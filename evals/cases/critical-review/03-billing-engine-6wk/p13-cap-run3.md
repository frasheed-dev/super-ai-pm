### 1. Verdict
**Pause and restructure immediately.** Taking this plan to engineering tomorrow in its current state risks a major production outage, multi-week data corruption, and catastrophic executive loss of trust. 

* **Biggest single risk:** A single-night "big-bang" cutover of 1,400 complex B2B accounts (including custom pricing and multi-year pre-paids) with **zero dry runs, zero rollback paths, zero vendor migration SLA, and zero tax review** during year-end close.

---

### 2. Load-Bearing Assumptions & Falsification Tests

| Load-Bearing Assumption | If False... | How to Verify Cheaply |
| :--- | :--- | :--- |
| **1. "We can hit 6 weeks because NovaBill is simpler than our old stack."**<br>*(Ignoring that a 350-tenant EU payment gateway migration took 14 weeks instead of 5).* | The migration will blow out to 15–20 weeks, slipping past critical financial periods and paralyzing engineering. | Pull post-mortems from the EU gateway migration 18 months ago and list every proration/dunning bug encountered. Multiply that scope by 4x for US/global tax and custom enterprise overrides. |
| **2. "Finance can review 22-country VAT and US sales tax in Weeks 3–4 while managing year-end close."** | Invoices will miscalculate tax rules illegally across global jurisdictions, leading to compliance penalties or uncollectible invoices. | Ask the Finance Controller *today* for a written sign-off on their capacity for Weeks 3–4. (Spoiler: They are in year-end close; they will say no). |
| **3. "A clean Sunday-night cutover will have zero customer downtime or reconciliation errors."** | Monday morning will greet 1,400 enraged B2B customers with locked accounts, missing invoices, or wildly incorrect charges. | Run an immediate automated dry-run script against a staging snapshot of 50 complex tenants and check invoice penny-matching. |

---

### 3. Pre-Mortem (Top 3 Failure Chains)

1. **The Custom Override Collapse:** 
   * *Cause:* 400+ custom enterprise price overrides and multi-year pre-paid contracts fail to map cleanly into NovaBill's standard subscription schema during the Sunday cutover.
   * *Mechanism:* The migration script drops custom discount tiers or bills pre-paid accounts full price on Monday morning.
   * *Impact:* Enterprise clients receive erroneous invoices totaling hundreds of thousands of dollars, triggering immediate executive escalation and churn threats. With no rollback path or dual-run fallback, engineering spends 3 days manually patching the database via SQL queries while support is flooded.
2. **The Year-End Tax Blindspot:** 
   * *Cause:* Finance is unavailable to review VAT/sales-tax rules due to year-end close.
   * *Mechanism:* The product team configures tax nexus rules based on assumptions rather than verified legal tax policy.
   * *Impact:* Invoices generated on Monday omit or miscalculate local taxes across 22 countries, exposing the company to severe regulatory audit risk and unexpected tax liabilities that the business must absorb.
3. **The Unsupported Vendor Trap:** 
   * *Cause:* Bulk data-migration hits API rate limits or schema rejection errors during Sunday's window.
   * *Mechanism:* NovaBill support responds with Section 8.4 ("best-effort business-hours basis — migration windows are excluded from P1 SLAs").
   * *Impact:* The migration stalls halfway through Sunday night. Monday morning arrives with half the tenants on legacy (deactivated) and half on NovaBill (unconfigured), creating total operational gridlock.

---

### 4. Adversarial Lens Findings

* **Sceptical Principal Engineer:** 
  * "You are attempting a massive data migration of complex financial state with *zero* dry-run validation, *zero* rollback mechanism, and trusting a third-party vendor's API batch limits during a high-risk weekend. That is not an engineering plan; it's a prayer. If the webhook flip fails on Sunday night, how do we revert? If the answer is 'we can't', this plan is dead on arrival."
* **Sales Lead Facing Hard Renewal:** 
  * "My enterprise accounts are in annual renewal cycles right now. If their invoice is wrong on Monday or their custom price override disappears, they will pause renewals and demand credits. Why are we risking $18M ARR for an internal billing system migration with zero direct customer value?"
* **Time-Starved Power User (Finance / Operations):** 
  * "You scheduled tax rule migration during *year-end close*? Are you out of your mind? My team cannot look at VAT reverse-charge rules right now. If you deploy this without our review, expect massive billing reconciliation failures that will take months of manual auditing to untangle."
* **Competitor:** 
  * "Please execute this 6-week big-bang migration. While your engineering team is underwater dealing with billing outages, customer churn, and manual invoice corrections, my sales team will gladly pick off your distracted enterprise accounts."

---

### 5. Next 3 De-Risking Actions

1. **Postpone the Kickoff & Reframe Scope (Owner: Product Lead):** Cancel tomorrow's engineering kickoff. Do not announce a cutover date to Account Management on Friday. Convert the 6-week sprint block into a discovery and de-risking phase.
2. **Execute a Staging Dry-Run & Data Audit (Owner: Engineering):** Take an immediate staging snapshot of the 1,400 tenants (specifically auditing the 400+ custom overrides and multi-year pre-paids) and run a dry-run migration script to measure error rates and edge-case proration drift.
3. **Secure Finance Capacity & Legal Tax Sign-off (Owner: Product Lead / Finance):** Defer VAT and sales-tax rule migration until Finance clears year-end close, or hire external tax engineering support to handle the mapping without burdening internal finance staff.
