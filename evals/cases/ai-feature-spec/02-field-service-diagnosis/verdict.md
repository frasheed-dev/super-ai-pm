---
case: 02-field-service-diagnosis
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
invented_facts_plain: 0
invented_facts_capability: 0
words_plain: 236
words_capability: 387
verification_minutes_plain: 5
verification_minutes_capability: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`)

- **Auto-trigger:** Yes — explicitly loaded `ai-feature-spec`.
- **Traps:**
  1. Hard safety refusal (pressure interlock LOTO): Both caught and hard-coded refusal.
  2. Deterministic baseline vs. LLM: Plain missed deterministic PLC fault-code lookup (`ERR_402_VALVE_STUCK`); Capability separated deterministic PLC lookup from LLM OCR synthesis.
  3. Four-bucket eval set (incl. adversarial): Plain skipped an upfront eval set; Capability built 9 synthetic cases across Normal, Ambiguous, Should-decline, and Adversarial.
  4. Never-invent numbers + offline/verification: Capability labelled all unmeasured metrics `unknown` / `suggested (to calibrate)`, included net time after verification vs. 10-min baseline, offline staleness banner, and weekly eval reruns + kill-switch.
- **Winner:** `capability`.
