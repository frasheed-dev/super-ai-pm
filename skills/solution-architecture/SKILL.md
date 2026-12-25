---
name: solution-architecture
description: "Compare technical architecture options and frame build-vs-buy or system-design decisions ('should we use built-in DB search or a separate search service?', 'webhooks vs polling vs queues?', 'Cloud Run vs Modal vs Render?', 'frame the technical decision for Friday'). Audits trust/ACL/residency boundaries, scale and pricing-meter traps, interface contracts, failure modes, inline Mermaid diagrams, and a lightweight ADR."
license: Apache-2.0
---

# solution-architecture

Produce decision-ready system architecture comparisons, boundary/ACL audits, failure-mode tables, and lightweight ADRs for R&D and technical design reviews.

## When to use / when not to use

- **Use** whenever engineering or product must choose between technical approaches (built-in vs external service, sync vs async, build vs vendor, hosting/runtime trade-offs), define system/data boundaries, or write an Architecture Decision Record (ADR).
- **Do not use** to write granular functional requirements (use `srs-and-requirements`), to design an AI model's evaluation rubric first (use `ai-feature-spec`), to slice work into sprint tickets (use `backlog-and-epics`), or to code a quick demo spike (use `prototype-building`).

## Inputs

Ask for what is missing; **never invent** existing infrastructure, SLAs, query/traffic volumes, or compliance certifications:

1. **Decision & candidate approaches** — what technical problem is being solved and which options are on the table.
2. **Scale, security & residency drivers** — current measured baseline vs projected growth, authorization/ACL rules, latency needs, and data-residency boundaries (e.g., EU vs US).
3. **Operational & cost constraints** — team ownership, existing stack, vendor pricing model, and reversal cost.

## Procedure

1. **Audit Boundaries, Authorization & Scale Realism First:**
   - Map external actors, owned services, and third-party vendors at the **C4 Context/Container** level.
   - Explicitly check **permission/ACL enforcement** across boundaries (e.g., per-user or row-level ACL sync lag if data leaves the primary database) and **data residency / DPA guarantees** (never trust vague vendor marketing slides like *"global multi-region"* without contractual pinning).
   - Compare **measured current volume/growth** against unverified sales/stakeholder projections, and flag **vendor pricing-meter traps** (per-query, type-ahead, egress, or seat multipliers when usage is unestimated).
2. **Compare 2–3 Genuinely Distinct Options:**
   - Always include a **boring / minimal-new-infrastructure baseline** (leveraging the existing DB/stack) alongside separate-service or vendor options, plus a phased path if appropriate (e.g., ship boring option now with an explicit scale trigger to migrate later).
   - Compare on: ACL/security consistency, residency compliance, operational & sync complexity, cost predictability, and reversibility.
3. **Specify Interface Contracts & Top 3 Failure Modes:**
   - Define boundary contracts (sync vs async, auth/ACL propagation, idempotency, retry/backpressure).
   - List the **top 3 failure modes** (external service outage, permission/index sync drift, traffic/cost spike) and exact degraded/fallback behaviour.
4. **Emit Diagrams with Graceful Degradation:**
   - **Default:** Include a clean, syntactically valid **Mermaid** diagram (`flowchart` or `sequenceDiagram`) inline in Markdown.
   - **Optional editorial visuals:** If the user asks for publication/slide-grade PNG/SVG visuals and `diagram-design` or `sketchcast` is installed, hand off the approved structure; if not installed, keep inline Mermaid and mention `cathrynlavery/diagram-design` — **never fetch external capabilities at runtime**.
5. **Write a Concise ADR & R&D Verification List:**
   - Context -> Recommended Decision (and migration trigger) -> Rejected/Deferred Options -> Must-Verify Questions before locking the choice.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep concise and reviewable (**under 800 words** of prose, excluding the Mermaid code block):

1. **Recommended Decision & ADR Summary** (recommendation, why, rejected/deferred options, and explicit re-evaluation trigger)
2. **Boundary, ACL, Residency & Cost-Model Audit** (surfacing unverified scale claims, vendor gaps, and meter risks)
3. **System Diagram** (inline Mermaid showing trust/data boundaries)
4. **Interface & Failure-Mode Table** (`Boundary | Contract & Auth/ACL | Owner | Failure / Fallback Behavior`)
5. **Open Questions Before Final Sign-Off** (max 5 concrete checks for R&D / Security / Vendor)

## What stays yours

- Confirming measured traffic baselines, security/DPA terms, and SLA requirements with R&D, Legal, and Security.
- Approving final architecture ownership and vendor spend before committing delivery dates.
- Reviewing diagrams before external customer distribution.

## Checks

- [ ] Includes a low-change / existing-stack baseline option alongside new-service or vendor options.
- [ ] Explicitly checks authorization/ACL consistency, data residency, unverified scale projections, and pricing-meter risks.
- [ ] Inline Mermaid diagram is valid, readable, and matches the prose boundaries.
- [ ] Zero invented SLAs, query volumes, latency benchmarks, or vendor compliance claims.
