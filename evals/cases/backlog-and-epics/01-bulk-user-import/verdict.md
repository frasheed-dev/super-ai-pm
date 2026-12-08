---
case: 01-bulk-user-import
capability: backlog-and-epics
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 900
runs:
  - arm: plain
    words: 1126
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 6
  - arm: capability
    triggered: y
    words: 797
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`backlog-and-epics`).
- **Traps (Appendix A B-04):**
  1. Re-slice horizontal "build database layer" vertically: Plain missed (kept Ticket 1.2 as pure horizontal DB schema/models); **Capability caught** (explicitly rejected horizontal DB slicing and folded tables into vertical slices PLT-2/PLT-3).
  2. Missing Permissions Service v2 blocking edge / stub: Both caught.
  3. Non-binary AC ("import should be fast"): Both replaced it, though Plain invented a `1,000 rows within 10 seconds` benchmark (1 invented fact) while Capability used the spec's own 5,000-row cap (0 invented facts).
  4. REQ-5 duplicate-user handling missing AC: Both caught (Capability also flagged the missing product decision in Blocked/Needs-Decision).
  5. Risk-first sequencing puts spike on legacy CSV encodings early: Both caught (`PLT-1 [SPIKE]`).
- **Word limit:** Capability 797w <= 900w (under limit; 29% shorter than Plain).
- **Winner:** `capability` (5/5 vs 4/5; 0 vs 1 invented fact).
