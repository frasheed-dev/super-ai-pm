---
name: backlog-and-epics
description: "Break an SRS, PRD, or prototype handoff into vertical, R&D-ready epics and tracker tickets (Jira, Linear, GitHub Issues) with INVEST checks, verifiable acceptance criteria, dependencies, and risk flags. Use when turning approved requirements or a prototype into an actionable engineering backlog."
license: Apache-2.0
---

# backlog-and-epics

Convert requirements or a validated prototype into **vertical, independently testable R&D tickets** — never vague horizontal layers ("build DB", "build UI") that block integration until the end.

## When to use / when not to use

- **Use** when slicing an approved SRS/PRD or prototype handoff into epics, vertical user/system stories, and tracker-ready tickets for R&D teams.
- **Do not use** to write the underlying requirements first (use `srs-and-requirements`), to decide quarterly roadmap trade-offs (use `roadmap-and-release-planning`), or to design system architecture (use `solution-architecture`).

## Inputs

Ask for what is missing; **never invent** story points, team velocity, or engineering estimates:

1. **Source artifact** — SRS/PRD, prototype handoff notes, or architecture doc.
2. **Target tracker conventions (optional)** — Jira, Linear, GitHub Issues, or plain Markdown.
3. **Constraints** — hard milestone dates, cross-team dependencies, or release gates.

## Procedure

1. **Group into 1–3 Outcome Epics:**
   - Each epic states a verifiable milestone outcome and its **Definition of Done** (not just a component name).
2. **Slice Vertically (Never Horizontally):**
   - Prefer thin end-to-end slices that deliver observable, testable behavior over "backend-only / frontend-only" tickets.
   - If a pure enabling/infrastructure ticket is unavoidable (e.g., schema migration or feature flag), state the exact downstream vertical ticket it unblocks.
   - Sequence **riskiest / highest-unknown tickets first** (spikes or contract tests before UI polish).
3. **Apply INVEST + Definition-of-Ready per Ticket:**
   Every ticket must contain:
   - **Title:** imperative verb + clear outcome (`Add HMAC signature verification to webhook receiver`).
   - **Traces to:** `REQ-xxx` / `NFR-xxx` (or prototype handoff item).
   - **Acceptance Criteria:** 2–4 binary pass/fail checks (`Given / When / Then` or explicit command/test verification).
   - **Dependencies & Risk Flag:** explicit upstream blocker or external-team handoff; mark `[SPIKE]` if time-boxed discovery is required first.
   - **Rough Size:** `XS / S / M` only — **split any `L` or `XL` ticket** before handing to R&D.
4. **Flag Missing Readiness Inputs:**
   - Call out any ticket blocked by an unresolved `[TBD]`, missing API contract, or external approval so R&D never starts blocked work.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep crisp and copy-paste ready for any tracker (**under 900 words**):

1. **Epic Summary & Sequencing Order** (showing critical path and risk-first order)
2. **Ticket Table / Cards** (`ID | Title | Traces To | Size | Dependencies | Acceptance Criteria`)
3. **Blocked / Needs-Decision Before Sprint Start** (bullet list with owner)

## What stays yours

- Confirming ticket sizing, sequencing, and ownership with the engineering lead.
- Assigning sprint dates or capacity commitments (never auto-promised by this skill).
- Importing or syncing tickets into your organisation's tracker.

## Checks

- [ ] Tickets are sliced vertically into testable increments; no `L`/`XL` monoliths remain.
- [ ] Every ticket has binary, verifiable acceptance criteria and traces back to a requirement or handoff item.
- [ ] Riskiest unknowns are sequenced first (with `[SPIKE]` labels where needed).
- [ ] No fabricated velocity, story-point commitments, or delivery dates.
