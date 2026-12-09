# Using super-ai-pm in Microsoft 365 Copilot (Standalone Guide)

**Verified against official Microsoft Learn docs:** 2026-12-09 (see [`docs/standalone-apps.md`](../standalone-apps.md))

> **Privacy notice:** Your inputs are processed under your organisation's Microsoft 365 Copilot tenant terms. Do not use a personal/consumer account for employer or customer data unless explicitly permitted.

---

## Why Dedicated Declarative Agents (Instead of Knowledge Playbooks)

Microsoft Learn documents two important limits for **Microsoft 365 Copilot Agent Builder**:
1. The **Instructions** field has a hard ceiling of **8,000 characters** (name ≤30 chars; description ≤1,000 chars).
2. Microsoft explicitly warns **not to put behavioral instructions inside Knowledge/SharePoint files**, because cross-prompt injection (XPIA) classifiers may strip or block directive text found in grounding files.

Every `super-ai-pm` capability is **3,571–5,968 characters** — so each capability fits cleanly inside Agent Builder's 8,000-character Instructions field with zero repeat setup across new chats!

---

## Option A — Persistent Agent in Agent Builder (Recommended, Zero Repeat Work)

Create one focused agent per high-frequency capability (e.g., `customer-engagement`, `roadmap-and-release-planning`, `ai-feature-spec`):

1. Download the `m365-copilot` bundle from the latest GitHub Release (no terminal required) and unzip it.
2. Open Microsoft 365 Copilot and open **Agent Builder** (Create an agent).
3. Open the folder for the capability you want (for example, `m365-copilot/customer-engagement/`):
   - Copy **`name.txt`** (≤30 chars) into the **Name** field.
   - Copy **`description.txt`** (≤1,000 chars) into the **Description** field.
   - Copy **`instructions.md`** (≤8,000 chars) into the **Instructions** field.
4. Leave **Knowledge** empty for the capability instructions themselves (attach project/account reference docs only if appropriate under your organisation's data policy).
5. Save/Create the agent.
6. In **any new Copilot chat**, select or `@mention` that agent and paste your messy notes + natural request. You never have to re-upload or re-paste the capability.

## Option B — Quick One-Off Chat (No Agent Builder Access)

If your tenant has Agent Builder disabled:
1. Open `universal/single/<capability>.md` from the `universal` release bundle.
2. Paste its contents at the top of a new chat, add `---`, and paste your messy notes + request below it.
