---
name: feedback-synthesis
description: "Synthesize a batch of customer feedback, support tickets, user reviews, survey responses, or interview notes into evidence-weighted themes ('what are users actually complaining about across these tickets/reviews?', 'cluster this feedback batch for quarterly planning'). Deduplicates repeated tickets from one loud account, tallies exact source counts without inventing percentages, separates severity from volume, and flags sampling bias."
license: Apache-2.0
---

# feedback-synthesis

Turn messy batches of support tickets, forum posts, surveys, and sales notes into **deduplicated, evidence-weighted themes** — never letting one loud account's 9 repeat tickets masquerade as broad market demand.

> **Data reminder:** Use only an agent and model approved for customer feedback data. Never commit real customer feedback or PII into public repositories.

## When to use / when not to use

- **Use** when analyzing 5+ feedback items across support tickets, interviews, surveys, community posts, or call notes to find root patterns, severity vs volume trade-offs, and product opportunities.
- **Do not use** for a single-account call or escalation brief (use `customer-engagement`), to allocate engineering capacity across a roadmap (use `roadmap-and-release-planning`), or to diverge on solution concepts for one chosen problem (use `idea-refinement` if installed).

## Inputs

Ask for what is missing; **never invent** total user counts, percentages, ARR figures, or quotes:

1. **Raw feedback items** — tickets, forum threads, survey verbatims, or call notes (with account/channel metadata if present).
2. **Decision context** — what decision this synthesis informs (triage, onboarding fix, next-quarter candidates).
3. **Channel context** — how the batch was collected so selection bias can be audited.

## Procedure

1. **Run an Exact Deterministic Source Tally & Sampling-Bias Audit First (Hard Rule):**
   - Count items **one by one per channel** and verify the arithmetic (`sum of channel counts == total items provided`) before writing a single number — never approximate or miscount channel splits.
   - If the total customer base / denominator is not provided, **never invent percentages** — report exact item and unique-account counts only.
   - Explicitly state **channel selection bias** (e.g., community forums skew toward vocal power users; sales notes are second-hand hearsay and weigh less than direct observed support incidents; silent churn is absent).
2. **Deduplicate by Unique Account & Cluster by Root Problem:**
   - Group by underlying user problem (not literal feature wishes) and keep **direct verbatim quotes** distinct from **second-hand sales/CS summaries**.
   - Count **unique accounts/users** separately from **raw item mentions** (e.g., `1 account — 9 repeat tickets` vs `3 distinct accounts — 1 ticket each`).
3. **Separate Severity from Volume:**
   - Distinguish **low-volume / high-severity blockers** (data loss, corruption, auth/billing failure) from **high-volume / low-severity polish** (dark mode, cosmetic preferences) and **second-hand sales wishlists**.
4. **Recommend Proportionality-Matched Actions:**
   - Map each theme to the right action: *Urgent bug/integrity fix*, *Doc/UX/config tweak*, *Discovery validation*, *Roadmap candidate (`roadmap-and-release-planning`)*, or *Park (second-hand / low signal)*.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep tight and audit-ready (**under 750 words**):

1. **Exact Sample Tally & Bias Audit** (verified per-channel item counts summing to total + sampling blind spots)
2. **Evidence-Weighted Theme Table** (`Rank & Theme | Unique Accounts (vs Raw Items) | Severity | Source Quality [Direct vs 2nd-Hand] | Verbatim Proof | Action`)
3. **Loud Outliers, Contradictions & Low-Signal Wishes** (single-account ticket storms or unverified sales hearsay)
4. **Follow-Up Verification Questions** (2–3 targeted checks before committing roadmap spend)

## What stays yours

- Verifying account counts, ARR exposure, and silent-telemetry rates in your CRM/analytics tools.
- Deciding when a low-volume integrity bug overrides high-volume community requests.
- Keeping raw customer PII inside approved systems.

## Checks

- [ ] Per-channel item counts are tallied accurately (`sum == total items`) with **zero invented percentages** when denominators are unknown.
- [ ] Every theme reports **unique accounts/sources** separately from raw ticket count (catching single-account repeat storms).
- [ ] High-severity data/reliability bugs are prioritised above high-volume cosmetic requests, and second-hand sales hearsay is down-weighted.
- [ ] Channel sampling bias (e.g., power-user forums, missing silent churn) is stated upfront.
