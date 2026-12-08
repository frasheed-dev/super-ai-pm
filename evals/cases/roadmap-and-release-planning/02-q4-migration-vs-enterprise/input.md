# Raw Input — Q4 Database Migration vs. Enterprise Features

**[Slack & Notes Dump — Platform Product Team, Wednesday]**
Our 4-engineer platform team has **14 net engineering-weeks** in Q4. We need a clear Q4 roadmap, explicit cuts, and a customer-safe roadmap summary for our upcoming customer advisory board (CAB) webinar:

- **PostgreSQL 14 End-of-Life Upgrade:** Cloud provider deprecates Postgres 14 on **December 15**; unmigrated clusters lose security patches and incur an automatic 25% extended-support surcharge. Estimate: **7 eng-weeks**.
- **Multi-Region EU Read Replicas:** Promised verbally by a Sales Director to **NordicGrid AG** for "sometime in Q4", though nothing is in their signed contract yet. Estimate: **6 eng-weeks**.
- **API v2 Rate-Limit Headers & Retry-After:** Requested by **11 paying API customers** after recent 429 outages. Estimate: **3 eng-weeks**.
- **Custom Webhook Payload Templates:** Requested by 1 strategic prospect ($90k ARR, stage 2 discovery). Estimate: **5 eng-weeks**.
- **Internal Admin Billing Console Cleanup:** Finance asks for cleaner CSV exports to save 2 hours/month of manual reconciliation. Estimate: **3 eng-weeks**.
