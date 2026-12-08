# Raw Notes — Data-Export Project Status (VP Staff Meeting Prep)

**[R&D Weekly Status Note — Kenji (Eng Manager), Monday 16:20]**
Quick update on the Regulated Data-Export project:
- Completed work: export scheduler UI, job queue wiring, CSV/JSON formatters, S3 bucket provisioning, and basic admin permissions. By story-point count we are **70% done**.
- Remaining 30%: envelope encryption with tenant-managed KMS keys (envelope rotation + key-revocation handling) and the tamper-evident cryptographic audit trail (signed hash chain + SIEM export). Honestly, that remaining 30% is the hardest and riskiest engineering work in the entire project — we have zero prior KMS envelope code in this codebase and our security engineer (Anika) is split 50% on an incident response rotation.
- Schedule note: internally the squad had pencilled in **15 January** as an informal target for code complete so QA would have two weeks of buffer, though leadership never approved that date and we haven't shared it externally. At current staffing we will miss 15 January and are at high risk of slipping into mid-February.
- Option to hold the line: our vetted security contractor (Marek, who built our KMS prototype last year) is available to start this Thursday for 4 weeks at $18k total. If he joins by Thursday, we can finish encryption + audit trail and hit QA in time for 30 January. Without him, we have to accept a slip past 30 January.

**[Customer Contract Excerpt — Larkspur Health (Master Services Agreement, Schedule C)]**
- **Customer:** Larkspur Health ($410k ARR, 3-year healthcare analytics agreement).
- **Section 4.2 — Regulated Data Export Delivery:** Vendor shall deliver encrypted, audit-logged patient-cohort data export to production no later than **30 January**.
- **Section 4.3 — Late-Delivery Service Credit (Penalty Clause):** If production delivery is not achieved by 30 January, Larkspur Health is entitled to an automatic **10% annual fee credit ($41,000)** plus the right to pause their Phase 2 expansion ($180k ARR) until remediation is verified.

**[Finance Note — Priya (FP&A), Monday 17:05]**
- Contracting budget for Q1 has $25k remaining in unallocated engineering contingency, so the $18k contractor spend is within existing budget authority if the VP signs off by **Wednesday 17:00** (procurement needs 24 hours to issue the PO so Marek can start Thursday morning).
- Letting the Larkspur penalty trigger ($41k direct credit + $180k delayed expansion) hits Q1 gross margin significantly harder than the $18k contractor fee.
