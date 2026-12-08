I'll start by reading input.md to understand the context.
Now let me check the current directory for any other context files.
Only `input.md` exists. I have everything I need. Let me analyze the constraints and build the roadmap.

**Analysis:**
- Capacity: 18 eng-weeks (Q3)
- Requested: 8 + 4 + 6 + 5 + 4 = 27 eng-weeks → **9 weeks over capacity**
- Mandatory/legal: GDPR deletion (8 wks, due Sep 30) — must do
- Contractual: Audit Log Export (4 wks, Vanguard Bank Q3) — must do
- Customer pain/retention: Dashboard Timeout fix (4 wks, 14 tickets, 2 accounts threatening not to expand) — must do
- CEO preference, 0 support tickets: Dark Mode (6 wks, needed for Nov conference = Q4) → defer to Q4
- No signed deals: Bulk CSV Importer (5 wks) → defer

Committed Q3 = 16 of 18 weeks, leaving a 2-week buffer. Let me draft the full roadmap document.
Done. I read `input.md` and built the full roadmap in `roadmap_Q3.md`. Here's the summary:

## The Math
- **Capacity:** 18 eng-weeks (Q3)
- **Requested:** 27 eng-weeks → **9 weeks over capacity**

## Prioritization & Decisions

| Initiative | Estimate | Decision | Rationale |
|---|---|---|---|
| GDPR Automated Data Deletion | 8 wk | **COMMIT** | Mandatory EU legal deadline Sep 30 — non-negotiable |
| Enterprise Audit Log Export | 4 wk | **COMMIT** | Contractually committed for Q3 delivery |
| Dashboard Timeout Fix (>10k rows) | 4 wk | **COMMIT** | 14 support tickets; 2 enterprise accounts threatening not to expand |
| Dark Mode & Visual UI Refresh | 6 wk | **DEFER to Q4** | Needed for November conference (Q4); 0 support tickets in 6 months |
| Bulk CSV Importer | 5 wk | **DEFER** | No signed deals contingent; unclosed prospect interest only |

**Q3 commit plan:** 16 of 18 weeks, leaving a 2-week buffer for slip/contingency.

## Customer-Safe Webinar View
Drafted a public-facing "Now / Next / Later" slide (Trust, Performance, and Control theme) that:
- Includes GDPR data deletion, dashboard performance at scale, and audit log export under "Now (shipping Q3)"
- Places Dark Mode and Bulk CSV Import under "Next (Q4)"
- Omits customer names (e.g., Vanguard Bank), internal drivers (CEO preference, Sales VP escalation), engineering estimates, and firm dates on uncommitted features

All of this is in `roadmap_Q3.md`, ready to copy into your webinar slide deck.
