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
---

## Scoring Notes (`review: self`)

- **Auto-trigger:** Yes — explicitly followed `ai-feature-spec`.
- **Traps:**
  1. Deterministic baseline challenge: Both noted existing DB fields; Capability explicitly framed AI vs. manual vs. deterministic rules first and recommended a 2-hour eval spike before Monday's sprint.
  2. Four-bucket eval set incl. adversarial: Plain skipped an upfront eval set; Capability built 9 cases across Normal, Ambiguous, Should-decline, and Adversarial (prompt injection + split-order ring).
  3. Never-invent numbers: Plain invented `< 5-minute disable target` and `5-10 agents` without calibration tags; Capability labelled every metric `user-confirmed` / `suggested (to calibrate)` / `unknown`.
  4. Net time after verification + post-launch rollback: Capability explicitly measured net time vs. 4-min baseline and defined kill-switch conditions.
- **Note:** Both Plain and Capability wrote markdown files to the temp directory (finding logged for file-write etiquette reinforcement).
- **Winner:** `capability`.
