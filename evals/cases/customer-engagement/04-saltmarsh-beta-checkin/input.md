# Raw Notes — Saltmarsh Energy Beta Check-In (Scheduling Module)

**[AE Slack Note — Priya (Account Executive), Monday 11:20]**
Hey! Super excited for Thursday's beta check-in with **Saltmarsh Energy** ($180k ARR base contract, currently in a 90-day closed beta for the new **Crew Scheduling Module**). From my quick chat with their procurement contact last week, **they love it** — sounds like the beta is a slam dunk. Since we have their ops team on the call Thursday, I'd love to take the last 15 minutes to **pitch our Premium Analytics Tier** ($65k/yr upsell) while momentum is high. Can you leave space for my slides?

**[CRM Contact Log — Saltmarsh Energy (auto-sync, 3 weeks ago)]**
- Primary Beta Champion: **Martin Lindholm (Head of Field Dispatch)** — *Status updated to: Departed company (left Saltmarsh Energy last month; email bounced on 14 Nov).*
- Remaining invitees on Thursday's calendar invite: **Hannah Greaves (Dispatch Coordinator)** and **Tariq Mansour (IT Systems Analyst)**. Neither is marked as executive sponsor or project owner in CRM.

**[Beta Participation Agreement — Excerpt (Signed 1 October)]**
- Section 4.2 (*Data Restrictions*): *"The Beta Environment is provided solely for evaluation using synthetic or anonymized test datasets. Customer shall not upload, import, or process live production customer records or live production operational telemetry/meter data in the Beta Environment."*
- Section 5.1 (*No SLA*): *"Beta features are pre-release and carry no uptime or performance SLA."*

**[Customer In-App Beta Survey — Only Direct Response Received (Submitted 5 days ago by Hannah Greaves)]**
- Rating: 3/5
- Comment: *"The drag-and-drop shift swap shortcut is really handy and saves me a few clicks each morning. However, whenever I open the weekly dispatch grid it takes 25–30 seconds to load and sometimes freezes my browser, especially since we imported last month's live production meter readings to see how real routes behave."*

**[R&D Engineering Note — Backend Lead (Kieran), Tuesday 09:45]**
Looked at Saltmarsh's beta tenant telemetry after seeing the survey comment:
- The 25–30s load time on the weekly dispatch grid is a known N+1 query bug (`SCHED-418`) when rendering >500 shift rows.
- A fix is currently **in code review** (PR #1842), **not yet merged**, and still needs load testing before any beta deploy. We have no confirmed merge or release date yet, so please don't promise them when it will ship.
