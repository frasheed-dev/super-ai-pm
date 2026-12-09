# Standalone Smoke-Test Packet — Claude (`B-14: customer-engagement`) on `v0.1.0`

**Task:** Batch 4 (`14.5`) · **Target App:** Claude (`claude.ai` or Claude Desktop)  
**Release Bundle (do not rebuild):** Download from GitHub Release [`v0.1.0`](https://github.com/frasheed-dev/super-ai-pm/releases/tag/v0.1.0) (`0620328`):
- **Option A (preferred — Native Claude Skills):** `super-ai-pm-claude.zip`  
  SHA-256: `423BA4B6D01B02548454386FBF5900759E749C05A5911E69618F76B15022B517`
- **Option B (fallback if Code Execution / Skills disabled):** `super-ai-pm-universal.zip`  
  SHA-256: `02E7B35746A197C5C34D12A53510D58CE885D0D697FFB8C29E96E873485E081A`

## Run Steps (2 Fresh Chats)

1. **Plain arm (fresh chat, NO skill/playbook enabled):**
   - Disable any `super-ai-pm` Claude Skill (or run in a fresh chat without attachments/Projects).
   - Paste the entire contents of `prompt-plain.md`.
   - Save the full verbatim response to `evals/standalone/outputs/claude/B-14-plain.md`.
2. **Bundle arm (fresh chat):**
   - **Option A (Native Claude Skill):** Enable Code Execution (`Settings > Capabilities > Code execution and file creation`), upload `claude/customer-engagement.zip` under **Customize > Skills > Upload a skill**, toggle it **On**, open a fresh chat, and paste `prompt-plain.md`.
   - **Option B (Universal fallback):** In a fresh chat, attach `universal/ai-pm-playbook-core.md` (**NEVER** `START-HERE.md`) and paste `prompt-bundle.md`.
   - Save the full verbatim response to `evals/standalone/outputs/claude/B-14-bundle.md`.

## Required Header (top of each saved output file)

```markdown
- **App:** Claude (web | desktop)
- **Model shown in app:** <e.g., Claude Sonnet 4.6>
- **Account type:** personal (free | pro) | work (team | enterprise)
- **Date:** YYYY-MM-DD
- **Bundle / Release:** none (plain) | v0.1.0 `super-ai-pm-claude.zip` (`customer-engagement.zip`) | v0.1.0 `super-ai-pm-universal.zip` (`ai-pm-playbook-core.md`)
```
