---
name: feedback-synthesis
description: "Synthesize batches of customer feedback, support tickets, interview notes, and reviews into evidence-weighted themes, segment patterns, and linked product opportunities without conflating loud anecdotes with broad demand. Use when analyzing multiple feedback items across accounts."
license: Apache-2.0
---

# feedback-synthesis

Turn noisy batches of support tickets, interviews, and customer reviews into **evidence-weighted themes** — separating recurring root problems from loud one-off requests.

> **Data reminder:** Use only an agent and model approved for customer feedback data. Never commit real customer feedback into public repositories.

## When to use / when not to use

- **Use** when analyzing 5+ feedback items (support tickets, interview summaries, survey responses, reviews) to uncover patterns, root problems, and candidate opportunities.
- **Do not use** for a single-account escalation or customer call prep (use `customer-engagement`), to sequence quarterly engineering capacity (use `roadmap-and-release-planning`), or to brainstorm solutions before framing themes (use `idea-refinement` if installed).

## Inputs

Ask for what is missing; **never invent** ticket counts, ARR weights, or verbatim quotes:

1. **Raw feedback batch** — tickets, interview notes, survey verbatims, or reviews (with account/segment tags if available).
2. **Decision context** — what this synthesis informs (quarterly planning, churn diagnosis, onboarding fix).
3. **Sampling caveats** — where the data came from (e.g., only support tickets, only churned SMBs) so selection bias is visible.

## Procedure

1. **Audit Sample & Selection Bias First:**
   - State the exact item count, date range (if known), and what is **missing** (e.g., silent churn, non-ticketed enterprise users).
2. **Cluster by Underlying Problem (Not Requested Feature):**
   - Group items by root friction rather than literal feature wishes. Keep **verbatim evidence** separated from your **interpretation**.
   - Count **distinct accounts/sources**, not raw duplicate mentions from one loud account.
3. **Weight Themes Transparently:**
   - Rank themes using only available signals: **Unique account count**, **Severity** (blocker / workaround / annoyance), and **Segment concentration** (e.g., Enterprise vs. SMB). Never fabricate ARR or frequency numbers.
4. **Flag Contradictions & Low-Evidence Noise:**
   - Explicitly list conflicting requests across segments and one-off anomalies so they don't hijack priorities.
5. **Map Top Themes to Concrete Next Steps:**
   - For each top theme, recommend the right next step: *Investigate root cause*, *Quick config/doc fix*, *Candidate for `roadmap-and-release-planning`*, or *Park (insufficient evidence)*.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep tight and evidence-linked (**under 750 words**):

1. **Sample & Bias Note** (item count, source mix, blind spots)
2. **Ranked Theme Table** (`Theme | Unique Sources | Severity | Segment | Representative Verbatim | Recommended Action`)
3. **Contradictions & Outliers** (loud one-offs or cross-segment conflicts)
4. **Open Questions for Follow-Up Discovery**

## What stays yours

- Verifying counts, account tiers, and revenue weights against your CRM/support system.
- Deciding which themes warrant roadmap investment vs. support/documentation fixes.
- Ensuring customer PII stays inside approved tools.

## Checks

- [ ] Counts reflect **unique accounts/items**, not repeated mentions from one source.
- [ ] Sample size and selection bias are stated upfront.
- [ ] Verbatim customer statements are separated from product interpretation.
- [ ] Zero fabricated counts, percentages, or revenue numbers.
