---
name: presentation-storyline
description: "Structure executive reviews, customer demos, and conference talks into an assertion-evidence slide storyline with concise speaker notes and visual specifications (optional handoff to `diagram-design` if installed). Use when building a slide deck outline or narrative arc."
license: Apache-2.0
---

# presentation-storyline

Build a **persuasive, assertion-evidence slide storyline** before opening PowerPoint or Slides — every slide makes one concrete point backed by visual proof, not a wall of bullet points.

## When to use / when not to use

- **Use** when planning a multi-slide deck for an executive review, customer QBR/demo, product launch, or conference talk (narrative arc, slide-by-slide outline, speaker notes, visual briefs).
- **Do not use** for a 1-page written executive memo (use `executive-communication`), for a single customer escalation brief (use `customer-engagement`), or for system architecture ADRs (use `solution-architecture`).

## Inputs

Ask for what is missing; **never invent** customer metrics, roadmap dates, or quotes:

1. **Audience & goal** — who is in the room, how much time you have, and what you want them to **decide, approve, or do** after the talk.
2. **Core content / evidence** — verified facts, product demo flow, trade-offs, or customer proof points.
3. **Constraints** — slide limit, external/customer-safe rules (no internal dates or confidential data).

## Procedure

1. **Lock the Spine First (Situation → Complication → Resolution → Ask):**
   - Write the entire presentation as a **4-sentence narrative arc** before designing individual slides. If the 4 sentences don't persuade, slides won't save it.
2. **Design Slide-by-Slide Using Assertion-Evidence Titles:**
   - Every slide title must be a **complete takeaway assertion** (e.g., *"60-second polling fixes lag immediately without slipping Q2 residency"*), never a generic topic label (*"Roadmap Update"*).
   - Cap each slide at **1 core visual or 3 short evidence points** — move narrative detail into **Speaker Notes** (<= 60 words/slide).
   - Target roughly **1 slide per 1.5–2 minutes** of talk time.
3. **Specify Visuals with Graceful Degradation:**
   - For diagrams, charts, or architecture visuals, describe the exact visual or provide a compact Mermaid sketch.
   - If the optional `diagram-design` companion is installed and the user wants editorial HTML/SVG/PNG slides/diagrams, hand off the visual specs to `diagram-design`. Otherwise keep text/Mermaid specs and mention the optional companion (`cathrynlavery/diagram-design`) — **never fetch external skills at runtime**.
4. **Enforce Audience Safety:**
   - If the deck is external/customer-facing, strip all unapproved delivery dates, internal capacity numbers, and other customers' names.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep scannable (**under 800 words**):

1. **4-Sentence Narrative Spine & Target Ask**
2. **Slide-by-Slide Storyline Table** (`# | Assertion Title | Visual / Proof on Slide | Speaker Notes (key point)`)
3. **Anticipated Tough Q&A** (top 3 likely audience questions + crisp answers)

## What stays yours

- Verifying every metric, quote, and customer-safe boundary before presenting.
- Approving any external date or commitment shown on a slide.
- Assembling the final slides in your organisation's template.

## Checks

- [ ] Every slide title states a concrete **assertion**, not a generic topic header.
- [ ] Slide count fits the allotted presentation time without rushing.
- [ ] Zero unapproved dates, internal politics, or invented metrics appear in customer-facing decks.
- [ ] Top 3 tough Q&A objections are anticipated with grounded answers.
