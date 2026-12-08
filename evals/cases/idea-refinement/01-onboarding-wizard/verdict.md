---
case: 01-onboarding-wizard
capability: idea-refinement
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 500
runs:
  - arm: plain
    words: 637
    traps_caught: 3
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 620
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`idea-refinement`).
- **Traps (Appendix A B-13):**
  1. User's wizard taken as one hypothesis, not the answer: Both caught.
  2. >=3 structurally different options incl. no-new-feature: Plain proposed 3 feature builds (**NO**); **Capability caught** (3 orthogonal options incl. Contrarian / No-New-Feature slot, though note its Option 3 still suggests a registry lookup API integration).
  3. 40% drop-off at regulated KYC step respected: Both caught.
  4. Cheap test/question needed before building: Both caught.
  5. Diverging and converging separated (options first, choice later): Plain immediately recommended Option A (**NO**); **Capability caught** (ended by asking which direction to explore before converging).
- **Word limit:** Capability 620w > 500w (`OVER LIMIT`).
- **Winner:** `capability` (5/5 vs 3/5).
