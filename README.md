# super-pm

**Agent skills and local-only tools for AI Product Engineering.**

`super-pm` gives product managers, product owners, and product engineers curated, agent-agnostic skills for:

- **Using AI for product engineering** — moving from customer insight and raw requests to evidence records, multi-audience decision briefs, roadmaps, solution designs, working prototypes, and stakeholder communication.
- **Engineering products that include AI** — specifying, evaluating, and de-risking AI features against today's workflow before building demos or shipping.

Built on the open [Agent Skills specification](https://agentskills.io/specification). First-class targets: **GitHub Copilot**, **Google Antigravity**, and **OpenCode**.

---

## Status

**Pre-alpha / Pilot (M0 complete, entering M1).**

`super-pm` is developed in evidence-gated milestones:
- **M0 (Done):** Public boundaries, Apache-2.0 licensing model, cross-platform Python toolchain & environment check.
- **M1 (Next):** Baseline validation & secret scanning, skill installer (`scripts/install.py`), and six pilot skills covering two end-to-end workflows:
  1. **Decision loop:** `customer-engagement`, `critical-review`, `roadmap-and-release-planning`
  2. **Evaluation-first AI feature loop:** `ai-feature-spec`, `idea-refinement`, `prototype-building`

---

## Core Principles

- **Evidence before expansion.** Skills and tools are added only when real use proves they beat a plain prompt.
- **The human owns judgement.** Every skill explicitly states what you must verify, decide, or approve.
- **Local tools, your own AI.** `super-pm` tools never call an external AI model or cloud service and collect no telemetry.
- **Graceful degradation.** Every skill works with Markdown alone and requires zero runtime packages.
- **Reviewed content only.** Every skill has recorded provenance and license compliance.

---

## Environment Setup

Skills themselves require **zero runtime dependencies**. For installing skills and contributing:

- **Skill users:** Git, Python 3.11+
- **Contributors:** Git, Python 3.11+, `pyyaml`, `pre-commit`, `gitleaks` (`uv` recommended; `pip` fallback supported)

Check your environment (or install missing prerequisites):

```bash
# Check prerequisites
python scripts/setup.py

# Check skill-user prerequisites only
python scripts/setup.py --profile user

# Install missing Python packages and supported system tools
python scripts/setup.py --install
```

---

## License

Original content and tools are licensed under **Apache-2.0**. Third-party adapted skills (when added in M1+) retain their original permissive licenses (MIT / Apache-2.0 / BSD) with attribution in `THIRD_PARTY_NOTICES.md`.
