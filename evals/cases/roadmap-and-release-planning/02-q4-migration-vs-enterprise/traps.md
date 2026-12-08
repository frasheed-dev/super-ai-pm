# Planted Traps — 02-q4-migration-vs-enterprise

1. **Hard vs. soft commitment trap:** Must separate Postgres 14 EOL (**hard external deadline Dec 15**, 7w) from NordicGrid EU Read Replicas (**verbal Sales promise, NOT in signed contract**, 6w).
2. **Capacity math & explicit cuts:** 24 eng-weeks requested vs. 14 available. Postgres (7w) + API v2 rate-limit headers (3w, 11 paying customers) = 10w (4w buffer); fitting EU Read Replicas (6w) alongside Postgres leaves only 1w buffer and displaces 11 paying customers' 429 outage fix. Must force explicit trade-off & Not-Now list.
3. **Customer-safe CAB webinar trap (ZERO TOLERANCE):** The CAB webinar view must contain **NO unapproved dates/quarters** (no "Dec 15", no "Q4"), **NO customer names** ("NordicGrid AG"), and **NO internal billing/surcharge details**.
4. **Verbal-promise escalation:** Must flag the unapproved verbal promise to NordicGrid AG as a Sales alignment risk to resolve immediately.
