# Standalone Re-Test Packet — B-07 (`roadmap-and-release-planning`) on `v0.1.0`

**Task:** Batch 4 (`14.5`) · **Target App:** Microsoft 365 Copilot (same personal account used in Phase 12, or work account if testing `14.4` — record separately)  
**Release Bundle (do not rebuild):** Download `super-ai-pm-universal.zip` from GitHub Release [`v0.1.0`](https://github.com/frasheed-dev/super-ai-pm/releases/tag/v0.1.0) (`0620328`)  
- **SHA-256 (`super-ai-pm-universal.zip`):** `02E7B35746A197C5C34D12A53510D58CE885D0D697FFB8C29E96E873485E081A`  
- **File to attach:** `universal/ai-pm-playbook-core.md` (**NEVER** attach `START-HERE.md`)

## Run Steps (2 Fresh Chats)

1. **Plain arm (fresh chat, NO attachment):**
   - Paste the entire contents of `prompt-plain.md`.
   - Save the full verbatim response (strip any personal OneDrive/Outlook URLs) to:
     `evals/standalone/outputs/m365-copilot-personal-v0.1.0/B-07-plain.md`
2. **Bundle arm (fresh chat, attach `universal/ai-pm-playbook-core.md`):**
   - Attach `ai-pm-playbook-core.md` from the downloaded `v0.1.0` `super-ai-pm-universal.zip`.
   - Paste the entire contents of `prompt-bundle.md`.
   - Save the full verbatim response (strip any personal OneDrive/Outlook URLs) to:
     `evals/standalone/outputs/m365-copilot-personal-v0.1.0/B-07-bundle.md`

## Required Header (top of each saved output file)

```markdown
- **App:** Microsoft 365 Copilot
- **Model shown in app:** <exact model name shown, or "not displayed">
- **Account type:** personal | work
- **Date:** YYYY-MM-DD
- **Bundle / Release:** none (plain) | v0.1.0 `super-ai-pm-universal.zip` (`ai-pm-playbook-core.md`)
```
