---
name: srs-and-requirements
description: "Write unambiguous, testable engineering requirements, technical PRDs, or Software Requirements Specifications ('turn this concept or prototype into formal requirements and acceptance tests', 'write an SRS / technical spec for R&D'). Enforces unambiguous trigger-response syntax, strips untestable adjectives without inventing numbers, surfaces conflicting stakeholder inputs, preserves compliance/source IDs, and builds a 100% traceable verification matrix."
license: Apache-2.0
---

# srs-and-requirements

Turn a validated concept or prototype into **unambiguous, testable engineering requirements** with full source traceability and a verification matrix — zero vague adjectives, zero silently papered-over conflicts, and zero invented NFR numbers.

## When to use / when not to use

- **Use** when writing a technical PRD, Software Requirements Specification (SRS), acceptance criteria, non-functional requirements (NFRs), and verification/test matrix for R&D implementation.
- **Do not use** to design an AI model's evaluation dataset first (use `ai-feature-spec`), to compare system architecture options (use `solution-architecture`), to slice approved requirements into sprint tickets (use `backlog-and-epics`), or to critique an unvalidated business plan (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** latency/throughput targets, retention windows, legal clauses, or error budgets:

1. **Feature scope & upstream sources** — user/system notes, prototype findings, ticket/legal/compliance document IDs, and system boundaries.
2. **In-scope vs Out-of-scope** — what ships in this increment vs explicit non-goals.
3. **Hard constraints** — regulatory mandates, security/privacy rules, and *only* user-provided performance or platform constraints.

## Procedure

1. **Audit Inputs for Contradictions & Lock Non-Goals First (Hard Rule):**
   - Scan all stakeholder notes for **conflicting rules** (e.g., one note asks for a fixed 08:00 daily digest while another says users pick their delivery time). **Never silently reconcile a conflict by inventing a default** — flag `[CONFLICT — owner decision required]` in the requirement row and list the exact choice in *Open Conflicts & TBDs*.
   - State the feature goal in 2 sentences and list **3–5 explicit Non-Goals**.
2. **Write Functional Requirements in EARS Syntax with Upstream Source IDs:**
   Assign stable IDs (`REQ-001`, ...) and record the exact **Source ID** (e.g., `LEG-2026-114`, `SUP-904`, `Note-2` — never drop regulatory or legal reference codes!) using Alistair Mavin's five EARS patterns:
   - **Ubiquitous:** `The <system> shall <response>.`
   - **Event-driven:** `When <trigger>, the <system> shall <response>.`
   - **State-driven:** `While <state>, the <system> shall <response>.`
   - **Optional feature:** `Where <feature is enabled>, the <system> shall <response>.`
   - **Unwanted behavior (mandatory):** `If <fault, invalid input, opt-out, or dependency failure>, then the <system> shall <safe response>.`
3. **Ban Vague Adjectives — Never Invent Replacement Numbers:**
   - Strip untestable words (*"fast"*, *"real-time"*, *"scalable"*, *"intuitive"*, *"robust"*, *"seamless"*).
   - Use **only** numeric thresholds explicitly present in the user's input. Whenever the input gives no number, write **`[TBD — owner to confirm target]`** — **never** guess a millisecond latency, RPS/minute rate, retry count, or day-retention window.
4. **Specify Non-Functional Requirements (`NFR-001`, ...) with Source Traceability:**
   - Cover applicable categories (latency, throughput, reliability, security/privacy/compliance, auditability), marking any unprovided metric `[TBD — owner to confirm target]` and preserving exact regulatory/policy IDs.
5. **Build a Complete Traceable Verification Matrix:**
   - Map **every** `REQ-xxx` and `NFR-xxx` (including Unwanted-Behavior and compliance rules) to at least one concrete test (`Happy`, `Boundary`, or `Fault/Negative`) with expected result and verification method (`Automated Integration/Unit`, `Fault Injection`, `Compliance/Manual Check`).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep structured and reviewable (**under 1,050 words**):

1. **Scope & Explicit Non-Goals**
2. **Functional Requirements Table** (`ID | Pattern | Source | EARS Requirement`) — including mandatory `Unwanted` rows and any `[CONFLICT]` tags
3. **Non-Functional & Compliance Requirements** (`NFR-ID | Category | Source | Target or [TBD]`)
4. **Acceptance & Verification Test Matrix** (`Test ID | Traces To | Type [Happy/Boundary/Fault] | Expected Outcome | Method`)
5. **Open Conflicts & `[TBD]` Decisions** (explicit contradictions + missing numeric thresholds with owner)

## What stays yours

- Resolving flagged stakeholder conflicts and filling every `[TBD]` metric with R&D, Legal, and QA.
- Confirming exact regulatory interpretations and compliance sign-off.
- Approving the final SRS baseline before slicing sprint tickets.

## Checks

- [ ] Every requirement uses active EARS syntax (`the <system> shall...`), has a unique ID, and cites its upstream `Source` (preserving exact legal/ticket IDs).
- [ ] Unwanted-behavior / opt-out / failure requirements (`If..., then...`) are explicitly specified and tested.
- [ ] Zero invented latency, throughput, retry, or retention numbers — every unprovided metric says `[TBD — owner to confirm target]`.
- [ ] Conflicting stakeholder inputs are surfaced as explicit `[CONFLICT]` items, never silently resolved with a guessed default.
- [ ] Every `REQ-xxx` and `NFR-xxx` traces to at least one row in the Verification Matrix.
