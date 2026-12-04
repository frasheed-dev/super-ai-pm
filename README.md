# super-pm

**Curated, agent-agnostic skills for AI Product Engineering.**

`super-pm` gives senior product engineers, product managers, and product owners practical, opinionated agent skills for:

- **Using AI for product engineering** — turning messy customer escalations into evidence records and multi-audience decision briefs, challenging weak plans before engineering starts, sequencing outcome roadmaps, and running fast throwaway spikes.
- **Engineering products that include AI** — specifying and de-risking AI features *evaluation-first* against today's workflow before building demos or production code.

Built on the open [Agent Skills specification](https://agentskills.io/specification). Works with **GitHub Copilot**, **Google Antigravity**, and **OpenCode**.

---

## Five-Minute Quickstart

**Prerequisites:** Git and Python 3.11+ (zero runtime packages needed for skills).

```bash
# 1. Clone the repository
git clone https://github.com/frasheed-dev/super-pm.git
cd super-pm

# 2. (Optional) Check your local environment
python scripts/setup.py --profile user

# 3. Preview where skills will be installed (dry-run)
python scripts/install.py --target antigravity --include-candidates --dry-run

# 4. Install into your agent (choose: antigravity, copilot, opencode, or all)
python scripts/install.py --target antigravity --include-candidates
```

> **Note:** During pre-alpha, skills are marked `candidate` in `registry/registry.json`, so pass `--include-candidates`. The installer copies skills into your user-level agent folder, refuses to overwrite unmanaged skills without `--force`, and supports `--uninstall`.  
> If you use Node.js 22.20+, the `skills/` layout is also compatible with `npx skills add frasheed-dev/super-pm -g --copy`.

Start a **new conversation** in your agent and describe a real task naturally — your agent will auto-load the matching skill (or you can invoke one explicitly, e.g. *"Use the `critical-review` skill on this draft..."*).

---

## Included Skills (6)

| Skill | Use When |
|---|---|
| [`customer-engagement`](skills/customer-engagement/SKILL.md) | Turning mixed customer requests, tickets, sales notes, and R&D facts into one evidence record, multi-audience decision brief, and customer-safe update (with zero unapproved dates). |
| [`critical-review`](skills/critical-review/SKILL.md) | Stress-testing a PRD, roadmap, or strategy using assumption inversion, pre-mortem failure chains, and four adversarial lenses before committing engineering time. |
| [`roadmap-and-release-planning`](skills/roadmap-and-release-planning/SKILL.md) | Sequencing Now / Next / Later outcome roadmaps, making explicit scope cuts, and producing customer-safe roadmap views without leaking internal dates. |
| [`ai-feature-spec`](skills/ai-feature-spec/SKILL.md) | Scoping an AI feature evaluation-first: comparing against a deterministic baseline, defining normal/ambiguous/must-decline eval cases, net time after verification, and UX for uncertainty. |
| [`idea-refinement`](skills/idea-refinement/SKILL.md) | Widening the solution space before a PRD: user hypothesis first, three structurally different options (including a **no-new-feature** option), and separate diverge/converge turns. |
| [`prototype-building`](skills/prototype-building/SKILL.md) | Running a 2-hour throwaway spike (comparing variants on ugly edge cases first) or a thin-slice demo with R&D handoff notes — using synthetic data only. |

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

- **Human owns judgement.** Every skill explicitly lists what you must verify, decide, or approve.
- **Local tools, your own AI.** `super-pm` scripts never call an external AI model or cloud service and collect no telemetry. Only the AI agent you already run sees your prompts — follow your organisation's data and model approval policies.
- **Graceful degradation.** Skills are plain Markdown and require zero runtime dependencies.
- **Reviewed content only.** Every skill has tracked provenance and license validation (`scripts/validate.py`).

---

## Known Limitations

- **Experimental / pre-alpha:** Skills are actively being validated on real workflows; expect refinements to descriptions and templates before `v0.1.0`.
- **No document-processing CLI yet:** Reading/generating Office/PDF files is intentionally deferred until real usage proves it necessary.
- **No parallel database or sync service:** `super-pm` works with Markdown and your existing trackers/CRM — it is not a PM SaaS tool.

---

## Contributing & Security

- Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) (DCO sign-off and validation checks required).
- Security policy and vulnerability reporting: [SECURITY.md](SECURITY.md).
- License: **Apache-2.0** (see [LICENSE](LICENSE), [NOTICE](NOTICE), and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

---

## Roadmap / Planned Next

- [ ] Promote validated pilot skills from `candidate` to `approved`
- [ ] Gather feedback from external testers across product engineering, PM, and PO roles
- [ ] Add next high-leverage skills only on observed need (top candidates: technical SRS/requirements with verification matrix, R&D ticket breakdown, user documentation, executive communication)
- [ ] Add automated neighbour-pair trigger tests before tagging `v0.1.0`
