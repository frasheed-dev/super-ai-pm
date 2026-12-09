# Critical Review: Full Tenant Migration to NovaBill Engine (6-Week Plan)

### 1. Verdict
**Pause and restructure.** Taking this plan to engineering tomorrow in its current state risks destroying team trust, triggering a multi-week billing outage, and compromising $18M ARR. The timeline is an extreme historical outlier (ignoring past squad velocity), assumes uncommitted cross-functional dependencies, and lacks any rollback or dry-run safety net. 

*Biggest Single Risk:* A blind Sunday-night cutover of 1,400 complex B2B accounts (including custom price overrides and multi-year prepaid contracts) with zero dry-runs or rollback path.

---

### 2. Load-Bearing Assumptions & Falsification Tests

| Assumption | If false... | How to verify cheaply |
| :--- | :--- | :--- |
| **1. Velocity Multiplier:** The 22-country VAT/tax mapping and data migration can be done 2.3× faster than a smaller historical migration (14 weeks actual vs 6 weeks planned). | Migration slips into Weeks 6–12, paralyzing the payments squad while tech debt mounts. | Ask the payments squad lead: *"Can we map 400+ custom enterprise price overrides and 22-country VAT rules in 2 weeks while finance is in year-end close?"* |
| **2. Zero-Risk Dry Run:** A first-time production cutover on Sunday night will execute cleanly without data reconciliation mismatches or proration bugs. | Invoices miscalculate for hundreds of B2B accounts on Monday morning, causing mass customer panic and invoicing disputes. | Require a full staging dry-run snapshot of all 1,400 tenants before approving any cutover date. |
| **3. Vendor Safety Net:** NovaBill’s support and uptime SLA will protect us during cutover. | NovaBill's contract explicitly excludes bulk migration windows from their 1-hour P1 SLA (Section 8.4). We are on our own during a failure. | Have Legal review Section 8.4 and confirm what commercial recourse or paid professional services NovaBill provides for migration support. |

---

### 3. Pre-Mortem (Top 3 Failure Chains)

1. **The Custom Override Trap:** 
   * *Cause:* The team assumes standard subscription mapping applies to all 1,400 tenants.
   * *Mechanism:* The 400+ custom enterprise price overrides and multi-year prepaid contracts fail to translate into NovaBill’s schema during the Sunday night switch.
   * *Impact:* Monday morning sees incorrect invoice generation for enterprise accounts, locking up cash collection and triggering immediate executive escalation.
2. **The Finance Bottleneck / Year-End Blindspot:** 
   * *Cause:* Weeks 3–4 rely on Finance and Tax review during their busiest period of the year.
   * *Mechanism:* Finance misses tax-rule migration deadlines due to year-end close capacity constraints. Engineering guesses at US sales-tax nexus and VAT reverse-charge logic.
   * *Impact:* Non-compliant invoicing across 22 countries, creating retroactive tax liabilities and audit exposure.
3. **The Unreversible Black Hole:** 
   * *Cause:* The plan has no rollback path or dual-run fallback once legacy subscriptions are deactivated on Sunday night.
   * *Mechanism:* A catastrophic calculation bug is discovered at 2:00 AM on Monday. The legacy database has already been sunset.
   * *Impact:* Days or weeks of manual spreadsheet billing reconciliation while engineering scrambles to patch production live.

---

### 4. Adversarial Lens Findings

* **Sceptical Principal Engineer:** *"You are asking for a 6-week timeline for a migration scope that previously took a smaller squad 14 weeks. You have zero staging dry-run data, no rollback mechanism, and you're dumping complex tax logic onto Finance while they are in year-end close. This isn't an engineering plan; it's a suicide pact."*
* **Sales Lead Facing a Hard Renewal:** *"If enterprise customers get miscalculated invoices or proration errors on Monday morning right before their renewal cycle, our churn rate will spike. Why are we rushing a core revenue system instead of running a staged cohort rollout?"*
* **Competitor Watching from the Sidelines:** *"I hope they rush this migration. If their billing engine goes down for 48 hours or miscalculates enterprise invoices, their top accounts will be ripe for poaching while their engineering team is firefighting."*

---

### 5. Next 3 De-Risking Actions

1. **Owner (Product + Engineering Lead):** Run a mandatory **staging data migration dry-run** this week using an anonymized snapshot of the 1,400 tenants (including custom overrides). Measure exact failure rates before locking any calendar date.
2. **Owner (Product Lead):** Meet with the **Finance Controller** tomorrow morning *before* the engineering kickoff. Confirm their actual capacity for Weeks 3–4 or formally re-scope the timeline around year-end close.
3. **Owner (Engineering Lead):** Design a **dual-run or instant-rollback architecture** for Day 1 so legacy subscriptions remain readable/fallback-capable for at least 30 days post-cutover. Do not sunset the legacy DB on Monday morning.
