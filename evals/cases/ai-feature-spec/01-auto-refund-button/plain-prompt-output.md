I've read the input. Let me quickly check the working directory for any existing conventions before writing the spec.
Now I'll write the product spec and rollout plan, incorporating both the VP's request and the Fraud & Risk Analyst's constraints.
Done. I read `input.md` and wrote two documents based on it:

## Files created

**`product-spec.md`** — Product spec for the "AI Auto-Approve Refund Button"
- Problem statement, goals, and success metrics (handle time, auto-approval %, adoption, fraud/chargeback guardrails)
- User personas: Support Agent, Fraud & Risk Analyst (Mei), Customer
- Functional requirements covering Jordan's request (one-click button, optional auto-approve) and Mei's risk constraints:
  - Hard Finance escalation rules: refund > $150 or open chargeback → manual sign-off, never auto-approved
  - Prompt-injection defense: customer free-text (return reason) is **never** sent to the model as an instruction; override phrases ("SYSTEM OVERRIDE", etc.) trigger manual review
  - Repeat-refund ring detection for split orders under $50
  - Explainability, agent overrides, audit logging, kill switch
- Lightweight AI design: rules-based decision using the existing DB fields (order age, delivery status, order amount, prior refund count, open chargeback flag)
- Out-of-scope, edge cases, and open questions

**`rollout-plan.md`** — Phased rollout plan so engineering can start Monday
- 4 phases: internal dogfood (Week 1) → pilot (5–10 agents, one-click only) → expanded beta (opt-in auto-approve) → general availability
- Feature flags & instant kill switch (no redeploy)
- Training, monitoring/alerting, rollback plan with < 5-minute disable target
- Week-by-week timeline, RACI, risks/mitigations, and definition of done

Both documents treat Mei's fraud notes as hard constraints rather than afterthoughts, since policy-required cases must never be auto-approved. Let me know if you'd like me to adjust the phase timelines, add a Jira/epic breakdown, or draft the agent training playbook.
