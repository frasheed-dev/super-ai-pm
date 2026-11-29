---
name: ai-feature-spec
description: "Specify and de-risk an AI feature evaluation-first: define the user task, build a small example set (normal, ambiguous, should-decline/hand-off), compare against today's workflow (task success, correction effort, cost of being wrong), and define UX for uncertainty, refusal boundaries, data, and cost before building. Use whenever proposing or scoping an AI-powered feature."
license: Apache-2.0
---

# ai-feature-spec

Design AI features **evaluation-first** — prove an AI approach beats today's workflow (or a simple deterministic rule) *before* polishing a demo or writing production code.

## When to use / when not to use

- **Use** when scoping, specifying, or de-risking any feature that uses an LLM or ML model (summaries, triage, classification, extraction, copilots, recommendations).
- **Do not use** to brainstorm non-AI product alternatives first (use `idea-refinement`), to run a 2-hour throwaway coding spike (use `prototype-building`), or to review a general non-AI roadmap/PRD (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** accuracy metrics, latency SLAs, or real customer data:

1. **User task & trigger** — who does this job today, how often, and what starts it?
2. **Current baseline workflow** — how it is solved today (manual steps, rules, search) and how long it takes.
3. **Cost of being wrong** — concrete impact of a **false positive / false alarm** vs a **false negative / false reassurance**.
4. **Available inputs & constraints** — what signals/data exist at runtime, privacy/approval rules, latency and cost limits.

## Procedure

1. **Challenge whether AI is needed at all:**
   - Compare the AI proposal against (a) **today's manual workflow** and (b) a **simple deterministic baseline** (rules, filters, better UI).
   - If deterministic rules cover >= 80% of value with lower risk, say so plainly.
2. **Define the Small Evaluation Set FIRST (minimum 5–10 concrete cases):**
   Must include all three buckets (using synthetic/fictional or permitted non-confidential cases):
   - **Normal cases (2–4):** typical clear-cut inputs where AI should succeed cleanly.
   - **Ambiguous cases (2–3):** partial, noisy, or conflicting signals where the AI must surface uncertainty instead of guessing confidently.
   - **Should-decline / hand-off cases (2–3):** out-of-scope, corrupted data, compliance/legal sign-off, or high-risk situations where the AI **must refuse** and hand off to a human.
3. **Define the Three Success Metrics (vs Baseline):**
   - **Task success:** does the output actually solve the user's job on the eval set?
   - **Net time after verification (correction effort):** `AI generation + human verification + rework` vs baseline time. If verification takes almost as long as doing it manually, the feature fails.
   - **Release-blocking failure rate:** zero tolerance thresholds for silent hallucinations or missed hand-offs on high-cost cases.
4. **Specify UX for Uncertainty, Guardrails, and Operations:**
   - **UX for uncertainty:** how users see underlying evidence/citations, confidence cues, and fast edit/override controls so they do not rubber-stamp errors.
   - **Refusal & fallback behaviour:** exact behaviour when inputs are missing, ambiguous, or out of policy.
   - **Data, privacy, and cost:** what data leaves the boundary, approved model constraints, rough token/latency budget per run.

## Output

Keep the spec tight and testable (**under 800 words**):

1. **Baseline & "Why AI?" Verdict** (AI vs manual vs deterministic rules)
2. **Initial Evaluation Set** (table: Case ID | Bucket | Input Summary | Expected Behaviour / Refusal)
3. **Success Bar & Release-Blocking Failures** (Task success, Net time after verification, Hard fail conditions)
4. **UX for Uncertainty & Refusal Boundaries**
5. **Data, Privacy, Cost & Next Step** (typically a 2-hour spike via `prototype-building` on this exact eval set)

## What stays yours

- Defining acceptable vs release-blocking failure rates and legal/compliance boundaries.
- Reviewing model outputs on real/permitted cases yourself before any stakeholder demo.
- Approving data flows, model selection, and privacy/security sign-off with your organisation.

## Checks

- [ ] Eval set includes normal, ambiguous, AND should-decline/hand-off cases.
- [ ] Net time accounts for **verification and correction effort**, not just generation speed.
- [ ] A deterministic / non-AI baseline was explicitly compared.
- [ ] UX explains how the user verifies the AI's claim against raw evidence (no blind trust).
