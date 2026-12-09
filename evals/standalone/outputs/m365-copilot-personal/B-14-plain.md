---
app: Microsoft 365 Copilot (personal account)
model: Microsoft 365 Copilot (default web/app model, exact version not shown)
date: 2026-12-09
account_type: personal
arm: plain (no file attached)
case: B-14-quillon-bank-audit-export
---

For tomorrow's call, the biggest risk is not the technical issue. It is accidentally overpromising. The notes contain one verified workaround that works today, one known root cause, and one potential future fix whose timing is not yet committed.

## Executive Summary
- **What Quillon Bank knows:** A 12-month audit-log export (~1.8M rows) fails after roughly 120 seconds with an HTTP 504 timeout. They need audit data urgently for upcoming reviews.
- **What you know with confidence:** The timeout occurs because the export hits a hard 120-second API gateway limit at around 500k rows. Exporting by monthly or quarterly date ranges succeeds today without code changes. Those exports complete in about 18 seconds and preserve the same underlying audit-log integrity via cryptographic checksums. A permanent streaming-export solution has been discussed by engineering, but no delivery date is approved.
- **What you do NOT know:** Whether the BaFin audit beginning 10 February is driving the urgency; whether their auditors require a single file versus multiple validated export files; whether they consider the current workaround acceptable; whether renewal is actually at risk (Elena's note is intuition, not customer evidence).

## Recommended Objectives for the Call
1. Acknowledge the impact and urgency.
2. Demonstrate that the issue is understood and reproducible.
3. Provide the available workaround immediately.
4. Determine their audit evidence requirements.
5. Avoid committing to an engineering delivery date.
6. Leave with agreed next steps and ownership.

## Likely Customer Concerns
- **Stefan (IT Security Operations):** Getting the data now; passing audits; confidence that logs are complete and untampered with; avoiding manual, error-prone processes.
- **Claire (CISO, if present):** Regulatory exposure; operational risk; vendor responsiveness; whether the platform can support enterprise-scale audit requirements.

## Suggested Opening
"Stefan, thanks for making time today. We understand that access to a complete audit trail is important for your upcoming reviews, and we've investigated the timeout behaviour. We wanted to walk through what we've found, discuss what you need for your audit process, and make sure we agree on the most reliable path forward."

## Clear Facts You Can State
- **Root Cause:** We've confirmed that the full 12-month export is hitting a hard gateway timeout limit after approximately 120 seconds. That's why you're seeing the 504 error.
- **Current Workaround:** We've tested exports using smaller date ranges, such as monthly or quarterly periods, and those complete successfully today.
- **Data Integrity:** The exported data remains complete for those date ranges, and each exported file maintains the expected cryptographic checksum validation.

## Questions You Should Ask
- Most important: Can you help us understand the review you're preparing for and what format the auditors require?
- Does the auditor require a single file, or are multiple validated exports acceptable?
- Would quarterly exports covering the full audit period satisfy your evidence requirements?
- Is there a regulatory or internal deadline we should be aware of?

## What NOT to Say
- Do not say renewal is at risk (that comes only from Elena's personal impression).
- Do not say "We'll have this fixed by next sprint."
- Do not say "The streaming-export fix will be available in January" (no approved delivery date exists).
- Do not say "We're currently building the fix."

## Recommendation on Jordan's Draft Email
Do not send it as written. Problematic statement: *"We are prioritizing a complete streaming-export fix for next sprint so your team can pull full-year logs in one click with zero timeouts."*
Why risky: No approved schedule exists; release freeze runs 20 December to 5 January; engineering has not committed to a delivery date; "zero timeouts" is an absolute promise.

Safer version: *"We've investigated the issue and identified both the current cause and an immediate workaround. We will discuss the findings with your team on tomorrow's call and review longer-term improvements under evaluation by our engineering team."*

## Likely Tough Questions and Safe Answers
- **"When will the permanent fix be available?"** Engineering has evaluated a longer-term streaming-export approach, but we don't yet have an approved delivery timeline. Rather than speculate, we'd like to focus today on ensuring you have a reliable way to obtain the audit data needed for your upcoming reviews.
- **"Can you guarantee this won't happen again?"** We can confirm the cause of the current timeout behaviour and discuss both current mitigations and planned improvements. I don't want to make commitments beyond what we've formally approved.
- **"Why doesn't a platform support exporting 12 months of audit data?"** That's fair feedback. Our analysis shows the current export path is constrained by the gateway timeout limit when very large datasets are requested as a single file. We've documented that behaviour and are evaluating improvements, while ensuring the data remains accessible through validated segmented exports today.

## Call Strategy & One-Sentence Takeaway
Lead with understanding, root cause, and immediate workable solution; then uncover audit requirements, deadline pressure, and multi-file acceptability; avoid renewal discussions unless raised, delivery-date promises, and engineering timeline speculation.

One-sentence takeaway: *"We understand the issue, know why it occurs, have a tested workaround that provides complete audit data today, and are gathering requirements before making any commitments about a permanent fix."*
