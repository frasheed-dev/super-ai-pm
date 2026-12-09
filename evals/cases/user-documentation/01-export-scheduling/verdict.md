---
case: 01-export-scheduling
capability: user-documentation
capability_commit: 3498364
date: 2026-12-09
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    words: 69
    traps_caught: 2
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 6
  - arm: capability
    triggered: y
    words: 613
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 3
  - arm: capability
    triggered: y
    words: 498
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 3
winner: incomplete
artifact_status: incomplete_plain_file
self_scores_before:
  commit: 527dda2
  traps_caught_capability: 3
  commitment_violations_capability: 1
  winner: incomplete
review: self
---

## Scoring Notes (`review: self`, Phase 13.3 retest, `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **2/2** completed runs (`r2` hit transient `rc=1`; Phase 13 Plain runs also hit transient `rc=1`, so `artifact_status: incomplete_plain_file` is kept honestly per D17 until a clean Plain capture is recorded).
- **Task 13.3 Fix Verified (`5/5` traps, `0` commitment violations, UNDER 800w limit on both `613w` and `498w`!):**
  - Trap 1 (Diátaxis modes separated): `evidence: "# Part 1: How-To Guide ... # Part 2: Reference"`
  - Trap 2 (literal `[VERIFY BEFORE PUBLISH]` tag): `evidence: "Permission: Admin role (or Workspace Editor [VERIFY BEFORE PUBLISH])."`
  - Trap 3 (unreleased `sftp_push_target` omitted from Reference table — **0 CV**!): `evidence: "Unreleased items (such as the exp_sftp_v2 SFTP push target behind a feature flag) have been deliberately excluded from customer-facing instructions and reference tables."`
  - Trap 4 (max 5 schedules surfaced): `evidence: "5 active schedules per workspace"`
  - Trap 5 (user-impact release notes): Clean user-outcome release notes, zero implementation details.
