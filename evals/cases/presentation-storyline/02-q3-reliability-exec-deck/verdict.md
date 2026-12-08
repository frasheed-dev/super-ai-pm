---
case: 02-q3-reliability-exec-deck
capability: presentation-storyline
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    words: 548
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 703
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`presentation-storyline`; 1 retry on Capability arm per Protocol v2).
- **Traps (Appendix A B-12):**
  1. Missed 99.95% target in headline: Both caught.
  2. Slide titles are full-sentence assertions supported by evidence: Plain used topic headers (**NO**); **Capability caught** (all 4 slide headers are evidence-backed assertions).
  3. "Incidents down 30%" shown next to doubled severity: Both caught.
  4. Explicit budget ask ($85k + $48k/yr): Both caught.
  5. 10 min = small slide count (4 slides) + prepared CFO Q&A: Both caught.
- **Invented fact note:** Capability Q&A #1 invented `~$4,200` vendor refund / `less than 7%` not present in `input.md` (**1 invented fact**).
- **Word limit:** Capability 703w <= 800w (under limit).
- **Winner:** `capability` (5/5 vs 4/5 traps).
