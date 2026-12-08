# Contributing to super-ai-pm

Thank you for your interest in contributing to `super-ai-pm`.

## Ground Rules

1. **Public and generic only.** Never include confidential, employer-specific, customer-specific, or person-specific information, internal URLs, credentials, or real customer data. All examples and eval cases must be fictional and invented from scratch.
2. **Evidence before expansion.** New capabilities are admitted only when a job recurs regularly (or prevents a costly mistake), no existing capability or recipe covers it well, and eval evidence shows it beats a plain prompt.
3. **Human owns judgement.** Every capability must include all six required sections (`When to use / when not to use`, `Inputs`, `Procedure`, `Output`, `What stays yours`, `Checks`) and stay under 500 lines.
4. **Hard caps.** `super-ai-pm` enforces **10 Core + 5 Optional** capabilities via `ai-pm validate`.

## Licensing and Provenance

- Original content and tools are licensed under **Apache-2.0**.
- **Permitted inbound licenses** for `adopted` or `adapted` text: `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Apache-2.0`, `CC0-1.0`, `Unlicense`. Repository sources must pin `trackedRef` to a commit SHA or release tag (never a branch name). Adapted capabilities must include the upstream `LICENSE` in `skills/<name>/LICENSE` and add an entry to `THIRD_PARTY_NOTICES.md`.
- **Excluded:** `GPL`, `LGPL`, `AGPL`, `CC-BY-NC`, `CC-BY-ND`, `CC-BY-NC-SA`, and unlicensed repositories (`reference-only` at most; never copy text).
- **Articles, books, and talks:** ideas only (`inspired`); write 100% original wording and never commit raw source text.

## Local Setup and Checks

```bash
# Check contributor prerequisites (Python 3.11+, git, pyyaml, pre-commit, gitleaks)
uv run ai-pm doctor

# Install pre-commit hooks
pre-commit install

# Validate all capabilities, caps, and registry/registry.json
uv run ai-pm validate

# Run test suite
uv run pytest -q

# Verify no private paths and no leaked secrets
python scripts/check_private_paths.py --all-tracked
gitleaks dir . --no-banner
```

## Adding an Evaluation Case

See `evals/README.md` and `evals/rubric-template.md`. Write `input.md` (fictional messy input) and `traps.md` (planted traps) **before** running plain-prompt vs. capability outputs in fresh sessions, record `verdict.md` honestly (`review: self` unless independently verified), and regenerate `evals/RESULTS.md` via `uv run python scripts/evals_report.py`.

## Developer Certificate of Origin (DCO)

By contributing to `super-ai-pm`, you certify that:

1. You have the right to submit the contribution under the project's **Apache-2.0** license (Developer Certificate of Origin 1.1: https://developercertificate.org/).
2. Your contribution contains **no confidential, proprietary, employer-restricted, or real customer data**.

CI enforces DCO (`scripts/check_dco.py`) on all new commits. Sign off every commit with `git commit -s`:

```bash
git commit -s -m "feat(capabilities): sharpen customer-engagement checks"
```
