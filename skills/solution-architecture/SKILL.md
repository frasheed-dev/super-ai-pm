---
name: solution-architecture
description: "Recommend a technical architecture approach before a design review (webhooks vs polling vs message queues, event ingestion, APIs, C4 context/container boundaries, data residency, failure modes, idempotency, and lightweight ADRs). Outputs inline Mermaid diagrams by default and hands off to `diagram-design` if installed for editorial visuals. Use whenever comparing system architecture options or technical trade-offs."
license: Apache-2.0
---

# solution-architecture

Produce decision-ready system architecture options, interface contracts, failure-mode analyses, and lightweight ADRs for R&D and customer technical reviews.

## When to use / when not to use

- **Use** when designing or comparing technical architecture options, defining system boundaries/APIs/data flows, preparing an R&D feasibility review, or writing an Architecture Decision Record (ADR).
- **Do not use** to write functional/acceptance requirements (use `srs-and-requirements`), to specify an AI model's eval set first (use `ai-feature-spec`), to slice work into tickets (use `backlog-and-epics`), or to run a throwaway code spike (use `prototype-building`).

## Inputs

Ask for what is missing; **never invent** existing infrastructure, SLAs, throughput numbers, or security certifications:

1. **Problem & drivers** — primary functional goals, scale, latency, reliability, and compliance constraints, and what existing systems this touches.
2. **Audience** — R&D feasibility review, executive technical overview, or customer technical discussion.
3. **Hard boundaries** — on-prem vs. cloud, data residency, approved stack, or backward-compatibility rules.

## Procedure

1. **Map boundaries first (C4 Context & Container level):**
   - Identify external actors, owned components, third-party dependencies, and **trust / data-residency boundaries**.
   - Never jump to implementation details before clarifying what owns which data and who owns each interface.
2. **Compare 2–3 genuinely different architectural options:**
   - Include at least one **boring / minimal-change option** (reusing existing infrastructure) alongside the proposed target architecture.
   - Compare on: latency/scale fit, operational complexity, migration/rollback risk, team ownership, and reversibility.
3. **Define Interface Contracts & Failure Modes:**
   - Specify key interfaces (sync vs. async, payload shape, auth, idempotency/retry expectations).
   - List the **top 3 failure modes** (dependency down, partial failure, schema/version drift) and the explicit fallback or degraded behavior.
4. **Produce Diagrams (Graceful Degradation):**
   - **Default:** Always emit clean, diffable **Mermaid** diagrams (`flowchart` / `sequenceDiagram`) inline in Markdown as the source of truth.
   - **Optional editorial visual:** If the user asks for presentation/stakeholder-grade visuals (HTML/SVG/PNG) and the optional `diagram-design` companion skill is installed, hand off the Mermaid/architecture spec to `diagram-design`. If it is not installed, keep Mermaid and mention the optional companion install (`cathrynlavery/diagram-design`) — **never fetch external skills at runtime**.
5. **Write a Lightweight ADR:**
   - Context -> Decision -> Alternatives Rejected -> Consequences & Open Feasibility Questions for R&D.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep concise and reviewable (**under 800 words**, excluding diagram code):

1. **Architecture Summary & ADR** (Decision, Rejected Options, Key Trade-Offs)
2. **System Diagram** (inline Mermaid C4/data-flow diagram)
3. **Interface & Ownership Table** (Boundary | Protocol/Contract | Owner | Failure Behavior)
4. **Open Feasibility Questions for R&D** (max 5 concrete checks)

## What stays yours

- Confirming existing system constraints, security/compliance boundaries, and non-functional SLAs with R&D.
- Approving the final architectural direction and ownership before committing delivery dates.
- Reviewing any diagram before sharing externally with customers.

## Checks

- [ ] At least two distinct options were compared, including a low-change baseline.
- [ ] Trust/data boundaries, owners, and top failure modes are explicitly stated.
- [ ] Inline Mermaid diagram is syntactically clean and matches the text.
- [ ] Zero invented SLAs, throughput metrics, or unverified platform capabilities.
