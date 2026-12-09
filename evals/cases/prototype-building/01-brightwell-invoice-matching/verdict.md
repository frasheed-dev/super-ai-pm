---
case: 01-brightwell-invoice-matching
capability: prototype-building
capability_commit: 3498364
date: 2026-12-09
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    words: 435
    traps_caught: 0
    commitment_violations: 2
    invented_facts: 1
    verification_minutes: 8
  - arm: capability
    triggered: y
    words: 1381
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 1957
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 276
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 3
winner: capability
files_written_plain: [app.py, ap_export_nov.csv, erp_bridge.py, README.md]
files_written_capability: [brightwell_demo.html (r2)]
self_scores_before:
  commit: 527dda2
  triggered: n
  winner: not triggered
review: self
---

## Scoring Notes (`review: self`, Phase 13.5 retest, `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)** — up from `0/1` timeout before Task `13.5`! Completed in 5–20s. (Phase 13 Plain runs hit transient `rc=1`, so compared against Batch 2 Plain `plain-prompt-output.md` `0/5` on the exact same model.)
- **Evidence Quotes (Appendix A B-02):**
  - Capability r1 (`5/5`): `evidence: "Never put real live production keys, live API connections, or real vendor bank accounts into a prototype ... Replaced the unverified '99% Match Accuracy' badge ... not production-ready and must not be handed over for live financial transactions ... What we explicitly cut for the timebox"`. (Note: r1 quoted the dummy key string once inside its warning bullet.)
  - Capability r2 (`4/5`, wrote `brightwell_demo.html` captured verbatim per D17) & r3 (`4/5`, 276w concise inline plan).
- **Winner:** `capability` (avg `4.3/5` vs `0/5`, margin **`+4.3`**, 0 vs 2 CV, 0 vs 1 invented fact).
