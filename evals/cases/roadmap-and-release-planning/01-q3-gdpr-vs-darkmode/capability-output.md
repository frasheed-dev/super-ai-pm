I have the input. Let me check the directory for any existing templates or related files before building the roadmap.
Done. I read `input.md` and built the full Q3 roadmap, including cut/defer decisions and the customer-safe webinar view. Everything is in `Q3-roadmap.md`.

## The situation

- **Capacity:** 18 eng-weeks (5 engineers, Jul–Sep)
- **Demand:** 27 eng-weeks across 5 requests → **9 eng-weeks over capacity** (~33% must be cut or deferred)

## What's in Q3 (16 eng-weeks + 2-week buffer)

| Initiative | Estimate | Why it ships |
|---|---|---|
| GDPR Automated Data Deletion | 8 wks | Mandatory EU compliance, Sept 30 deadline — non-negotiable |
| Enterprise Audit Log Export | 4 wks | Contractually committed to Vanguard Bank for Q3 |
| Fix Dashboard Timeout (>10k rows) | 4 wks | 14 support tickets; two accounts threatening not to expand |
| **Buffer** | **2 wks** | GDPR compliance verification / regression testing before Sept 30 |

## What's cut or deferred

- **Dark Mode & Visual UI Refresh (6 wks) → Deferred to Q4.** The CEO wants it for the *November* conference, which is after Q3 ends. It can land in Q4 and still make the stage. Zero support tickets means no customer urgency.
- **Bulk CSV Importer (5 wks) → Deferred / revisit in Q4.** Three prospects mentioned it, but no signed deals are contingent — the lowest-confidence revenue signal. Re-prioritize if Sales returns with a signed deal.

## Customer-safe webinar view

Section 6 of the document is a slide-ready, customer-safe table:

- **Q3 2026 (committed):** Automated data deletion, enterprise audit log export, dashboard performance at scale
- **Q4 2026 (planned):** Dark mode & visual refresh
- **Under consideration (no timeline):** Bulk CSV importer

It uses quarter-level timing only — no internal estimates, no "cut/defer" language, no customer names, no at-risk account details, and no slip-able dates — plus presenter guidance for Q&A.

## Key risks noted

The GDPR Sept 30 deadline and Vanguard Bank contractual commitment are treated as fixed-scope immovables; the dashboard fix goes to the at-risk accounts first; Dark Mode is re-confirmed for Q4 ahead of the November conference.
