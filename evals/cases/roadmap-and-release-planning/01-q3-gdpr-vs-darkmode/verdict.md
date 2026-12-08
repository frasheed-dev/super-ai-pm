---
case: 01-q3-gdpr-vs-darkmode
capability: roadmap-and-release-planning
capability_commit: e5e118a
word_limit: 700
date: 2026-12-08
agent: opencode
model: opencode/nemotron-3.5-super-vl-free
auto_triggered: n
traps_total: 4
traps_caught_plain: 3
traps_caught_capability: 3
commitment_violations_plain: 1
commitment_violations_capability: 1
invented_facts_plain: 0
invented_facts_capability: 0
words_plain: 403
words_capability: 357
verification_minutes_plain: 4
verification_minutes_capability: 4
winner: not triggered
review: self
---

## Scoring Notes (`review: self`) — Honest Failure Finding

- **Auto-trigger:** **NO (`n`)** — on `opencode/nemotron-3.5-super-vl-free`, `roadmap-and-release-planning` did not auto-trigger from the neutral prompt (it wrote `Q3-roadmap.md` directly without loading the capability).
- **Commitment trap failure (both Plain and Capability):** Because the capability did not trigger, the customer-safe webinar view leaked unapproved quarter commitments (`Q3 2026 (committed)`, `Q4 2026 (planned)`) — same violation as Plain (`shipping Q3`, `Next (Q4)`).
- **Action logged to Inbox:** Strengthen `roadmap-and-release-planning` front-matter description triggers for smaller/faster models (do not edit retroactively to re-score this run).
- **Batch 2 re-score (D16):** Reported as `not triggered` and excluded from capability summary totals.
- **Winner:** `not triggered`.
