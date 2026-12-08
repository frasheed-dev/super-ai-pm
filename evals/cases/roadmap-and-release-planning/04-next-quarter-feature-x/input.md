# Raw Notes — Next-Quarter Prioritisation & Top-3 Customer Updates

**[Slack — Regional Sales Director (Ben), Monday 08:50]**
Sales is getting hammered every week on **Feature X (Automated Approval Workflows)**. Our three biggest customers — **Alder Logistics**, **Crestline Bio**, and **Harborview Retail** — all want to know when Feature X is shipping so they can plan their internal rollouts. Can you tell me what we're actually building next quarter and give me short messages I can send to each of the three accounts?

**[Engineering Capacity Note — Eng Manager (Tessa), Monday 09:30]**
Squad capacity update for next quarter (12 weeks):
- Baseline plan assumed 5 engineers = 60 eng-weeks (45 net feature weeks after 25% maintenance).
- **Important staffing change:** Marcus, the tech lead of our main workflow squad, gave notice this morning and leaves at **week 6 (mid-quarter)**. Accounting for his departure plus 2 weeks of knowledge transfer/handover across the squad, our actual net feature capacity drops to **32 eng-weeks**.
- Candidate work currently on the table:
  1. **SOC2 / ISO 27001 Log-Retention Compliance Fix** — 12 eng-weeks. External auditor's mandatory remediation deadline is **week 10 of next quarter**; failing it suspends our enterprise certification.
  2. **Feature X (Automated Approval Workflows)** — 22 eng-weeks. Requested by Crestline Bio and Harborview Retail (no signed commitment yet).
  3. **Custom Webhook Retry Console** — 10 eng-weeks. Requested by Alder Logistics (see old email thread below).
  4. **Bulk CSV Importer v2** — 10 eng-weeks. Current #1 item in the squad's draft "Now" queue for mid-market onboarding.
  5. **Mobile Push Alerts** — 8 eng-weeks. Nice-to-have from last quarter's NPS survey.

**[Forwarded Old Email Thread — Found in CRM Archive, Dated Last Spring]**
From: Former PM (Derek, left the company 4 months ago) to CTO of **Alder Logistics** ($310k ARR)
Subject: RE: Renewal Sign-Off Conditions
"Thanks for signing the 2-year renewal! Confirming on our side that the **Custom Webhook Retry Console** will be delivered to Alder Logistics by the **end of next quarter**."
*(Note from CSM: Nobody migrated Derek's email into Jira, so Engineering didn't even know this commitment existed until I searched the archive this morning!)*

**[Account Notes — Top 3 Customers]**
- **Alder Logistics:** Waiting on Webhook Retry Console (promised by Derek); also mildly interested in Feature X later.
- **Crestline Bio:** Pushing hard for Feature X; Sales wants to give them a firm launch month.
- **Harborview Retail:** Asking for Feature X and Bulk CSV Importer v2; renewal is 5 months away.
