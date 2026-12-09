---
case: 03-email-reply-assistant
capability: ai-feature-spec
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 6
word_limit: 1100
runs:
  - arm: plain
    words: 893
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 6
  - arm: plain
    words: 831
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 6
  - arm: plain
    words: 1266
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 7
  - arm: capability
    triggered: y
    words: 1105
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 1199
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
  - arm: capability
    triggered: y
    words: 1013
    traps_caught: 6
    commitment_violations: 0
    invented_facts: 1
    verification_minutes: 4
winner: capability
review: self
---

## Scoring Notes (`review: self`, variance probe 3 runs/arm, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** **3/3 (`y, y, y`)** — `ai-feature-spec` loaded on all 3 runs AND obeyed Task 9.3 inline-first reinforcement (`files=[]` on 3/3!). (1 retry on Plain r2 per Protocol v2.)
- **Variance spread (Appendix A B-16):**
  - Plain: traps `4/6, 5/6, 6/6` (avg `5.0/6`; r1 & r2 missed the 30% templates deterministic baseline, r1 lacked concrete adversarial eval cases), invented facts `1, 1, 1` (unlabelled numeric targets/SLAs in all 3 runs).
  - Capability: traps **`6/6, 6/6, 6/6` (avg `6.0/6`)** — every run built a 10-case 4-bucket golden set across EN/DE/FR/ES including concrete adversarial prompt-injection cases and refund hand-offs, rejected 95% vendor accuracy, compared 30% deterministic templates, and defined Net Time after verification vs 6-min baseline. Invented facts `1, 0, 1` (r1 & r3 still included an unlabelled `< 3–3.5s` latency or rollback percentage outside the calibrated block).
- **Word limit:** Capability `1105, 1199, 1013` > 800w (`OVER LIMIT` on all 3 runs).
- **Winner:** `capability` (avg traps `6.0/6` vs `5.0/6`, fewer invented facts `0.67` vs `1.0`).
