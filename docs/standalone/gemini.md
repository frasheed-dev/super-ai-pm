# Using super-ai-pm in Google Gemini App (Standalone Guide)

**Verified against official Google Support docs:** 2026-12-09 (see [`docs/standalone-apps.md`](../standalone-apps.md))

> **Privacy notice:** Your inputs and uploaded bundles are processed by Google under your account's terms. Use an organisation-approved Google Workspace account for work data; do not paste employer or customer data into a personal account unless permitted.

> **Workspace rollout caveat:** Google's Gems → Skills transition rolled out to personal accounts starting November 2026, with Google Workspace / school accounts rolling out into 2027. If **Customize > Skills** is not yet visible in your Workspace account, use Option B below.

---

## Option A — Gemini Skills (Persistent, Zero Repeat Work)

1. Download the `gemini` bundle from the latest GitHub Release (no terminal required) and unzip it.
2. Open **Customize > Skills** in the Gemini web app and click **Create skill**.
3. Open a capability folder (for example, `gemini/customer-engagement/`):
   - Copy **`name.txt`** into the Skill name field.
   - Copy **`description.txt`** into the Description field.
   - Copy **`instructions.md`** into the Instructions field.
4. Save the skill. You can now invoke or stack it in any new Gemini chat (and share View/Edit access with teammates if permitted by your Workspace policy).

## Option B — Attach & Prompt (Works Today in Any Gemini Account)

1. Start a new Gemini chat.
2. Attach `universal/ai-pm-playbook-core.md` (or a smaller pack like `ai-pm-playbook-customer.md`).
3. Paste `universal/bootstrap-prompt.txt` followed by your messy notes and request.
