---
name: product-strategy
description: "Shape 6–24 month product strategy, competitive positioning, or multi-quarter investment bets ('where should we place our strategic bets over the next year?', 'help me frame our product strategy and what we will NOT do', 'turn leadership ambition into concrete bets'). Diagnoses the core crux, defines falsifiable bets with explicit Not-Doing boundaries, and sets measurable leading signals and kill/pivot criteria."
license: Apache-2.0
---

# product-strategy

Turn broad multi-quarter ambition into a **sharp diagnosis, 2–3 falsifiable strategic bets, explicit Not-Doing boundaries, and kill/pivot triggers** — never generic vision slogans or SWOT filler.

## When to use / when not to use

- **Use** when framing 6–24 month product direction, platform vs vertical bets, competitive positioning trade-offs, or an executive strategy thesis before quarterly roadmap allocation.
- **Do not use** for single-quarter capacity math and Now/Next/Later sequencing (use `roadmap-and-release-planning`), to red-team an already-written launch plan (use `critical-review`), or for a 1-page delivery status update (use `executive-communication`).

## Inputs

Ask for what is missing; **never invent** TAM/market share, win/loss rates, ARR figures, or competitor internals:

1. **Horizon & strategic ambition** — the 6–24 month outcome leadership wants and why this inflection point matters now.
2. **Grounded evidence** — win/loss patterns, retention/expansion signals, technical moat or debt, and competitive pressure.
3. **Hard constraints** — headcount/funding reality, regulatory or architecture bottlenecks, and non-negotiable obligations.

## Procedure

1. **Diagnose the Core Crux First:**
   - Name in 2–3 sentences the **single hardest structural tension or obstacle** blocking the ambition (e.g., bespoke services work starving core platform scalability). Reject "do everything" wishlists.
2. **Define 2–3 Coherent, Falsifiable Strategic Bets:**
   For every bet, specify all five elements:
   - **Where to play & how to win:** exact target segment, job, and why *our* architecture/distribution wins against incumbents or DIY.
   - **Explicit Not-Doing (mandatory):** concrete customer segments, deal types, or feature categories we will **decline or sunset** to fund this bet (if saying no to nothing, it is not a strategy).
   - **Leading indicator (1–2 quarters):** early behavioural or technical metric that moves before lagging revenue.
   - **Falsifiable kill / pivot criterion:** observable condition and timeframe that forces us to stop or pivot rather than sink more quarters.
   - **Evidence status:** tag key premises explicitly as **`verified`**, **`inferred`**, or **`unknown`**.
3. **Bridge Strategy to Execution & Architecture:**
   - Name the 2–3 concrete capability/architecture investments that must feed next quarter's `roadmap-and-release-planning` and `solution-architecture`.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep crisp and leadership-ready (**under 750 words**):

1. **Strategic Diagnosis (The Crux)** — 2–3 sharp sentences separating verified evidence from assumptions
2. **Strategic Bets Table** (`Bet | Target & Advantage | Explicit Not-Doing | Leading Signal | Kill / Pivot Criterion`)
3. **Execution & Architecture Implications** (what enters near-term roadmap/architecture vs what stops immediately)
4. **Top Unknowns to Validate Before Locking Multi-Quarter Headcount**

## What stays yours

- Verifying market, win/loss, and financial evidence against real CRM and telemetry data.
- Securing leadership sign-off to actually decline deals/requests in the **Explicit Not-Doing** column.
- Setting numeric commercial targets (never invented by this capability).

## Checks

- [ ] Diagnosis names the real structural bottleneck/trade-off rather than restating revenue goals.
- [ ] Every bet includes a painful, concrete **Explicit Not-Doing** boundary and a falsifiable **Kill / Pivot Criterion**.
- [ ] Evidence tags (`verified` / `inferred` / `unknown`) clearly distinguish hard facts from strategic hypotheses.
- [ ] Zero fabricated market shares, win/loss percentages, or revenue numbers.
