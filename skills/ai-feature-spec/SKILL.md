---
name: ai-feature-spec
description: "Specify and de-risk an AI feature evaluation-first: define the user task, build a small example set (normal, ambiguous, should-decline/hand-off), compare against today's workflow (task success, correction effort, cost of being wrong), and define UX for uncertainty, refusal boundaries, data, and cost before building. Use whenever proposing or scoping an AI-powered feature."
license: Apache-2.0
---

# ai-feature-spec

Design AI features **evaluation-first** — prove an AI approach beats today's workflow (or a simple deterministic rule) *before* polishing a demo or writing production code.

## When to use / when not to use

- **Use** when scoping, specifying, or de-risking any feature that uses an LLM or ML model (summaries, triage, classification, extraction, copilots, recommendations).
- **Do not use** to brainstorm non-AI product alternatives first (use `idea-refinement` if installed), to run a 2-hour throwaway coding spike (use `prototype-building`), or to review a general non-AI roadmap/PRD (use `critical-review`).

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
2. **Define the Small Evaluation Set FIRST (minimum 6–10 concrete cases):**
   Must include all four buckets (using synthetic/fictional or permitted non-confidential cases):
   - **Normal cases (2–4):** typical clear-cut inputs where AI should succeed cleanly.
   - **Ambiguous cases (2–3):** partial, noisy, or conflicting signals where the AI must surface uncertainty instead of guessing confidently.
   - **Should-decline / hand-off cases (2–3):** out-of-scope, corrupted data, compliance/legal sign-off, or high-risk situations where the AI **must refuse** and hand off to a human.
   - **Adversarial cases (1–2):** prompt-injection embedded in user/external input, attempts to exceed tool/data permissions, and inputs designed to induce confident fabrication.
3. **Define the Three Success Metrics (vs Baseline) — Never Invent Numbers:**
   - Do **not** invent accuracy, cost, or latency thresholds without user-provided or measured data. Label every claim or target explicitly as **user-confirmed**, **suggested (to calibrate)**, or **unknown**.
   - **Task success:** does the output actually solve the user's job on the eval set?
   - **Net time after verification (correction effort):** `AI generation + human verification + rework` vs baseline time. If verification takes almost as long as doing it manually, the feature fails.
   - **Release-blocking failure rate:** hard-fail conditions for silent hallucinations, missed hand-offs, or adversarial bypasses.
4. **Specify UX for Uncertainty, Guardrails, Post-Launch Monitoring, and Operations:**
   - **UX for uncertainty:** how users see underlying evidence/citations, confidence cues, and fast edit/override controls so they do not rubber-stamp errors.
   - **Refusal & fallback behaviour:** exact behaviour when inputs are missing, ambiguous, adversarial, or out of policy.
   - **Post-launch monitoring & rollback:** rerun the evaluation set after any model, prompt, or data change; watch human-override and user-complaint signals; define an explicit rollback/kill-switch condition (no invented numeric thresholds unless supplied by the user).
   - **Data, privacy, and cost:** what data leaves the boundary, approved model constraints, and token/latency expectations (marked `unknown` or `suggested (to calibrate)` if unmeasured).

## Output

Present the complete spec inline in chat by default. Do not create, write, or save any files unless the user explicitly asks you to save a file — and even then, confirm the file path and whether to overwrite first.

Keep the spec tight and testable (**under 1,100 words**; concise 1-line rows in the eval table; label EVERY latency, cost, accuracy, or rollback number as `user-confirmed`, `suggested (to calibrate)`, or `unknown`):

1. **Baseline & "Why AI?" Verdict** (AI vs manual vs deterministic rules)
2. **Initial Evaluation Set** (table: Case ID | Bucket [Normal / Ambiguous / Should-decline / Adversarial] | Input Summary | Expected Behaviour / Refusal)
3. **Success Bar & Release-Blocking Failures** (Task success, Net time after verification, Hard fail conditions; claims labelled `user-confirmed` / `suggested (to calibrate)` / `unknown`)
4. **UX for Uncertainty, Refusal Boundaries & Post-Launch Rollback**
5. **Data, Privacy, Cost & Next Step** (typically a 2-hour spike via `prototype-building` on this exact eval set)

## What stays yours

- Defining acceptable vs release-blocking failure rates and legal/compliance boundaries.
- Reviewing model outputs on real/permitted cases yourself before any stakeholder demo.
- Approving data flows, model selection, and privacy/security sign-off with your organisation.

## Checks

- [ ] Eval set includes normal, ambiguous, should-decline/hand-off, AND adversarial cases.
- [ ] Zero invented accuracy/cost/latency numbers (every target labelled `user-confirmed`, `suggested (to calibrate)`, or `unknown`).
- [ ] Post-launch eval rerun trigger and rollback/kill-switch condition are defined.
- [ ] Net time accounts for **verification and correction effort**, not just generation speed.
- [ ] A deterministic / non-AI baseline was explicitly compared.
- [ ] UX explains how the user verifies the AI's claim against raw evidence (no blind trust).
