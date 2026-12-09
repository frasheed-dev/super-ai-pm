---
name: critical-review
description: "Poke holes in or stress-test a product plan, migration plan, PRD, roadmap, decision brief, or strategy before taking it to engineering or executive sign-off ('what could go wrong', 'stress-test this', 'red-team this'). Uses assumption inversion, Top 3 pre-mortem failure chains, and four adversarial lenses (sceptical principal engineer, sales lead at renewal, time-starved power user, competitor)."
license: Apache-2.0
---

# critical-review

Expose the hidden assumptions, failure modes, and weak logic in a plan *before* engineering time or customer trust is spent.

## When to use / when not to use

- **Use** when you have a draft PRD, decision brief, roadmap trade-off, strategy, or architecture proposal and want to pressure-test it before acting.
- **Do not use** when you haven't explored alternatives yet (use `idea-refinement` if installed), when you are still separating raw customer/sales inputs (use `customer-engagement`), or when you are designing an AI evaluation set (use `ai-feature-spec`).

## Inputs

Ask for what is missing; **never invent** evidence or metrics:

1. **The artifact or proposal** — brief, PRD, roadmap change, or decision under review.
2. **Stakes** — what is lost if this fails (engineering weeks, renewal, compliance, trust)?
3. **Your own biggest doubt (ask first)** — what already makes you uneasy about this plan?

## Procedure

1. **Ask for the user's own hypothesis/doubt first** (if not already provided), then proceed — do not soften the critique to match their view.
2. **Run Assumption Inversion:**
   - Extract the **top 3–5 load-bearing assumptions** (if any one is false, the plan collapses).
   - Invert each assumption ("What if the opposite is true?") and state: *What would we observe if the inversion were true, and what single question to a real customer or engineer would test it?*
3. **Run a Pre-Mortem:**
   - Assume it is 6 months later and this initiative failed or caused a costly incident. List the **3 most plausible failure chains** (concrete cause -> mechanism -> impact), not generic platitudes.
4. **Apply the Four Adversarial Lenses** (skip any lens that truly does not apply, and state why):
   - **Sceptical Principal Engineer:** hidden complexity, migration/maintenance drag, displaced commitments, brittle dependencies.
   - **Sales Lead facing a hard renewal:** why this won't move the needle, objection traps, unfulfilled promises.
   - **Time-starved Power User:** workflow friction, verification overhead, why they'll ignore it or revert to spreadsheets.
   - **Competitor trying to make this obsolete:** how a rival undercuts or leapfrogs this approach.
5. **Issue a Verdict & Minimum De-Risking Actions:**
   - Verdict: **Proceed as-is** / **Proceed with guardrails** / **Pause and test assumptions first** / **Stop / reframe**.
   - Name at most **3 concrete, cheap tests** to run before committing full build effort.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep the critique sharp and decision-ready (**under 750 words**; max 3 assumptions, 3 pre-mortem chains, and 1–2 tight bullets per adversarial lens):

1. **Verdict** (one line + biggest single risk)
2. **Load-Bearing Assumptions & Falsification Tests** (table: Assumption | If false... | How to verify cheaply)
3. **Pre-Mortem (Top 3 Failure Chains)**
4. **Adversarial Lens Findings** (only concrete, non-overlapping points)
5. **Next 3 De-Risking Actions** (owner + cheap check)

## What stays yours

- Deciding which risks are acceptable vs release-blocking.
- Validating model-generated critiques against real customers, engineers, and telemetry (model answers are hypotheses, not evidence).
- Making the final go / pause / stop call.

## Checks

- [ ] At least one critique directly challenges the framing of the problem, not just execution details.
- [ ] Every assumption includes a concrete observation or customer/R&D question to test it.
- [ ] Zero filler praise ("great start", "solid plan") — only decision-relevant critique.
- [ ] Output ends with a clear verdict and <= 3 concrete de-risking actions.
