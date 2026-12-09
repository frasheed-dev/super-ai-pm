---
name: customer-engagement
description: "Turn mixed customer requests, escalations, and account notes into a structured evidence record, a multi-audience decision brief (R&D, sales, executives), and a customer-safe update without making unapproved commitments. Use when preparing for a customer call, renewal escalation, business review, or customer-safe communication around a customer request."
license: Apache-2.0
---

# customer-engagement

Turn noisy customer requests into one consistent evidence record, audience-specific briefs, and safe external communication.

> **Data and agent reminder:** Use only an agent and model approved by you or your organisation for customer data. Keep customer records in your own workspace or CRM — never put real customer data into prototypes or public repositories.

## When to use / when not to use

- **Use** when handling a customer request, renewal escalation, executive business review, beta-programme check-in, or preparing one decision for multiple audiences (customer, sales/CS, R&D, executives).
- **Do not use** to stress-test a strategy or PRD (use `critical-review`), to re-sequence a full quarterly roadmap (use `roadmap-and-release-planning`), for multi-stakeholder internal alignment (use `stakeholder-alignment` if installed), or to explore product alternatives from scratch (use `idea-refinement` if installed).

## Inputs

Ask for whatever is missing; **never invent** customer quotes, contract terms, dates, or engineering estimates:

1. **Raw inputs** — customer email/notes, support tickets, sales/CS summary, and any R&D input.
2. **Stakes & deadline** — renewal date, escalation urgency, or meeting date.
3. **Target audiences** — who needs an output (e.g., customer, AE/CSM, R&D lead, VP/executive).
4. **Known commitments or constraints** — existing roadmap commitments or SLAs that could be affected.

If R&D has not verified feasibility yet, explicitly record that under **Unknowns** rather than guessing effort.

## Procedure

1. **Build the Evidence Record first (separate signal from noise):**
   Partition every claim into four buckets — never blend them:
   - **Customer observed:** exact symptoms, workflows, or quotes directly from the customer or tickets.
   - **Sales / CS inferred:** interpretations of urgency, competitor claims, or assumed solutions (e.g., "they need X by next month").
   - **R&D verified:** confirmed technical facts, root causes, existing capabilities, and rough effort bounds.
   - **Unknowns:** missing facts that would change the decision, plus the exact question that resolves each unknown.
2. **Surface hidden conflicts and commitment traps:**
   - Flag any gap between what the customer *observed* (the underlying problem) and what sales/the customer *prescribed* (a specific feature or date).
   - Separate **internal target dates** from **external customer commitments**. An internal date must never appear in a customer-safe update without explicit human approval.
3. **Draft the Multi-Audience Decision Brief:**
   - **Decision requested:** one sentence naming the decision owner and deadline.
   - **Options (2–3):** include at least one fast/low-regret option (e.g., configuration fix, workaround, or discovery call before committing build work) alongside the requested build option.
   - **Trade-offs & displaced work:** explicitly name what slips if engineering takes this on.
   - **Audience views (consistent commitments across all):**
     - *R&D action:* concrete investigation or scoped spike, not vague "look into it."
     - *Sales / CS guidance:* what can be said on the call, what must NOT be promised, and the discovery questions to ask.
     - *Customer-safe update / call agenda:* acknowledges the observed problem, states concrete next steps and dates *only* for approved actions, and **never** implies an unapproved delivery quarter, month, or early-access window.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep the entire response under **600 words** for brief-only prep, or under **900 words** when full customer email drafts or call scripts are requested (max 2–3 tight bullets per section):

1. **Evidence Record** (4-part table or bullet list: Observed / Inferred / Verified / Unknowns)
2. **Decision Brief** (Decision requested, 2–3 options with trade-offs, open risks)
3. **Audience Actions** (R&D action, Sales/CS talking points & red lines, Customer-safe update)

## What stays yours

- Verifying every factual claim, ticket detail, and contract stake against your CRM/tracker.
- Approving any external commitment, date, or scope statement before it is sent to the customer.
- Deciding which trade-off to accept when existing roadmap commitments are at risk.

## Checks

- [ ] Every claim is labelled as Observed, Inferred, Verified, or Unknown — nothing invented.
- [ ] No internal target date or unapproved delivery promise appears in the customer-safe update.
- [ ] Commitments are 100% consistent across the R&D, Sales/CS, and Customer views.
- [ ] At least one concrete question is listed to resolve the highest-impact unknown on the next call.
