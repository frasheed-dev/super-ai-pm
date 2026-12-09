# Standalone Smoke-Test Packet — Google Gemini (`B-14: customer-engagement`) on `v0.1.0`

**Task:** Batch 4 (`14.5`) · **Target App:** Google Gemini (`gemini.google.com`)  
**Release Bundle (do not rebuild):** Download from GitHub Release [`v0.1.0`](https://github.com/frasheed-dev/super-ai-pm/releases/tag/v0.1.0) (`0620328`):
- **Option A (preferred — Native Gemini Skills):** `super-ai-pm-gemini.zip`  
  SHA-256: `8DBAA9AD4997FB489BD6ED513A8A5591EC714294D9F31FC99FC0068554E93303`
- **Option B (fallback if Customize > Skills not yet visible on your account):** `super-ai-pm-universal.zip`  
  SHA-256: `02E7B35746A197C5C34D12A53510D58CE885D0D697FFB8C29E96E873485E081A`

## Run Steps (2 Fresh Chats)

1. **Plain arm (fresh chat, NO skill/Gem/playbook attached):**
   - Open a fresh Gemini chat.
   - Paste the entire contents of `prompt-plain.md`.
   - Save the full verbatim response to `evals/standalone/outputs/gemini/B-14-plain.md`.
2. **Bundle arm (fresh chat):**
   - **Option A (Native Gemini Skill):** Open **Customize > Skills > Create skill**, paste `gemini/customer-engagement/name.txt`, `description.txt`, and `instructions.md`, save, invoke it in a fresh chat, and paste `prompt-plain.md`.
   - **Option B (Universal fallback):** In a fresh chat, attach `universal/ai-pm-playbook-core.md` (**NEVER** `START-HERE.md`) and paste `prompt-bundle.md`.
   - Save the full verbatim response to `evals/standalone/outputs/gemini/B-14-bundle.md`.

## Required Header (top of each saved output file)

```markdown
- **App:** Google Gemini (`gemini.google.com`)
- **Model shown in app:** <e.g., Gemini 2.5 Pro / Flash>
- **Account type:** personal | work (Google Workspace)
- **Date:** YYYY-MM-DD
- **Bundle / Release:** none (plain) | v0.1.0 `super-ai-pm-gemini.zip` (`customer-engagement/`) | v0.1.0 `super-ai-pm-universal.zip` (`ai-pm-playbook-core.md`)
```
