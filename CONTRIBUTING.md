# Contributing to super-pm

Thank you for your interest in contributing to `super-pm`.

## Ground Rules

1. **Public and generic only.** Never include confidential, employer-specific, customer-specific, or person-specific information, internal URLs, credentials, or real customer data. All examples must be fictional and created from scratch.
2. **Evidence before expansion.** New skills are admitted only when a job recurs regularly (or prevents a costly mistake), no existing skill or recipe covers it well, and the skill clearly beats a plain prompt on the same input.
3. **Human owns judgement.** Every skill must include all six required sections (`When to use / when not to use`, `Inputs`, `Procedure`, `Output`, `What stays yours`, `Checks`) and stay under 500 lines.

## Licensing and Provenance

- Original content and scripts are licensed under **Apache-2.0**.
- **Permitted inbound licenses** for `adopted` or `adapted` skill text: `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Apache-2.0`, `CC0-1.0`, `Unlicense`. Adapted skills must record a pinned revision in `registry/registry.json`, include the upstream `LICENSE` in `skills/<name>/LICENSE`, and add an entry to `THIRD_PARTY_NOTICES.md`.
- **Excluded:** `GPL`, `LGPL`, `AGPL`, `CC-BY-NC`, `CC-BY-ND`, `CC-BY-NC-SA`, and unlicensed repositories (`reference-only` at most; never copy text).
- **Articles, books, and talks:** ideas only (`inspired`); write 100% original wording and never commit raw source text.

## Local Setup and Checks

```bash
# Check contributor prerequisites (Python 3.11+, git, pyyaml, pre-commit, gitleaks)
python scripts/setup.py

# Install missing prerequisites (optional)
python scripts/setup.py --install

# Install pre-commit hooks
pre-commit install

# Validate all skills and registry/registry.json
uv run python scripts/validate.py

# Run secret scan
gitleaks dir . --no-banner
```

## Developer Certificate of Origin (DCO)

By contributing to `super-pm`, you certify that:

1. You have the right to submit the contribution under the project's **Apache-2.0** license (Developer Certificate of Origin 1.1: https://developercertificate.org/).
2. Your contribution contains **no confidential, proprietary, employer-restricted, or real customer data**.

Please sign off your commits using `git commit -s`:

```bash
git commit -s -m "feat(skills): sharpen customer-engagement checks"
```
