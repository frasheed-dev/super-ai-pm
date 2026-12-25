---
name: stakeholder-alignment
description: "Align internal teams (Engineering, Sales, Marketing, Legal, Security, Finance, Leadership) when incentives conflict before a high-stakes review ('teams are split before Friday's review', 'how do I pre-wire this decision across R&D, Sales, and Legal?', 'clarify who owns the final call'). Maps real incentives and veto power, assigns unambiguous decision rights, and sequences 1:1 pre-wiring."
license: Apache-2.0
---

# stakeholder-alignment

Align conflicting internal functions *before* walking into a high-stakes meeting — clarifying who holds the single final decision, who holds compliance/security veto power, and how to pre-wire sceptics 1:1.

## When to use / when not to use

- **Use** when internal teams (R&D, Sales, Finance, Legal, Security, Marketing, Execs) have competing incentives, unclear decision ownership, or unresolved objections ahead of a sign-off meeting.
- **Do not use** for external customer call prep or account escalations (use `customer-engagement`), for a 1-page written VP status update (use `executive-communication`), or for multi-initiative quarterly capacity math (use `roadmap-and-release-planning`).

## Inputs

Ask for what is missing; **never invent** org charts, personal motives, or unstated approvals:

1. **Decision & deadline** — what concrete proposal needs sign-off and when the group review happens.
2. **Involved functions** — who builds, sells, prices, audits, or funds it, plus any known objections so far.
3. **Governance constraints** — non-negotiable legal, security, or financial guardrails.

## Procedure

1. **Map Incentives, Risk Fears & Stances:**
   - For each internal function, state its **primary incentive/KPI**, **concrete risk objection** ( grounded strictly in provided notes — mark `Unknown` where unconfirmed), and **current stance** (`Supportive / Conditional / Sceptical / Unknown`).
2. **Lock Unambiguous Decision Rights (RAPID):**
   - Assign **exactly one Decide (`D`)** owner (never a committee!), **Recommend (`R`)**, **Agree (`A`)** *(strictly limited to true compliance/legal/security veto gates)*, **Input (`I`)**, and **Perform (`P`)**.
   - If the input leaves the `D` owner ambiguous or contested between two VPs, flag that immediately as Blocker #1.
3. **Sequence Ordered 1:1 Pre-Wiring (Never Surprise Veto Holders Live):**
   - Order 1:1 pre-reads *before* the group review: resolve hard `Agree (A)` compliance/security gates and engineering feasibility facts first, then address commercial/Sales trade-offs, and brief the `Decide (D)` owner last with clean options.
   - For each 1:1, specify: *what evidence/artifact to bring, what concession or guardrail to offer, and what explicit question to ask.*
4. **Isolate True Escalation Trade-Offs:**
   - Separate solvable misunderstandings from genuine incentive trade-offs that only the `D` owner can arbitrate.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep actionable and confidential-safe (**under 850 words**; max 2 crisp bullets per pre-wiring step):

1. **Decision Charter & Single `Decide (D)` Owner** (flagging any contested authority or hard veto gates)
2. **Stakeholder Incentive & RAPID Table** (`Function/Role | Core Incentive | Key Objection / Fear | RAPID | Stance`)
3. **Ordered 1:1 Pre-Wiring Plan** (step-by-step sequence before the meeting: who, what to bring, concession/guardrail, ask)
4. **Unresolved Trade-Offs for the `D` Owner** (binary choices that cannot be solved by consensus)

## What stays yours

- Verifying internal reporting lines, real veto authority, and interpersonal context.
- Keeping real colleague names and sensitive internal disputes inside organisation-approved tools.
- Conducting the 1:1 pre-wiring conversations and recording agreed guardrails.

## Checks

- [ ] Exactly **one** `Decide (D)` owner is assigned (or flagged as an urgent governance gap), and `Agree (A)` veto power is restricted to real compliance/legal/security gates.
- [ ] Every sceptical or veto-holding stakeholder has a concrete 1:1 pre-wiring step *before* the group meeting.
- [ ] All stances and objections come from the provided notes (`Unknown` when unstated — zero invented office politics).
- [ ] Strictly internal cross-functional focus, under 850 words.
