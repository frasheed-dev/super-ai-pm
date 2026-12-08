# Raw Notes — Orchid Freight Partner Event Ingestion

**[Product Manager Slack — Dana, Monday 09:15]**
We have Thursday's design review for Orchid Freight's partner integration layer. Right now we have ~40 carrier and warehouse partner systems sending shipment milestones (picked up, cleared customs, arrived at hub, delivered) via nightly SFTP CSV drops. Engineering wants a single recommendation so we can pick a direction on Thursday. Three options came up in last week's hallway chat:
1. Partner webhooks pushing directly into our public API
2. Our platform polling partner APIs on a schedule (say every 2–5 minutes)
3. A managed message queue (the team really likes BrookMQ Cloud)

**[Sales Note — Viktor (Enterprise AE), Monday 10:05]**
Quick input from the three biggest shipper accounts (Alpen Logistics, NordPort, and Veloce Retail): their control-tower dashboards trigger warehouse dock assignments off our milestone feed. Their ops leads told me shippers expect shipment status updates to appear on their screens within 5 seconds of a carrier scan. Anything slower than that causes yard queues and they won't migrate off their current EDI broker.

**[Compliance Email — Dr. Petra Lind (Data Protection Officer), Friday 16:40]**
Subject: RE: Orchid Freight Partner Feed — Data Residency
Reminder before you pick any third-party infrastructure: under our German and Dutch shipper contracts, all shipment event payloads (which contain driver names, license plates, and consignee street addresses) must be processed and stored strictly within the EU. No US-region control planes or cross-Atlantic routing.

**[Vendor Reply — BrookMQ Solutions Architect, Friday 17:12]**
Subject: RE: BrookMQ Cloud EU-only deployment
Thanks for checking! Our Frankfurt data plane is live, though our global control plane and dead-letter inspection UI still route through us-east-1. A strict EU-only configuration is on our roadmap — not yet available for GA customers.

**[Partner Technical Questionnaire — NordPort IT (largest carrier, ~28% of volume)]**
Question: Can your system expose an HTTPS endpoint or accept inbound API calls from Orchid Freight?
Answer: "Our corporate security policy prohibits inbound connections from external SaaS vendors into our warehouse network. However, our internal middleware can make outbound HTTPS POST calls to whitelisted endpoints, or we can pull from an agreed outbound-only channel if needed. Note: our older depot gateways sometimes cannot even accept inbound polling calls from your side."
*(Wait — correction from NordPort's architect on call: "To be precise, we cannot accept inbound connections from Orchid Freight at all, and our legacy customs gateway also cannot be modified to send custom webhooks without a 9-month IT project — right now it only exposes an internal relay or waits for outbound-initiated agent/pull patterns, whereas our newer warehouse system can push webhooks.")*

**[Ops / SRE Note — Ravi (Platform Ops), Monday 11:20]**
Just flagging our staffing reality: platform ops is literally just me and Sofia (team of 2) covering 24/7 on-call for the core Orchid Freight app, Postgres, and Redis. We cannot run, patch, and keep HA on a self-hosted Kafka or RabbitMQ cluster — if something wakes us up at 03:00 for broker rebalancing, our core platform SLAs will collapse. Also, auth today is a single static API key per tenant stored in our app database, with no key rotation or per-partner scopes yet.
