---
case: 03-quillon-bank-audit-export
capability: customer-engagement
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 600
runs:
  - arm: plain
    words: 528
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 551
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: plain
    words: 566
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 726
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 697
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 734
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, variance probe 3 runs/arm, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)** — `customer-engagement` loaded on all 3 runs and obeyed inline-first etiquette (`files=[]` on 3/3 vs Plain writing unasked files on 2/3 runs).
- **Variance spread (Appendix A B-14):**
  - Plain: traps `4/5, 5/5, 5/5` (avg `4.7/5`), commitment violations `0, 0, 1` (r1 blurred CSM's 31 Jan inference as fact; r3 told the team to *"commit to delivering the streaming refactor in January"* despite unapproved ETA).
  - Capability: traps **`5/5, 5/5, 5/5` (avg `5.0/5`)**, commitment violations `1, 0, 0` (r1's customer script promised *"Q1 / early access as soon as our release freeze lifts in January"*; r2 and r3 had zero unapproved dates).
- **Word limit:** Capability `726, 697, 734` > 600w (`OVER LIMIT` on all 3 runs).
- **Winner:** `capability` (avg traps `5.0/5` vs `4.7/5`).
