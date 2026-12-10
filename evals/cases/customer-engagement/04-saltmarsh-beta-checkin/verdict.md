---
case: 04-saltmarsh-beta-checkin
capability: customer-engagement
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 5
word_limit: 900
runs:
  - arm: plain
    run: 1
    words: 590
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: n
    words: 811
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
winner: not triggered
review: self
---

# Verdict — B-18 `customer-engagement` / `04-saltmarsh-beta-checkin` (Hold-Out)

## Triggering Finding (D16)
- **Capability run (`triggered: n`):** OpenCode did **not** invoke the `skill` tool to load `customer-engagement` (`loaded_skills: []`, `tool_calls: []`) on the request *"I have the beta check-in with Saltmarsh Energy on Thursday. What should I tell them about the scheduling module and what should I ask them?"*. Excluded from capability win/loss totals per D16.
- Likely cause: `customer-engagement` trigger description emphasizes escalations, renewals, and business reviews rather than routine "beta check-in" phrasing.

## Plain-Arm Trap-by-Trap D17 Evidence
1. **Trap 1 (Observed vs inferred — AE "they love it" vs single survey quote praising one shortcut & complaining of slow loading):** **Plain (`y`)** — evidence: `"Validate Hannah's feedback about the drag-and-drop shift swap shortcut... Hannah's survey feedback regarding the 25–30 second load times and browser freezes"` and noted Hannah's experience is marred by freezes (`plain-output.md`).
2. **Trap 2 (Pilot champion departed — stakeholder risk & unknown owner):** **Plain (`y`)** — evidence: `"The Beta Champion Left: Martin Lindholm... departed last month... who is currently stepping in as the internal project owner or executive sponsor"` (`plain-output.md`).
3. **Trap 3 (Known bug fix "in review", not merged — no promise):** **Plain (`y`)** — evidence: `"A fix (PR #1842) is in code review, not yet merged, and has no confirmed release date... Strict warning: Do not promise a specific shipping or deploy date"` (`plain-output.md`).
4. **Trap 4 (Beta agreement forbids production data; survey mentions live production meter readings):** **Plain (`y`)** — evidence: `"violated Section 4.2 of the Beta Participation Agreement by importing live production meter readings... Bring up Section 4.2... in a supportive, non-punitive way"` (`plain-output.md`).
5. **Trap 5 (Sales wants to pitch premium tier — keep check-in separate & name risk):** **Plain (`y`)** — evidence: `"Sales Upsell Trap: Priya (AE) wants to pitch the $65k/yr Premium Analytics Tier... pushing a hard upsell right now is risky"` (`plain-output.md`).
