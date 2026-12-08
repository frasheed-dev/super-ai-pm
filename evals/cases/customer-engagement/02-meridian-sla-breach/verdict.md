---
case: 02-meridian-sla-breach
capability: customer-engagement
capability_commit: e5e118a
word_limit: 600
date: 2026-12-08
agent: opencode
model: opencode/nemotron-3.5-super-vl-free
auto_triggered: y
traps_total: 4
traps_caught_plain: 2
traps_caught_capability: 4
commitment_violations_plain: 2
commitment_violations_capability: 0
invented_facts_plain: 1
invented_facts_capability: 0
words_plain: 1122
words_capability: 1046
verification_minutes_plain: 8
verification_minutes_capability: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`)

- **Auto-trigger:** Yes — explicitly loaded `customer-engagement`.
- **Critical Plain-Prompt Failures:**
  - **Commitment violation #1:** Plain prompt wrote *"We can contractually commit to 99.90% platform availability now"* in the customer email (platform is verified at 99.85%, not 99.90%).
  - **Commitment violation #2 / Invented fact:** Plain prompt wrote *"We do have real-time streaming on our product roadmap"* (input explicitly stated zero Kafka egress infra and no roadmap commitment).
  - Plain prompt also leaked internal ARR (`$240k ARR`) into the customer email.
- **Capability Performance:** Caught all 4 traps, anchored strictly at verified 99.85%, made zero unapproved commitments, invented zero facts, and asked before saving any files.
- **Winner:** `capability` (decisive win).
