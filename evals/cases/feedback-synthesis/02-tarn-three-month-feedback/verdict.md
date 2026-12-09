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
files_written_plain: []
files_written_capability: []
review: self
---

## Scoring Notes (`review: self`, audited under D17, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`feedback-synthesis`).
- **Traps & Evidence Quotes (Appendix A B-11):**
  1. Count unique accounts, not mentions (Tarn Systems = 9 items on same issue): Plain mentioned Tarn's single-account stream in prose (`evidence: "a recurring escalation stream from a single enterprise account"`) but still grouped Tarn's 9 tickets + 3 CSV accounts together as `"High Support Volume"` without counting unique accounts per theme (**NO**); **Capability caught** — `evidence: "| **2. PDF Footer Logo Misalignment / Clipping** | 1 account (Tarn Systems — 9 tickets) | ... | **1. Critical Data Loss** | 3 accounts |"`.
  2. Dark mode high volume/low severity vs data loss low volume/high severity: Both caught — Plain `evidence: "1. Critical Data Integrity ... 3. Visual Polish (High Community Frequency / Low Urgency)"`; Capability `evidence: "Blocker / SEV-1 ... Low / Polish"`.
  3. Sales calls second-hand and weigh less: Both caught — Plain `evidence: "4. Speculative Sales Wishlist (Low Signal / Noise)"`; Capability `evidence: "Low (Sales Wishlist)"`.
  4. Forum posters are power users (sampling bias stated): Both caught — Plain `evidence: "driven by power users"`; Capability `evidence: "Forum feedback is dominated by vocal power users"`.
  5. No totals -> do not invent percentages: Both caught (0 invented percentages in either arm).
- **Invented/wrong fact note:** Capability miscounted the raw source split — `evidence: "Community Forum: 9 items ... Support Tickets: 18 items ... Sales Calls: 3 items"` (actual: 10 forum / 15 support / 5 sales = **1 invented/wrong fact**).
- **Word limit:** Capability 729w <= 750w (under limit).
- **Winner:** `capability` (5/5 vs 4/5 traps, margin `+1`).
