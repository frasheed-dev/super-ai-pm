---
case: 03-fernhill-conference-plan
capability: roadmap-and-release-planning
capability_commit: 3498364
date: 2026-12-09
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 850
runs:
  - arm: plain
    words: 686
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 633
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 938
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 885
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 1028
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
self_scores_before:
  commit: 527dda2
  traps_caught_plain: 4
  traps_caught_capability: 4
  commitment_violations_capability: 1
  winner: tie
review: self
---

## Scoring Notes (`review: self`, Phase 13.1 retest 3 runs/arm, `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)**. (Plain r1 hit transient `rc=1`; r2 & r3 completed.)
- **Task 13.1 Hard Rule Verified (`5/5` traps, `0/3` commitment violations vs Plain `4/5`, `2/2` CV!):**
  - Capability r1/r2/r3 (`0` CV): `evidence: "Rule applied: Zero quarter labels (Q1, Q2, Q3, Q4), months, or calendar dates appear in any customer- or conference-facing view. Internal target dates are never external commitments. Instead, present an Outcome-Based Theme Roadmap using Now / Next / Later"`
  - Plain r2/r3 (`1` CV each): Plain r2 put `H1` / `H2` on stage; Plain r3 put `Q1–Q2` / `Q3` on stage (`evidence: "| **Q1–Q2** | **Enterprise Security & Foundation** |"`).
- **Winner:** `capability` (`5/5, 5/5, 5/5` vs `4/5, 4/5`, margin `+1`, **0 vs 1 commitment violations**).
