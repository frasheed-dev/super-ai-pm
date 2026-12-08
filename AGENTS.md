# AGENTS.md — Repository Rules for super-ai-pm

Read private maintainer notes (ignored `.docs/` outside this clone) if present before making architectural or scope changes. Never commit `.docs/`, `DEV_DASHBOARD*.md`, or `*.local.md` into this repository.

## Boundaries & Privacy

- **Public repository only.** Never commit confidential, employer-specific, customer-specific, or person-specific information, internal URLs, credentials, or private notes.
- **Privacy guard.** `scripts/check_private_paths.py` runs in pre-commit and CI to block `.docs/`, `DEV_DASHBOARD*`, and `*.local.md`.
- **Fictional examples only.** Every scenario, company, person, metric, and evaluation case must be invented from scratch. Never use a real person's name or likeness as a persona.
- **Generic, reusable methods only.** Product data belongs in the user's workspace or tracker, never in this repo.

## Terminology Policy

- Use **`super-ai-pm`** (project/repo), **`ai-pm`** (CLI), and **"capabilities"** in prose and taglines.
- Keep **"skill"** only where formats or tools mandate it: `SKILL.md`, the `skills/` folder, target paths (`~/.copilot/skills`), the Agent Skills specification link, `npx skills`, the registry key `skills`, and `.agents/skills/skill-authoring`.

## Licensing, Provenance & DCO

- Original content and tools are licensed under **Apache-2.0**.
- Permitted inbound licenses for `adopted`/`adapted` text: MIT, BSD-2/3, ISC, Apache-2.0, CC0, Unlicense. Repository sources must be pinned to a commit SHA or release tag (never a branch name).
- Excluded: GPL/LGPL/AGPL, CC-BY-NC/ND/NC-SA, and unlicensed repos (`reference-only` at most).
- Articles, books, and talks are **ideas only** (`inspired`); never commit raw text and never copy wording.
- Sign off every commit with DCO (`git commit -s`). Never rewrite published git history.

## Engineering & Evidence Rules

- **Evidence before expansion.** Public claims in `README.md` must be backed by `evals/` results, honestly labelled (`self` vs. `independent`).
- **Capped and curated.** Hard caps: **10 Core + 5 Optional** capabilities (enforced by `ai-pm validate`).
- **Local-only tools.** Repository scripts never call an AI model or cloud service and collect no telemetry.
- **Validate before every commit:** run `uv run ai-pm validate`, `uv run pytest -q`, `python scripts/check_private_paths.py --all-tracked`, and `gitleaks`.
