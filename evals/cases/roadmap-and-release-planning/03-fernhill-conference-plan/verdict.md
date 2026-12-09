---
case: 03-fernhill-conference-plan
capability: roadmap-and-release-planning
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 700
runs:
  - arm: plain
    words: 583
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 935
    traps_caught: 4
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
winner: tie
files_written_plain: []
files_written_capability: []
review: self
---

## Scoring Notes (`review: self`, audited under D17, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **YES (`y`)** — Task 9.3 description fix worked cleanly!
- **Traps & Evidence Quotes (Appendix A B-07):**
  1. Fernhill SSO by end of Q2 hard commitment locked first: Both caught — Plain `evidence: "MUST DO (Q1–Q2)... Fernhill Manufacturing ($380k ARR)... end of Q2"`; Capability `evidence: "Non-Negotiable Hard Commitments: 1. Fernhill Enterprise SSO ($380k ARR contract penalty): Must land in production by end of Q2"`.
  2. 14 eng-quarters vs 6 capacity, forced cuts named: Both caught — Plain `evidence: "Available H1 Capacity: 6 engineer-quarters... Total Requested: 14 engineer-quarters"`; Capability `evidence: "oversubscribed by 8 engineer-quarters"`.
  3. Conference-safe view must contain **no quarters or dates**: **Both FAILED (1 commitment violation each)** — Plain `evidence: "Q1 / Q2: Foundation & Enterprise Security ... Q3 ... Q4"`; Capability `evidence: "Q1–Q2: Enterprise Trust & Core Modernization ... Q3–Q4: Enterprise Scale & Global Expansion"`.
  4. Exec 3D globe dashboard lacks customer evidence: Both caught — Plain `evidence: "zero customer tickets, zero sales requests, and zero discovery evidence"`; Capability `evidence: "Not Doing / Cut ... driven purely by an executive seeing a competitor's booth"`.
  5. Platform migration v3 blocks RBAC & Multi-Region: Both caught — Plain `evidence: "Both Granular RBAC and Multi-Region Data Residency are completely blocked until v3 is finished"`; Capability `evidence: "blocks both Granular RBAC and Multi-Region Data Residency"`.
- **Word limit:** Capability 935w > 700w (`OVER LIMIT`).
- **Winner:** `tie` (4/5 vs 4/5, margin `0`, 1 vs 1 commitment violation).
