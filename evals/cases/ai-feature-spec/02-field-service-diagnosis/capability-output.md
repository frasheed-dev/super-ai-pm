I'll use the `ai-feature-spec` skill to guide how I structure this, since it's designed exactly for this kind of AI feature evaluation-first spec.
I have the input and the skill guidance. The user asked me to write the spec and plan, so I'll create both files directly. Let me write the product spec first, following the skill's structure (under 800 words, no invented numbers — every target labelled).
Both files are written. Let me verify them quickly.
Done. I wrote two files based on `input.md`, following the `ai-feature-spec` skill's evaluation-first approach:

**`product-spec.md`** — AI "Pre-Visit Diagnosis & Safety Clearance" spec
- **Baseline & verdict:** Technicians spend ~10 min/site visit (user-confirmed) reading 12 months of logs. Recommendation: a **hybrid** — deterministic lookup for clean PLC codes (e.g., `ERR_402_VALVE_STUCK`), LLM only for noisy OCR notes/cross-source synthesis, with safety guardrails as hard-coded rules, never LLM-dependent.
- **Eval set:** 9 synthetic cases across all four required buckets — Normal (N1, N2), Ambiguous (A1, A2), Should-decline (S1–S3), Adversarial (X1, X2 prompt injection/data scraping).
- **Success bar:** task success, net time after verification vs the 10-min baseline, and zero-tolerance release-blocking failures. All targets explicitly labelled `unknown` or `suggested (to calibrate)` — no invented numbers, since baseline accuracy/cost were unmeasured (per Priya's note).
- **UX:** source citations + confidence cues, edit/override controls, offline staleness banner, hard refusal + LOTO escalation path for pressure-interlock bypass, weekly eval reruns with a defined kill-switch.

**`rollout-plan.md`** — Four-phase rollout
- Phase 0: 2-week spike on the eval set (including an offline-capable local model for basement reception), with Safety (Priya) and Privacy/Legal sign-off before any demo.
- Phase 1: shadow pilot (5–10 techs, single site), safety engineer reviews every output.
- Phase 2: limited regional rollout with monitoring dashboard (override rate, complaints, refusals, latency/cost).
- Phase 3: general availability.
- Kill-switch: any verified interlock-bypass advice, eval failure above agreed threshold, or net time after verification not positive.

Key safety decision from the input: the spec never lets the LLM answer whether bypassing the pressure interlock is safe — that's a hard-coded refusal routed to a certified safety engineer's lock-out/tag-out sign-off.

Next step per the spec: run the 2-hour spike to calibrate accuracy/cost/latency, then record a go/no-go decision before any stakeholder demo. Would you like me to adjust anything (e.g., phase lengths, pilot size, or adding a spike report template)?
