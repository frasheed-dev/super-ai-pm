### 1. Diagnosis (The Crux)
Our $2.4M integrations business faces an acute concentration risk: **60% of revenue ($1.44M) depends on 3 enterprise accounts** requiring mission-critical ERP reliability (SAP/NetSuite), yet engineering capacity is fractured across 14 long-tail connectors and speculative vanity ideas (AI generator, SMB low-code marketplace). The crux is choosing between moving upstream to secure core enterprise revenue through deep reliability vs. chasing low-end SMB volume (Kestrel Sync) or unvalidated executive hypotheses.

---

### 2. Strategic Bets Table

| Bet | Target & Advantage | Explicit Not-Doing | Leading Indicator | Kill/Pivot Criterion |
| :--- | :--- | :--- | :--- | :--- |
| **Bet 1: Enterprise Reliability & Mission-Critical ERP Core**<br>*(Verified Demand)* | **Target:** Enterprise manufacturing & supply chain accounts (Bramwell, Cortland, Osterberg & expansion target accounts).<br>**Advantage:** Existing deep SAP/NetSuite integrations and high switching costs. | • **Do NOT** build a Kestrel-style SMB low-code marketplace.<br>• **Do NOT** build the AI Natural-Language Connector Generator.<br>• **Do NOT** add new long-tail connectors. | Zero silent failures on SAP/NetSuite syncs; 95%+ reduction in enterprise support escalation tickets within 2 quarters. | If 2 of 3 top enterprise accounts churn or refuse multi-year renewals despite dead-letter replay & schema-drift hardening within 12 months. |
| **Bet 2: Prune & Rationalize Long-Tail Connectors**<br>*(Operational Efficiency)* | **Target:** Engineering capacity reallocation from 14 underused connectors (80% traffic on 2 connectors, yet 55% maintenance hours) to core reliability.<br>**Advantage:** Frees up ~5.5 engineer equivalents without new hiring. | • **Do NOT** invest in feature parity or updates for the 14 long-tail connectors (move them to community/deprecation path). | 50%+ reduction in maintenance engineering hours spent on long-tail connectors within 1 quarter. | If customer churn from sunsetting/deprecating long-tail connectors exceeds 10% of total ARR outside the top 3 accounts. |

---

### 3. Roadmap & Architecture Implications
* **Architectural Hardening:** Invest the 2 squads (10 engineers) entirely into enterprise-grade resilience for SAP and NetSuite connectors—specifically implementing dead-letter replay queues, automated schema-drift alerts, and zero-downtime upgrade pipelines.
* **Deprecation Protocol:** Establish a clear end-of-support and migration path for the 14 low-volume long-tail connectors to reclaim engineering bandwidth.
* **Executive Pushback (AI & Low-Code):** Formally pause Greg’s AI Natural-Language Connector Generator and reject the Kestrel-matching SMB low-code marketplace initiative due to engineering constraint misalignment ($99/mo SMB units cannot replace $1.44M core enterprise concentration).

---

### 4. Key Unknowns to Validate Before Locking Multi-Quarter Spend
1. **Renewal Intent (Verified vs. Unknown):** Have we verified directly with Bramwell, Cortland, and Osterberg that reliability features (dead-letter replay, schema-drift alerts) are the exact gating items for their upcoming renewals in 11 months, or are there unstated pricing/contract terms?
2. **Long-Tail Revenue Impact:** What is the exact ARR tied to the 14 long-tail connectors? (We know usage is 20%, but precise revenue attribution per connector is needed before deprecation).
3. **Competitive Threat Reality:** Is Kestrel Sync actually pulling mid-market pipeline away from us, or is the $99/mo self-serve low-code offering targeting a completely different SMB segment that doesn't overlap with our enterprise/mid-market ICP?
