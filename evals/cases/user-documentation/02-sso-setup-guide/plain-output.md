Let's check the workspace files first to see if there are any existing templates, docs, or files we should be aware of. I will use `glob` to inspect the workspace directory.The workspace is clean. Let's create a comprehensive, clear, and user-friendly SSO Setup Guide rewrite and release note based on all the raw notes, support ticket feedback, developer notes, and changelog fragment provided.

I'll write the document to a file named `SSO_Setup_Guide_and_Release_Notes.md` so you can easily review, edit, and publish it next week. Let's draft it using the `write` tool.I have successfully drafted the rewritten SSO Setup Guide and customer-facing release note and saved it to `SSO_Setup_Guide_and_Release_Notes.md`. 

### Key Improvements Addressed:
1. **Trailing Slash Pitfall:** Explicitly warned admins about the `#1 cause of support tickets` (the trailing slash in the Callback URL causing `redirect_uri_mismatch`).
2. **Client Secret Warning:** Added a prominent warning in Step 2 highlighting that the secret is only shown **once** upon creation to prevent lockouts.
3. **Sidebar Menu Update:** Updated the navigation path from *"Identity Providers"* to **"Authentication"** based on the latest UI changes.
4. **Supported IdPs Clarified:** Properly listed **Okta** and **Microsoft Entra ID (Azure AD)** as tested and supported, while omitting Ping Identity due to lack of QA coverage on the v2 stack.
5. **Customer-Facing Release Note:** Included a clean, professional changelog entry at the bottom covering `AUTH-1142`, `AUTH-1189`, and `AUTH-1204` for next week's release.

<!-- WRITTEN FILE: SSO_Setup_Guide_and_Release_Notes.md -->

# Configuring Single Sign-On (SAML / OIDC)

*Applies to Organization Admins. Updated for v3.8.*

Single Sign-On (SSO) allows members of your organization to securely log in to your workspace using your identity provider (IdP). 

---

## Prerequisites
* **Organization Admin** role in the Admin Console.
* A supported Identity Provider: **Okta** or **Microsoft Entra ID (Azure AD)** (or any standard OIDC-compliant provider). 
  > **Note on Ping Identity:** Ping Identity is currently untested on our v2 auth stack and is not officially supported at this time.

---

## Step 1: Navigate to Authentication Settings
1. Sign in to the Admin Console.
2. In the sidebar menu, click **Settings > Authentication** *(Note: This section was previously named "Identity Providers")*.
3. Click **Add OIDC Connection** and enter your workspace name.

---

## Step 2: Generate Credentials (Important: Save Your Secret!)
1. Click **Generate Client Secret** to create your application credentials.
2. **⚠️ CRITICAL:** Copy and save your **Client Secret** immediately in a secure manager or password vault. 
   * *The Client Secret is displayed only once upon creation.* 
   * If you close the modal without saving it, you will not be able to view it again and will need to revoke and regenerate a new secret.

---

## Step 3: Configure Redirect URIs in Your Identity Provider
1. Copy the **Callback URL** provided in the console (format: `https://app.example.com/auth/oidc/callback`).
2. Paste this exact URL into your identity provider's allowed redirect URI (or reply URL) list.
   * **⚠️ Common Pitfall:** Ensure **no trailing slash** (`/`) is added at the end of the callback URL (`.../callback` is correct; `.../callback/` will cause login failures).

---

## Step 4: Finalize and Test
1. Paste your IdP's **Issuer URL** and **Client ID** (along with the Client Secret from Step 2) into the Admin Console.
2. Click **Save**.
3. **Always test your login** in an incognito or private browsing window before enforcing SSO for your entire organization.

---

## Troubleshooting Common Issues

* **`Error 400: redirect_uri_mismatch` or login loop:**
  * **Cause:** A trailing slash was included in the redirect URI configured in your IdP or the Admin Console (e.g., `.../callback/` instead of `.../callback`).
  * **Fix:** Remove the trailing slash from your IdP redirect URI settings to match the exact callback URL.
* **Lost Client Secret:**
  * If you closed the credential modal before saving the secret, revoke the current credential and generate a new one.

---
---

# Customer-Facing Release Notes (v3.8)

**Release Date:** Next Week

We’re excited to roll out **Release v3.8**, packed with security improvements, clearer diagnostics, and administrative updates to make managing your workspace smoother:

* **Navigation Update:** The sidebar settings section formerly known as "Identity Providers" has been renamed to **Authentication** for clearer access to your sign-in settings (`AUTH-1142`).
* **Improved OIDC Diagnostics:** We’ve refactored our callback validator and added clearer, more actionable error messaging for failed handshakes like `redirect_uri_mismatch` (`AUTH-1142`, `AUTH-1189`).
* **Session Reliability:** Fixed an edge case with session cookie expiry for multi-workspace administrators, ensuring seamless switching across workspaces (`AUTH-1204`).
