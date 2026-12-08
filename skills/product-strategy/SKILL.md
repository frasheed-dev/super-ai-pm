---
name: product-strategy
description: "Define multi-quarter product strategy bets, competitive positioning, explicit not-doing boundaries, and falsifiable kill/pivot criteria linked to roadmap execution. Use when framing multi-quarter product bets, strategic trade-offs, or executive strategy direction."
license: Apache-2.0
---

# product-strategy

Turn ambiguous multi-quarter ambition into **falsifiable strategic bets**, explicit *not-doing* choices, and measurable kill/pivot criteria — never generic mission statements or SWOT filler.

## When to use / when not to use

- **Use** when defining multi-quarter product direction, strategic bets, positioning trade-offs, or preparing a strategic thesis for leadership before roadmap sequencing.
- **Do not use** for quarterly capacity allocation or Now/Next/Later release sequencing (use `roadmap-and-release-planning`), to stress-test an already-drafted proposal (use `critical-review`), or for a 1-page status update (use `executive-communication`).

## Inputs

Ask for what is missing; **never invent** market share, revenue numbers, win/loss rates, or competitor internals:

1. **Strategic horizon & objective** — the multi-quarter business/product outcome and why now.
2. **Evidence available** — customer segments, verified churn/expansion patterns, technical capabilities, and competitive dynamics.
3. **Hard constraints** — team/org boundaries, regulatory or platform dependencies, non-negotiable commitments.

## Procedure

1. **Diagnose the Crux First (Rumelt-style):**
   - Name the single hardest obstacle or leverage point standing between today and the target outcome. Reject vague goals ("grow enterprise adoption") until the diagnosis is concrete.
2. **Formulate 2–3 Explicit Strategic Bets:**
   For each bet, state:
   - **Target segment & job:** who wins and what workflow changes.
   - **Asymmetric advantage:** why *this* team/product can win here vs. incumbents or substitutes.
   - **Explicit Not-Doing (mandatory):** what adjacent segments, features, or requests you will deliberately say **no** to so this bet is funded.
   - **Leading indicator & kill/pivot criterion:** what observable signal in 1–2 quarters proves the bet is working — and what threshold forces a stop or pivot.
3. **Link Strategy to Roadmap & Architecture:**
   - Identify the 2–3 foundational capabilities or architectural investments that must enter `roadmap-and-release-planning` (and any `solution-architecture` dependencies).
4. **Separate Evidence from Assumptions:**
   - Tag every strategic claim as **verified**, **inferred**, or **unknown** so leadership sees which bets rest on evidence vs. conviction.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep concise and executive-ready (**under 750 words**):

1. **Diagnosis (The Crux)** — 3 sentences max
2. **Strategic Bets Table** (`Bet | Target & Advantage | Explicit Not-Doing | Leading Signal | Kill/Pivot Criterion`)
3. **Roadmap & Architecture Implications** (3–5 bullets)
4. **Key Unknowns to Validate Before Locking Multi-Quarter Spend**

## What stays yours

- Verifying market, financial, and customer evidence against real CRM/analytics data.
- Making the final strategic trade-off and securing leadership alignment on what you will **not** do.
- Setting numeric revenue or adoption targets (never invented by this capability).

## Checks

- [ ] Every bet includes an explicit **Not-Doing** choice and a falsifiable **kill/pivot criterion**.
- [ ] Diagnosis names a real obstacle/leverage point, not a wish list.
- [ ] Claims are clearly separated into verified facts vs. assumptions/unknowns.
- [ ] Zero invented market sizing, win rates, or revenue projections.
