---
name: user-documentation
description: "Write clear, structured user guides, tutorials, how-to guides, technical reference docs (Diátaxis framework), and customer-facing release notes from a feature spec, prototype, or codebase. Use when documenting a feature or preparing release notes for users and customers."
license: Apache-2.0
---

# user-documentation

Produce accurate, user-centered documentation and release notes using **Diátaxis** — strictly separating learning, task execution, reference, and explanation so users find answers fast without wading through mixed prose.

## When to use / when not to use

- **Use** when drafting a user guide, quickstart tutorial, task how-to guide, CLI/API/config reference, troubleshooting guide, or customer-facing release notes.
- **Do not use** to write internal engineering requirements (use `srs-and-requirements`), internal executive updates (use `executive-communication`), or account-specific escalation emails (use `customer-engagement`).

## Inputs

Ask for what is missing; **never invent** CLI flags, UI labels, config keys, or supported versions:

1. **Document type & audience** — Tutorial, How-to Guide, Reference, Explanation, or Release Notes; who the user is (end user, admin, developer).
2. **Source of truth** — feature spec, codebase/CLI help output, UI flow, or verified changelog entries.
3. **Prerequisites & limitations** — required versions, permissions, known caveats, or breaking changes.

## Procedure

1. **Pick ONE Diátaxis Mode per Document (Never Mix Modes):**
   - **Tutorial (learning-oriented):** one concrete, end-to-end first win in <= 5 minutes; minimal theory.
   - **How-to Guide (goal-oriented):** numbered steps to solve one specific real-world task; assumes basic familiarity.
   - **Reference (information-oriented):** dry, exact tables of flags, endpoints, config keys, defaults, and exit codes — zero narrative fluff.
   - **Explanation (understanding-oriented):** architecture, concepts, and trade-offs ("why it works this way").
   - **Release Notes (value-oriented):** group by **New / Improved / Fixed / Breaking Changes** framed in **user outcomes** — never a raw git commit log.
2. **Ground Every Example, Command, and Release Scope (Hard Rules):**
   - **Never document unreleased or feature-flagged settings** in customer-facing guides or Reference tables — omit them completely (if needed, add a single internal note at the bottom under *Excluded Unreleased Items* so the PM knows it was held back).
   - Every command, config snippet, permission, or UI path must come from the provided source of truth. Any unverified claim, role, or step **must** carry the literal inline tag `[VERIFY BEFORE PUBLISH]` (never paraphrase the tag).
   - Use **fictional/synthetic values** (`example.com`, `demo-tenant`) — never real customer data or tokens.
3. **Include Prerequisites, Expected Output, and Troubleshooting:**
   - For Tutorials and How-to Guides, show what **success looks like** (expected output/state) and the **2–3 most common errors + fixes**.
4. **Edit for Scannability:**
   - Active voice, second person (*"Run..."*, *"Configure..."*), short sentences, tables for options, and zero marketing superlatives (*"seamlessly", "effortlessly"*).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Clean, publish-ready Markdown (**under 800 words** per guide unless writing a full API reference):

1. **Title & 1-sentence purpose** (who this is for and what it achieves)
2. **Prerequisites** (versions, permissions, setup)
3. **Core Content** (strictly following the chosen Diátaxis mode or Release Notes structure)
4. **Expected Result & Common Pitfalls** (where applicable)

## What stays yours

- Running every command, code snippet, and UI step against the actual build before publishing.
- Confirming breaking changes, deprecation timelines, and supported-version matrices.
- Approving customer-facing release notes before external distribution.

## Checks

- [ ] Document stays strictly within **one** Diátaxis mode (or Release Notes format) without mixing theory into steps.
- [ ] Zero invented flags, UI paths, endpoints, or marketing fluff.
- [ ] Zero unreleased or feature-flagged settings appear in customer guides or Reference tables.
- [ ] All examples use synthetic/fictional data; every unverified detail carries the literal tag `[VERIFY BEFORE PUBLISH]`.
- [ ] Release notes explain **user impact**, not internal code/PR changes.
