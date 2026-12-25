---
name: presentation-storyline
description: "Outline a persuasive slide deck, executive review presentation, customer QBR/demo deck, or technical talk ('turn these notes into a 10-minute exec slide deck', 'build a slide-by-slide storyline and speaker notes', 'prepare my presentation and tough Q&A'). Structures assertion-evidence slide titles, time-fitted slide counts, honest metric pairings, visual specs, and grounded Q&A."
license: Apache-2.0
---

# presentation-storyline

Build a **persuasive, time-fitted assertion-evidence slide storyline** before opening PowerPoint or Slides — every slide title states one proven takeaway backed by an honest visual, never a generic topic header over a wall of bullets.

## When to use / when not to use

- **Use** when structuring a multi-slide presentation for an executive/board review, budget ask, customer QBR/demo, product launch, or conference/technical talk.
- **Do not use** for a 1-page written memo or email update (use `executive-communication`), for a single-account escalation brief (use `customer-engagement`), or for deep system-architecture ADRs (use `solution-architecture`).

## Inputs

Ask for what is missing; **never invent** SLA credits, refund dollar amounts, percentages, roadmap dates, or customer quotes:

1. **Audience, time & decision ask** — who is in the room (e.g., CEO, CFO, VP Eng, customer), exact minutes allotted, and the exact approval/budget/action requested.
2. **Verified facts & metrics** — outcomes, misses, incidents, root causes, and cost figures present in the notes.
3. **Audience boundary** — internal leadership vs external/customer-safe (zero unapproved dates or internal names).

## Procedure

1. **Lock the 4-Sentence Narrative Spine & Calibrate Slide Count to Time:**
   - Write **Situation -> Complication (honest miss/problem) -> Resolution -> Explicit Ask** in 4 sentences. Lead candidly with any missed target (never bury a missed SLA or outage on slide 6).
   - Size the deck strictly to allotted talk time (**~1 slide per 2–2.5 minutes**, leaving time for Q&A — e.g., **4–5 slides max for a 10-minute exec review**).
2. **Write Full-Sentence Assertion Titles & Honest Metric Pairings:**
   - Every slide title must be a **complete, evidence-backed claim** (*"Q3 missed our 99.95% SLA despite 30% fewer incidents because SEV-1 duration doubled"*), never a label (*"Q3 Reliability Overview"*).
   - **Never cherry-pick misleading metrics:** always pair volume improvements with severity/impact movements right beside them.
   - Cap each slide body at **1 concrete visual spec + <= 3 proof points**, moving spoken context into concise **Speaker Notes** (<= 55 words/slide).
3. **Specify Visuals with Graceful Degradation:**
   - Define the exact chart/diagram per slide (or inline Mermaid sketch). If editorial PNG/SVG visuals or animated explainers are requested and `diagram-design` or `sketchcast` is installed, hand off the slide visual spec; otherwise keep clean text/Mermaid specs and mention `cathrynlavery/diagram-design` — **never fetch external capabilities at runtime**.
4. **Prepare Tough Q&A Without Inventing Numbers (HARD RULE):**
   - Anticipate the top 3 hardest stakeholder questions (e.g., CFO ROI/cost challenge, VP Eng delivery risk).
   - **Zero-fabrication rule in Q&A & Speaker Notes:** Use **only** dollar figures, percentages, and timelines present in the input. If an answer depends on an unprovided number (e.g., exact SLA credit payout or vendor refund), write **`[confirm exact figure with Finance/Eng before presenting]`** — never estimate or invent a number.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Keep crisp and rehearsal-ready (**under 750 words**):

1. **4-Sentence Narrative Spine, Slide Budget & Explicit Ask**
2. **Slide-by-Slide Storyline Table** (`Slide # | Full-Sentence Assertion Title | Visual / Proof Spec | Concise Speaker Notes`)
3. **Prepared Tough Q&A** (3 sharpest executive/customer objections + grounded answers with `[confirm exact figure...]` placeholders wherever data wasn't supplied)

## What stays yours

- Confirming every metric, financial figure, and `[confirm...]` placeholder before presenting.
- Enforcing external customer-safe rules (zero unapproved dates or other customers' names).
- Building the final deck in your organisation's slide template or visual tool.

## Checks

- [ ] Slide count fits the allotted minutes (e.g., 4–5 slides for a 10-minute review) and leads honestly with any missed target + explicit ask.
- [ ] Every slide title is a **full-sentence assertion**, never a generic topic label, and counter-metrics (volume vs severity) are shown side-by-side.
- [ ] **Zero invented dollar amounts, refund figures, percentages, or dates** appear anywhere — including Tough Q&A and Speaker Notes.
- [ ] External/customer decks contain zero unapproved delivery dates or internal confidential details.
