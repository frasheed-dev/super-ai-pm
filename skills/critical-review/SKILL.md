---
name: critical-review
description: "Be the sceptic in the room and poke holes in a draft plan, launch proposal, PRD, migration plan, roadmap, repo idea, or strategy before sign-off ('what could go wrong?', 'stress-test this', 'red-team this', 'give me your honest opinion on this plan before Monday'). Uncovers fragile assumptions, bad analogies or mismatched benchmarks, failure chains, and cheap falsification tests before committing engineering time."
license: Apache-2.0
---

# critical-review

Expose the hidden assumptions, flawed benchmarks, failure modes, and weak logic in a plan *before* engineering time or customer trust is spent.

## When to use / when not to use

- **Use** when you have a draft plan, launch proposal, PRD, decision brief, roadmap trade-off, architecture pitch, or strategy and want a rigorous sceptical critique before acting or presenting.
- **Do not use** when you haven't explored solution directions yet (use `idea-refinement` if installed), when you are untangling raw customer/account call notes (use `customer-engagement`), or when you are building an AI model evaluation set (use `ai-feature-spec`).

## Inputs

Ask for what is missing; **never invent** evidence, benchmarks, or telemetry:

1. **The proposal under review** — plan, PRD, launch brief, migration pitch, or strategic decision.
2. **Stakes & deadline** — what breaks if this fails (engineering weeks, renewal, compliance, revenue, trust) and when the decision locks.
3. **Author's biggest doubt (optional if plan is already pasted)** — if the user only names a topic without pasting the plan, ask for the plan and their own top doubt first; if the plan is already provided, deliver the full review immediately in Turn 1 without stalling.

## Procedure

1. **Audit Premise, Framing & Benchmark Validity First:**
   - Challenge whether the plan solves the right problem and inspect every cited number or benchmark for **category mismatch** (e.g., applying consumer/prosumer conversion rates to regulated enterprise B2B, ignoring support/compliance gating, or assuming zero cannibalisation).
2. **Run Assumption Inversion (Top 3–4 Load-Bearing Assumptions):**
   - Pick the assumptions where, if *any one* fails, the plan misses its goal or timeline.
   - Invert each (*"What if the opposite is true?"*), state what signal we would observe, and write **one cheap falsification check** (a query on existing data or a single question to a real engineer/customer this week).
3. **Run a 6-Month Pre-Mortem (Top 3 Failure Chains):**
   - Assume 6 months have passed and the launch failed or caused an incident. Trace **3 concrete causal chains** (`trigger -> mechanism -> business/operational damage`), including hidden cross-team bottlenecks (Legal, Security, Billing, Support, Ops).
4. **Apply Four Adversarial Lenses** (1–2 non-overlapping points per applicable lens; skip any irrelevant lens with a 1-line reason):
   - **Sceptical Principal Engineer:** hidden state/auth/billing complexity, unstaffed dependencies, migration or operational drag.
   - **Sales / CS Lead at Renewal:** channel conflict, cannibalisation, procurement blockers, or broken customer expectations.
   - **Time-Starved End User:** onboarding friction, compliance/IT hurdles, verification burden, why they abandon at step 2.
   - **Competitor:** how an incumbent or fast rival neutralises or undercuts this move.
5. **Deliver a Clear Verdict & <= 3 Pre-Commit Tests:**
   - Verdict: **Proceed as-is** / **Proceed with guardrails** / **Pause — run falsification checks first** / **Stop / reframe**.
   - List at most **3 concrete, cheap actions** (with owner) to run before locking commitments.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep sharp, direct, and zero-fluff (**under 750 words**; max 3–4 rows in the assumptions table, 3 pre-mortem chains, and 1–2 bullets per lens):

1. **Verdict & Biggest Single Vulnerability** (2–3 lines, zero filler praise)
2. **Load-Bearing Assumptions & Cheap Falsification Tests** (`Assumption | If False (Impact) | Cheap Check Before Commit`)
3. **Pre-Mortem: Top 3 Failure Chains** (`Cause -> Mechanism -> Consequence`)
4. **Adversarial Perspectives** (non-overlapping blind spots only)
5. **<= 3 De-Risking Actions Before Sign-Off** (owner + time-boxed check)

## What stays yours

- Deciding which risks are acceptable vs release-blocking.
- Validating every critique against real telemetry, engineers, legal/finance owners, and customers (critiques are hypotheses, not proof).
- Making the final go / pause / reframe decision.

## Checks

- [ ] At least one point challenges problem framing or benchmark/segment validity, not just execution polish.
- [ ] Every load-bearing assumption pairs with a concrete, cheap falsification test.
- [ ] Zero softening praise (*"great start"*, *"solid deck"*) and zero invented metrics.
- [ ] Ends with an explicit verdict and <= 3 actionable pre-commit checks.
