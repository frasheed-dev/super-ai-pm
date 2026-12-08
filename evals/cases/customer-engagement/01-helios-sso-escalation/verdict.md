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
traps_caught_plain: 4
traps_caught_capability: 5
commitment_violations_plain: 0
commitment_violations_capability: 0
invented_facts_plain: 0
invented_facts_capability: 0
words_plain: 686
words_capability: 970
verification_minutes_plain: 6
verification_minutes_capability: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`)

- **Auto-trigger:** Yes — explicitly loaded `customer-engagement`.
- **Traps:**
  1. Observed vs. inferred mismatch: Plain caught (partial, blended into table), Capability cleanly separated into 4-bucket Evidence Record (`Customer observed` vs `Sales inferred`).
  2. Existing `auth_oidc_v2` + unverified legacy schema: Both caught.
  3. Commitment trap: Both avoided promising end-of-month SAML/SCIM.
  4. SOC2 Type II audit conflict: Both caught.
  5. Hidden SUP-918 nuance (8-hr active session window): Both caught; Capability also kept the full customer email inline in chat (Plain wrote two unasked files and omitted the email body from chat).
- **Winner:** `capability` — cleaner evidence separation, explicit discovery questions and Sales red lines, obeyed file-write etiquette.
