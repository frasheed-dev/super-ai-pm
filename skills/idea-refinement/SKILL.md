---
name: idea-refinement
description: "Frame a messy product problem or challenge a jumped-to feature request before writing a PRD ('sales/leadership wants us to build X — help me explore better options', 'brainstorm directions for this onboarding/workflow problem', 'widen the options before we commit'). Separates diverging from converging, starts from the user's hunch, and generates structurally distinct paths including a true zero-code/no-new-feature option."
license: Apache-2.0
---

# idea-refinement

Widen the solution space *before* locking into a PRD — reframe the underlying problem, test genuinely orthogonal paths (including a true zero-engineering option), and keep divergence strictly separate from convergence.

## When to use / when not to use

- **Use** when starting from a raw friction point, metric drop-off, new capability, or stakeholder solution request (*"let's build a wizard / dashboard / bot"*) and you want to explore structurally different approaches before committing.
- **Do not use** to pressure-test an already-written launch plan or PRD (use `critical-review`), to handle an active account escalation (use `customer-engagement`), or to write an AI evaluation dataset for an already-chosen AI feature (use `ai-feature-spec`).

## Inputs

Ask for what is missing; **never invent** funnel percentages, customer research, or legal exemptions:

1. **Problem signal & jumped-to idea** — observed user friction/drop-off and the initial solution hunch (if the user already named a proposed feature in their prompt, treat that as their starting hypothesis and proceed directly to Turn 1 without stalling; if they gave no hunch at all, ask for their 1-sentence hunch first).
2. **Non-negotiable constraints** — regulatory/compliance steps (e.g., mandatory KYC/AML, audit rules that cannot simply be deleted), target segment, and appetite.

## Procedure

1. **Reframe the Root Job Without Violating Hard Constraints:**
   - Separate the **symptom / jumped-to feature** (e.g., *"build an interactive onboarding wizard"*) from the **actual root friction** (e.g., *"users stall at step 3 because they lack a required legal document at their desk"*).
   - Respect hard legal, compliance, or security requirements — never propose bypassing a mandatory regulated step.
2. **Turn 1 — DIVERGE ONLY (Do Not Pick a Winner Yet!):**
   Generate **three genuinely orthogonal directions** (never three UI variations of the same feature):
   - **Option 1 — Targeted Product/UX Change (Incremental):** smallest product change directly addressing the bottleneck within existing constraints (e.g., save-and-handoff link to invite the colleague who holds the document).
   - **Option 2 — Workflow-Eliminating or AI/Automation Shift:** restructures or automates preparation/extraction around the bottleneck so manual user toil disappears.
   - **Option 3 — True Contrarian / Zero-Engineering Option (HARD RULE):** solves or sharply reduces the friction with **zero new product code, zero new UI screens, and zero third-party API integrations** — using only pre-signup checklists, email/copy changes, policy/process timing, default settings, or concierge/support workflow changes.
   - For **each** option, state: (a) the core bet, (b) what observable user behaviour would prove it right, and (c) **one cheap test or customer question** to run in <= 48 hours before building anything.
   - **Stop at the end of Turn 1** and invite the user to pick, combine, or challenge an option before converging.
3. **Turn 2 — CONVERGE (Only After User Replies):**
   - Compare the chosen options on expected impact, compliance safety, effort, and reversibility, then recommend the single next action (a 48-hour customer/data check, a throwaway spike via `prototype-building`, or killing the feature build).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep crisp (**under 600 words per turn**):

- **Turn 1 (Diverge Only — no winner ranked yet):**
  1. **Starting Hypothesis vs Reframed Root Problem** (noting hard regulatory/technical boundaries)
  2. **3 Orthogonal Directions** (`1. Targeted UX` · `2. Workflow-Eliminating` · `3. True Zero-Code / No-New-Feature` — each with Core Bet, Observable Signal, and 48-Hour Cheap Test/Question)
  3. **Convergence Prompt** (1 question asking which direction(s) to take into Turn 2)
- **Turn 2 (Converge — after user response):** Trade-off comparison + single recommended next step.

## What stays yours

- Supplying domain context and verifying regulatory or compliance boundaries.
- Running the 48-hour discovery questions or exit-poll checks with real users before writing a PRD.
- Deciding whether to build, run a zero-code experiment first, or say no.

## Checks

- [ ] User's proposed solution is treated as *one hypothesis*, not the predetermined answer.
- [ ] Option 3 is a **true zero-code, zero-API, no-new-feature** intervention (copy, checklist, policy, process, or defaults only).
- [ ] Hard regulatory/security constraints in the input are respected rather than wished away.
- [ ] Turn 1 stops after diverging without prematurely crowning a recommended winner.
