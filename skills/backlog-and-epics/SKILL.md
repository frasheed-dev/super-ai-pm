---
name: backlog-and-epics
description: "Slice requirements, an SRS/PRD, an architecture plan, or prototype handoff notes into vertical, R&D-ready epics and tracker tickets for Jira, Linear, or GitHub Issues ('break this spec into tickets/issues', 'create an actionable engineering backlog', 'turn this prototype into sprint stories'). Enforces end-to-end vertical slices, risk-first spikes, binary acceptance criteria, and zero monolith tickets."
license: Apache-2.0
---

# backlog-and-epics

Convert approved requirements or a validated prototype into **vertical, independently testable R&D epics and tickets** — never horizontal layer tasks (*"build DB"*, *"build UI"*) that hide integration risk until the end.

## When to use / when not to use

- **Use** when breaking an SRS/PRD, technical plan, or prototype handoff into epics, vertical stories, and copy-pasteable tickets (Jira, Linear, GitHub Issues, or Markdown).
- **Do not use** to author missing requirements from scratch first (use `srs-and-requirements`), to decide quarterly capacity cuts across competing initiatives (use `roadmap-and-release-planning`), or to compare system architecture options (use `solution-architecture`).

## Inputs

Ask for what is missing; **never invent** story points, team velocity, headcount, or delivery dates:

1. **Source spec or handoff** — SRS/PRD, ADR, or prototype handoff notes.
2. **Tracker format (optional)** — GitHub Issues, Linear, Jira, or Markdown table/cards.
3. **Dependencies & constraints** — feature-flag strategy, external team interfaces, or compliance gates.

## Procedure

1. **Define 1–3 Outcome Epics:**
   - Name each epic by the **verifiable user/system capability unlocked** and state its **Definition of Done** (including observability/rollout gate), not a code layer.
2. **Slice Vertically & Sequence Riskiest Unknowns First:**
   - Every story must cut end-to-end through the needed layers to produce a demoable, testable increment (e.g., *dry-run validation on 1 CSV row end-to-end* before *batch async worker + progress UI*).
   - If a foundational enabling task is unavoidable (schema migration, feature flag), keep it minimal and name the exact vertical ticket it unblocks.
   - Sequence **highest-risk unknowns and external contract checks first** using time-boxed `[SPIKE]` tickets before UI polish.
3. **Apply INVEST + Definition-of-Ready to Every Ticket:**
   - **Title:** imperative verb + concrete outcome.
   - **Traces to:** upstream `REQ-xxx` / `NFR-xxx` / handoff item.
   - **Size:** `XS / S / M` only — **split any `L` or `XL` scope** into smaller vertical increments.
   - **Dependencies & Risk:** explicit upstream ticket IDs, cross-team contracts, or `[SPIKE]` time-box.
   - **Acceptance Criteria:** 2–4 binary pass/fail checks covering both happy path and key failure/edge case (`Given / When / Then` or exact test assertion).
4. **Quarantine Blocked Work:**
   - Explicitly flag any ticket blocked by an unresolved `[TBD]`, missing API schema, or legal/security sign-off so R&D never pulls blocked tickets into a sprint.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep crisp and tracker-ready (**under 850 words**):

1. **Epic Outcomes & Risk-First Execution Order** (critical path + why sequenced this way)
2. **Vertical Ticket Backlog** (`ID | Title | Traces To | Size [XS/S/M] | Depends On | Binary Acceptance Criteria`)
3. **Pre-Sprint Blockers & Open Decisions** (items that must be resolved before R&D starts specific tickets, with owner)

## What stays yours

- Confirming sizing, sequencing, and team ownership with the engineering lead.
- Assigning sprint dates, points, or release commitments (never auto-promised by this capability).
- Creating or syncing the final tickets in your issue tracker.

## Checks

- [ ] Tickets are vertical, end-to-end testable slices — zero horizontal layer dumps and zero `L`/`XL` monoliths.
- [ ] Riskiest technical or external-contract unknowns appear first (marked `[SPIKE]` where needed).
- [ ] Every ticket includes binary pass/fail acceptance criteria (including error/edge handling) and requirement traceability.
- [ ] Blocked items and unresolved `[TBD]`s are quarantined upfront; zero invented velocity or delivery dates.
