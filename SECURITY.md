# Security Policy

## Reporting a Vulnerability

If you discover a security issue, leaked secret, prompt-injection risk in a shipped skill, or unsafe script behaviour in `super-pm`, **please do not open a public issue**.

Instead, report it privately via **GitHub Private Vulnerability Reporting** (Security tab → *Report a vulnerability*) or contact the maintainer directly. Please include:

- A clear description of the issue and affected file(s)
- Minimal reproduction steps
- Any suggested fix or mitigation

We will acknowledge reports promptly and coordinate disclosure once a fix is verified.

## Security Guarantees and Boundaries

- **Local-only tooling:** `super-pm` scripts (`scripts/setup.py`, `scripts/validate.py`, `scripts/install.py`) run strictly locally, never call an external AI model or cloud service, and collect no telemetry.
- **No automatic remote updates:** `super-pm` never fetches or executes remote skills at runtime. Updates are always explicit and user-initiated.
- **Instruction-only skills:** Shipped skills under `skills/` are Markdown instructions only; executable logic lives in reviewed, tested scripts.
- **AI & data boundary:** Using `super-pm` skills does **not** make your AI agent session confidential — your agent sends prompt context to its configured model provider. Always follow your organisation's rules on approved agents, models, and permitted data classes, and never put real customer data or secrets into prototypes.
- **Secret scanning:** Commits and pull requests are scanned with `gitleaks` in pre-commit hooks and CI.
