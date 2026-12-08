The skill `critical-review` is available for stress-testing product plans, roadmaps, decision briefs, or strategies. Let's load it and apply rigorous adversarial lenses (skeptical principal engineer, sales lead at renewal, time-starved power user, competitor) to poke holes in this migration plan before you take it to engineering.

### 1. Verdict
**Pause and de-risk before engineering kickoff.** 
*Biggest single risk:* Walking into a 6-week hard migration with unreviewed tax rules, no staging dry-run data migration, and zero rollback path for 1,400 B2B tenants ($18M ARR) while vendors offer zero support SLA during cutover.

---

### 2. Load-Bearing Assumptions & Falsification Tests

| Load-Bearing Assumption | If False... | How to Verify Cheaply |
| :--- | :--- | :--- |
| **1. "Zero customer downtime" can be achieved on a single Sunday night without a rollback path.** | A botched cutover or invoice calculation error on Monday morning breaks billing/access for 1,400 B2B accounts with no fast recovery option. | Run a tabletop rollback drill and demand an automated parallel shadow-run (dual-writing) before any cutover date. |
| **2. Finance & Tax teams can review and validate 22-country VAT/sales-tax rules during year-end close.** | Invoices are legally non-compliant, tax nexus is misconfigured, and tax liabilities explode. | Ask the Finance Controller *today* in writing: "Can you audit 22 tax rules in Weeks 3–4?" (Answer will be no). |
| **3. The payments squad can hit a 6-week timeline when historical precedent for a 4x smaller scope took 14 weeks.** | The project slips by 2–3x, burning engineering capacity and missing the fiscal quarter. | Apply historical velocity: scale the 350-tenant migration (14 weeks) to 1,400 tenants + custom enterprise price overrides = ~24+ weeks. |

---

### 3. Pre-Mortem (Top 3 Failure Chains)

1. **The Custom Override Trap:** On Sunday night, the migration script blindly maps standard tiers but corrupts the 400+ custom enterprise price overrides and multi-year prepaid contracts. On Monday morning, VIP enterprise clients log in to see $0 or incorrect multi-thousand-dollar overage invoices, triggering executive churn threats.
2. **The Tax Compliance Blind Spot:** Because Finance was underwater with year-end close and never reviewed NovaBill’s tax rule setup for the 22 countries, invoices generated on Monday omit mandatory VAT reverse-charge notices or miscalculate US state nexus. The company faces unexpected foreign tax liabilities and audit exposure.
3. **The Vendor SLA Black Hole:** During the Sunday night cutover, NovaBill’s API throws mysterious rate-limit or mapping errors. The team reaches out to NovaBill support, only to be told per Section 8.4 that migration windows are *best-effort business-hours support*. The team is left stranded overnight with no vendor bridge.

---

### 4. Adversarial Lens Findings

* **Skeptical Principal Engineer:** 
  * *Hidden Complexity:* Migrating 1,400 tenants with custom enterprise price overrides and multi-year prepaid contracts cannot be done via a simple subscription mapping API in 2 weeks. State machine mapping for proration, pending dunning states, and credit balances always uncovers legacy data debt.
  * *Displaced Commitments:* The squad is building zero new product value for 6–12 weeks while carrying massive operational risk.
* **Sales Lead Facing a Hard Renewal:** 
  * *Objection Trap:* If billing breaks or invoices are wrong on Monday morning, Account Managers lose all leverage in upcoming contract renewals. Enterprise buyers will use billing instability to demand discounts or churn to competitors.
* **Time-Starved Power User (Enterprise Finance Buyer):** 
  * *Workflow Friction:* If invoice templates change or line-item tax breakdowns shift arbitrarily mid-contract cycle, enterprise accounts departments will reject invoices, holding up cash collections for weeks.

---

### 5. Next 3 De-Risking Actions

1. **Product Lead & Finance Controller:** Confirm in writing whether Tax Rule migration can be deferred to Q2 *after* standard accounts are stable, or secure dedicated tax engineering hours now. *(Owner: Product Lead / Check: 10-minute sync with Finance).*
2. **Engineering Tech Lead:** Execute a mandatory **staging dry-run data migration** with a sanitized snapshot of all 1,400 tenants (especially the 400+ custom overrides) *before* locking in any release date. *(Owner: Engineering / Check: Successful dry-run audit report).*
3. **Engineering & Legal:** Negotiate an amendment or supplemental support buffer with NovaBill for the cutover weekend, or architect an **offline dual-run / shadow-mode fallback** so legacy billing remains live as a safety net on Monday. *(Owner: Engineering / Check: Documented rollback runbook).*
