---
name: roadmap-and-release-planning
description: "Plan next quarter or next year, decide what to do next when competing initiatives exceed engineering capacity, cut or defer scope, build a release plan, or decide what you can safely tell customers, sales, or a user conference without leaking unapproved dates. Produces Now/Next/Later outcome roadmaps, explicit trade-offs, and customer-facing plans. Do not use for a single customer escalation (use customer-engagement) or to red-team one specific proposal (use critical-review)."
license: Apache-2.0
---

# roadmap-and-release-planning

Turn competing initiatives and constraints into a clear outcome-based roadmap, explicit trade-offs, and consistent views for internal and external audiences.

## When to use / when not to use

- **Use** when sequencing initiatives (Now / Next / Later), weighing roadmap trade-offs or scope cuts, planning a release, or adapting an internal roadmap into a customer-safe view.
- **Do not use** for a single customer escalation brief (use `customer-engagement`), to red-team one specific proposal (use `critical-review`), or to explore product ideas from scratch (use `idea-refinement` if installed).

## Inputs

Ask for what is missing; **never invent** capacity, dates, or commitments:

1. **Candidate initiatives & current commitments** — what is already committed (and to whom) vs newly requested.
2. **Outcome goals & constraints** — target outcomes, hard deadlines (regulatory, contract, launch), and rough capacity bounds.
3. **Dependencies & risks** — cross-team, platform, or technical blockers.
4. **Target audience(s)** — R&D/delivery, executive leadership, sales, or customers.

## Procedure

1. **Lock non-negotiables first:**
   - Separate **hard commitments** (contractual, regulatory, already promised externally) from **flexible bets**.
   - State explicitly what happens if a hard commitment slips.
2. **Run lightweight prioritisation (decision rules over fake precision):**
   - Score or rank candidates on **Outcome Impact**, **Evidence Strength** (verified vs assumed), **Urgency / Cost of Delay**, and **Rough Effort** (S / M / L).
   - Flag any item ranked high solely on loud escalation with weak evidence.
   - Force explicit **Not Now / Cut** decisions — every addition to **Now** must name what moves out or slips.
3. **Structure the Roadmap (Now / Next / Later):**
   - **Now (committed / active):** concrete outcomes, owners, dependencies, and known risks.
   - **Next (high-confidence candidates):** problem statement and key unknowns to resolve before committing.
   - **Later (directional themes):** hypotheses only — **no dates**.
4. **Produce Audience-Safe Views (without commitment drift):**
   - **Internal (R&D / Exec):** includes dependencies, capacity trade-offs, and internal target windows.
   - **Customer-safe:** frames work as **problems/outcomes** in Now / Next / Later; strips unapproved dates and internal engineering milestones. *An internal target date never becomes an external commitment without explicit approval.*

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep concise and scannable (**under 700 words**):

1. **Trade-Off Summary** (what moves in, what moves out/slips, and why)
2. **Prioritisation Table** (Initiative | Outcome | Evidence | Urgency | Effort | Horizon)
3. **Now / Next / Later Roadmap** (with dependencies and open risks)
4. **Customer-Safe View** (if requested — outcome-focused, zero unapproved dates)

## What stays yours

- Confirming engineering capacity, dependency realism, and contractual penalties.
- Approving any date or scope item before it is shared externally with customers or sales.
- Making the final cut/defer decision when capacity is exceeded.

## Checks

- [ ] Every item added to **Now** names what was displaced or why capacity absorbs it.
- [ ] Hard commitments and evidence strength are clearly distinguished from assumptions.
- [ ] No internal target date leaked into the customer-safe view.
- [ ] At least one explicit **Not Now / Deferred** item is listed with its revisit trigger.
