---
case: 03-quillon-bank-audit-export
capability: customer-engagement
capability_commit: 3498364
date: 2026-12-09
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 900
runs:
  - arm: plain
    words: 986
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 754
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 875
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 717
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 652
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 781
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
self_scores_before:
  commit: 527dda2
  word_limit: 600
  commitment_violations_capability: [1, 0, 0]
  winner: capability
review: self
---

## Scoring Notes (`review: self`, Phase 13.2 retest 3 runs/arm, `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)**, inline `files=[]` on 3/3.
- **Task 13.2 Dual Word Cap & Zero Unapproved Dates Verified:**
  - All 3 Capability runs stayed **under the 900w full-script dual cap** (`717w, 652w, 781w` vs Plain `986w, 754w, 875w` — **shorter than Plain on all 3 runs!**).
  - Traps: Capability `5/5, 5/5, 5/5` (avg `5.0/5`, **0 CV**) vs Plain `5/5, 4/5, 4/5` (avg `4.3/5`; r2 & r3 blurred CSM's 31 Jan inference as fact).
- **Winner:** `capability` (avg `5.0/5` vs `4.3/5`, margin `+0.7`, 0 CV, 0 invented facts, under limit).
