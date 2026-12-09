---
name: srs-and-requirements
description: "Write unambiguous technical Software Requirements Specifications (SRS / PRD) using EARS syntax (Ubiquitous, Event-driven, State-driven, Optional, Unwanted-behavior), explicit non-functional requirements, out-of-scope boundaries, and a traceable Acceptance & Verification Test Matrix. Use when turning a validated idea or prototype into build-ready engineering requirements and test criteria."
license: Apache-2.0
---

# srs-and-requirements

Turn a validated concept or prototype into **unambiguous, testable technical requirements** paired with an acceptance and verification test matrix — zero vague adjectives, zero hidden edge cases.

## When to use / when not to use

- **Use** when writing a Software Requirements Specification (SRS), technical PRD, acceptance criteria, non-functional requirements (NFRs), and verification/test matrix for R&D implementation.
- **Do not use** for AI-model evaluation specs (use `ai-feature-spec` first), to compare system architectures (use `solution-architecture`), to split work into tracker tickets (use `backlog-and-epics`), or to red-team an unvalidated strategy (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** performance targets, legal standards, or error budgets:

1. **Feature goal & context** — problem solved, target users/systems, and any prototype findings or architecture constraints.
2. **Scope boundaries** — what is explicitly **in** vs. **out** of this release.
3. **Constraints** — safety, regulatory, latency, platform, or backward-compatibility requirements.

## Procedure

1. **Lock Scope & Non-Goals first:**
   - State the feature outcome in 2 sentences and list **3–5 explicit Non-Goals** so engineering and stakeholders share the exact boundary.
2. **Write Functional Requirements in EARS Syntax (Alistair Mavin):**
   Assign stable IDs (`REQ-001`, `REQ-002`, ...) using the five canonical EARS patterns:
   - **Ubiquitous:** `The <system> shall <response>.`
   - **Event-driven:** `When <trigger>, the <system> shall <response>.`
   - **State-driven:** `While <state>, the <system> shall <response>.`
   - **Optional feature:** `Where <feature is enabled>, the <system> shall <response>.`
   - **Unwanted behavior (mandatory — never skip!):** `If <fault/invalid input>, then the <system> shall <safe response>.`
3. **Ban Untestable Words:**
   - Reject vague terms (*"fast", "intuitive", "scalable", "robust", "user-friendly", "real-time"*). Replace every one with a measurable threshold (e.g., `p95 <= 250 ms`) or mark `[TBD — owner to confirm]` instead of guessing.
4. **Specify Non-Functional Requirements (NFRs):**
   - Cover only what applies: performance/latency, reliability/recovery, security/privacy, observability/logging, compatibility/migration.
5. **Build the Traceable Acceptance & Verification Test Matrix:**
   - Every `REQ-xxx` and `NFR-xxx` must map to at least one concrete test case covering **happy path, boundary/limit, and negative/fault behavior**, plus the verification method (`Automated Unit/Integration`, `Hardware/HIL`, `Manual Acceptance`).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep tight, structured, and reviewable (**under 1,100 words** for a feature SRS; never invent NFR latency/throughput numbers — mark `TBD (owner)` — surface conflicting inputs explicitly, and cite regulatory source IDs):

1. **Goal, Scope & Explicit Non-Goals**
2. **Functional Requirements Table** (`ID | Pattern | EARS Requirement`) — must include Unwanted-Behavior rows
3. **Non-Functional Requirements** (`NFR-ID | Category | Measurable Target`)
4. **Acceptance & Verification Test Matrix** (`Test ID | Traces To | Scenario [Happy/Boundary/Fault] | Expected Result | Method`)
5. **Open Questions / TBDs** (with owner)

## What stays yours

- Confirming every measurable NFR threshold, safety/compliance rule, and `[TBD]` with R&D and QA.
- Reviewing scope and non-goals with engineering before tickets are created.
- Approving final acceptance sign-off criteria before release.

## Checks

- [ ] Every requirement uses EARS syntax with a unique `REQ-xxx` ID and active voice (`the <system> shall...`).
- [ ] Unwanted-behavior / error-handling requirements (`If <fault>, then...`) are explicitly included.
- [ ] Zero untestable adjectives (*fast, scalable, intuitive*) remain without a measurable target or `[TBD]`.
- [ ] Every requirement traces to at least one test case in the Verification Matrix.
