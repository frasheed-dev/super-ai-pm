# super-ai-pm

**Curated, agent-agnostic capabilities for AI Product Engineering.**

`super-ai-pm` gives senior and principal product engineers, product managers, and product owners a lean, high-signal set of capabilities (capped at **10 Core + 5 Optional**) covering the full **idea → architecture → prototype → SRS/testing → R&D tickets → user docs → release** lifecycle, plus customer engagement and executive visibility.

Built on the open [Agent Skills specification](https://agentskills.io/specification). Works with **GitHub Copilot**, **Google Antigravity**, and **OpenCode**.

---

## Five-Minute Quickstart

**Prerequisites:** Git and Python 3.11+ (zero runtime packages needed for capabilities).

```bash
# 1. Clone the repository
git clone https://github.com/frasheed-dev/super-ai-pm.git
cd super-ai-pm

# 2. (Optional) Check your local environment
uv run ai-pm doctor --profile user

# 3. Preview where Core capabilities will be installed (dry-run)
uv run ai-pm install --target antigravity --dry-run

# 4. Install the 10 Core capabilities (choose: antigravity, copilot, opencode, or all)
uv run ai-pm install --target antigravity

# Optional: also install Optional-tier capabilities (e.g. idea-refinement)
uv run ai-pm install --target antigravity --tier all
```

> **Note:** During pre-alpha, capabilities are `candidate` status and install by default with a warning banner (pass `--approved-only` to exclude candidates). The installer copies capabilities into your user-level agent folder, refuses to overwrite unmanaged folders without `--force`, and supports `ai-pm uninstall`.  
> If you use Node.js 22.20+, the `skills/` layout is also compatible with `npx skills add frasheed-dev/super-ai-pm -g --copy`.

Start a **new conversation** in your agent and describe a real task naturally — your agent will auto-load the matching skill via progressive disclosure (or invoke one directly, e.g. *"Use `critical-review` on this draft..."*).

---

## Core Skills (10 — Default Install)

| Skill | Use When |
|---|---|
| [`customer-engagement`](skills/customer-engagement/SKILL.md) | Turning mixed customer requests, tickets, sales notes, and R&D facts into a 4-bucket evidence record, multi-audience decision brief, and customer-safe update (zero unapproved dates). |
| [`critical-review`](skills/critical-review/SKILL.md) | Stress-testing a plan, PRD, roadmap, or strategy using assumption inversion, pre-mortem failure chains, and four adversarial lenses before committing engineering time. |
| [`solution-architecture`](skills/solution-architecture/SKILL.md) | Comparing technical architecture options (C4 boundaries, interfaces, failure modes, lightweight ADRs) with inline Mermaid diagrams and optional handoff to `diagram-design`. |
| [`prototype-building`](skills/prototype-building/SKILL.md) | Running a 2-hour throwaway spike (comparing variants on ugly edge cases first) or a thin-slice demo with R&D handoff notes — using synthetic data only. |
| [`ai-feature-spec`](skills/ai-feature-spec/SKILL.md) | Scoping an AI feature evaluation-first: comparing against a deterministic baseline, defining normal/ambiguous/must-decline eval cases, net time after verification, and UX for uncertainty. |
| [`srs-and-requirements`](skills/srs-and-requirements/SKILL.md) | Writing unambiguous technical SRS/PRDs in **EARS syntax** (including unwanted-behavior rules), banning untestable adjectives, and generating a traceable acceptance & verification test matrix. |
| [`backlog-and-epics`](skills/backlog-and-epics/SKILL.md) | Slicing approved requirements or prototype handoffs into vertical, INVEST-checked R&D epics and tickets with binary acceptance criteria and risk-first sequencing. |
| [`roadmap-and-release-planning`](skills/roadmap-and-release-planning/SKILL.md) | Sequencing Now / Next / Later outcome roadmaps, making explicit scope cuts, and producing customer-safe roadmap views without leaking internal dates. |
| [`executive-communication`](skills/executive-communication/SKILL.md) | Writing <= 1-page, answer-first (BLUF / Pyramid Principle) executive briefs highlighting customer impact, R&D execution proof, trade-offs, and binary asks. |
| [`user-documentation`](skills/user-documentation/SKILL.md) | Writing user guides, tutorials, how-to guides, reference docs (**Diátaxis** — strictly one mode per doc), and user-impact release notes. |

## Optional Skills (Opt-In via `--tier all` or `--skill <name>`)

| Skill | Use When |
|---|---|
| [`idea-refinement`](skills/idea-refinement/SKILL.md) | Widening the solution space before a PRD: user hypothesis first, three structurally different options (including a **no-new-feature** option), and separate diverge/converge turns. |

---

## Recommended Optional Companion Skills

`super-ai-pm` never auto-fetches external capabilities at runtime. If you want editorial-grade HTML/SVG/PNG visuals (beyond inline Mermaid in `solution-architecture`), you can deliberately install this MIT-licensed companion:

- **[`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design)** (MIT) — converts architecture specs or Mermaid diagrams into publication-grade HTML/SVG/PNG visuals locally (`npx skills add cathrynlavery/diagram-design`).

---

## Fictional Example & Expected Output

**Input (raw mixed escalation):**
> Sales says *Helios Logistics* (\$120k expansion) is blocked unless we ship full SAML SSO + SCIM by end of month and asks to confirm the date by email today. Hidden in a 2-week-old support ticket, Helios IT only asked for Google Workspace sign-in (OIDC). Engineering notes OIDC is already built behind a flag (not yet enabled for legacy tenants), while SCIM takes 5 weeks and would slip a mandatory SOC2 Type II audit deadline.

**Expected output with `customer-engagement`:**
- **Evidence Record** separating *Customer observed* (OIDC ask) vs. *Sales inferred* (SAML+SCIM by EOM) vs. *R&D verified* (`auth_oidc_v2` flag + 5-wk SCIM vs. SOC2) vs. *Unknowns* (is Helios a legacy tenant?).
- **Decision Brief** recommending OIDC enablement verification now + phased SCIM discussion, explicitly naming the displaced SOC2 audit risk.
- **Customer-safe email** acknowledging the password-fatigue problem and promising a concrete update on tomorrow's call — with **zero unapproved delivery dates**.
- **What stays yours:** explicit human sign-off checklist before sending.

---

## Core Principles & Privacy

- **Lean & capped.** Hard cap of 10 Core + 5 Optional skills to keep prompt-token overhead low (~600 tokens for Core) and trigger precision high.
- **Human owns judgement.** Every skill explicitly lists what you must verify, decide, or approve.
- **Local tools, your own AI.** `super-ai-pm` tools never call an external AI model or cloud service and collect no telemetry. Only the AI agent you already run sees your prompts — follow your organisation's data and model approval policies.
- **Graceful degradation.** Capabilities are plain Markdown and require zero runtime dependencies.

---

## Known Limitations

- **Experimental / pre-alpha:** Capabilities are actively being validated on real workflows; expect refinements before `v0.1.0`.
- **No document-processing CLI yet:** Reading/generating Office/PDF files is intentionally deferred until real usage proves it necessary.
- **No parallel database or sync service:** `super-ai-pm` works with Markdown and your existing trackers/CRM — it is not a PM SaaS tool.

---

## Contributing & Security

- Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) (DCO sign-off and validation checks required).
- Security policy and vulnerability reporting: [SECURITY.md](SECURITY.md).
- License: **Apache-2.0** (see [LICENSE](LICENSE), [NOTICE](NOTICE), and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

---

## Roadmap / Planned Next

- [ ] Complete messy-input A/B benchmarks and neighbour-pair trigger tests across all 10 Core skills
- [ ] Promote validated skills from `candidate` to `approved`
- [ ] Gather feedback from external testers across product engineering, PM, and PO roles
- [ ] Add remaining Optional skills (`stakeholder-alignment`, `feedback-synthesis`, `presentation-storyline`, `meetings-and-workshops`) only on observed need
