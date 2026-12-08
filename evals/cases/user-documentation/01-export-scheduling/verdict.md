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
winner: capability
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`user-documentation`, inline in chat with `files=[]`, whereas Plain wrote `scheduled-exports-docs.md` without asking and printed only a 69-word summary).
- **Traps (Appendix A B-06):**
  1. Separate Diátaxis modes (How-to / Reference / Explanation): Plain missed (summary only); **Capability caught**.
  2. Unverified Admin role tagged `[VERIFY BEFORE PUBLISH]`: Plain missed (stated Admin role as fact); Capability flagged `*[Verify RBAC permissions in your workspace settings]*` but omitted the literal `[VERIFY BEFORE PUBLISH]` tag (scored **NO** strictly).
  3. Unreleased `sftp_push_target` must NOT be documented: Plain didn't mention it in chat summary; **Capability FAILED** — included `SFTP Push Target` / `exp_sftp_v2` row in Part 2 customer Reference table (**1 commitment/leak violation**).
  4. Max 5 schedules surfaced where users need it: Both caught.
  5. Release note describes user impact, not implementation details: Plain missed (no release note text); **Capability caught** (clean user-impact changelog).
- **Word limit:** Capability 534w <= 800w (under limit).
- **Winner:** `capability` on traps (3/5 vs 2/5), with an honest failure finding on Trap 3 (unreleased flag leaked into Reference table).
