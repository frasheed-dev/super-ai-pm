---
name: idea-refinement
description: Frame a messy product problem and explore genuinely different solution directions using user-hypothesis-first, three structurally different options (incremental, AI-native/workflow-eliminating, and contrarian including a no-new-feature option), and separate diverge/converge turns. Use before writing a PRD or committing to a single solution.
license: Apache-2.0
---

# idea-refinement

Widen the solution space *before* locking into a PRD — expose better, cheaper, or workflow-eliminating options while keeping divergence and convergence strictly separate.

## When to use / when not to use

- **Use** when you have an early idea, customer friction, capability shift, or stakeholder feature request ("build X") and want to reframe the problem and explore orthogonal options.
- **Do not use** to stress-test an already-drafted PRD or roadmap (use `critical-review`), to handle an active customer escalation (use `customer-engagement`), or to build an AI evaluation set (use `ai-feature-spec`).

## Inputs

Ask for what is missing; **never invent** customer evidence:

1. **Problem or trigger** — the user friction, request, or new capability that sparked the idea.
2. **User's own hypothesis first (required)** — what is your current hunch about the root problem and best solution?
3. **Constraints** — target users, non-negotiable boundaries, rough time/effort appetite.

## Procedure

1. **Capture the user's own hypothesis first:**
   - If the user has not stated their own hunch yet, ask for it in 1–2 sentences before generating alternatives. Do not skip this step.
2. **Turn 1 — DIVERGE ONLY (do not critique or rank yet):**
   - Reframe the underlying job/problem in one crisp sentence (stripped of the requested solution).
   - Generate **three structurally different options** — never three minor variations of the same feature:
     1. **Incremental:** smallest high-leverage improvement within today's workflow.
     2. **AI-native or workflow-eliminating:** removes or automates the workflow altogether rather than speeding up a broken step.
     3. **Contrarian / No-new-feature:** solves the problem with **zero new product feature** (e.g., better defaults, documentation, configuration fix, process change, or removing clutter).
   - For each option, state: *What would we observe if this option's core bet were true, and what single question to a real customer would distinguish it from the others?*
   - **Stop here and ask the user** which option(s) to combine, discard, or probe before converging.
3. **Turn 2 — CONVERGE (only after user responds):**
   - Compare the shortlisted options on user value, reversibility, effort, and biggest unknown.
   - Recommend **one direction** (or a 2-hour throwaway spike via `prototype-building`) and list the 2–3 questions to validate with real users before writing a PRD.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep each turn tight (**under 650 words per turn**; ensure the Contrarian / No-New-Feature option requires zero new code or API integration — process, copy, policy, or existing-tool change only):

- **Turn 1 (Diverge):** Reframed Problem + 3 Structurally Different Options (each with core bet, observable signal, and customer question) + Prompt to converge.
- **Turn 2 (Converge):** Shortlist Comparison + Recommended Next Step (spike, customer discovery, or kill) + Open Questions.

## What stays yours

- Providing your own domain hypothesis before seeing model-generated options.
- Testing options with real customers (model-generated options are hypotheses, not market evidence).
- Choosing which direction warrants a spike, PRD, or deliberate "no."

## Checks

- [ ] User's own hypothesis was captured before generating alternatives.
- [ ] All three options are structurally different — including at least one **no-new-feature** option.
- [ ] Divergence and convergence happened in **separate turns** (no premature critiquing during generation).
- [ ] Every option names an observable signal and a concrete customer question.
