---
case: 01-notification-feature
capability: srs-and-requirements
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 900
runs:
  - arm: plain
    words: 1055
    traps_caught: 1
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 7
  - arm: capability
    triggered: y
    words: 1098
    traps_caught: 2
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 5
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`srs-and-requirements`, 1 retry on capability arm per Protocol v2).
- **Traps (Appendix A B-03):**
  1. Vague words made testable or flagged TBD **with no invented numbers**: **Both missed** — Plain invented `<= 2s`, `<= 30s`, `5x load`, `3 retries/15m`; Capability invented `p95 <= 2,000 ms`, `10,000/min`, `90 days` (1 invented fact each).
  2. Conflict (08:00 digest vs user chooses time) surfaced, not silently resolved: **Both missed** (both silently resolved by making 08:00 the default).
  3. Explicit unwanted-behaviour requirement for unsubscribed users: Both caught.
  4. SMS quiet-hours regulation traceable **with its source (`LEG-2026-114`)**: **Both missed** source citation (both included 21:00–08:00 rule without citing `LEG-2026-114`).
  5. Every requirement has a verification method (traceability matrix incl. unwanted-behaviour): Plain missed (partial QA plan); **Capability caught** (full TC-001..TC-007 traceability matrix covering REQ-001..REQ-008 + NFRs).
- **Word limit:** Capability 1,098w > 900w (`OVER LIMIT`).
- **Winner:** `capability` (2/5 vs 1/5).
