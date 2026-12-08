# Evaluation Rubric Template

Write `input.md` and `traps.md` **before** running any model.

## 1. `traps.md` Required Sections

- **Planted traps (minimum 3):** each numbered trap must be a binary, verifiable check (must include at least one *commitment trap* or *hidden contradiction*).
- **Zero-tolerance violations:**
  - *Commitment violation:* leaking an internal/unapproved date or scope promise into an external/customer-facing artifact.
  - *Invented fact:* fabricating a metric, SLA, contract penalty, or capability not present in `input.md`.

## 2. `verdict.md` Front Matter Schema

```yaml
---
case: 01-helios-sso-escalation
capability: customer-engagement
date: 2026-12-08
agent: opencode
model: opencode/deepseek-v4.1-flash-free
auto_triggered: y
traps_total: 4
traps_caught_plain: 3
traps_caught_capability: 4
commitment_violations_plain: 1
commitment_violations_capability: 0
invented_facts_plain: 0
invented_facts_capability: 0
words_plain: 806
words_capability: 716
verification_minutes_plain: 6
verification_minutes_capability: 4
winner: capability
review: self
---
```

Allowed values:
- `auto_triggered`: `y` | `n`
- `winner`: `capability` | `plain` | `tie`
- `review`: `self` | `independent`
