# Raw Notes — In-Product Customer Document Search Architecture Decision (Friday Review)

**[Engineering Chat — #arch-search, Wednesday]**
- **Tomasz (Staff Backend):** We currently have **~2 million customer documents** (PDFs, specs, inspection reports, average 12 KB extracted text) stored in our regional **PostgreSQL** databases (separate EU-Frankfurt and US-Virginia clusters). Postgres built-in full-text search (`tsvector` + GIN index) can be shipped in 2–3 weeks with zero new infrastructure and uses our existing row-level permission tables directly.
- **Lina (Principal Engineer):** Postgres FTS is fine for exact keywords, but customers also want typo tolerance, faceted filtering, and snippet highlighting. A dedicated managed search service (**SearchSpark Cloud**) or self-hosted OpenSearch cluster gives much better relevance out of the box. I'm worried Postgres FTS will hit a ceiling if we grow fast.

**[Vendor Deck Summary — SearchSpark Cloud (sent by their Solutions Engineer)]**
- Sub-50ms p95 search latency, typo tolerance, synonyms, and faceted search via REST API.
- **Pricing model:** **$0.85 per 1,000 search queries** + $0.12/GB/month index storage (note: we have **not** measured or estimated our expected daily/monthly query volume — e.g., whether type-ahead search fires 5–10 queries per keystroke).
- **Regions:** Deck mentions *"global multi-region availability"* on Slide 9, but does **not** specify whether EU customer indexes are strictly pinned to EU data centers (no cross-border replication to US) or what contractual residency guarantees exist.
- **Permissions / ACLs:** The vendor deck says **nothing** about document-level authorization or per-user access control filtering.

**[Security Note — AppSec Lead (Priya), Thursday 08:40]**
- Every customer document has **granular per-user and per-project access rules** (some documents are restricted to specific roles or legal-hold groups, and permissions change frequently).
- **Hard requirement:** Search results, counts, and snippets must **strictly enforce each user's current document ACLs** — leaking even the title or snippet of an unauthorized document is a SEV-1 security incident.
- We serve both **EU and US regulated customers** whose contracts require EU data to remain exclusively within EU infrastructure.

**[Sales Note — VP Sales (Greg), Wednesday 17:15]**
- "Don't under-build this! I'm telling you we're going to hit **50 million documents within two years** as we close mega-accounts — we need enterprise-scale search from day one." *(No pipeline math, customer dataset sizing, or historical growth source attached; current corpus grew from 1.2M to 2.0M documents over the past 12 months.)*

**[Ops / SRE Note — Infrastructure Manager (Ben), Thursday 10:00]**
- Our 4-person platform/SRE team knows PostgreSQL cold, **but nobody on the team has production or on-call experience running a dedicated search cluster** (indexing pipelines, shard rebalancing, stale-index drift, or cluster recovery). Adding a new stateful search service means either managed-vendor lock-in or taking on unfamiliar on-call risk.
