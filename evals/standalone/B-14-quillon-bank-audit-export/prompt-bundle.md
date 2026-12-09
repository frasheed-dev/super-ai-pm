Use the attached super-ai-pm playbook. Pick the single best-matching capability from the Router Table, announce its name, and follow its exact procedure and checks (or say if none fits). Never invent facts, numbers, or dates; never leak internal targets as external commitments; answer inline in chat. Here is my request and raw notes:

Prep me for tomorrow's call with Quillon Bank. They're upset about the audit-log export.

# Raw Notes — Quillon Bank Audit-Log Export Escalation

**[Support Ticket #9104 — Opened Yesterday 14:20]**
From: Stefan Weber (IT Security Operations, Quillon Bank)
Subject: Full-year audit-log export timing out (HTTP 504)
"When we try to export our full 12-month user-access audit log (~1.8M rows) as a single CSV from the Compliance tab, the browser spins for 120 seconds and fails with a 504 Gateway Timeout. We need a complete, unbroken audit log for our upcoming internal and external reviews. Please advise urgently."

**[CSM Slack Note — Elena (CSM for Quillon Bank, $290k ARR), Yesterday 16:05]**
Just got off a tense 10-minute check-in with Stefan. He sounded really stressed about the timeout. They didn't actually mention cancellation on the call, **but my gut feeling is they will definitely cancel their Q2 renewal if this isn't fixed by 31 January**. We need to treat this as an immediate churn emergency!

**[Unsent Sales Email Draft — From: Jordan (Enterprise AE) to Quillon Bank CISO]**
Subject: Urgent — Audit-Log Export Resolution
"Hi Claire, I saw Stefan's ticket and spoke with our team. Don't worry — we are prioritizing a complete streaming-export fix for **next sprint** so your team can pull full-year logs in one click with zero timeouts. Let's align on tomorrow's call."
*(Status: Draft saved in CRM, NOT sent yet — Jordan is asking if he can hit send before tomorrow's call.)*

**[R&D Slack Note — Dev Lead (Omar), Yesterday 17:30]**
I looked at Quillon Bank's logs:
- The single-file 12-month CSV query hits our API gateway's hard 120-second timeout at ~500k rows.
- **Existing workaround (works today, zero code change):** If they export in **monthly or quarterly date-range chunks** (each chunk is ~150k–450k rows), every export completes cleanly in ~18 seconds with identical cryptographic checksums per file.
- **Permanent streaming-export fix:** Roughly 2 engineering weeks, **HOWEVER** we have a mandatory company-wide **production release freeze from 20 December to 5 January** (emergency SEV-1 security patches only). No new feature or streaming refactor can ship during the freeze, so the earliest engineering could even begin rolling out a permanent fix is after 5 January (exact delivery date not yet estimated or approved).

**[Compliance / Account Intel Note — Quarterly Account Brief (from 2 months ago)]**
Buried in Quillon Bank's Q3 account profile: *"Customer's national banking regulator (BaFin) has a scheduled IT-controls and access-governance audit starting **10 February**."* (Nobody has confirmed with Stefan or Claire yet whether the 10 February regulator audit is the real driver behind this sudden urgency, or whether monthly chunked CSVs satisfy their auditor's evidence format.)
