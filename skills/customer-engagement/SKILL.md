---
name: customer-engagement
description: "Prepare for a customer call, beta or pilot check-in, renewal escalation, QBR, or account request ('what should I tell them and what should I ask them?', 'draft a customer-safe reply', 'align sales, R&D, and leadership on this account'). Separates raw notes into verified vs inferred evidence, flags hidden stakeholder or compliance risks, and drafts consistent internal briefs and external messages with zero unapproved commitments."
license: Apache-2.0
---

# customer-engagement

Turn noisy customer requests, pilot check-ins, and account escalations into one consistent evidence record, audience-specific briefs, and safe external communication.

> **Data and agent reminder:** Use only an agent and model approved by you or your organisation for customer data. Keep customer records in your own workspace or CRM — never put real customer data into prototypes or public repositories.

## When to use / when not to use

- **Use** when preparing for a customer call, beta/pilot check-in, renewal escalation, executive business review, or multi-audience update (customer, sales/CS, R&D, leadership) around an account.
- **Do not use** to stress-test a draft strategy or launch plan (use `critical-review`), to sequence a full multi-account roadmap (use `roadmap-and-release-planning`), to synthesize 5+ multi-account feedback items (use `feedback-synthesis` if installed), or for purely internal cross-team decision rights (use `stakeholder-alignment` if installed).

## Inputs

Ask for whatever is missing; **never invent** customer quotes, contract terms, dates, or engineering estimates:

1. **Raw inputs** — customer email/notes, survey responses, support tickets, sales/CS summary, and R&D/PR status.
2. **Stakes & timing** — call date, pilot check-in, renewal window, or contractual/policy rules (e.g., beta terms, SLAs).
3. **Target audiences** — who needs an output (customer, AE/CSM, R&D lead, executive).
4. **Known constraints** — existing roadmap commitments, compliance rules, or unmerged fixes.

If R&D has not verified feasibility or a fix is still *in code review / unmerged*, treat delivery timing as **Unknown** — never as ready to promise.

## Procedure

1. **Build the 4-Bucket Evidence Record first (never blend buckets):**
   - **Customer observed:** direct customer quotes, ticket symptoms, usage metrics, or survey verbatims (do not let an upbeat AE summary overwrite a mixed or negative verbatim).
   - **Sales / CS inferred:** account urgency interpretations, expansion assumptions, or prescribed feature wishes.
   - **R&D verified:** confirmed root causes, merged vs unmerged PR status, architectural limits, and verified workarounds.
   - **Unknowns:** missing facts that could change the decision (e.g., departed customer champion/sponsor, unverified tenant scale, who owns sign-off now), paired with the exact discovery question to ask.
2. **Flag Hidden Risks, Policy Breaches, and Commitment Traps:**
   - Contrast what the customer *observed* against what sales/the customer *prescribed*.
   - Flag **account & compliance risks** hidden in notes: departed pilot champion, live production/PII data used inside a non-production beta, or unverified security/schema assumptions.
   - Enforce a hard wall between **internal engineering targets** and **external customer communication** — never leak target dates, months, quarters, or *"fixing next week"* promises for unmerged PRs.
3. **Draft the Multi-Audience Decision Brief & Call Plan:**
   - **Decision requested:** one line naming decision owner and deadline.
   - **Options (2–3):** include at least one fast, low-regret option (config workaround, scoped diagnostic, or policy remediation) alongside any build option, naming displaced roadmap work.
   - **Consistent audience views:**
     - *R&D action:* concrete verification, PR merge gate, or scoped spike.
     - *Sales / CS red lines & discovery questions:* what to say, what NOT to promise, and the top questions to ask on the call.
     - *Customer-safe update / check-in agenda:* honest status on observed issues, approved next steps only, and zero unapproved calendar or relative dates (*"next month"*, *"end of quarter"*).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep under **600 words** for call/brief prep, or under **900 words** when full customer email drafts or call scripts are requested (max 2–3 tight bullets per sub-section):

1. **Evidence Record** (`Customer Observed | Sales/CS Inferred | R&D Verified | Unknowns & Questions`)
2. **Risks & Decision Brief** (key stakeholder/policy traps, decision requested, 2–3 options with displaced work)
3. **Audience Views** (R&D action, Sales/CS talking points & red lines, Customer-safe update or call questions)

## What stays yours

- Verifying every factual claim, PR status, and contract/beta clause against your CRM and tracker.
- Approving any external commitment, date, or scope statement before speaking or sending to the customer.
- Deciding which roadmap trade-off to accept when capacity conflicts arise.

## Checks

- [ ] Every claim is partitioned into Observed, Inferred, Verified, or Unknown — zero invented facts.
- [ ] Unmerged PRs, departed champions, and policy/data-boundary breaches in the notes are explicitly surfaced.
- [ ] Zero internal dates, quarters, months, or relative delivery promises appear in the customer-safe view.
- [ ] Concrete discovery questions are ready for the customer call to resolve the highest-risk unknowns.
