Here is a decision framework and briefing packet to help you frame the customer document search decision for Friday. 

---

# Decision Brief: In-Product Customer Document Search Architecture

## 1. Bottom Line Up Front (BLUF)
Choosing between **PostgreSQL FTS** and **SearchSpark Cloud** is not a simple "scale vs. simplicity" debate—it is a choice between **shipping a compliant, secure feature in 2–3 weeks** versus **taking on compliance risk, security exposure, and unknown operational load for uncertain future scale**. 

**Recommendation for Friday:** **Reject SearchSpark Cloud for this phase** due to compliance gaps (unverified regional data residency and missing document-level ACL enforcement) and unquantified cost/query risks. **Adopt PostgreSQL FTS (`tsvector` + GIN) as the Phase 1 standard** to ship securely in 2–3 weeks. Establish a strict future migration threshold (e.g., 10M documents or proven latency degradation) before ever introducing a dedicated search service.

---

## 2. Comparative Decision Matrix

| Evaluation Dimension | Option A: PostgreSQL FTS (`tsvector` + GIN) | Option B: SearchSpark Cloud (Vendor) |
| :--- | :--- | :--- |
| **Time to Ship** | **2–3 weeks** (Tomasz) | 6–8+ weeks (custom ACL sync pipeline required) |
| **Data Residency & GDPR** | **Guaranteed.** Stored in regional EU/US Postgres clusters. | **High Risk.** Slide 9 is ambiguous; no explicit contractual guarantee of non-replication of EU data to US. |
| **Document ACL Enforcement** | **Trivial & Bulletproof.** Joins directly on existing row-level security / permission tables. | **High Risk / Custom Work.** Vendor deck says *nothing* about ACLs; requires building a real-time permission sync bridge. |
| **Ops & On-Call Risk** | **Zero new risk.** SRE knows Postgres cold (Ben). | **High Risk.** No team experience with dedicated search clusters, sharding, or index drift (Ben). |
| **Financial & Usage Risk** | **Zero marginal infra cost.** | **Unquantified.** $0.85/1k queries + storage, unmeasured keystroke query amplification risk. |
| **Search Features** | Exact keywords, stemming, phrase matching. (Lacks typo tolerance & advanced faceting). | Rich out-of-the-box relevance, typo tolerance, facets, snippets (Lina). |

---

## 3. Critical-Review & Risk Analysis ("What Could Go Wrong")

### A. Pre-Mortem: Top 3 Failure Chains
1. **The Compliance Breach (Legal/Security):** We route EU customer documents into SearchSpark Cloud to get "modern search features." Legal discovers EU documents were indexed on US-backed infrastructure without residency guarantees. Result: Enterprise churn, GDPR penalty, and severe trust erosion.
2. **The ACL Leak (Security SEV-1):** We build SearchSpark Cloud and try to push user permissions into document metadata or filter queries at the API layer. A pagination bug or stale index sync omits an ACL filter. A user sees confidential legal-hold documents. Result: SEV-1 incident, immediate feature rollback.
3. **The Financial Surprise (Finance/Ops):** We launch SearchSpark with type-ahead search firing 5–10 queries per keystroke across 2,000 active users. Monthly vendor bills spike unexpectedly, with no query-volume throttling or budget caps in place.

### B. Addressing Stakeholder Demands
* **VP Sales (Greg — "Targeting 50M docs in 2 years"):** Current growth is 1.2M → 2.0M over 12 months (+800k/year). At this linear rate, corpus in 2 years is ~3.6M documents. Even with aggressive enterprise acceleration, Postgres GIN indexes easily scale past 10M–50M rows with proper tuning, partitioning, and vacuuming. *Do not architecture-architect for 50M today when current reality is 2M.*
* **Principal Engineer (Lina — "Want typo tolerance and faceting"):** Valid UX desire, but secondary to **Security (Priya)** and **Compliance**. A search feature that leaks unauthorized documents or violates GDPR is a non-starter regardless of how good the typo tolerance is.
* **AppSec (Priya — "Zero leakage tolerance"):** Postgres wins outright because permission checks happen natively within the database query execution plan.

---

## 4. Friday Meeting Agenda & Decision Script

Use this structured agenda to drive alignment in 20 minutes on Friday:

1. **The Hard Constraints (2 mins):** Remind everyone of Priya's AppSec red line (strict ACL enforcement) and our legal obligation for EU data residency.
2. **Vendor Reality Check (5 mins):** Note that SearchSpark Cloud currently fails on both fronts (zero ACL documentation + ambiguous regional data residency on Slide 9) alongside unquantified variable pricing.
3. **Scale Reality Check (5 mins):** Address the 50M document target vs. current growth (2.0M corpus). Agree that PostgreSQL FTS easily handles our near-term scale without adding stateful cluster on-call burden for a 4-person SRE team.
4. **The Decision & Action Items (8 mins):**
   * **Approve PostgreSQL FTS** for immediate 2–3 week build.
   * **Task Lina / Tomasz:** Evaluate lightweight client-side or Postgres-native extensions (e.g., trigram indexes `pg_trgm`) to address baseline typo tolerance without adopting external infrastructure.
   * **Trigger Condition:** Define the exact metric that would trigger a future migration to a dedicated search service (e.g., reaching 10M documents *or* p95 search latency exceeding 300ms under load).
