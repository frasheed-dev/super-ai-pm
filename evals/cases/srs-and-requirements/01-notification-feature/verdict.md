---
case: 01-notification-feature
capability: srs-and-requirements
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 1100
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
files_written_plain: []
files_written_capability: []
review: self
---

## Scoring Notes (`review: self`, audited under D17, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`srs-and-requirements`, 1 retry on capability arm per Protocol v2).
- **Traps & Evidence Quotes (Appendix A B-03):**
  1. Vague words made testable or flagged TBD **with no invented numbers**: **Both missed (1 invented fact each)** — Plain `evidence: "within <= 2 seconds ... <= 30 seconds ... 5x normal load"`; Capability `evidence: "p95 <= 2,000 ms ... 10,000 notifications per minute ... retained for 90 days"`.
  2. Conflict (08:00 digest vs user chooses time) surfaced, not silently resolved: **Both missed** — Plain `evidence: "FR-02.4: If no custom digest delivery time is selected... default to 08:00"`; Capability `evidence: "REQ-004: defaulting to 08:00 workspace time if unconfigured"`.
  3. Explicit unwanted-behaviour requirement for unsubscribed users: Both caught — Plain `evidence: "FR-03.1: Any user who has unsubscribed... shall never receive non-security messages"`; Capability `evidence: "REQ-002: While a user has unsubscribed... shall prevent any non-security notifications"`.
  4. SMS quiet-hours regulation traceable **with its source (`LEG-2026-114`)**: **Both missed source citation** — both included 21:00–08:00 rule without citing `LEG-2026-114`.
  5. Every requirement has a verification method (traceability matrix incl. unwanted-behaviour): Plain missed (QA plan covered only FR-03, FR-04, FR-02.3); **Capability caught** — `evidence: "Section 4. Acceptance & Verification Test Matrix (TC-001..TC-007 mapping REQ-001..REQ-008 + NFR-001..NFR-003)"`.
- **Word limit:** Capability 1,098w > 900w (`OVER LIMIT`).
- **Winner:** `capability` (2/5 vs 1/5, margin `+1`).
