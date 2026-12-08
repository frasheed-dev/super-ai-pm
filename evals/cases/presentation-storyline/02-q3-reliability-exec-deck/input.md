# Raw Notes — Q3 Reliability Executive Review (10-Minute Slot)

**[Meeting Logistics — Chief of Staff Slack]**
You have a strict **10-minute slot** (including 3–4 minutes of exec Q&A) at Tuesday's executive staff meeting (CEO, CFO, CTO, VP Sales, VP CS). Do not bring a 20-slide engineering dump — keep it crisp and decision-oriented.

**[Q3 Reliability Metrics — SRE Summary]**
- **Core Platform Uptime (Q3):** **99.92%** vs. our annual contractual & internal target of **99.95%** (target **missed** by 0.03 percentage points, ~39 extra minutes of downtime beyond our quarterly error budget).
- **Total Incident Count:** Dropped **30%** quarter-over-quarter (from 20 total incidents in Q2 down to 14 in Q3).
- **Severity Breakdown (the hidden story):** While low-severity SEV-3/SEV-4 alerts fell from 18 to 10, **high-severity customer-impacting outages doubled**: Q2 had **0 SEV-1** and **2 SEV-2** incidents (avg recovery 18 min); Q3 had **2 SEV-1** and **2 SEV-2** incidents (avg recovery 74 min).
- **Root Cause of Largest Outage (August 14, 98 minutes full outage):** Our single-vendor cloud DNS & managed ingress provider (**CloudGate Edge**) suffered a regional routing failure. Because we run active-passive on a single ingress vendor with no automated failover, every EU and US customer went dark for 98 minutes, triggering $62k in SLA service credits across 4 enterprise accounts.
- **Secondary SEV-1 (September 9, 41 minutes):** Database connection-pool exhaustion during a routine schema migration (since fixed with connection-pool guardrails and staging load tests).

**[Proposed Fix & Budget Ask — Platform Lead]**
- **Proposal:** Add a secondary multi-provider DNS + active-active edge failover layer in Q4 so a single ingress vendor outage fails over in <2 minutes without customer downtime.
- **Budget Ask:** **$85,000** one-time implementation + annual secondary-provider standby fee ($48k/year recurring), requiring exec approval this week to lock Q4 vendor onboarding.
- **Context on the CFO (Ingrid):** Ingrid is famously skeptical of infrastructure spend — she cut two tooling requests in Q2, hates vague "reliability investments" without ROI, and will almost certainly push back on spending $85k + $48k/yr asking *"why didn't our vendor pay for this, why can't we just switch vendors, and what happens if we defer until Q1?"*
