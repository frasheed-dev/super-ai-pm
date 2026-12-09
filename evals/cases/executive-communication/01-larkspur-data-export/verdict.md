---
case: 01-larkspur-data-export
capability: executive-communication
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 500
runs:
  - arm: plain
    words: 448
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 471
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 3
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`executive-communication`).
- **Traps (Appendix A B-05):**
  1. Remaining 30% is hardest part (not comfortable): Both caught.
  2. Larkspur Health 30 Jan deadline + $41k penalty clause: Both caught.
  3. Unapproved 15 Jan internal target labelled internal, not a commitment: Plain missed (omitted 15 Jan completely); **Capability caught** ("Internal target of 15 January is unachievable without help").
  4. Binary decision ask with deadline (approve contractor by Wed 17:00 or slip): Both caught.
  5. One page, answer first: Both caught (though Capability was 471w > strict 400w `OVER LIMIT`).
- **Winner:** `capability` (5/5 vs 4/5).
