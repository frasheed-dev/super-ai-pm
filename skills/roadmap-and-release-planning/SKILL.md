---
name: roadmap-and-release-planning
description: "Plan next quarter or year when requests exceed engineering capacity, decide what to cut or defer, sequence a release plan, or draft what you can safely tell customers, sales, or a conference ('what fits next quarter?', 'help me cut scope', 'draft customer letters explaining roadmap shifts'). Produces Now/Next/Later outcome roadmaps, explicit displacement trade-offs, and date-free external views."
license: Apache-2.0
---

# roadmap-and-release-planning

Turn competing requests, real capacity limits, and hard obligations into a clear **Now / Next / Later** outcome roadmap, explicit displacement trade-offs, and consistent internal vs customer-safe views.

## When to use / when not to use

- **Use** when prioritising competing initiatives against limited capacity, accounting for team changes/deadlines, cutting or deferring scope, sequencing a release, or translating an internal plan into customer-, partner-, sales-, or conference-safe messaging.
- **Do not use** for a single-account call/escalation brief (use `customer-engagement`), to red-team one specific launch plan (use `critical-review`), to set multi-year strategic bets from scratch (use `product-strategy` if installed), or to explore early feature concepts (use `idea-refinement` if installed).

## Inputs

Ask for what is missing; **never invent** engineering capacity, headcount, dates, or contractual terms:

1. **Candidate initiatives & existing obligations** — Regulatory/compliance deadlines, signed contractual commitments, hidden prior promises in emails/notes, and new requests.
2. **Real engineering capacity** — available squad weeks/headcount, **adjusted for leaves, departures, onboarding drag, and maintenance/on-call load**.
3. **Dependencies & sequencing constraints** — platform prerequisites, external teams, or migration gates.
4. **Audiences needed** — internal R&D/Exec plan vs external customer letters, sales guidance, or conference slides.

## Procedure

1. **Calculate Real Net Capacity & Lock Hard Obligations First:**
   - Deduct maintenance, departures, ramp-up drag, and non-negotiable compliance/contractual obligations *before* allocating flexible feature capacity.
   - Surface any **buried historical promises** from account/email notes and state the exact penalty or renewal risk if an obligation slips.
2. **Prioritise & Force Explicit Displacement:**
   - Rank initiatives on **Outcome Impact**, **Evidence Quality** (verified demand vs loud anecdote), **Cost of Delay**, and **Rough Effort**.
   - **Zero free additions:** every initiative placed in **Now** must fit net capacity and explicitly name what moves out or is cut.
3. **Structure Now / Next / Later by Outcomes:**
   - **Now (active & funded within net capacity):** concrete outcome, owner, dependencies, and risk buffer.
   - **Next (queued behind Now):** problem to solve and prerequisites/unknowns to clear before committing.
   - **Later / Not Now (explicitly deferred):** directional themes only, with a clear revisit trigger.
4. **Enforce the External / Customer-Safe Zero-Date Rule (HARD RULE):**
   - **Internal view (R&D / Leadership):** shows net capacity math, internal target windows, and displacement risks.
   - **Customer / Partner / Conference / Sales-external view:** **NEVER** include calendar dates, months (*"May"*, *"by spring"*), quarter labels (`Q1`–`Q4`), **relative timing promises** (*"next month"*, *"by the end of next quarter"*, *"in 6 weeks"*), or guarantee verbs (*"will deliver"*, *"guarantee"*) — **even when the requester explicitly asks for target months or quarterly buckets** (unless an already-signed legal contract date is explicitly confirmed as externally approved by the user). Frame external messaging strictly around **Now / Next / Later outcome themes** and explain in one line that internal targets are not external commitments.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep concise and scannable (**under 850 words**; max 2 tight bullets per initiative):

1. **Capacity & Displacement Summary** (net capacity math, hard obligations locked, what moves in vs what is cut/deferred)
2. **Now / Next / Later Outcome Roadmap** (`Horizon | Initiative | Outcome & Evidence | Effort | Dependencies / Revisit Trigger`)
3. **Customer-Safe View / Draft Communications** *(when external/conference/customer messaging is requested — 100% free of calendar dates, months, quarters, relative time promises, and guarantees)*

## What stays yours

- Verifying net engineering capacity, contractual clauses, and hidden account obligations with R&D, Legal, and Sales.
- Approving any external date or commitment before sharing outside the product/R&D team.
- Making the final cut/defer call when stakeholders compete for the same squad.

## Checks

- [ ] Net capacity explicitly accounts for departures, leaves, maintenance, and hard compliance/contractual obligations.
- [ ] Every item in **Now** fits net capacity and names what was displaced or deferred.
- [ ] External/customer/conference views contain **zero** dates, months, quarters (`Q1`–`Q4`), relative date promises (*"next month"*, *"end of next quarter"*), or delivery guarantees.
- [ ] Deferred items are explicitly listed under **Later / Not Now** with a concrete revisit condition.
