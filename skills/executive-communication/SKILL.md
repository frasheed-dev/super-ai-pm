---
name: executive-communication
description: "Draft crisp, high-visibility executive summaries, feature-impact briefs, status updates, and leadership escalation notes using the Pyramid Principle (BLUF: answer first, 3 pillars, explicit ask/decision) to communicate product leadership, R&D execution, and customer impact. Use when briefing VPs, executives, or senior leadership."
license: Apache-2.0
---

# executive-communication

Write **one-page, answer-first executive briefs** that surface decisions, trade-offs, R&D execution proof, and customer impact — never chronological activity logs or buried asks.

## When to use / when not to use

- **Use** when writing an executive summary, VP/C-level status update, feature-impact brief, promotion/visibility readout, or leadership escalation memo.
- **Do not use** for customer-facing updates or multi-audience account briefs (use `customer-engagement`), for full quarterly roadmap sequencing (use `roadmap-and-release-planning`), or to stress-test a flawed plan first (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** revenue numbers, customer quotes, dates, or status colors:

1. **Audience & goal** — who is reading (VP Eng, VP Product, GM, Exec Staff) and what you want from them (**Inform**, **Approve**, **Unblock**, or **Decide**).
2. **Core facts** — current status (`Green / Yellow / Red`), verified milestones/metrics, customer proof, and key risks or trade-offs.
3. **Deadline** — when any decision or unblock is needed.

## Procedure

1. **Lead with the Bottom Line Up Front (Minto Pyramid Principle):**
   - First 2–3 sentences must state: (a) the headline outcome or recommendation, (b) current status (`Green / Yellow / Red`), and (c) the **exact decision or action requested** (with owner and deadline). If it is FYI-only, say `FYI — no decision needed` in line 1.
2. **Support with at Most 3 Sharp Pillars:**
   - Structure evidence around **outcomes and impact**, never a diary of tasks:
     - **Customer / Business Impact:** verified customer adoption, deal/renewal impact, or problem solved.
     - **Execution & R&D Proof:** concrete milestones shipped, risks retired, or cross-team alignment achieved.
     - **Trade-Offs / Risks & Mitigation:** what is at risk, what is displaced, and the concrete mitigation with owner.
3. **Make Every Ask Binary and Time-Bound:**
   - Replace vague asks (*"thoughts?"*, *"alignment needed"*) with explicit choices (*"Approve Option B by Thursday 17:00 so R&D can lock Q3 scope"*).
4. **Cut ruthlessly:**
   - Strip internal implementation jargon, ticket IDs, and defensive backstory. Every sentence must earn its space for a 60-second executive scan.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Strictly **<= 1 page (under 500 words)**; max 2–3 crisp bullets per pillar:

1. **BLUF / Headline** (Status + Recommendation + Explicit Ask/Deadline)
2. **Key Impact & Evidence** (3 tight bullets: Customer/Business, Execution, Risks/Trade-Offs)
3. **Options & Decision Table** *(only if a decision is requested — 2–3 rows max)*
4. **Next Milestone** (1 line: next verified checkpoint + date only if confirmed)

## What stays yours

- Verifying every metric, customer claim, status color, and date before sending.
- Calibrating political tone and deciding what sensitive context belongs verbally vs. in writing.
- Owning the final recommendation and any executive commitment.

## Checks

- [ ] A busy executive gets the full point and required decision in the **first 3 lines** (under 15 seconds).
- [ ] Framed around **outcomes, customer impact, and execution proof** — not an activity diary.
- [ ] Status (`Green / Yellow / Red`) matches the stated risks (no "watermelon" green-outside/red-inside reporting).
- [ ] Under 400 words; zero invented metrics or unverified claims.
