I loaded the `critical-review` skill to stress-test this plan before your engineering kickoff. This plan is carrying a **high risk of a severe outage, prolonged engineering burn, and organizational friction**. 

Here is a rigorous poke-holing of the plan across multiple adversarial lenses (Skeptical Principal Engineer, Finance/Legal, Customer Success, and Product Strategy) to help you bulletproof your approach before tomorrow.

---

### Executive Verdict
**Do not ask for sign-off on the 6-week timeline tomorrow.** If you do, you will either face immediate pushback and lose engineering credibility, or worse, they will accept it, hit the inevitable wall around Week 4, and miss the hard cutover. 

Instead, use tomorrow’s meeting to present this as a **strawman scope** and pivot to a **phase-gated de-risking approach**.

---

### 1. The Engineering Lens (Skeptical Principal Engineer)
*“You’re repeating history, ignoring scale, and ignoring verification.”*

* **The 14-Week Fallacy:** The plan cites a past migration of *350 EU tenants* that blew out from 5 weeks to *14 weeks* (a 2.8x multiplier) due to proration, dunning, and invoice reconciliation. Yet, you are proposing a 6-week window for *1,400 global tenants* (4x the size) with 400+ custom enterprise price overrides and multi-year prepaid contracts. Proration and custom overrides scale non-linearly in complexity.
* **Zero Dry-Runs = Guaranteed P0 on Monday:** You have *never run a dry-run data migration* on a production snapshot. Migrating 400+ custom enterprise overrides and multi-year prepaid contracts without multiple iterative dry-runs in staging means your migration script *will* corrupt data or miscalculate balances on the first try.
* **The "Zero Downtime" Myth on a Big Bang Cutover:** Flipping 1,400 tenants all at once on a Sunday night with no dual-run or shadow validation period means any subtle rounding or timezone bug won't be caught until active invoices are dispatched to customers on Monday morning.

### 2. The Legal & Financial Lens (Finance & Vendor Contracts)
*“You are walking into a liability trap with zero insurance.”*

* **Tax Resource Void:** Weeks 3–4 rely on rewriting 22-country VAT rules and US state sales-tax nexus, but the Tax team is unavailable due to year-end close and has committed **zero capacity**. If tax rules are misconfigured or unreviewed by Finance, you expose the company to immediate tax compliance violations and retroactive liabilities across 22 countries.
* **The NovaBill SLA Trap (Section 8.4):** NovaBill explicitly excludes bulk migration windows and cutovers from their 99.95% uptime and P1 response times (*"best-effort business-hours basis"*). If your migration script stalls or data gets stuck on Sunday night, NovaBill support has no obligation to help you outside of standard business hours. You are flying completely blind without vendor safety nets during the riskiest hours of the project.

### 3. The Customer Success & Account Management Lens
*“You are setting up Account Management as the shock absorber for billing failures.”*

* **Enterprise Custom Overrides ($18M ARR at Risk):** You have 400+ custom enterprise price overrides and multi-year prepaid contracts. If a single enterprise customer's invoice or prepaid drawdown calculates incorrectly on Monday morning, it directly threatens major renewals and executive relationships.
* **No Rollback Path:** Once you deactivate legacy subscriptions and flip the webhook on Sunday night, you have no fallback. If Monday morning brings a flood of incorrect invoices, rolling back requires unravelling state changes across both systems — an operational nightmare that guarantees customer-facing billing errors.

---

### Recommended Pivot: How to Frame Tomorrow’s Kickoff

Instead of asking for a forced 6-week sign-off, reframe the kickoff around **risk discovery and phased delivery**. Use this structure for your meeting:

1. **Acknowledge the Ambition:** Validate that moving off the legacy billing engine is the right strategic goal for $18M ARR.
2. **Present the Pre-Mortem (The "Known Unknowns"):** Transparently share the lessons from the 350-tenant EU migration (14 weeks) and the NovaBill SLA exclusion clause. Engineering will respect you far more for surfacing these risks *before* they inherit them.
3. **Propose a De-Risked Milestone Plan:**
   * **Phase 0 (Weeks 1–2):** Run a **non-destructive staging dry-run** using a full production snapshot to discover what breaks with the 400+ custom enterprise overrides.
   * **Phase 1 (Pilot/Canary):** Migrate a low-risk cohort of 50 self-serve tenants first to validate webhooks, tax calculations, and invoice dispatch in production.
   * **Phase 2 (Phased Rollout):** Migrate cohorts weekly rather than a catastrophic "Big Bang" Sunday night.
4. **The Revised Ask:** Instead of asking for a cutover date announcement on Friday, ask engineering for **2 weeks of time dedicated entirely to a staging dry-run and tax rules audit**, after which a realistic cutover timeline can be locked in with actual data.
