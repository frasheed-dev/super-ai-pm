---
name: user-documentation
description: "Write clear user guides, setup walkthroughs, quickstart tutorials, task how-to guides, CLI/API reference docs, README guides, or customer-facing release notes ('write a walkthrough or setup guide for this feature/repo', 'document this CLI/config', 'draft customer release notes from these engineering notes'). Separates doc modes cleanly, warns BEFORE irreversible steps, tags unverified UI/flags with [VERIFY BEFORE PUBLISH], and strips unreleased flags, internal codenames, and Jira/ticket IDs."
license: Apache-2.0
---

# user-documentation

Produce accurate, scannable user documentation, walkthroughs, and release notes — keeping each document focused on one user job, placing irreversible warnings *before* the user clicks, and stripping internal engineering noise.

## When to use / when not to use

- **Use** when writing a setup guide, technical walkthrough, quickstart tutorial, task how-to guide, CLI/API/config reference, README usage guide, troubleshooting section, or customer-facing release notes.
- **Do not use** to specify internal engineering requirements (use `srs-and-requirements`), to brief internal executives on project status (use `executive-communication`), or to draft a single-account escalation reply (use `customer-engagement`).

## Inputs

Ask for what is missing; **never invent** CLI flags, UI menu paths, config keys, IdP/platform support, or version numbers:

1. **Document goal & audience** — Quickstart Tutorial, Task How-To, Technical Walkthrough, Reference, or Customer Release Notes; target reader (end user, admin, developer).
2. **Ground-truth source** — codebase, CLI `--help`, verified UI steps, or engineering changelog notes.
3. **Boundaries & caveats** — tested vs untested integrations/platforms, feature-flagged items, and irreversible steps (e.g., one-time secrets).

## Procedure

1. **Choose ONE Document Mode per Guide (Never Blur Modes):**
   - **Tutorial / Quickstart:** one end-to-end first win in <= 5 minutes; zero digressions.
   - **How-To / Setup Guide:** numbered steps to complete one real task (e.g., configuring SSO), with inline pitfall guards right where mistakes happen.
   - **Reference:** exact tables of flags, config keys, defaults, types, and error codes — zero marketing prose.
   - **Explanation / Technical Walkthrough:** system mental model, data flow, and *"why it works this way"*.
   - **Customer-Facing Release Notes:** grouped by **New / Improved / Fixed / Breaking Changes** framed around **user value and required action** — never raw commit logs.
2. **Enforce Grounding, Pre-Action Warnings & External Hygiene (HARD RULES):**
   - **Warn BEFORE irreversible or trap-prone actions:** Any one-time secret display (*"Copy the Client Secret immediately before closing — it is shown only once"*), destructive step, or strict syntax trap (e.g., *"Do not add a trailing `/` to the Callback URL or login fails with `Error 400: redirect_uri_mismatch`"*) **must appear BEFORE or directly inside that exact action step** — never after the user has already clicked *Generate / Save*, and never buried only at the bottom.
   - **Strip internal engineering identifiers:** **Never** include internal project codenames (*"Project Kestrel"*), **internal Jira/tracker ticket IDs** (`AUTH-1142`, `ENG-204`), internal PR numbers, or unreleased/feature-flagged settings in customer-facing guides, Reference tables, or Release Notes (unless documenting a public open-source repo's public issue numbers when explicitly requested). If you hold back an unreleased flag, note it briefly at the very end under an `[Internal Author Note — Remove Before Publish]` line.
   - **Never claim untested third-party/platform support:** If an integration (e.g., Ping Identity) is untested, state clearly which providers *are* supported and tested rather than implying broad compatibility.
   - **Tag unverified UI/flags literally:** Every unconfirmed UI label, renamed menu, role, or flag must carry the exact literal inline tag **`[VERIFY BEFORE PUBLISH]`** (never paraphrase the tag).
   - Use **synthetic placeholder values** (`sso.example.com`, `demo-tenant`) — never real customer domains or secrets.
3. **Show Expected Verification & Top Pitfalls:**
   - Tell the reader exactly how to verify the setup worked and list 2–3 symptom -> cause -> fix rows.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Clean, publish-ready Markdown (**under 800 words** per guide unless a full multi-endpoint Reference is requested):

1. **Title, Purpose & Supported Scope** (who it's for + tested platforms/prerequisites)
2. **Core Guide or Release Notes** (one clean mode, pre-action warnings *before* trigger clicks, `[VERIFY BEFORE PUBLISH]` on unconfirmed labels, zero internal ticket IDs or codenames)
3. **Verify Success & Troubleshooting** (`Symptom / Error Code | Cause | Fix`)

## What stays yours

- Verifying every `[VERIFY BEFORE PUBLISH]` label, command, and UI path against the live release build.
- Confirming supported third-party versions, breaking changes, and deprecation dates.
- Removing any bottom `[Internal Author Note]` and approving external publication.

## Checks

- [ ] Stays strictly within **one** Diátaxis mode (or Release Notes structure) with active, fluff-free prose.
- [ ] One-time secret warnings and formatting pitfalls (with exact error symptoms) appear **before** or **at** the action step, never after clicking.
- [ ] Zero unreleased/feature-flagged items, zero internal codenames, and **zero internal Jira/ticket IDs** leak into customer-facing text or release notes.
- [ ] Untested providers/platforms are never claimed as supported, and every unverified UI/config detail carries the literal tag `[VERIFY BEFORE PUBLISH]`.
