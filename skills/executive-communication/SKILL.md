---
name: executive-communication
description: "Write a crisp 1-page executive summary, VP/leadership status update, escalation memo, or feature-impact readout ('brief my VP on this slip or decision', 'turn these messy project notes into a leadership update', 'draft an executive escalation'). Leads with the bottom-line answer, honest RAG status, 3 outcome pillars, and a binary time-bound decision ask."
license: Apache-2.0
---

# executive-communication

Write **one-page, answer-first executive briefs** that surface decisions, honest status, customer/business impact, and R&D execution proof in under 60 seconds of reading — never chronological activity diaries or buried asks.

## When to use / when not to use

- **Use** when drafting an executive summary, VP/C-level status readout, leadership escalation memo, decision brief for senior management, or feature-impact summary.
- **Do not use** for external customer updates or multi-audience account call prep (use `customer-engagement`), for multi-slide presentation outlines (use `presentation-storyline` if installed), for full quarterly capacity sequencing (use `roadmap-and-release-planning`), or to red-team a weak plan first (use `critical-review`).

## Inputs

Ask for what is missing; **never invent** ARR/revenue figures, percentages, customer quotes, dates, or status colors:

1. **Reader & objective** — who is reading (VP Eng, VP Product, GM, CFO, Exec Staff) and whether you need them to **Decide**, **Approve**, **Unblock**, or **Note (FYI)**.
2. **Verified facts & risks** — real delivery status (`Green / Yellow / Red`), shipped proof, customer/revenue stakes, and what breaks or slips under each option.
3. **Decision deadline** — exact date/time by which inaction causes a concrete consequence.

## Procedure

1. **Put the Bottom Line Up Front (First 3 Lines):**
   - State immediately: (a) **Honest Status** (`Green / Yellow / Red` — never report "watermelon" Green/Yellow when a hard deadline or key account is at critical risk), (b) the **headline outcome or recommended option**, and (c) the **exact binary/concrete ask, decision owner, and deadline** (or `FYI — no action required`).
2. **Organise Evidence into 3 Outcome Pillars (Not a Work Diary):**
   - **Business & Customer Stakes:** verified account/revenue impact, contractual or compliance exposure, or user outcome achieved.
   - **R&D Execution & Ground Truth:** what is proven/shipped vs what is blocked and why (plain English, zero internal ticket noise).
   - **Trade-Offs & Risk Mitigation:** explicit cost of each option — including what slips if leadership picks the expedited path — plus owner-assigned mitigation.
3. **Make the Decision Frictionless:**
   - If asking for a decision, compare **2–3 concrete options** (marking one **Recommended**) with clear cost/impact trade-offs and state the default consequence if no decision arrives by the deadline.
4. **Edit Ruthlessly for a 60-Second Scan:**
   - Strip defensive chronological backstory, internal PR/Jira IDs, and vague asks (*"thoughts?"*, *"seeking alignment"*).

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

Strictly **under 450 words** total (max 2–3 tight bullets per pillar):

1. **BLUF Header** (`Status [Green/Yellow/Red]` · **Recommendation** · **Decision / Unblock Requested + Owner + Deadline**)
2. **3-Pillar Situation & Impact** (Business/Customer Stakes · Execution Ground Truth · Risks & Displaced Work)
3. **Decision Options Table** *(include when a decision/approval is needed: `Option | Outcome | Cost / What Slips`)*
4. **Next Verified Checkpoint** (1 line: owner + confirmed checkpoint)

## What stays yours

- Verifying every financial number, customer stake, status color, and deadline before sending.
- Judging organisational tone and what sensitive context should be briefed live 1:1 first (see `stakeholder-alignment` if installed).
- Owning the recommendation and executing the committed follow-up.

## Checks

- [ ] A time-starved executive gets the honest status, recommendation, and exact ask/deadline in the **first 3 lines**.
- [ ] Status color matches actual risk severity (zero "watermelon" reporting).
- [ ] Framed around business impact, trade-offs, and displaced work — zero chronological task logs or internal ticket IDs.
- [ ] Strictly under 450 words with zero invented numbers, quotes, or dates.
