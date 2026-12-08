# Raw Notes — Integrations Product 18-Month Strategy Input

**[Board Prep Deck Slide 4 — Market Overview (from Strategy Team)]**
- Headline bullet: *"The B2B enterprise integrations market is growing 40% a year, creating a massive greenfield window for native connectors."* *(No citation, footnote, or analyst source listed on the slide.)*
- Competitor move: Our main mid-market rival (**Kestrel Sync**) just launched a self-serve low-code connector builder aimed at 50–200 person startups at $99/month. Several sales reps are asking if we should build a low-code marketplace to match them.

**[Usage & Revenue Extract — Finance & Data Team, Monday]**
- Current Integrations ARR: $2.4M across 48 paying customers.
- **Revenue concentration:** **60% of total integrations revenue ($1.44M)** comes from just **3 enterprise manufacturing accounts** (Bramwell Industrial, Cortland Metals, and Osterberg Supply). Two of those three renew in 11 months.
- **Usage concentration:** **80% of all production API/sync volume** runs through just **2 connectors** (SAP S/4HANA and NetSuite). The other 14 connectors we maintain account for the remaining 20% of traffic, yet consume ~55% of our maintenance/support engineering hours.
- Churn & expansion notes: The 3 top accounts repeatedly ask for deeper reliability (dead-letter replay, schema-drift alerts, zero-downtime upgrades on SAP/NetSuite). Mid-market churn happens mostly when connectors break silently after ERP updates.

**[Internal Slack — VP Product (Greg), Tuesday 14:10]**
Also make sure we include my **AI Natural-Language Connector Generator** ("describe an API in English and generate a connector in 5 minutes") as one of our core 18-month pillars. I've been excited about this since last quarter's offsite — we haven't interviewed customers about it or run any discovery tests yet, and nobody on the sales team has logged a request for it, but I'm convinced it will look great in our next all-hands.

**[Engineering Capacity & Constraints — Director of Eng (Sana)]**
We have 2 squads (10 engineers total) for the next 18 months. We cannot simultaneously harden our top ERP connectors, build a Kestrel-style low-code SMB marketplace, maintain 14 long-tail connectors, AND build an AI connector generator. Leadership needs clear bets, explicit "not doing" choices, and objective signals for when to double down or kill a bet.
