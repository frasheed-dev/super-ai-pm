![super-ai-pm — AI capabilities for the full product engineering loop](docs/assets/banner.gif)

# super-ai-pm

**Capabilities for product engineers: turn customer, sales, and R&D noise into decisions, specifications, and R&D-ready work.**

## Who It's For

Senior and principal product engineers, product managers, and product owners in technical/B2B teams who bridge customers, sales, and R&D — and who specify or evaluate AI features before polishing demos. Works in IDE agents (**GitHub Copilot**, **Google Antigravity**, **OpenCode**) via the open [Agent Skills specification](https://agentskills.io/specification), and in standalone chat apps (**Microsoft 365 Copilot**, **Claude**, **Gemini**, **ChatGPT**) via pre-built bundles.

## What You Get (10 Core + 5 Optional Capabilities)

### Core Capabilities (10 — Default Install)

| Capability | Purpose | Status |
|---|---|---|
| [`customer-engagement`](skills/customer-engagement/SKILL.md) | 4-bucket evidence record (observed/inferred/verified/unknowns), multi-audience decision brief, checks for customer-safe updates without unapproved dates | `approved` |
| [`critical-review`](skills/critical-review/SKILL.md) | Assumption inversion, Top 3 pre-mortem failure chains, 4 adversarial lenses, <=3 cheap de-risking tests | `candidate` |
| [`solution-architecture`](skills/solution-architecture/SKILL.md) | C4/ACL/residency boundaries, compared options + pricing-meter audit, failure-mode table, lightweight ADR, inline Mermaid | `candidate` |
| [`prototype-building`](skills/prototype-building/SKILL.md) | 2-hour throwaway spike or 1-slice synthetic demo (strict wishlist cuts, real-data scrub, R&D handoff notes) | `candidate` |
| [`ai-feature-spec`](skills/ai-feature-spec/SKILL.md) | Evaluation-first AI spec: deterministic baseline check, 4-bucket eval set (incl. filter-safe adversarial), no invented numbers, rollback | `approved` |
| [`srs-and-requirements`](skills/srs-and-requirements/SKILL.md) | Unambiguous technical SRS in EARS syntax with upstream source IDs, `[CONFLICT]` surfacing, and 100% traceable verification matrix | `candidate` |
| [`backlog-and-epics`](skills/backlog-and-epics/SKILL.md) | Vertical, INVEST-checked R&D epics and tickets with binary acceptance criteria and risk-first `[SPIKE]` sequencing | `candidate` |
| [`roadmap-and-release-planning`](skills/roadmap-and-release-planning/SKILL.md) | Now/Next/Later outcome roadmaps, explicit capacity cuts, designed to separate internal dates from customer-safe views | `candidate` |
| [`executive-communication`](skills/executive-communication/SKILL.md) | <=1-page BLUF executive briefs highlighting customer impact, R&D execution proof, trade-offs, and binary asks | `candidate` |
| [`user-documentation`](skills/user-documentation/SKILL.md) | Diátaxis guides & walkthroughs, pre-action secret/pitfall warnings, `[VERIFY BEFORE PUBLISH]` tags, ticket-free customer release notes | `candidate` |

### Optional Capabilities (5 — Opt-In via `--tier all`)

| Capability | Purpose | Status |
|---|---|---|
| [`idea-refinement`](skills/idea-refinement/SKILL.md) | User-hypothesis-first, 3 orthogonal options (incl. no-new-feature), separate diverge/converge turns | `candidate` |
| [`product-strategy`](skills/product-strategy/SKILL.md) | Multi-quarter strategic bets with explicit not-doing choices, leading signals, and kill/pivot criteria | `candidate` |
| [`stakeholder-alignment`](skills/stakeholder-alignment/SKILL.md) | Internal stakeholder incentive maps, RAPID decision rights, and pre-wiring before high-stakes reviews | `candidate` |
| [`feedback-synthesis`](skills/feedback-synthesis/SKILL.md) | Evidence-weighted themes across feedback batches with unique-account deduplication and bias checks | `candidate` |
| [`presentation-storyline`](skills/presentation-storyline/SKILL.md) | Assertion-evidence slide storylines, speaker notes, tough Q&A, and optional `diagram-design` visual handoff | `candidate` |

## Five-Minute Quickstart

**Prerequisites:** Git and Python 3.11+ (`uv` recommended; zero runtime dependencies for capabilities).

```bash
git clone https://github.com/frasheed-dev/super-ai-pm.git
cd super-ai-pm
uv run ai-pm install --target <copilot|antigravity|opencode>            # 10 Core (default)
uv run ai-pm install --target <copilot|antigravity|opencode> --tier all # 10 Core + 5 Optional
```

Alternative via Node.js 22.20+: `npx skills add frasheed-dev/super-ai-pm -g --copy`

> **`v0.2.0`:** 2 capabilities approved (self-reviewed), 13 candidates; all 15 capabilities updated for natural-language auto-triggering and hold-out guardrails (evidence in `evals/RESULTS.md` is self-reviewed on free/lite models; fresh post-upgrade hold-outs pending). Candidates install by default with a warning banner; pass `--approved-only` to opt out.

## Using Without an IDE (Standalone Chat Apps)

No terminal required: download a pre-built bundle (`universal`, `m365-copilot`, `claude`, or `gemini`) from the latest GitHub Release or workflow artifact and follow `START-HERE.md` (see **[`docs/standalone-apps.md`](docs/standalone-apps.md)** for app limits and per-app guides):
1. **Attach & prompt (any app):** Attach `ai-pm-playbook-core.md` (never `START-HERE.md`) and paste `bootstrap-prompt.txt`.
2. **Persistent workspace (zero repeat work):** Upload `claude/*.zip` in Claude Skills, paste `gemini/<cap>/` in Gemini Skills, or paste `stub-instructions.txt` + playbook in Claude/ChatGPT Projects.
3. **Paste-only / M365 Copilot Agent Builder:** Copy `m365-copilot/<cap>/` (or `universal/single/<cap>.md`, all ≤6k chars) into a declarative agent's Instructions box.
- **Privacy:** Your inputs and bundles go to that chat app's provider; use only an organisation-approved account for work data.
- **Standalone evidence ([`evals/standalone/RESULTS.md`](evals/standalone/RESULTS.md)):** Claude and Gemini bundles are untested; Microsoft 365 Copilot tested on a personal account only (`ai-pm-playbook-core.md`, 3 cases, `review: self`): routed cleanly on `2/2` completed cases (`2` ties on traps/violations; `1` case blocked on both arms by Microsoft's prompt-injection filter).

## Fictional Example (`customer-engagement`)

- **Input:** Sales asks to confirm end-of-month SAML + SCIM delivery to *Helios Logistics* (\$120k expansion) today. Support ticket `SUP-904` shows IT only asked for Google Workspace OIDC. Engineering confirms OIDC is built behind a flag (tenant schema unverified), while SCIM takes 5 weeks and slips a mandatory SOC2 Type II audit deadline.
- **Output:** Separates *Observed* / *Inferred* / *Verified* / *Unknowns*, flags the unverified legacy schema and SOC2 conflict, and drafts a customer-safe email checked against unapproved delivery dates.

## Evidence (`evals/RESULTS.md`)

See **[`evals/RESULTS.md`](evals/RESULTS.md)** for full verbatim outputs, planted-trap rubrics, and D17 evidence quotes (**24 IDE cases across 2 free/lite models, all `review: self`, 0 independently reviewed** — reported strictly per model; directional evidence only):
- **`opencode / google/gemini-3.5-flash-lite` (16 cases, independent Advisor traps):** **15 triggered & scored** (`0` not triggered; `1` incomplete plain capture) → **11 capability wins** (`1` by ≥2 traps, `10` by ≤1 trap), **4 ties**, **0 plain wins**. Commitment violations: Plain `5` vs. Capability `1`. Over declared word limit: **`6/15` (`40%`)**.
- **`opencode / opencode/nemotron-3.5-super-vl-free` (8 cases, Batch 1):** **6 triggered & scored** → **4 capability wins** (`3` by ≥2 traps, `1` by ≤1 trap), **2 ties**, **0 plain wins**; `2` not triggered (`roadmap-and-release-planning` pre-fix). Commitment violations: Plain `2` vs. Capability `0`. Over declared word limit: **`4/6` (`67%`)**.
- **Headline limitations:** Free/lite models only; `n=1` on non-probe cases (same-arm spread reached 2 traps in probes); `40%` over declared word limit on the latest model; independent blind reviews and PRs adding eval cases are welcome.

## How It Differs

- **Technical B2B product-engineering focus:** Built for the customer ↔ sales ↔ R&D bridge (4-bucket evidence, commitment-trap checks, EARS + traceability, vertical R&D tickets, adversarial AI evals).
- **Capped at 10 Core + 5 Optional:** Avoids the token bloat and trigger collisions of 60–100-item collections.
- **Provenance, tests, and public evals:** Automated license/pinning validation, 40-test CI across Windows/macOS/Linux, and public self-reviewed evals. *(Note: `konglong87/superPM` is a different project with a similar name; not affiliated.)*

## Name Collisions & Companion Tools

- Generic names (e.g. `critical-review`) are intentional. `ai-pm install` never overwrites unmanaged folders without `--force`; with `npx skills`, use `--rename`.
- **Optional companion (never auto-fetched):** Install [`cathrynlavery/diagram-design`](https://github.com/cathrynlavery/diagram-design) (MIT) if you want editorial HTML/SVG/PNG visuals alongside inline Mermaid in `solution-architecture` and `presentation-storyline`.

## Privacy & Known Limitations

- **Local tools, your own AI:** `ai-pm` never calls external AI or cloud services and collects no telemetry. Your agent sends prompts to its configured model provider — follow your organisation's data approval rules.
- **Limitations:** 2 Core capabilities are `approved` (self-reviewed); the remaining 13 are `candidate` status pending full eval coverage and independent review; no document-reading CLI yet; not a PM database or SaaS tracker.

## Contributing & License

Licensed under **Apache-2.0** ([LICENSE](LICENSE), [NOTICE](NOTICE), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)). Contributions require DCO sign-off ([CONTRIBUTING.md](CONTRIBUTING.md)); report vulnerabilities privately via [SECURITY.md](SECURITY.md).
