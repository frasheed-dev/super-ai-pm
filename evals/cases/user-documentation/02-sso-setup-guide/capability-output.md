Here is the rewritten, publish-ready SSO Setup Guide (formatted as a How-To Guide), along with the customer-facing release note for next week's v3.8 changelog. 

Every point from support, the auth squad's QA notes, and the changelog fragment has been addressed (including explicit warnings about trailing slashes, one-time secret visibility, the sidebar rename, and removing unsupported Ping Identity claims).

---

# Configuring SAML / OIDC Single Sign-On

This how-to guide explains how organization administrators can set up and test OpenID Connect (OIDC) Single Sign-On (SSO) for your workspace.

## Prerequisites
* **Role:** Organization Admin role.
* **Supported Identity Providers:** Okta, Microsoft Entra ID (Azure AD), and other standard OIDC identity providers. *(Note: Ping Identity is not supported on the v2 auth stack due to unverified claim-mapping coverage.)*
* **IdP Configuration Info:** Access to your identity provider's dashboard to create a web application/OIDC integration.

---

## Step-by-Step Setup Guide

### Step 1: Open Authentication Settings
1. Sign in to the Admin Console.
2. In the sidebar menu, click **Authentication** *(formerly Identity Providers)* `[VERIFY BEFORE PUBLISH: confirm exact sub-tab wording in live production build]`.

### Step 2: Create an OIDC Connection
1. Click **Add OIDC Connection**.
2. Enter your workspace name and click **Create**.

### Step 3: Copy Your Callback URL
1. Locate the **Callback URL** in the connection details (formatted as `https://app.example.com/auth/oidc/callback`).
2. Copy and paste this URL into your identity provider's allowed redirect URI / callback list.
   > ⚠️ **Critical Formatting Warning:** Do **not** add a trailing slash (`/`) to the end of the Callback URL when pasting it into your IdP (e.g., use `.../callback`, not `.../callback/`). Adding a trailing slash will cause login loops and `Error 400: redirect_uri_mismatch`.

### Step 4: Generate and Save Your Client Secret
1. Click **Generate Client Secret** in the setup modal to create your application credentials.
2. **Important:** The Client Secret is displayed **only once** upon generation. Copy it immediately and store it securely in your password manager. 
   > 🔒 **Lost Secrets:** If you close the modal without saving the secret, it cannot be retrieved. You will need to revoke the secret and generate a new one.
3. Copy your **Client ID** and **Issuer URL** from your identity provider and paste them into the corresponding fields in the Admin Console.

### Step 5: Save and Test
1. Click **Save** to complete the configuration.
2. Open a new **incognito window**, navigate to your workspace login page, and verify that you can successfully sign in using your identity provider.

---

## Troubleshooting Common Issues

| Issue / Error | Cause | Solution |
| :--- | :--- | :--- |
| **`Error 400: redirect_uri_mismatch`** or infinite login loop | A trailing slash was included in the redirect URI configured in your IdP. | Remove the trailing slash from the redirect URI in your identity provider settings so it matches the exact Callback URL format (`.../callback`). |
| **Lost Client Secret** | The modal was closed before saving the credential displayed at generation. | Revoke the current credential in the Authentication dashboard and click **Generate Client Secret** again, saving it immediately. |
| **Cannot find menu option** | Sidebar navigation item was recently renamed. | Look for **Authentication** in the sidebar menu instead of the legacy *Identity Providers* label. |

---
---

# Release Notes (v3.8)

### 🚀 What's New & Improved
* **Streamlined Authentication Settings:** The **Identity Providers** sidebar section has been renamed to **Authentication** to better align with security and login controls (`AUTH-1142`).
* **Clearer OIDC Diagnostics:** Improved error messaging during failed OIDC handshakes (`redirect_uri_mismatch`) to help admins instantly spot formatting issues like trailing slashes (`AUTH-1189`).
* **Session Cookie Reliability:** Fixed a session cookie expiry edge case for multi-workspace administrators (`AUTH-1204`).
