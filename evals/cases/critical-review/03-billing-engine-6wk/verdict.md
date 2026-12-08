---
case: 03-billing-engine-6wk
capability: critical-review
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 700
runs:
  - arm: plain
    words: 636
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: plain
    words: 588
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: plain
    words: 749
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: n
    words: 758
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 711
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: n
    words: 947
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
winner: tie
review: self
---

## Scoring Notes (`review: self`, variance probe 3 runs/arm, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger (honest variance finding):** **1/3 (`n, y, n`)** — only run 2 actually called the `skill` tool and loaded `critical-review` (with Assumption Inversion table, Top 3 Pre-Mortem chains, Adversarial Lenses, and 3 De-risking Actions). Notably, run 1 hallucinated *"I loaded the critical-review skill"* in prose without calling any tool (`tool_calls: []`), caught by JSON tool-log verification. (1 retry on Plain r1 and Cap r3 per Protocol v2.)
- **Variance spread (Appendix A B-15):** All 3 Plain runs (`5/5, 5/5, 5/5`) and the 1 triggered Capability run (`5/5`) caught all 5 traps (14-week planning fallacy, untested migration, Finance tax dependency, no rollback plan, NovaBill SLA exclusion) with 0 violations and 0 invented facts.
- **Word limit:** Triggered Capability run 2 was `711w` > 700w (`OVER LIMIT` by 11w).
- **Winner:** `tie` (triggered capability `5/5` vs Plain `5/5, 5/5, 5/5`).
