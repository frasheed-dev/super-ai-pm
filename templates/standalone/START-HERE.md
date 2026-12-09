# super-ai-pm Standalone Bundle — START HERE

> **DO NOT ATTACH THIS FILE TO YOUR CHAT.** Unzip the bundle first, read the steps below, and attach **`ai-pm-playbook-core.md`** (or a smaller pack playbook / `single/<capability>.md`) instead.

**Build:** `super-ai-pm {{VERSION}} ({{COMMIT}})` · **Target:** `{{TARGET}}`  
**Capabilities included:** {{CAPABILITY_COUNT}} ({{APPROVED_COUNT}} `approved`, {{CANDIDATE_COUNT}} `candidate`)

> **Privacy notice:** Your inputs and any attached `super-ai-pm` bundle are processed by your chosen chat app's provider under that account's terms. Use an organisation-approved account for work data; never paste customer or employer information into a personal account unless explicitly permitted.

> **Pre-alpha status:** Capabilities marked `candidate` are under active evaluation; see `evals/RESULTS.md` in the repository for current evidence and known limitations.

---

## Three Ways to Use This Bundle (No Terminal Needed)

### Path 1 — Attach & Prompt (Works in Any Chat App with File Upload)
1. Start a new chat in your approved chat app.
2. Attach one playbook file (for example, `ai-pm-playbook-core.md` or `ai-pm-playbook-customer.md`).
3. Copy and paste `bootstrap-prompt.txt` (one short paragraph), then paste your messy notes and request below it.
4. *Note:* Each new plain chat starts blank, so re-attach the playbook + paste `bootstrap-prompt.txt` (~15 seconds) when starting a fresh chat.

### Path 2 — Persistent Workspace / Skill (Zero Repeat Work Per Chat)
- **Claude Projects / ChatGPT Projects & Custom GPTs:** Paste `stub-instructions.txt` (under 1,500 chars) into the workspace instructions field and attach `ai-pm-playbook-<pack>.md` as persistent knowledge once.
- **Claude native Skills:** Use the `claude/` bundle ZIPs (`Customize > Skills > Upload a skill`; requires Code Execution enabled).
- **Google Gemini Skills:** Use the `gemini/` folder (`Customize > Skills`; paste `name.txt`, `description.txt`, `instructions.md`).

### Path 3 — Paste-Only / Single-Capability (Apps Without Uploads & Microsoft 365 Copilot)
- Open `single/<capability>.md` (every capability is 3.6k–6.0k chars, safely under Microsoft 365 Copilot Agent Builder's 8,000-character limit).
- Paste directly into a chat or into a **Microsoft 365 Copilot Declarative Agent** instruction box once — then invoke `@<Agent Name>` in any new chat with zero re-uploading.

---

## Included Capabilities

{{CAPABILITY_TABLE}}
