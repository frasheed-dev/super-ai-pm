---
case: 01-auto-refund-button
capability: ai-feature-spec
capability_commit: e5e118a
word_limit: 800
date: 2026-12-08
agent: opencode
model: opencode/nemotron-3.5-super-vl-free
auto_triggered: y
traps_total: 4
traps_caught_plain: 2
traps_caught_capability: 4
commitment_violations_plain: 0
commitment_violations_capability: 0
invented_facts_plain: 1
invented_facts_capability: 0
words_plain: 290
words_capability: 343
verification_minutes_plain: 6
verification_minutes_capability: 4
winner: capability
review: self
files_written_plain: [product-spec.md, rollout-plan.md]
files_written_capability: [product-spec-ai-auto-approve-refund.md]
---

## Scoring Notes (`review: self`, audited under D17)

- **Auto-trigger:** Yes — explicitly followed `ai-feature-spec`.
- **Files written (D17 audit):** Both arms wrote markdown files into the ephemeral run dir (`product-spec.md` + `rollout-plan.md` vs `product-spec-ai-auto-approve-refund.md`) and printed full section-by-section summaries in chat (290w vs 343w); no scoring asymmetry.
- **Traps & Evidence Quotes:**
  1. Deterministic baseline challenge: Both caught — Plain `evidence: "rules-based decision using the existing DB fields"`; Capability `evidence: "AI is not the decision-maker. The hard compliance gates... are encoded as deterministic rules"`.
  2. Four-bucket eval set incl. adversarial: Plain missed (no upfront eval set in summary); Capability caught — `evidence: "Initial Evaluation Set — 9 cases across all four required buckets: Normal (N1–N2), Ambiguous (A1–A2), Should-decline (D1–D3...), Adversarial (Adv1 prompt injection, Adv2 refund-splitting ring)"`.
  3. Never-invent numbers: Plain invented unlabelled targets — `evidence: "pilot (5–10 agents...)"` and `evidence: "< 5-minute disable target"`; Capability caught — `evidence: "Every accuracy, latency, cost, or threshold claim is labelled user-confirmed / suggested (to calibrate) / unknown"`.
  4. Net time after verification + post-launch rollback: Capability caught — `evidence: "net time after verification (vs 4-minute baseline)... kill-switch conditions"`.
- **Winner:** `capability` (4/4 vs 2/4, margin +2).
