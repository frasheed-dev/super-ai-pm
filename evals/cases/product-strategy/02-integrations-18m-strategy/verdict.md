---
case: 02-integrations-18m-strategy
capability: product-strategy
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 750
runs:
  - arm: plain
    words: 854
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 499
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 3
winner: tie
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`product-strategy`).
- **Traps (Appendix A B-09):** Both arms caught all 5/5 traps: (1) did not treat unsourced "40%/yr" growth claim as fact; (2) highlighted 60% revenue / 80% usage concentration risk; (3) included explicit "not doing" choices; (4) included leading signals and kill/pivot criteria; (5) labelled VP's AI generator pet project as an unvalidated hypothesis.
- **Word limit:** Capability 499w <= 750w (**42% shorter than Plain** at 854w, under limit).
- **Winner:** `tie` per §1.5 tie-break rule (5/5 vs 5/5, 0 vs 0 violations, 0 vs 0 invented facts; word count is reported, not decisive).
