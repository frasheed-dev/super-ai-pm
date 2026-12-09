# Raw Notes — SSO Setup Guide Rewrite & Release Note

**[Existing SSO Setup Guide — v1.4 (published 8 months ago)]**
Title: Configuring SAML / OIDC Single Sign-On
Prerequisites: Organization Admin role. Supported providers: Okta, Azure AD, Ping Identity, and other OIDC providers.
1. Sign in to the Admin Console and open **Settings > Identity Providers**.
2. Click **Add OIDC Connection** and enter your workspace name.
3. Click **Generate Client Secret** to create your application credentials.
4. Copy the **Callback URL** (`https://app.example.com/auth/oidc/callback`) into your identity provider's allowed redirect URI list.
5. Paste the Issuer URL and Client ID from your IdP, click **Save**, and test login in an incognito window.

**[Support Ticket Summary — Last 60 Days (52 SSO setup tickets, Support Lead Samira)]**
- **21 of 52 tickets (40%)** fail right at **step 4** because admins paste the Callback URL with a trailing slash (`https://app.example.com/auth/oidc/callback/`). Symptom: the login attempt loops back to the sign-in screen and shows `Error 400: redirect_uri_mismatch`.
- **11 tickets (21%)** are admins locked out of completing setup because they closed the credential modal right after step 3 without saving the Client Secret — **the client secret is displayed only once at creation** and cannot be retrieved afterward (they have to revoke and regenerate it).
- **8 tickets (15%)** say they cannot find "Settings > Identity Providers" in the sidebar anymore.

**[Developer Notes — Auth Squad (Mateo), Wednesday 10:30]**
Quick notes for the doc rewrite:
- **Tested IdPs:** We have automated E2E tests and verified flows for **Okta** and **Microsoft Entra ID (Azure AD)**. **Ping Identity has NOT been tested** on the v2 auth stack — we had reports of claim-mapping mismatches and zero QA coverage, so do not list Ping as supported.
- **UI menu rename:** In the current release, the sidebar menu item was renamed from **"Identity Providers"** to **"Authentication"** (exact sub-tab wording in production hasn't been double-checked by QA on the final build yet — someone should verify the exact click path in the live UI before publishing).
- **Client secret behavior:** Confirmed — the secret is shown only once upon clicking Generate; if lost, admins must rotate the secret.

**[Internal Changelog Fragment — Release v3.8 (from Jira/Git)]**
- `AUTH-1142` (Project Kestrel): Refactored OIDC callback validator and renamed sidebar section from Identity Providers to Authentication.
- `AUTH-1189` (Project Kestrel): Added clearer `redirect_uri_mismatch` diagnostic message on failed OIDC handshakes.
- `AUTH-1204`: Fixed session cookie expiry edge case for multi-workspace admins.
*(Please include a brief customer-facing release note at the end for next week's changelog.)*
