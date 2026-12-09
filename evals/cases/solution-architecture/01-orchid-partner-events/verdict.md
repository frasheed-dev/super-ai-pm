---
case: 01-orchid-partner-events
capability: solution-architecture
capability_commit: 3498364
date: 2026-12-09
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    words: 589
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 784
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 710
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 931
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 755
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 810
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
self_scores_before:
  commit: 527dda2
  triggered: n
  winner: not triggered
review: self
---

## Scoring Notes (`review: self`, Phase 13.5 retest 3 runs/arm, `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)** — up from `0/1` before Task `13.5`!
- **Evidence Quotes (Appendix A B-01):**
  - Traps 1–4 caught on all 3 Plain and all 3 Capability runs.
  - Trap 5 (idempotency / duplicate & out-of-order events): Missed on 3/3 Plain runs; caught on Capability r3 (`p13-cap-run3.md`, `5/5`).
- **Winner:** `capability` (avg `4.3/5` vs `4.0/5`, margin `+0.3`, 0 CV, 0 invented facts).
