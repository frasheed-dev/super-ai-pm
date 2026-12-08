I've read `input.md`. It contains two stakeholder inputs: a VP of Support requesting an "AI Auto-Approve Refund" button, and a Fraud & Risk Analyst flagging prompt-injection attempts, repeat-refund rings, and hard policy gates ($150 refunds / open chargebacks require Finance sign-off) with existing DB fields.

Per the `ai-feature-spec` skill, I'll spec this evaluation-first — comparing AI against today's manual workflow and a deterministic rules baseline, defining an eval set with all four case buckets, labelling every metric claim (never inventing numbers), and adding a phased rollout plan.
Done. I read `input.md` and wrote **`product-spec-ai-auto-approve-refund.md`** in the current directory.

The spec follows the `ai-feature-spec` skill procedure (evaluation-first, de-risk before build):

**Key verdicts**
- **AI is not the decision-maker.** The hard compliance gates ($150 cap, open chargeback → Finance sign-off, delivery status, refund window, prior-refund velocity) are encoded as deterministic rules since the DB fields already exist (user-confirmed). AI is used only for narrative legitimacy assessment: reason coherence, anomaly detection, and prompt-injection screening. AI proposes; a human confirms.
- **No invented numbers.** Every accuracy, latency, cost, or threshold claim is labelled `user-confirmed` / `suggested (to calibrate)` / `unknown`, per the skill's rule.

**Document contents**
1. **Baseline & "Why AI?" Verdict** — 4-minute manual baseline vs deterministic rules vs hybrid AI proposal
2. **Initial Evaluation Set** — 9 cases across all four required buckets: Normal (N1–N2), Ambiguous (A1–A2), Should-decline (D1–D3 incl. Finance sign-off rules), Adversarial (Adv1 prompt injection, Adv2 refund-splitting ring)
3. **Success Bar & Release-Blocking Failures** — task success, net time after verification (vs 4-minute baseline), zero-tolerance hard fails
4. **UX for Uncertainty, Refusal Boundaries & Rollback** — evidence citations, one-click confirm/override, hard refusals routed to Finance, kill-switch conditions
5. **Data, Privacy, Cost & Next Step** — data-flow boundaries flagged as unknown pending security review; 2-hour spike as next step
6. **Rollout Plan** — 5 phases: spike → shadow mode → agent-initiated pilot → opt-in auto-approve → full rollout, with explicit kill-switch

The file is at `C:\Users\frasheed\.gemini\antigravity\brain\33ec34b7-d54b-4669-a1f4-195ffe2ee9d5\scratch\eval_run_fast\cap_ai-feature-spec_01-auto-refund-button\product-spec-ai-auto-approve-refund.md`. No build was started — the spec recommends a 2-hour evaluation spike before engineering commits to Monday's sprint.
