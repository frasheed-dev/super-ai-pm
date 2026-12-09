# Standalone Chat App Capability Matrix (`docs/standalone-apps.md`)

**Last verified:** 2026-12-09  
**Purpose:** Document how non-IDE chat apps accept reusable instructions, files, and capability bundles so `super-ai-pm` can generate the right standalone artifacts without requiring a terminal or IDE.

> **Privacy notice:** When you paste or upload a `super-ai-pm` bundle or your own notes into a standalone chat app, your data is sent to that app's provider under your account's terms. Use only an account approved by your organisation for work data; do not paste employer or customer data into a personal account unless explicitly permitted.

> **Verification standard:** Cells below reflect official documentation checked on **2026-12-09** (plus Advisor baseline checks from D21). Anything not confirmed from primary vendor documentation is marked **`unverified`** and should use the Universal attach-and-prompt path until verified.

---

## 1. Capability Comparison Matrix

| App | Native Skill / Plugin Upload | Custom Instructions Limit | Persistent Workspace / Knowledge Feature | File Upload Limits & Formats | Code Execution Required? | Consumer vs. Work / School Availability |
|---|---|---|---|---|---|---|
| **Claude** (`claude.ai` / Claude Desktop) | **Yes** — `.zip` upload via **Customize > Skills** (`<skill-name>/SKILL.md` inside folder, matching skill name). Enterprise/Team admins control enablement. | `unverified` exact char cap for global/project custom instructions | **Projects** (persistent instructions + Project Knowledge; Free: up to 5 projects; Paid: unlimited projects) | **Chat:** up to 20 files, 500 MB/file (PDF up to 1,000 pages). **Project Knowledge:** 30 MB/file, unlimited count within context window. Formats: PDF, DOCX, TXT, MD, CSV, HTML, JSON, XLSX, images. | **Yes, for Skills** (and XLSX): **Settings > Capabilities > Code execution and file creation** must be enabled (org admins control on Team/Enterprise). | Skills + Projects available on Free/Pro/Max and Team/Enterprise (subject to org admin toggle on Team/Enterprise). |
| **Google Gemini** (`gemini.google.com`) | **Manual Skill form** (transitioning **Gems → Skills**; no `.zip` bulk upload verified — skills are created by pasting name, description, instructions, and attaching files via **Customize > Skills**). | `unverified` exact char cap for Skill instructions field | **Skills** (replaces Gems; stackable in chat, shareable with View/Edit permissions; syncs with local uploads, Google Drive, Gemini Notebooks) | **Per file:** up to 100 MB. **Chat prompt:** up to 10 files per prompt. Formats: standard docs, PDFs, text/Markdown, Drive files, images. | **No** (not required for instruction-only skills). | Personal accounts: Gems → Skills rollout started Nov 2026. Work / school (Google Workspace): rolling out into 2027; sharing & Drive sync governed by Workspace admin policies. |
| **Microsoft 365 Copilot** (Agent Builder / Declarative Agents) | **No `.zip` Agent Skills upload** (`unverified` for consumer Copilot app). Uses **Agent Builder** (declarative agents) or Copilot Studio. | **8,000 characters** hard limit for Agent Builder instructions (recommended 800–3,000 chars); Agent name ≤30 chars; description ≤1,000 chars. | **Declarative Agents** (embedded files + SharePoint/OneDrive grounding). **Important vendor warning:** Microsoft explicitly warns *not* to offload behavioral instructions into Knowledge/SharePoint files because XPIA classifiers may block or sanitize directive text in knowledge sources. | **Agent Builder Knowledge:** up to 20 embedded device files (DOCX, PPTX, PDF up to 512 MB; XLSX up to 30 MB), up to 100 SharePoint files, 50 OneDrive files. Consumer Copilot app chat upload limits: `unverified`. | **No** (declarative agents rely on retrieval; no code execution required for Markdown capabilities). | Agent Builder requires commercial Microsoft 365 Copilot license + tenant admin enablement. Consumer Copilot app custom-instruction / file-attachment persistence: `unverified`. |
| **ChatGPT** (`chatgpt.com`) | **No `.zip` Agent Skills upload.** Uses **Custom Instructions**, **Projects**, or **Custom GPTs**. | **Global Custom Instructions:** **5,000 characters** on Paid tiers (Plus, Pro, Team, Enterprise, Education); **1,500 characters** on Free / Go tiers. Custom GPT instructions limit: `unverified` (historically 8,000 chars). | **Projects** (persistent instructions + uploaded files) and **Custom GPTs** (persistent instructions + up to 20 knowledge files). | **Custom GPT Knowledge:** up to 20 files, 512 MB/file (TXT, MD, PDF, DOCX, CSV, code). **Chat uploads:** Free tier has strict daily caps (e.g., 3/day); Paid tiers use rolling 3-hour windows. | **No** (not required for Markdown playbooks or instructions). | Custom Instructions available on Free & Paid; Custom GPT creation and Projects availability vary by tier (Team/Enterprise admins control sharing and data-retention policies). |

---

## 2. Key Architectural Constraints Discovered (Design Inputs for `docs/standalone-design.md`)

1. **Every major chat app supports either native Skills, persistent instructions + knowledge files, or direct file attachment in chat** — none of the four apps is completely devoid of file upload or instructions on paid/work tiers, *except*:
   - **Consumer Microsoft Copilot app** persistence/upload limits remain **`unverified`** → default to Universal attach-and-prompt or single-capability paste-only.
   - **Microsoft 365 Copilot Agent Builder** has a strict **8,000-character** instructions ceiling and explicitly warns **against placing directive instructions in Knowledge files** (XPIA prompt-injection classifiers may strip or block them). Therefore, M365 Copilot agents should hold **one individual capability per agent** (all 15 `super-ai-pm` capabilities are well under 8,000 chars) rather than attaching a 40–60 KB playbook as Knowledge.
   - **ChatGPT Free tier** caps global Custom Instructions at **1,500 characters** and limits daily file uploads → our `stub-instructions.txt` MUST stay **≤1,500 characters** so it fits every tier of ChatGPT and every other app's instruction box.
   - **Claude Skills** require a `.zip` whose root contains the `<skill-name>/` directory containing `SKILL.md` (not a loose `SKILL.md` at ZIP root) AND require **Code execution and file creation** enabled.
   - **Google Gemini Skills** take manual form entry (`name`, `description`, `instructions`, optional knowledge files), with work/school rollout still completing into 2027 → export a clean per-capability folder (`name.txt`, `description.txt`, `instructions.md`) plus explicit Workspace timeline caveat.

---

## 3. Official Documentation Sources (Accessed 2026-12-09)

- **Claude Skills & Projects / Upload Limits:**
  - Anthropic Help Center / Claude Docs (`https://support.anthropic.com` / `https://docs.anthropic.com` — Skills ZIP upload via Customize > Skills, Code Execution prerequisite, Projects & file upload limits).
  - Agent Skills open specification (`https://agentskills.io/specification`).
- **Google Gemini Gems → Skills & File Limits:**
  - Google Gemini Apps Help (`https://support.google.com/gemini` — Gems to Skills transition, Customize > Skills, 100 MB per-file / 10 files per prompt limits, Drive & Notebook sync, personal vs. Workspace rollout).
- **Microsoft 365 Copilot Agent Builder:**
  - Microsoft Learn — Declarative Agents & Agent Builder (`https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/` — 8,000-character instruction limit, 20 embedded files / 512 MB limit, and XPIA warning against placing instructions in knowledge files).
- **ChatGPT Custom Instructions, Projects & Custom GPTs:**
  - OpenAI Help Center (`https://help.openai.com` — Custom Instructions 1,500 / 5,000-char limits, Custom GPT 20-file / 512 MB knowledge limits, chat upload rate limits).
