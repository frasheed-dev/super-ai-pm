I've read `input.md`. This is a classic customer-engagement situation: Sales wants to promise end-of-month SAML + SCIM to a $120k account, but R&D says OIDC already exists behind a feature flag and full SCIM would jeopardize a SOC2 audit deadline.

Let me load the `customer-engagement` skill to structure this properly.
I've read `input.md` and applied the customer-engagement procedure. Here is the aligned position and a draft customer update.

---

## Evidence Record — Helios Logistics SSO Escalation

| Bucket | Evidence (source) |
|---|---|
| **Customer observed** | Helios is "completely blocked" unless full SAML 2.0 SSO + SCIM automated provisioning ships by end of month (Sam, Slack). Renewal/upsell closes in 4 weeks; $120k annual expansion (Sam). CTO David joins the call tomorrow morning (Sam). Ops staff manage separate passwords; all on Google Workspace; want "Sign in with Google" (OIDC) (Nina, SUP-904). When a warehouse contractor leaves and HR deactivates in Google Workspace, will app access auto-revoke? (Nina, SUP-918). Competitor Y includes SAML + SCIM out of the box (Sam). SUP-904 escalated to eng 14 days ago; no reply sent yet (Support note). |
| **Sales / CS inferred** | Sam wants to email David today confirming end-of-month delivery to save the expansion. Assumed solution: SAML + SCIM by end of month. Implied risk: lose $120k to Competitor Y. |
| **R&D verified** | Google Workspace OIDC login already built behind `auth_oidc_v2` feature flag; not enabled on legacy-schema tenants; Helios schema unknown (Lina). OIDC: Google account revocation stops new logins immediately; existing sessions valid up to 8 hours unless tokens force-revoked (Lina). Full SCIM 2.0 (groups sync, deprovisioning webhooks, admin UI): ~5 engineering weeks (Lina). SCIM work would push mandatory SOC2 Type II access-control remediation past the external auditor's fixed deadline (Lina). |
| **Unknowns** | Is Helios on legacy or v2 schema? (decides if OIDC can be enabled quickly) Does David require SAML specifically, or is Google OIDC acceptable? Effort to flip `auth_oidc_v2` for Helios if v2. Can the SOC2 auditor deadline slip, or is it fixed? Exact contractual requirements in the $120k expansion. |

---

## Decision Brief

**Decision requested:** VP Engineering + Head of Sales jointly decide by end of today what Helios can be offered on tomorrow's call with David. Owner: VP Eng & Head of Sales. Deadline: before the call.

**Options:**

1. **Fast / low-regret (Recommended):** Verify Helios' schema today. If v2, enable `auth_oidc_v2` (Google sign-in). Solves the observed problem — password fatigue and contractor deprovisioning — without new build. Revoking a Google account blocks new logins immediately (sessions last up to 8h unless force-revoked). Do **not** promise SAML or SCIM by end of month. Open a discovery track on SAML/SCIM roadmap.
2. **Requested build:** Full SAML 2.0 + SCIM by end of month. ~5 engineering weeks — cannot realistically meet end of month, and displaces mandatory SOC2 Type II remediation with a fixed auditor deadline. High compliance and delivery risk.

**Trade-offs & displaced work:** Taking on SCIM pushes SOC2 Type II access-control remediation past the auditor's fixed deadline — a compliance failure. Option 1 may not satisfy David if SAML is a hard requirement, but it addresses the underlying observed problem without unapproved commitments.

**Open risk:** SUP-904 has had no reply for 14 days — customer trust is already at risk independent of the feature ask.

**Concrete question to resolve the highest-impact unknown on tomorrow's call:** "Is SAML a hard requirement, or would Google Workspace OIDC meet your security team's needs?" (Resolved partly by today's schema check.)

---

## Audience Actions

**R&D action:** Confirm Helios' schema (legacy vs v2) today; scope the effort to enable `auth_oidc_v2` for Helios; test force-revoke token behavior to close the 8-hour session window. Report back before tomorrow's call.

**Sales / CS guidance:**
- Can say: We hear the password-fatigue and contractor deprovisioning needs; Google Workspace sign-in is an option we're validating for Helios; we'll confirm quickly.
- Must **not** say: end-of-month SAML + SCIM delivery; any specific date; that SCIM is on the near-term roadmap.
- Discovery questions for David: Is SAML a hard requirement, or would Google Workspace OIDC work? What deprovisioning SLA do you need when contractors leave?

**Customer-safe update / call agenda:** Acknowledges observed problem, states next steps only for approved actions, no unapproved delivery dates. All customer-facing dates require approval before sending.

---

## Draft Customer Update

Subject: Re: SSO and user provisioning — Helios Logistics

Hi David and Nina,

Thank you for flagging this, and I apologize we haven't replied to your support ticket sooner — that's on us.

I understand the urgency with your renewal coming up. Here's where things stand:

- **Google Workspace sign-in:** You already run on Google Workspace, and we have single sign-on via Google (OIDC) built into our platform. We're checking right now whether we can switch it on for your Helios tenant. With Google sign-in, when a contractor's Google account is deactivated, they can't log in anymore — active sessions expire within 8 hours unless we force-revoke them.
- **SAML + automated provisioning (SCIM):** Full SCIM-based provisioning is a larger build, and I can't confirm end-of-month delivery. I'd rather not give you a date we can't keep.

Next steps:
1. Today we confirm whether Google sign-in can be enabled for your tenant, and we'll get back to you before your call tomorrow.
2. We'll scope what's needed for SAML and SCIM and share a realistic timeline — not a promise.

We value the expansion and want to get this right rather than rush a commitment. Happy to walk through the options on tomorrow's call.

Best,
[Sam / AE]

---

**Recommended sequence:** R&D runs the schema check today → Sales and Eng align on Option 1 → send the customer update (after approving any dates) → use tomorrow's call to ask David whether OIDC suffices or SAML is mandatory.
