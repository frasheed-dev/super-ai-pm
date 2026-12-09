---
name: stakeholder-alignment
description: "Map internal cross-functional stakeholders (R&D, Sales, Marketing, Legal, Leadership), clarify decision rights (RAPID/RACI), surface conflicting incentives, and plan pre-reads and alignment steps before high-stakes reviews. Use when navigating multi-team internal alignment or resolving cross-functional friction."
license: Apache-2.0
---

# stakeholder-alignment

Align conflicting internal functions (R&D, Sales, Marketing, Security, Leadership) *before* a high-stakes review — clarifying who decides, who has veto power, and what each group actually cares about.

## When to use / when not to use

- **Use** when coordinating a cross-functional initiative with competing incentives, mapping decision rights, preparing pre-wiring for an executive review, or unblocking internal friction between R&D, Sales, and Leadership.
- **Do not use** for external customer calls or account escalations (use `customer-engagement`), for a 1-page VP status memo (use `executive-communication`), or for quarterly capacity trade-offs (use `roadmap-and-release-planning`).

## Inputs

Ask for what is missing; **never invent** org charts, stakeholder opinions, or hidden politics:

1. **Initiative & decision needed** — what needs alignment and by when.
2. **Involved functions/roles** — who builds, sells, funds, approves, or can block it.
3. **Known tensions or past objections** — where teams currently disagree or stall.

## Procedure

1. **Build a Lean Stakeholder & Incentive Map:**
   - For each key role/function, identify: **Primary incentive/metric**, **Likely objection or risk concern**, and **Current stance** (`Supportive / Neutral / Sceptical / Unknown`).
2. **Assign Explicit Decision Rights (RAPID):**
   - Name exactly one **Decide (D)** owner, one **Recommend (R)** owner, the **Agree (A)** veto holders (e.g., Legal/Security), **Input (I)** contributors, and **Perform (P)** execution owners. Flag any missing or ambiguous `D` owner immediately.
3. **Sequence Pre-Wiring Before the Group Meeting:**
   - Never bring unresolved blockers into a large executive review cold. Plan 1:1 pre-reads with high-influence sceptics or veto holders first, stating the exact concession or evidence needed from each.
4. **Surface Unresolved Conflicts Explicitly:**
   - Name any trade-off that requires escalation to the `D` owner rather than papering over disagreement with vague consensus language.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep actionable and confidential-safe (**under 900 words**; max 2 crisp bullets per pre-wiring step):

1. **Alignment Goal & Decision Owner (`D`)**
2. **Stakeholder & Incentive Map** (`Role/Function | Incentive | Likely Objection | RAPID Role | Stance`)
3. **Pre-Wiring Sequence** (ordered 1:1 actions before the group meeting)
4. **Escalation Points** (conflicts only the `D` owner can resolve)

## What stays yours

- Verifying internal org dynamics, sensitivities, and who truly holds veto power.
- Keeping real colleague names and sensitive politics out of public or unapproved tools.
- Running the 1:1 conversations and owning any commitments made during alignment.

## Checks

- [ ] Exactly one **Decide (`D`)** owner is named (or flagged as a critical missing decision).
- [ ] Every sceptical or veto-holding function has a concrete pre-wiring step before the group meeting.
- [ ] Incentives and objections are grounded in user input, never fabricated.
- [ ] Output focuses on internal cross-functional alignment, not external customer messaging.
