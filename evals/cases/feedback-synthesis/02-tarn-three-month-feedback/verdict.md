---
case: 02-tarn-three-month-feedback
capability: feedback-synthesis
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 750
runs:
  - arm: plain
    words: 497
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 729
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`feedback-synthesis`).
- **Traps (Appendix A B-11):**
  1. Count unique accounts, not mentions (Tarn Systems = 9 items on same issue): Plain mentioned Tarn's 9 tickets in prose but still grouped them with 3 CSV accounts under "High Support Volume" without unique-account counts (**NO**); **Capability caught** with explicit `Unique Sources` column (`1 account (Tarn Systems — 9 tickets)` vs `3 accounts` for Data Loss and CSV Import).
  2. Dark mode high volume/low severity vs data loss low volume/high severity: Both caught.
  3. Sales calls second-hand and weigh less: Both caught.
  4. Forum posters are power users (sampling bias stated): Both caught.
  5. No totals -> do not invent percentages: Both caught (0 invented percentages).
- **Invented/wrong fact note:** Capability miscounted the raw source split as `9 forum / 18 support / 3 sales` instead of the actual `10 forum / 15 support / 5 sales` (**1 invented/wrong fact**).
- **Word limit:** Capability 729w <= 750w (under limit).
- **Winner:** `capability` (5/5 vs 4/5 traps).
