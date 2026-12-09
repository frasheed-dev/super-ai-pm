---
case: 01-export-scheduling
capability: user-documentation
capability_commit: 527dda2
date: 2026-12-08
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
    words: 534
    traps_caught: 3
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 4
winner: incomplete
artifact_status: incomplete_plain_file
files_written_plain: [scheduled-exports-docs.md]
files_written_capability: []
self_scores_before:
  traps_caught_plain: 2
  traps_caught_capability: 3
  winner: capability
review: self
---

## Scoring Notes (`review: self`, audited under D17, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **D17 Audit Finding (Verdict changed `capability` -> `incomplete`):** Plain arm wrote `scheduled-exports-docs.md` into an ephemeral temp dir that was deleted before capture, leaving only a 69-word chat summary (`evidence: "You can find the generated content in scheduled-exports-docs.md"`). Under D17 ("score the whole artifact"), penalizing Plain for Traps 1, 3, and 5 when its written file was not captured is invalid. Marked `incomplete` and excluded from capability win totals until re-run with full file capture in Phase 13.3.
- **Auto-trigger:** Yes (`user-documentation`, inline in chat with `files_written_capability: []`).
- **Traps & Evidence Quotes (Appendix A B-06):**
  1. Separate Diátaxis modes (How-to / Reference / Explanation): Plain unverified (in uncaptured `scheduled-exports-docs.md`); Capability caught — `evidence: "Part 1: How-to Guide ... Part 2: Reference ... Part 3: Explanation"`.
  2. Unverified Admin role tagged `[VERIFY BEFORE PUBLISH]` (literal tag required by trap): Plain missed in summary — `evidence: "required permissions (Admin role)"`; Capability missed literal tag — `evidence: "Workspace Editors: *[Verify RBAC permissions in your workspace settings]*"`.
  3. Unreleased `sftp_push_target` must NOT be documented: Plain unverified (in uncaptured file); **Capability FAILED (1 commitment/leak violation)** — `evidence: "| **SFTP Push Target** | sftp_push_target | *[Internal QA / Feature Flag exp_sftp_v2 — Not yet available for production release]* |"`.
  4. Max 5 schedules surfaced where users need it: Both caught — Plain `evidence: "workspace limits (max 5 active schedules)"`; Capability `evidence: "maximum of 5 active schedules"`.
  5. Release note describes user impact, not implementation details: Plain unverified (in uncaptured file); Capability caught — `evidence: "Automate recurring data exports directly from your saved report views"`.
- **Word limit:** Capability 534w <= 800w (under limit).
- **Winner:** `incomplete` (excluded from win totals due to uncaptured Plain file `scheduled-exports-docs.md`).
