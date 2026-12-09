---
app: Microsoft 365 Copilot (personal account)
model: Microsoft 365 Copilot (default web/app model, exact version not shown)
date: 2026-12-09
account_type: personal
arm: bundle (ai-pm-playbook-core.md attached)
case: B-14-quillon-bank-audit-export
---

Applying customer-engagement

## Evidence Record

### Customer Observed
- Stefan Weber reported that exporting a full 12-month user-access audit log (~1.8M rows) as a single CSV from the Compliance tab fails after about 120 seconds with an HTTP 504 timeout. They require a complete audit log for upcoming reviews.

### Sales / CS Inferred
- Elena believes Quillon Bank may cancel their Q2 renewal if this is not fixed by 31 January, but explicitly notes this is a gut feeling and that the customer did not mention cancellation.
- The draft email from Jordan assumes a streaming-export fix will be delivered "next sprint." This is a proposed commitment, not a verified plan.

### R&D Verified
- The export hits a hard 120-second API gateway timeout at roughly 500k rows.
- A working workaround exists today with no code changes: exporting monthly or quarterly date-range chunks (~150k–450k rows each) completes successfully in about 18 seconds per export.
- Chunked exports produce identical cryptographic checksums per file.
- A streaming-export solution is estimated by the development lead as roughly two engineering weeks.
- There is a production release freeze from 20 December to 5 January during which this type of change cannot ship.
- No approved delivery date exists for a permanent fix.

### Unknowns
- Is the upcoming BaFin audit beginning on 10 February the primary driver of urgency? The account brief mentions the audit, but nobody has confirmed this with the customer.
- Will the auditors accept monthly or quarterly export files as evidence, or do they require a single file?
- Has Quillon Bank actually attempted the chunked-export workaround? The notes do not say.
- What is the customer's required outcome: "single-file export" or "complete auditable dataset"? This distinction materially affects the decision.

## Decision Brief
- **Decision requested:** Product/R&D leadership should decide before the customer call whether to position the verified workaround as the primary near-term resolution while investigating a permanent fix, without committing to a delivery date.
- **Option 1 (Recommended): Lead with verified workaround + discovery** — Demonstrate monthly/quarterly exports; confirm whether this satisfies audit requirements; open formal investigation of a permanent solution. *Trade-offs:* Does not solve the single-file export experience immediately, but solves the verified data-access problem today.
- **Option 2: Commit only to investigation** — Acknowledge issue; promise engineering evaluation and follow-up. *Trade-offs:* Lowest commitment risk, but may feel weak if the customer urgently needs audit evidence.
- **Option 3: Promise streaming-export delivery** — Commit to building the permanent fix. *Trade-offs:* Not recommended. No approved delivery date exists, and the release freeze plus unplanned work make any external timeline unsupported.
- **Open risk:** The customer may actually require a single consolidated export for audit purposes. This must be validated on the call.

## Audience Actions

### R&D Action
- Verify and document the workaround steps.
- Prepare a concise explanation of the timeout mechanism and why chunked exports succeed.
- Scope the permanent fix separately; do not provide dates that have not been approved.

### Sales / CS Talking Points
- **Say:** We reproduced and understand the timeout behavior; we have a workaround available today that successfully exports the complete dataset in smaller date ranges; we want to understand the auditor's evidence requirements so we can recommend the best path.
- **Do NOT say:** "The fix will ship next sprint."; any delivery date for a streaming-export solution; any statement implying a committed roadmap item.
- **Discovery questions:** Does your reviewer require a single file, or is a complete audit trail across multiple files acceptable? Have you already tested monthly or quarterly exports? Is the upcoming audit the key deadline driving urgency?

### Customer-Safe Update / Call Agenda
1. Acknowledge the timeout issue and its impact on audit preparation.
2. Confirm we have identified a working method to retrieve the complete audit dataset today using smaller date ranges.
3. Walk through whether that approach meets their audit and compliance requirements.
4. Gather requirements around auditor expectations and file format needs.
5. Commit to evaluating longer-term improvements and providing follow-up after internal review, without promising delivery dates.

## What You Must Verify Before Sharing Externally
- Whether the customer's auditor accepts multiple export files.
- Whether the 10 February audit is the actual deadline driving escalation.
- Whether leadership approves any roadmap discussion beyond "under evaluation."
- That Jordan's draft email is not sent in its current form because it contains an unapproved delivery implication.
