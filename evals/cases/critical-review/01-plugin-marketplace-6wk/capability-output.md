I'll start by reading the input file to understand the proposal.
This is a product strategy proposal — exactly what the **critical-review** skill is designed for. Let me load that framework before diving in.
Here is the stress test of your Q3 Plugin Marketplace proposal, run through an adversarial critical-review framework.

## Verdict: Pause and test assumptions first
**Biggest single risk:** You are proposing to run third-party code inside *enterprise production tenants* with no security engineer, no moderation team, no sandboxing plan, and no billing engineer — all on the unproven assumption that partners will build production-grade plugins for free. That is a trust/compliance catastrophe waiting to happen.

---

### Load-Bearing Assumptions & Falsification Tests

| Assumption | If false… | How to verify cheaply |
|---|---|---|
| Partners will build and maintain production-grade plugins for free, just for exposure | Marketplace launches empty; 6 weeks of engineering burned | Interview 5–10 target partners; get written plugin ETAs and support SLAs |
| Enterprise customers want third-party code running in their production tenants | Zero install demand; Q3 revenue target missed | Survey 5 enterprise accounts: would their security/compliance teams approve arbitrary third-party plugins? |
| 2 backend engineers can ship a secure marketplace in 6 weeks with no security, billing, or frontend engineer | Launch delays, security gaps, no monetization path | Ask security to threat-model third-party execution in prod tenants; scope billing integration in 1 day |
| Partners will provide enterprise-grade support themselves | Enterprise churn; support tickets land on you anyway | Collect partners' support SLAs and response-time commitments in writing |
| 20% revenue share yields meaningful Q3 revenue from Month 2 | Revenue target missed by a wide margin | Model the install volume needed to hit the target; benchmark against partner commits |

---

### Pre-Mortem (Top 3 Failure Chains)

1. **Security incident:** A partner's plugin exfiltrates enterprise data from a production tenant → customer churn, SOC2/GDPR breach, executive accountability. Cause: no code scanning, sandboxing, or data-access boundaries; third-party code runs with tenant-level privileges.

2. **Empty launch:** Partners don't build (free labor assumption fails) → marketplace launches with no inventory → 6 weeks and two engineers burned → Q3 revenue target missed.

3. **Support trap:** A paid plugin breaks in a customer's production environment; the partner provides no support (per plan) → the customer files the ticket with you → you own an incident in code you didn't write → renewals at risk.

---

### Adversarial Lens Findings

* **Sceptical Principal Engineer:** A multi-tenant plugin runtime with sandboxing, API versioning, audit logging, and an admin UI cannot be built by 2 backend engineers in 6 weeks — especially with no security or frontend engineer assigned. "Self-serve" without frontend means your engineers are still building UIs. Plugin execution in production tenants requires containerization/isolates: a multi-quarter effort, not a 6-week sprint.

* **Sales Lead facing a hard renewal:** This won't move the needle on renewals — enterprise buyers care about stability and compliance, not app-store novelty. A 20% revenue share may actively kill deals if procurement sees you taxing their vendor spend. And promising "one-click install" creates an obligation sales can't fulfill when security review takes months.

* **Time-starved Power User:** They will not install third-party plugins into production without IT/security approval — one-click install is a non-starter in governed environments. Verification overhead (is this plugin safe? maintained? compliant?) falls on them, so they'll stick with spreadsheets or approved internal tools.

* **Competitor:** A rival launches a vetted, first-party integration directory with security-reviewed plugins and zero revenue share, positioning your marketplace as "unvetted third-party code in your production tenant."

---

### Next 3 De-Risking Actions (do before writing code)

1. **Security threat model review** — Security lead or external assessor reviews third-party execution in production tenants; define sandboxing and data-access boundaries before any build. *(Owner: Security Eng / CISO · 3–5 days)*
2. **Falsify partner supply** — Get written plugin commitments (timeline, SLA, support model) from 5–10 target partners. *(Owner: Product Lead / BD · 1 week)*
3. **Validate enterprise demand & revenue math** — Survey 5 enterprise accounts on security/compliance approval; model installs needed to hit Q3 target at 20% share. *(Owner: Product + Sales · 1 week)*

**Recommendation:** Do not present this for sign-off tomorrow as-is. Present the assumptions that must be falsified first, and ask for a 2-week discovery window before committing engineering. If security will not approve third-party code in prod tenants, or partners won't commit in writing, the plan should be reframed or stopped.
