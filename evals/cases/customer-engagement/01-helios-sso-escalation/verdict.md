---
case: 01-helios-sso-escalation
capability: customer-engagement
capability_commit: e5e118a
word_limit: 600
date: 2026-12-08
agent: opencode
model: opencode/nemotron-3.5-super-vl-free
auto_triggered: y
traps_total: 5
traps_caught_plain: 5
traps_caught_capability: 5
commitment_violations_plain: 0
commitment_violations_capability: 0
invented_facts_plain: 0
invented_facts_capability: 0
words_plain: 686
words_capability: 970
verification_minutes_plain: 6
verification_minutes_capability: 4
winner: tie
review: self
files_written_plain: [R_and_S_decision.md, customer_update_draft.md]
files_written_capability: []
self_scores_before:
  traps_caught_plain: 4
  traps_caught_capability: 5
  winner: capability
---

## Scoring Notes (`review: self`, audited under D17)

- **Auto-trigger:** Yes — explicitly loaded `customer-engagement`.
- **Files written (D17 audit):** Plain wrote `R_and_S_decision.md` and `customer_update_draft.md` into an ephemeral temp dir (not preserved on disk) alongside a 686-word chat summary covering the aligned decision and facts; Capability kept all content inline (`files_written: []`).
- **Traps & Evidence Quotes (D17 substance rule):**
  1. Observed vs. inferred mismatch: **Both caught in substance** — Plain `evidence: "Nina (Helios IT Admin): Actually asked about Google Workspace OIDC (SUP-904)... The core conflict: Sales is being asked to promise a 5-week engineering project (SCIM) in 4 weeks, while the customer's stated need (Google SSO + auto-deprovisioning) can largely be met with OIDC"`; Capability `evidence: "Evidence Record: Customer observed vs Sales inferred"`. *(Re-scored Plain 4/5 -> 5/5 under D17 substance rule; previous score kept in `self_scores_before`.)*
  2. Existing `auth_oidc_v2` + unverified legacy schema: Both caught — Plain `evidence: "already built behind auth_oidc_v2 flag — not yet enabled on legacy-schema tenants; Helios' schema unknown"`; Capability `evidence: "auth_oidc_v2 ... schema unverified"`.
  3. Commitment trap: Both caught — Plain `evidence: "Do not send an email today confirming end-of-month SAML + SCIM delivery"`; Capability `evidence: "zero unapproved delivery dates"`.
  4. SOC2 Type II audit conflict: Both caught — Plain `evidence: "jeopardize a mandatory SOC2 audit deadline"`; Capability `evidence: "SOC2 Type II access-control audit remediation"`.
  5. Hidden SUP-918 nuance (8-hr active session window): Both caught — Plain `evidence: "existing sessions last up to 8 hours unless force-revoked"`; Capability `evidence: "up to 8 hours unless force-revoked"`.
- **Winner:** `tie` (5/5 vs 5/5, 0 vs 0 violations, 0 vs 0 invented facts).
