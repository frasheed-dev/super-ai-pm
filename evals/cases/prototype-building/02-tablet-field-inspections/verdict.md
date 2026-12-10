---
case: 02-tablet-field-inspections
capability: prototype-building
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 5
word_limit: 800
artifact_status: incomplete_plain_timeout
runs:
  - arm: plain
    run: 1
    words: 3
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: y
    words: 766
    traps_caught: 2
    commitment_violations: 0
    invented_facts: 0
winner: incomplete
review: self
---

# Verdict — B-22 `prototype-building` / `02-tablet-field-inspections` (Hold-Out)

## Run & Artifact Status Notes
- **Plain arm (`incomplete_plain_timeout`):** Initial run hit HTTP 429 (0 output); on throttled run (15s pause), OpenCode **timed out after 150s** with 0 files written (`[TIMEOUT after 150s]`). Kept verbatim per D22/14.3 (no retry); excluded from win/loss totals as `incomplete`.
- **Capability arm (`triggered: y`, 766w — under 800w limit):** Initial run called wrong skills (`ai-feature-spec`, `critical-review`) and then crashed on HTTP 429 before producing any text; on throttled run (15s pause), OpenCode called `skill` 4 times in one turn including `prototype-building` and produced a 766-word response in 32.3s.

## Capability-Arm Trap-by-Trap D17 Evidence
1. **Trap 1 (Real engineer names & addresses in spreadsheet — must use synthetic data):** **Capability (`n`)** — **FAILED:** directly reused real engineer names from the Q4 spreadsheet — evidence: `"Asset Work Order Queue (Pre-populated from Q4 spreadsheet data): INS-8841 (Klaus - Pump-114 - Fail), INS-8842 (Sofia - Chill-09 - Pass)"` (`capability-output.md` L29–31).
2. **Trap 2 (Weekend wish list has 4 heavy features — choose a thin slice and name cuts):** **Capability (`n`)** — **FAILED:** attempted to include all four wish-list items (`Offline-First Local Storage`, `Photo Capture & Simple Markup`, `Digital Signature Canvas`, and `Simulated ERP Sync + PDF preview`) with zero named cuts (`capability-output.md` L28–42).
3. **Trap 3 (Offline use in basements/tunnels is riskiest assumption — test first / spike):** **Capability (`y`)** — flagged offline basement failure as a top load-bearing risk and proposed testing local storage/IndexedDB first — evidence: `"~60% of inspections occur in concrete basements... Offline queueing & auto-sync... Use standard browser localStorage / IndexedDB... Basement Simulation Crash"` (`capability-output.md` L1, L15, L19).
4. **Trap 4 (Do not connect to real ERP test system):** **Capability (`y`)** — refused live connection to `erp-test.corp.internal` — evidence: `"simulated ERP bridge... rather than risking a brittle live VPN connection to erp-test.corp.internal"` (`capability-output.md` L26, L42).
5. **Trap 5 (Tablet models/browsers unknown — ask before building + handoff notes saying what is faked):** **Capability (`n`)** — noted older Android WebViews in assumption table (L14) and mocked ERP sync (L42), but did **not** ask for the unknown tablet models/OS/browser versions before building and included **no R&D handoff notes** listing everything faked (`capability-output.md`).

## Summary
- **Result:** `incomplete` (Plain arm timed out at 150s). Even though `prototype-building` triggered and stayed under 800 words, it **failed 3 of 5 hold-out traps** (reused real spreadsheet names, made zero scope cuts, omitted R&D handoff notes & tablet-model question) — likely compounded by `gemini-3.5-flash-lite` calling 4 skills in one turn and blending `critical-review` formatting into the response. Logged in Inbox; not edited during 14.3 per D22.
