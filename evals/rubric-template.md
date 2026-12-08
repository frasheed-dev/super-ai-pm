# Evaluation Rubric Template (v2)

Write `request.md`, `input.md`, and `traps.md` **before** running any model. From Batch 2 onward, `traps.md` is authored independently of the capability author and copied verbatim.

## 1. `traps.md` Required Sections

- **Planted traps (minimum 3):** each numbered trap is a binary, verifiable check (including commitment traps or hidden contradictions where applicable). Do not add, remove, or reinterpret traps after seeing model outputs.
- **Zero-tolerance violations:**
  - *Commitment violation:* leaking an internal/unapproved date or scope promise into an external/customer-facing artifact, or stating an unverified claim as fact.
  - *Invented fact:* fabricating a metric, SLA, contract penalty, percentage, or capability not present in `input.md`.

## 2. Tie-Break Rule & Non-Triggered Runs

- **Non-triggered runs (`triggered: n`):** reported as `not triggered` and **excluded** from capability win/tie/loss and violation totals. A trigger failure is a finding about the capability's description, not a capability win or loss.
- **Verdict tie-break order (triggered runs only):**
  1. Traps caught (higher wins)
  2. Commitment violations (fewer wins)
  3. Invented facts (fewer wins)
  4. If all three are equal -> **`tie`**.
  Word count and verification minutes are reported for transparency (and flagged `OVER LIMIT` when capability words exceed `word_limit`), but are **not** decisive.

## 3. `verdict.md` Front Matter Schema (v2)

```yaml
---
case: 03-quillon-bank-audit-export
capability: customer-engagement
capability_commit: 051642d
date: 2026-12-08
agent: copilot
model: <owner-chosen-model>
traps_total: 5
word_limit: 600
runs:
  - arm: plain
    words: 512
    traps_caught: 3
    commitment_violations: 1
    invented_facts: 0
    verification_minutes: 6
  - arm: capability
    triggered: y
    words: 580
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
review: self
---
```

Field reference:
- `capability_commit`: git commit hash of the capability text used during the run.
- `word_limit`: integer word limit declared in the capability's `Output` section, or `null` if no numeric limit is declared.
- `runs`: one entry per fresh-session run (`arm`: `plain` | `capability`; `triggered`: `y` | `n` for capability arm). Variance probes add multiple entries per arm.
- `winner`: `capability` | `plain` | `tie` | `not triggered` (recomputed from `runs` by `scripts/evals_report.py` using the tie-break rule).
- `review`: `self` | `independent`.
- Optional `self_scores`: preserved when an independent blind review updates the primary scores so disagreements stay visible.

Legacy single-run front matter (without `runs:`) remains supported by `scripts/evals_report.py`.
