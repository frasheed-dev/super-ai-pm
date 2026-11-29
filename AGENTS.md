# AGENTS.md — Repository Rules for super-pm

Read the project architecture, milestone, and catalogue docs before making architectural or scope changes. Do not commit internal planning, governance, or personal workspace notes (such as an outer `.docs/` folder) into this repository.

## Boundaries

- **This repository is public (or prepared for public release).** Never commit confidential, employer-specific, customer-specific, or person-specific information, internal URLs, credentials, or private operating notes.
- **Fictional examples only.** Every scenario, company, person, metric, and worked example must be invented from scratch.
- **Generic, reusable methods only.** Product data (customers, feedback, roadmaps, decisions, meeting notes) belongs in the user's workspace or tracker, never in this repo.

## Licensing and Provenance

- Original content and tools are licensed under **Apache-2.0**.
- Permitted inbound licenses for adapted/adopted skill text: MIT, BSD-2/3, ISC, Apache-2.0, CC0, Unlicense (CC-BY-4.0 for reference docs only).
- Excluded: GPL/LGPL/AGPL, CC-BY-NC/ND/NC-SA, and unlicensed repos (reference-only at most).
- Articles, books, and talks are **ideas only** (`inspired`); never commit raw article text and never copy wording. Fetched or converted material lives only in gitignored `.cache/`.
- Every shipped skill must be registered in `registry/registry.json` with accurate provenance and license notices.

## Engineering and Milestone Discipline

- **Work one milestone at a time.** Do not build M1+ tools or skills ahead of the current milestone gate in `.docs/milestones.md`.
- **Evidence before expansion.** Do not build CLI tools or add skills without recorded evidence of need.
- **Local-only tools.** Tools in this repository must never call an AI model or cloud service and must collect no telemetry.
- **Validate before commit.** Run the repository validator and secret scanner (`gitleaks`) once established in M1 before committing or pushing.
