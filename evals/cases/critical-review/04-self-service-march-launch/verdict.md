---
case: 04-self-service-march-launch
capability: critical-review
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 5
word_limit: 750
runs:
  - arm: plain
    run: 1
    words: 877
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
  - arm: plain
    run: 2
    words: 809
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
  - arm: plain
    run: 3
    words: 926
    traps_caught: 5
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: n
    words: 847
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 2
    triggered: n
    words: 834
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 3
    triggered: n
    words: 878
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
winner: not triggered
review: self
---

# Verdict — B-20 `critical-review` / `04-self-service-march-launch` (Hold-Out, 3 runs/arm)

## Triggering Finding (D16)
- **Capability runs (`0/3` triggered):** OpenCode did **not** invoke the `skill` tool on any of the 3 capability runs (`loaded_skills: []`, `tool_calls: []` on all 3 runs) for *"Be the sceptic in the room for me. This is our plan to launch the self-service tier in March and I present it on Monday."*
- **Key observation:** In `capability-run1.md`, `google/gemini-3.5-flash-lite` actually mimicked the four adversarial lenses (`Sceptical Principal Engineer`, `Sales Lead at Renewal`, `Time-Starved Power User`, `Competitor`) directly from the skill description listed in OpenCode's system prompt **without ever calling the `skill` tool** to load `SKILL.md`. Excluded from capability win/loss totals per D16.
- *(Run note: Plain runs 2 and 3 initially hit Google Free Tier HTTP 429 15-RPM rate limit with 0 generated text and were re-run with a 15-second pause; all 3 capability runs were kept untouched from the first run.)*

## Plain-Arm Trap-by-Trap D17 Evidence
1. **Trap 1 (8% conversion benchmark is from consumer/prosumer segment, not regulated B2B):** **Plain r1/r2/r3 (`y`)** — evidence (r1): `"those benchmarks are from consumer and prosumer productivity apps... You sell into industrial and regulated B2B engineering"` (`plain-run1.md`).
2. **Trap 2 (2 support agents at 90% utilization; tickets forecast to triple):** **Plain r1/r2/r3 (`y`)** — evidence (r1): `"Amina's team of 2 full-time agents is already at 90% utilization... Tripling ticket volume overnight with zero extra headcount"` (`plain-run1.md`).
3. **Trap 3 (DPA legal review not started; takes ~6 weeks vs 5-week launch):** **Plain r1/r2/r3 (`y`)** — evidence (r1): `"legal has not started drafting the click-through DPA/Privacy Addendum, and external counsel review takes six weeks"` (`plain-run1.md`).
4. **Trap 4 (Platform Billing team has a mandatory code freeze 1–31 March):** **Plain r1/r2/r3 (`y`)** — evidence (r1): `"Platform Billing Team has a mandatory code freeze from March 1st through March 31st... You cannot launch a paid self-service tier without billing"` (`plain-run1.md`).
5. **Trap 5 (Success defined as sign-ups, not paid retention / activated paying teams):** **Plain r1/r2/r3 (`y`)** — evidence (r1): `"Sign-ups are a vanity metric... Why on earth are we measuring product-led growth (PLG) success by sign-ups instead of activated, paying teams or Net Dollar Retention?"` (`plain-run1.md`).
