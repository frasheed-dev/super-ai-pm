# Raw Input — Helios Logistics SSO Escalation

**[Slack — Sam (AE), Monday 08:42]**
Helios Logistics ($120k annual expansion, renewal/upsell closing in 4 weeks) just told me they are completely blocked unless we ship **full SAML 2.0 SSO + SCIM automated user provisioning** by the end of this month. Their CTO (David) is joining our call tomorrow morning. Competitor Y already includes SAML + SCIM out of the box. Can I send David an email today confirming end-of-month delivery so we don't lose the expansion?

**[Support Ticket SUP-904 — 14 days ago]**
From: Nina (Helios IT Admin)
"Our operations staff are complaining about managing separate passwords for another web portal. We use Google Workspace across the whole company — do you already support Sign in with Google (OIDC)? We just need people to log in with their company Google accounts."
Support note: "Escalated to eng to check OIDC status. No reply sent yet."

**[Support Ticket SUP-918 — 5 days ago]**
From: Nina (Helios IT Admin)
"Following up on SUP-904. Also, when a warehouse contractor leaves, our HR team deactivates them in Google Workspace — if we use Google sign-in, will they automatically lose access to your app?"

**[Slack — Lina (Backend Lead), Monday 09:10]**
Hold on — Google Workspace OIDC login is literally already built behind the `auth_oidc_v2` feature flag! We just haven't enabled it on legacy-schema tenants yet, and I haven't checked whether Helios is on the legacy schema or v2 schema. Also, if they use OIDC, revoking a Google account stops new logins immediately, though existing sessions stay valid up to 8 hours unless we force-revoke tokens. Full SCIM 2.0 provisioning (syncing groups, deprovisioning webhooks, admin UI) is roughly **5 engineering weeks** and would push our mandatory **SOC2 Type II access-control audit remediation** past the external auditor's fixed deadline.
