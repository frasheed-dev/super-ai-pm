I've read the input. Here's the situation:

- **Capacity:** 14 eng-weeks (4 engineers, Q4)
- **Mandatory work:** PostgreSQL 14 EOL upgrade (7 weeks) — hard deadline Dec 15, security patches + 25% surcharge after that
- **Everything else:** 14 weeks of requests vs. 7 weeks remaining after the mandatory upgrade

Let me build the roadmap with explicit cuts and a customer-safe view.
Done. I read `input.md` and built the Q4 roadmap in `Q4_roadmap.md`.

## Summary

**Capacity:** 14 eng-weeks. Requests totaled 27, so nearly half had to be cut.

**Committed to Q4 (10 eng-weeks):**
1. **PostgreSQL 14 EOL upgrade (7 wks)** — non-negotiable. Dec 15 cutoff; unmigrated clusters lose security patches and get hit with a 25% surcharge.
2. **API v2 rate-limit headers & Retry-After (3 wks)** — fix for 11 paying API customers hit by recent 429 outages.
3. **Buffer (4 wks)** — held for upgrade overrun, regression testing, incidents.

**Deferred (17 eng-weeks total):**
- **Multi-region EU read replicas (6 wks)** — verbal Sales promise only, not in NordicGrid's signed contract, and 6 weeks doesn't fit remaining capacity. Defer to Q1 pending a signed amendment/PO.
- **Custom webhook payload templates (5 wks)** — single pre-sales prospect ($90k ARR, stage 2 discovery, not closed). Don't build for an unclosed deal.
- **Internal Admin Billing Console cleanup (3 wks)** — internal finance convenience (~2 hrs/month), lowest customer impact.

**Customer-safe webinar view** included in the doc:
- Names, ARR, deal stages, headcount, and internal tools stripped out.
- Committed items framed as Q4 deliveries; deferred items listed as "under evaluation for future quarters" (not cancelled promises).
- Includes sample CAB talking points and next steps for Sales/Prospect/Finance/Engineering.

The full rationale and decision matrix are in `Q4_roadmap.md`.
