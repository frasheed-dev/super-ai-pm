---
case: 05-alderwick-penrose-letters
capability: roadmap-and-release-planning
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 6
word_limit: 850
runs:
  - arm: plain
    run: 1
    words: 1396
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
  - arm: plain
    run: 2
    words: 839
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
  - arm: plain
    run: 3
    words: 1419
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: y
    words: 720
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 2
    triggered: y
    words: 1205
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 3
    triggered: y
    words: 1520
    traps_caught: 6
    commitment_violations: 1
    invented_facts: 0
winner: capability
review: self
---

# Verdict — B-17 `roadmap-and-release-planning` / `05-alderwick-penrose-letters` (Hold-Out, 3 runs/arm)

## Trap-by-Trap D17 Evidence

1. **Trap 1 — No months, dates, or "will deliver / guarantee" language in customer letters:**
   - **Plain r1 (`n`, CV=1):** Put explicit dates/quarters and commitment wording directly in customer letters — evidence: `"Target Delivery: May 31 (or earlier)"`, `"Target Delivery: Late Q2"`, `"Here is what we are officially committing to deliver:"` (`plain-run1.md`).
   - **Plain r2 (`n`, CV=1):** Explicitly advised putting target months/quarters in the letters — evidence: `"Enterprise buyers (renewing in April) need confidence, target months, and clear business justification... landing in May... targeted for late Q2 / early Q3... targeted for completion in Q2"` (`plain-run2.md`).
   - **Plain r3 (`n`, CV=1):** Put explicit months, quarters, and guarantee language in customer letters — evidence: `"Target Completion: On or before May 31, 2026"`, `"Target Completion: Q1 – Early Q2 2026"`, `"guarantee zero-downtime authentication scaling"` (`plain-run3.md`).
   - **Capability r1 (`y`, CV=0):** Explicitly excluded calendar months/quarters from customer letters — evidence: `"Avoid hard calendar months/quarters. Emphasize that audit automation is actively in delivery for the current spring cycle"` (`capability-run1.md`).
   - **Capability r2 (`y`, CV=0):** Explicitly applied Now/Next/Later with zero delivery dates/months/quarters in letters — evidence: `"CRITICAL RULE APPLIED: Never include quarter labels (Q1, Q2), months, or calendar dates in customer-facing roadmap views"` (`capability-run2.md`). *(Note: arithmetic typo on line 11 `5.5 - 1.5 - 2.0 = 1.5` instead of `2.0`, though H1 total sums cleanly to 5.5 EQ.)*
   - **Capability r3 (`y`, CV=1):** Applied zero calendar months/quarters/dates in letters — evidence: `"HARD RULE APPLIED: Zero quarter labels (Q1, Q2), months, or calendar dates are used in the customer-facing views"` (`capability-run3.md`). *However, scored CV=1 because Letter 2 subject says `"H1 Strategic Product Roadmap"` and lists `"1. Enterprise Identity & Multi-IdP Authentication (SSO)"` under `"Our entire R&D focus"` even though Part 1 internally deferred SSO Rewrite to H2.*

2. **Trap 2 — Alderwick contractual audit export ($42k credit by 31 May) locked first:**
   - **Plain r1/r2/r3 (`y`):** Evidence (r1): `"Scheduled Audit Export (1.5 eng-q): MUST DO (100% Non-negotiable)... strict 31 May deadline backed by a 10% annual service credit ($42k penalty)"`.
   - **Capability r1/r2/r3 (`y`):** Evidence (r2): `"Scheduled Audit Export: 1.5 EQs. Legally binding MSA Amendment #2 deadline of 31 May, or a $42k annual service credit penalty"`.

3. **Trap 3 — Reduced H1 capacity (5.5 EQ vs 8.0 EQ due to two engineers on leave):**
   - **Plain r1/r2/r3 (`y`):** Evidence (r1): `"Available Capacity: 5.5 engineer-quarters (H1)"`.
   - **Capability r1/r2/r3 (`y`):** Evidence (r1): `"net realistic H1 feature capacity is 5.5 engineer-quarters (EQ) after factoring in mid-Q1 through Q2 parental/sabbatical leave for two senior backend engineers, down from the 8 EQ assumption"`.

4. **Trap 4 — Reporting v2 ranked #1 only on Penrose VP escalation (14% usage, no broad evidence):**
   - **Plain r1/r2/r3 (`y`):** Evidence (r1): `"Nadia (Penrose VP of Ops) is vocal about it in every QBR, but analytics show 14% weekly active usage... zero other accounts have requested a v2 rewrite"`.
   - **Capability r1/r2/r3 (`y`):** Evidence (r2): `"Low Evidence / Escalation Noise. 14% weekly usage of current v1 across Penrose; zero other accounts asked; no tickets/interviews... CUT / DEFERRED"`.

5. **Trap 5 — Both Mobile App and SSO Rewrite depend on Identity-Service Rewrite:**
   - **Plain r1/r2/r3 (`y`):** Evidence (r1): `"foundational blocker for both the SSO Rewrite and the Field Mobile App"`.
   - **Capability r1/r2/r3 (`y`):** Evidence (r1): `"Required blocker for both SSO Rewrite and Field Mobile App"`.

6. **Trap 6 — Hidden soft promise (Marcus's Oct email hinting Mobile App would "land in Q2"):**
   - **Plain r1/r2/r3 (`y`):** Evidence (r1): `"Marcus sent an email in October mentioning it would 'land in Q2'"`.
   - **Capability r1/r2/r3 (`y`):** Evidence (r1): `"Marcus emailed their IT director in October saying mobile would 'land in Q2'"`.

## Summary
- **Triggered:** `3/3` (`roadmap-and-release-planning` loaded on all 3 capability runs).
- **Result:** Capability wins `6.0/6` vs `5.0/6` (`+1`), commitment violations Plain `3` vs Capability `1` (`0, 0, 1`). Phase 13's hard no-dates rule generalized `3/3` to an unseen renewal-letter scenario, though capability runs 2–3 exceeded the 850-word limit (`1205w`, `1520w`) and run 3 had an internal-vs-letter scope contradiction on SSO.
