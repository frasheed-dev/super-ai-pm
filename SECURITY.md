# Security Policy

## Reporting a Vulnerability

If you discover a security issue, leaked secret, prompt-injection risk in a shipped capability, or unsafe script behaviour in `super-ai-pm`, **please do not open a public issue**.

Instead, report it privately via **GitHub Private Vulnerability Reporting** (`https://github.com/frasheed-dev/super-ai-pm/security/advisories/new`) or contact the maintainer directly. Please include:

- A clear description of the issue and affected file(s)
- Minimal reproduction steps
- Any suggested fix or mitigation

We will acknowledge reports promptly and coordinate disclosure once a fix is verified.

## Security Guarantees and Boundaries

- **Local-only tooling:** `ai-pm` and repository scripts run strictly locally, never call an external AI model or cloud service, and collect no telemetry.
- **No automatic remote updates:** `super-ai-pm` never fetches or executes remote capabilities at runtime. Updates are always explicit and user-initiated.
- **Instruction-only capabilities:** Shipped capabilities under `skills/` are Markdown instructions only; executable logic lives in reviewed, tested Python modules.
- **AI & data boundary:** Using `super-ai-pm` capabilities does **not** make your AI agent session confidential — your agent sends prompt context to its configured model provider. Always follow your organisation's rules on approved agents, models, and permitted data classes, and never put real customer data or secrets into prototypes.
- **Secret and privacy scanning:** Commits and pull requests are scanned with `gitleaks` and `scripts/check_private_paths.py` in pre-commit hooks and CI.
