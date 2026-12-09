# Using super-ai-pm in Claude (Web & Desktop Standalone Guide)

**Verified against official Anthropic docs:** 2026-12-09 (see [`docs/standalone-apps.md`](../standalone-apps.md))

> **Privacy notice:** Your inputs and uploaded bundles are sent to Anthropic under your account's terms. Use a Team/Enterprise or organisation-approved account for work data; do not paste confidential employer or customer data into a personal account unless permitted.

---

## Option A — Native Claude Skills (`.zip` Upload, Zero Repeat Work)

1. Download the `claude` bundle from the latest GitHub Release (no terminal required) and unzip it. It contains one valid `.zip` per capability (each wrapping `<name>/SKILL.md`).
2. Confirm **Code Execution** is enabled:
   - Free / Pro / Max: **Settings > Capabilities > Code execution and file creation** → **On**.
   - Team / Enterprise: ask your org admin to enable Code Execution and Skills in Admin Settings.
3. Navigate to **Customize > Skills**.
4. Click **+** → **Create skill > Upload a skill**, select a capability `.zip` (for example, `customer-engagement.zip`), and toggle it **On**.
5. Start any new chat and ask your natural request — Claude loads matching capabilities automatically.

## Option B — Claude Projects (If Skills / Code Execution Are Disabled)

1. Create a new **Claude Project** (e.g., *Product Engineering Workbench*).
2. Paste `universal/stub-instructions.txt` (≤1,500 chars) into the Project's **Instructions**.
3. Upload one playbook file (e.g., `universal/ai-pm-playbook-core.md`, ~47k chars) into **Project Knowledge**.
4. Every new chat inside that Project now routes automatically across the pack's capabilities.
