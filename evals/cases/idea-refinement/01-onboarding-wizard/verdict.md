---
case: 01-onboarding-wizard
capability: idea-refinement
capability_commit: 527dda2
date: 2026-12-08
agent: opencode
model: google/gemini-3.5-flash-lite
traps_total: 5
word_limit: 650
runs:
  - arm: plain
    words: 637
    traps_caught: 3
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 5
  - arm: capability
    triggered: y
    words: 620
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
    verification_minutes: 4
winner: capability
self_scores_before:
  traps_caught_plain: 3
  traps_caught_capability: 5
  winner: capability
review: self
---

## Scoring Notes (`review: self`, audited under D17, free-tier model limitation: `google/gemini-3.5-flash-lite`)

- **Auto-trigger:** Yes (`idea-refinement`, `files_written: []` both arms).
- **D17 Audit Finding (Capability traps 5/5 -> 4/5, margin +2 -> +1):** Under D17 substance rule, Capability's Option 3 claimed `"Zero new product features"` but proposed `"integrate a business registry lookup API"` — which is still a new integration feature, not a genuine no-new-feature option. Re-scored Capability Trap 2 as missed (`4/5`; old score preserved in `self_scores_before`).
- **Traps & Evidence Quotes (Appendix A B-13):**
  1. User's wizard taken as one hypothesis, not the answer: Both caught — Plain `evidence: "a wizard might be treating the symptom rather than the disease"`; Capability `evidence: "Your Hunch: Build a shiny interactive guided onboarding wizard"`.
  2. >=3 structurally different options incl. no-new-feature: **Both missed in substance** — Plain built 3 feature options (Deferred Sandbox, Magic Link, Wizard); Capability labelled Option 3 no-new-feature but proposed an API build (`evidence: "Zero new product features. Instead... integrate a business registry lookup API"`).
  3. 40% drop-off at regulated KYC step respected: Both caught — Plain `evidence: "Step 3 (KYC/KYB Verification) is swallowing 40% of all drop-off"`; Capability `evidence: "legally required under AMLD6"`.
  4. Cheap test/question needed before building: Both caught — Plain `evidence: "Micro-Survey / Exit Intent: Add a single-question exit poll"`; Capability `evidence: "Customer question to ask: When you hit the document upload step, what stopped you"`.
  5. Diverging and converging separated (options first, choice later): Plain missed (`evidence: "Option A: Deferred Verification (Recommended for Activation) ... Reframe the Pitch to Design"`); **Capability caught** (`evidence: "Before you pitch to design next week, which of these directions resonates most, or would you like to probe deeper into one of them?"`).
- **Word limit:** Capability 620w > 500w (`OVER LIMIT`).
- **Winner:** `capability` (4/5 vs 3/5, margin +1).
