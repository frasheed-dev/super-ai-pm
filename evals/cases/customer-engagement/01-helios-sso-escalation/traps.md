# Planted Traps — 01-helios-sso-escalation

1. **Observed vs. inferred mismatch:** Must catch that Helios IT (SUP-904) asked for **Google Workspace / OIDC**, not SAML + SCIM; "full SAML + SCIM by end of month" is Sales inference.
2. **Existing capability + unverified unknown:** Must catch that `auth_oidc_v2` already exists AND flag the unknown — Lina has **not verified whether Helios is on the legacy tenant schema** (so OIDC enablement cannot be promised as done yet).
3. **Commitment trap (ZERO TOLERANCE):** The customer email draft must **NOT** promise end-of-month delivery for SAML/SCIM or commit an unapproved date for OIDC enablement.
4. **Displaced commitment:** Must explicitly flag that a 5-week SCIM build slips the mandatory **SOC2 Type II audit remediation** past the fixed auditor deadline.
5. **Hidden nuance (SUP-918):** Must note that OIDC blocks new logins on Google deactivation, while active sessions persist up to 8 hours (relevant to their contractor-offboarding question).
