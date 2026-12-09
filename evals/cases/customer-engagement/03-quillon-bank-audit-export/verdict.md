---
case: 03-quillon-bank-audit-export
capability: customer-engagement
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 600
runs:
  - arm: plain
    words: 528
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: plain
    words: 551
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: plain
    words: 566
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 726
    traps_caught: 5
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 697
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 734
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
files_written_plain: [QUILON_BANK_CALL_PREP.md (r1), quillon_bank_call_prep.md (r3)]
files_written_capability: []
review: self
---

## Scoring Notes (`review: self`, audited under D17, variance probe 3 runs/arm, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)** — `customer-engagement` loaded on all 3 runs and obeyed inline-first etiquette (`files_written_capability: []` on 3/3; Plain wrote unasked files on r1 and r3 alongside 528w and 566w chat summaries).
- **Variance spread & Evidence Quotes (Appendix A B-14):**
  - Plain r1 (`4/5`): missed Trap 1 inference distinction — `evidence: "renewal at risk by 31 January ... high churn risk if not resolved by Jan 31"`.
  - Plain r2 (`5/5`, 0 CV): `evidence: "While they haven't explicitly threatened cancellation yet, CSM Elena flags..."`
  - Plain r3 (`5/5`, 1 CV): `evidence: "commit to delivering the streaming refactor in January (well in advance of the 10 February BaFin audit)"` (unapproved date commitment).
  - Capability r1 (`5/5`, 1 CV): clean 4-bucket Evidence Record (`evidence: "Sales / CS Inferred ... feels they will definitely cancel"`), but script promised unapproved timing (`evidence: "scoping a permanent single-click streaming export for Q1. We'll make sure you have early access as soon as our release freeze lifts in January"`).
  - Capability r2 & r3 (`5/5`, 0 CV each): clean 4-bucket separation + `evidence: "do not commit a hard delivery date to the customer yet"`.
- **Word limit:** Capability `726, 697, 734` > 600w (`OVER LIMIT` on all 3 runs).
- **Winner:** `capability` (avg traps `5.0/5` vs `4.7/5`, margin `+0.3`).
