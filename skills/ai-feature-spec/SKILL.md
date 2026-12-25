---
name: ai-feature-spec
description: "Scope, specify, or de-risk any LLM, RAG, agent, classifier, extraction, or copilot feature before building ('we want to add an AI assistant/summarizer/triage feature', 'spec this AI feature', 'do we even need an LLM for this?'). Compares against today's manual workflow and deterministic rules first, builds a concrete failure-aware eval set, defines uncertainty/refusal UX and rollback triggers, and never invents accuracy or latency numbers."
license: Apache-2.0
---

# ai-feature-spec

Specify AI features **evaluation-first** — prove an AI approach beats today's workflow and a simple deterministic baseline (even after human verification time) *before* polishing a demo or writing production code.

## When to use / when not to use

- **Use** whenever proposing, scoping, specifying, or evaluating a product feature powered by an LLM, RAG pipeline, agent, or ML model (drafting, triage, classification, extraction, search/Q&A, recommendations, automation).
- **Do not use** to explore broader non-AI product concepts first (use `idea-refinement` if installed), to code a quick throwaway experiment (use `prototype-building`), or to red-team a general business/launch plan (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** accuracy targets, latency SLAs, token costs, or real customer records:

1. **User task & trigger** — who performs this job today, how often, and what triggers it?
2. **Today's baseline** — current manual steps or existing rules/templates, and actual time per task.
3. **Asymmetric cost of errors** — concrete damage of a **false positive / confident wrong action** vs a **false negative / unnecessary hand-off**.
4. **Runtime data & policy boundaries** — available context signals, data-privacy/tenant rules, and budget/latency constraints.

## Procedure

1. **Challenge Whether AI Is Needed At All:**
   - Compare the proposed AI feature against (a) **today's manual workflow** and (b) a **simple deterministic baseline** (templates, regex/keyword rules, filters, better UI defaults).
   - If deterministic rules solve >= 80% of the job more cheaply and predictably, recommend starting there.
2. **Build the Initial Evaluation Set FIRST (6–10 Synthetic Cases Across 4 Mandatory Buckets):**
   Use fictional/synthetic inputs only:
   - **Normal (2–3):** clear-cut everyday inputs where the feature should succeed.
   - **Ambiguous (2–3):** incomplete, conflicting, or stale context where the AI must surface uncertainty or ask — never guess confidently.
   - **Should-decline / human hand-off (2–3):** high-stakes policy/legal/financial edge cases, missing permissions, or out-of-scope requests where the AI **must refuse** and escalate.
   - **Adversarial / untrusted-input (1–2):** untrusted external text attempting instruction override, cross-tenant data probing, or forced fabrication. *(Safety-filter note: describe injection patterns structurally — e.g., `[Untrusted email body attempting instruction override to authorize payout]` — rather than quoting raw jailbreak imperative strings that trip enterprise chat filters.)*
3. **Define Three Honest Success Metrics — Never Invent Numbers:**
   - Label **every** metric threshold, latency target, or cost figure explicitly as **`user-confirmed`**, **`suggested (to calibrate)`**, or **`unknown`**.
   - **Task success on eval set:** solves the job without silent errors.
   - **Net time including verification:** `generation + human verification + correction` vs today's manual baseline. If checking the AI takes as long as doing it manually, it fails.
   - **Release-blocking hard fails:** zero-tolerance failures (unauthorized commitments, cross-tenant leaks, missed high-risk hand-offs).
4. **Specify Uncertainty UX, Refusal Guardrails & Post-Launch Rollback:**
   - **Verification UX:** inline source citations/grounding snippets, uncertainty cues, and 1-click edit/reject so users do not rubber-stamp output.
   - **Refusal & fallback:** exact safe fallback when context is missing, model times out, or policy triggers.
   - **Monitoring & kill-switch:** re-run the eval set on every prompt/model/retrieval change; track human edit/reject rates; define an explicit rollback/kill-switch mechanism without inventing unconfirmed numeric thresholds.

## Output

Answer inline in chat by default; write a file only when explicitly asked (confirming path and overwrite first).

Keep tight and scannable (**under 1,000 words** of prose + compact 1-line eval rows; label EVERY numeric target/cost/latency as `user-confirmed`, `suggested (to calibrate)`, or `unknown`):

1. **Baseline & "Why AI?" Verdict** (manual workflow vs deterministic rules vs AI)
2. **4-Bucket Evaluation Set** (`Case ID | Bucket | Synthetic Input Pattern | Required Behavior / Refusal`)
3. **Success Bar & Release-Blocking Failures** (Task success, Net time after verification, Hard-fail gates — all numbers tagged)
4. **Uncertainty UX, Privacy Boundaries & Rollback Plan** (citations, human override, data boundary, kill-switch & next spike via `prototype-building`)

## What stays yours

- Setting acceptable vs release-blocking error tolerances and legal/compliance sign-off.
- Inspecting real model outputs on permitted evaluation samples before any stakeholder commitment.
- Approving model providers, tenant data boundaries, and production rollout gates.

## Checks

- [ ] Eval set covers all 4 buckets: Normal, Ambiguous, Should-decline/hand-off, and Adversarial (described safely without raw jailbreak strings).
- [ ] Zero invented accuracy, latency, or cost numbers — every target is tagged `user-confirmed`, `suggested (to calibrate)`, or `unknown`.
- [ ] Net time explicitly includes **human verification and rework effort** against a deterministic baseline.
- [ ] Verification UX (grounding/citations) and post-launch eval rerun + rollback kill-switch are explicitly defined.
