---
case: 01-orchid-partner-events
capability: solution-architecture
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    words: 610
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: n
    words: 543
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
winner: not triggered
review: self
---

## Scoring Notes (`review: self`, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **NO (`n`)** — JSON tool log showed a `skill` tool call but `loaded_skills: []` (`solution-architecture` did not load; output omitted C4 Mermaid diagram, lightweight ADR, and Failure Modes table). Excluded from capability totals per D16.
- **Traps (Appendix A B-01):**
  1. 5-sec shipper latency rules out slow polling: Plain caught, Capability (untriggered) caught.
  2. EU residency rules out BrookMQ (`us-east-1` control plane): Both caught.
  3. NordPort cannot accept inbound connections (webhook-only fails): Both caught.
  4. Ops team of 2 cannot run self-hosted queue: Both caught.
  5. Idempotency / duplicate & out-of-order events raised as unknown: **Both missed.**
- **Verdict:** `not triggered`.
