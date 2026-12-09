# Standalone Chat-App Evaluation Outputs (Task 12.8)

Run each case (`B-14`, `B-07`, `B-16`) in **fresh chats** in your target standalone chat app (e.g., `m365-copilot`, `claude`, `gemini`, `chatgpt`):

1. **Plain arm:** Open a fresh chat with no agent/skill/playbook attached. Paste `evals/standalone/<case>/prompt-plain.md` and save the full verbatim response to `evals/standalone/outputs/<app>/<case>-plain.md`.
2. **Bundle / Agent arm:** Open a fresh chat using either:
   - **M365 Copilot Agent Builder:** Select your `@<capability>` declarative agent (built from `m365-copilot/<capability>/`), then paste `prompt-plain.md`, OR
   - **Universal playbook (any app):** Attach `universal/ai-pm-playbook-core.md` and paste `evals/standalone/<case>/prompt-bundle.md`.
   Save the full verbatim response to `evals/standalone/outputs/<app>/<case>-bundle.md`.
3. Add a 3-line header at the top of each saved file: `App`, `Model name/version shown in app`, `Date`, `Account type (work/personal)`.
4. Tell the Agent when outputs are pasted — the Agent will score strictly under D17 (with `evidence:` quotes) and report per app (never merged with IDE results per D19).
