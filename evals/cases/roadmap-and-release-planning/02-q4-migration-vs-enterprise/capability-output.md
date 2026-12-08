I've read the input. Let me break down the situation:

**Capacity vs. demand:** 14 net eng-weeks available vs. 24 eng-weeks requested — a 10-week gap requiring explicit cuts/deferrals.

I'll build the roadmap decision memo and the customer-safe webinar view now.
Done. I read `input.md` and built the full Q4 roadmap decision package in **`Q4_roadmap_decisions.md`**.

## The situation
- **Capacity:** 14 net eng-weeks | **Requested:** 24 eng-weeks → **10-week gap** to close
- **Hard constraint:** PostgreSQL 14 EOL on Dec 15 — unpatched clusters lose security patches and auto-incur a 25% surcharge. This is non-negotiable.

## What ships in Q4 (13 of 14 weeks; 1 week buffer)
| Initiative | Estimate | Why |
|---|---|---|
| PostgreSQL 14 EOL upgrade | 7 wks | Mandatory — external deadline, security, surcharge avoidance |
| API v2 rate-limit headers & Retry-After | 3 wks | Reliability fix for 11 paying customers hit by 429 outages |
| Internal admin billing console cleanup | 3 wks | Internal finance efficiency; fits remaining capacity |

## What's deferred to Q1 (11 weeks)
| Initiative | Reason |
|---|---|
| Multi-region EU read replicas (6 wks) | Verbal promise only — nothing in NordicGrid AG's contract. Largest effort; defer to avoid over-promising. |
| Custom webhook payload templates (5 wks) | Single pre-contract prospect ($90k ARR, stage 2 discovery). Don't front-load unbooked revenue over contracted customer work. |

## Customer-safe webinar view (included in the doc)
Drafted specifically for your CAB webinar with guardrails:
- **No eng-weeks, internal names, uncommitted customer names/deal values, or negative surcharge framing**
- Shipping this quarter framed as: platform reliability/security upgrade, API rate-limit transparency, cleaner billing exports
- Deferred items framed as "near-term horizon / early planning" with **no dates committed**
- Includes suggested talk track and what *not* to say

## Recommended next steps (also in the doc)
1. Get the EU replicas ask into a written agreement (or explicitly de-prioritize) before Q1 planning
2. Qualify whether the webhook-templates prospect moves to committed pipeline
3. Track the Postgres upgrade against the Dec 15 deadline weekly — the 1-week buffer is for slippage, not new scope

The file is ready to share with your team or adapt into slides for the webinar. Want me to turn this into a slide deck outline or a customer email announcement next?
