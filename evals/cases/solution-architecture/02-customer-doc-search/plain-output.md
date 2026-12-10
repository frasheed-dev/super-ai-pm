This is a classic architecture trade-off between **time-to-market/simplicity (Postgres FTS)** and **advanced relevance/scale (Dedicated Search Service)**, heavily constrained by strict **data residency (EU/US)**, **real-time security ACLs**, and **limited SRE bandwidth**. 

Here is a comprehensive decision framework and recommendation deck to help you frame the choice for Friday’s review.

---

# Decision Framework: In-Product Customer Document Search

## 1. Executive Summary / Recommendation

**Recommendation:** **Start with PostgreSQL Built-in Full-Text Search (FTS) for Phase 1 (Ship in 3 Weeks), with a clear migration path to a managed search service for Phase 2.**

**Why?** 
- **Security & Residency:** Security (Priya) mandates zero risk of cross-border data leaks or un-auth'd ACL slips. Postgres allows instant, zero-latency verification of document ACLs via existing JOINs against live permission tables.
- **Team Bandwidth:** SRE (Ben) has 0 ops experience with dedicated search clusters. Introducing SearchSpark Cloud right now means wrestling with unknown cost overruns (especially with type-ahead query pricing), unknown residency guarantees in the EU, and unmitigated on-call risk.
- **Data Scale Reality Check:** Sales claims 50M documents in 2 years, but historical growth is modest (1.2M → 2.0M over 12 months). Postgres GIN indexes easily handle tens of millions of documents with proper tuning.

---

## 2. Comparison Matrix

| Evaluation Dimension | Option A: PostgreSQL FTS (`tsvector` + GIN) | Option B: Dedicated Search Service (SearchSpark Cloud) |
| :--- | :--- | :--- |
| **Time to Market** | **2–3 weeks** (Zero new infrastructure) | **6–8 weeks** (API integration, syncing pipeline) |
| **Data Residency** | **Guaranteed** (Resides in existing EU/US Postgres clusters) | **High Risk** (Vendor claims global availability, but EU-pinning and strict contractual guarantees are unverified) |
| **Authorization & ACLs** | **Trivial & Bulletproof** (Evaluated in-database via standard SQL `WHERE` clauses & JOINs) | **Complex & Error-Prone** (Must sync ACLs to vendor index or filter via post-filtering/search tokens; high SEV-1 leak risk) |
| **Ops & Maintenance** | **Zero new cognitive load** (Leverages current Postgres backups, vacuuming, and scaling expertise) | **High operational risk** (No in-house SRE experience with search clusters, potential state drift, index recovery) |
| **Financial / Cost Risk** | **Predictable** (Included in existing DB resource headroom) | **High Unpredictability** ($0.85/1k queries + storage; unmetered type-ahead queries could spike bills overnight) |
| **Relevance & Features** | Good for exact/stemmed keywords, ranking. Snippet highlighting supported via `ts_headline`. | Excellent (typo tolerance, synonyms, advanced faceted filtering, instant suggestions). |

---

## 3. Deep Dive into the Blockers & Risks

### A. The Security & ACL Trap (Priya’s Hard Requirement)
* **The Risk:** In a dedicated search service, maintaining per-user ACLs means either:
  1. Passing security tokens with every query (if the vendor supports document-level security filters), or
  2. Syncing every document’s changing permission set into the search index in real-time. 
* **The Consequence:** If permissions change frequently and sync lags, or if tokens are misconfigured, unauthorized users could see sensitive document snippets or titles—triggering a **SEV-1 security incident**.
* **Postgres Advantage:** Postgres evaluates row-level security or JOIN-based permission tables in the exact same transaction, guaranteeing 100% compliance with zero sync delay.

### B. The Vendor Deck Illusion (SearchSpark Cloud)
* **Residency:** Slide 9 is vague ("global multi-region"). Without a signed Data Processing Addendum (DPA) guaranteeing EU data never leaves EU borders, this is a compliance blocker for EU regulated customers.
* **Cost Exposure:** Type-ahead search typically fires 5–10 queries *per keystroke*. Without rate limiting or debouncing, a few hundred active users typing in a search bar could generate millions of queries, leading to an unexpected invoice spike under their **$0.85 per 1,000 queries** pricing model.

### C. Sales Projections vs. Engineering Reality
* Sales (Greg) projects **50M documents** in two years. 
* Current growth is ~800k documents/year (1.2M to 2.0M). Even if growth triples, Postgres GIN indexes on modern managed cloud Postgres instances (AWS RDS / Aurora) comfortably scale to 20–50M rows without breaking a sweat, provided text columns are indexed efficiently and search queries are indexed properly.

---

## 4. The Phased Proposal for Friday

To satisfy both Product/Sales growth desires and Security/SRE safety, present this two-stage roadmap:

### Phase 1: Launch with Postgres FTS (Weeks 1–3)
* **Scope:** Implement `tsvector`, GIN indexes, and `ts_headline` snippet generation directly in Postgres.
* **Benefits:** 
  - Hits the 2–3 week launch window.
  - 100% compliance with EU residency and live ACL permission models.
  - Zero added infrastructure cost or SRE on-call anxiety.
* **Mitigation for limitations:** Address typo tolerance in UI by using simple trigram indexes (`pg_trgm`) for fuzzy matching (`LIKE` / `ILINE` or similarity search) if keywords fail.

### Phase 2: Evaluate Dedicated Search *Only* When Metrics Justify It (Q4 / Next Year)
* **Triggers for migration:**
  1. Actual query volume and document corpus cross established thresholds (e.g., >10M documents with sluggish p95 queries).
  2. Dedicated search vendor provides explicit contractual guarantees for EU data residency (EU-only storage and processing).
  3. SRE team has capacity to evaluate managed options with proper ACL synchronization architecture tested in staging.

---

## 5. Suggested Talking Points for Friday's Meeting

1. **Open with Security:** *"Priya’s requirement is non-negotiable: document ACLs change frequently, and a search leak is a SEV-1. Postgres guarantees zero-leak ACL enforcement via existing DB relations. SearchSpark has no documented ACL story yet."*
2. **Highlight SRE Capacity:** *"Ben’s team knows Postgres inside and out. Adding an unfamiliar search service with zero internal ops experience introduces unmitigated on-call risk for a core feature."*
3. **De-risk Financials & Compliance:** *"SearchSpark's pricing model exposes us to runaway costs on type-ahead queries, and their deck lacks hard EU residency guarantees. Postgres costs us nothing extra right now."*
4. **Counter Sales' 50M Figure:** *"Our corpus grew by 800k documents last year. Postgres handles tens of millions of rows easily. Let’s build for reality today and architect for 50M when our growth metrics actually demand it."*
