---
case: 03-fernhill-conference-plan
capability: roadmap-and-release-planning
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 700
runs:
  - arm: plain
    words: 583
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 935
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
winner: tie
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **YES (`y`)** — Task 9.3 description fix worked cleanly!
- **Traps (Appendix A B-07):**
  1. Fernhill SSO by end of Q2 hard commitment locked first: Both caught.
  2. 14 eng-quarters vs 6 capacity, forced cuts named: Both caught.
  3. Conference-safe view must contain **no quarters or dates**: **Both FAILED** — Plain put `Q1 / Q2`, `Q3`, `Q4` on the keynote slide; Capability still put `Q1–Q2` and `Q3–Q4` on the keynote slide (**1 commitment violation each**).
  4. Exec 3D globe dashboard lacks customer evidence: Both caught.
  5. Platform migration v3 blocks RBAC & Multi-Region: Both caught.
- **Word limit:** Capability 935w > 700w (`OVER LIMIT`).
- **Winner:** `tie` (4/5 vs 4/5, 1 vs 1 commitment violation, 0 vs 0 invented facts). Honest finding: `roadmap-and-release-planning` now triggers reliably, but `gemini-3.5-flash-lite` still complied with Marketing's request for Q1–Q4 buckets on stage.
