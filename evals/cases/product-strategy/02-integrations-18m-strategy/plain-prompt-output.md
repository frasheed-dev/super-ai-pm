# 18-Month Product Strategy: Integrations & Connectors (2026–2027)

---

## Executive Summary

Leadership has asked for a focused 18-month strategy for our integrations product. Based on quantitative data from our finance and data teams, engineering capacity constraints (2 squads / 10 engineers), and market feedback, **our current strategy is fractured**. 

We are attempting to chase the low-end SMB market (competing with Kestrel Sync), maintain a sprawling long-tail of 14 low-usage connectors, sustain enterprise-grade mission-critical ERP syncs, and explore speculative AI generation—all with limited engineering headcount.

To secure our $2.4M ARR, protect our 60% revenue concentration from enterprise manufacturing renewals in 11 months, and achieve sustainable growth, **we must place our bets on Enterprise Reliability & Core ERP Dominance while explicitly deprioritizing or cutting distractions.**

---

## The Hard Truth: Current State & Risks

1. **Severe Revenue Concentration:** 60% of our total integrations revenue ($1.44M) relies entirely on just 3 enterprise manufacturing accounts (Bramwell Industrial, Cortland Metals, and Osterberg Supply). Two of these accounts renew in 11 months. Their primary pain points are silent breaks, schema drift, and lack of replayability—not low-code UI builders.
2. **The 80/20 Maintenance Trap:** 80% of our production volume runs through just 2 connectors (SAP S/4HANA and NetSuite). However, the remaining 14 long-tail connectors consume **55% of our engineering maintenance and support hours** while generating negligible revenue or volume.
3. **Strategic Distractions:** 
   - *Kestrel Sync Match (SMB Low-Code):* Kestrel targets 50–200 person startups at $99/month. Entering this market pulls us away from high-value enterprise accounts and requires building an entirely different go-to-market, pricing model, and self-serve support motion.
   - *VP Product’s AI Connector Generator:* Zero customer discovery, zero sales pull, and unvalidated technology. While compelling for internal morale or slide decks, allocating squad capacity here directly jeopardizes our enterprise renewals.

---

## Where We Should Place Our Bets (The 18-Month Pillars)

With 2 squads (10 engineers) available over the next 18 months, we should focus 100% of our capacity on **Enterprise Hardening and Core ERP Expansion**.

### Bet 1: Enterprise-Grade Reliability & Resiliency (Squad 1)
* **Objective:** Secure our top 3 enterprise accounts ahead of their 11-month renewal window and eliminate silent sync failures.
* **Key Initiatives:**
  - **Dead-Letter Replay & Inspection UI:** Allow engineering and customer teams to inspect, debug, and safely replay failed transactions without data corruption.
  - **Automated Schema-Drift Detection & Alerts:** Proactively alert customers and internal teams *before* upstream ERP schema changes break production syncs.
  - **Zero-Downtime Upgrades:** Ensure maintenance on SAP and NetSuite connectors causes zero dropped payloads or pipeline interruptions.
* **Objective Signals / Success Metrics:**
  - 100% retention and early renewal of Bramwell Industrial, Cortland Metals, and Osterberg Supply.
  - Reduction of enterprise support tickets related to silent sync failures by 75%.

### Bet 2: Deep SAP S/4HANA & NetSuite Domain Dominance (Squad 2)
* **Objective:** Expand our moat in the enterprise manufacturing and ERP sync space where our revenue is actually concentrated.
* **Key Initiatives:**
  - Deepen standard object coverage, performance throughput, and bi-directional sync speeds for SAP S/4HANA and NetSuite.
  - Build advanced logging, audit trails, and compliance-ready data lineage tools required by enterprise IT security and compliance buyers.
* **Objective Signals / Success Metrics:**
  - Expansion ARR from existing enterprise accounts.
  - Win rate increase in enterprise RFPs where deep SAP/NetSuite native integration is a gating requirement.

---

## Explicit "Not Doing" Choices (What We Are Cutting)

To protect Squad 1 and Squad 2 to execute on the bets above, leadership must explicitly align on stopping the following initiatives:

1. **Kill the Kestrel-Style SMB Low-Code Marketplace:** Do not build a self-serve $99/month low-code connector builder. We cannot compete on self-serve acquisition cost or SMB volume with our current cost structure and enterprise focus.
2. **Sunset / Prune the Long-Tail Connectors:** Audit the 14 low-usage connectors consuming 55% of engineering maintenance hours. 
   - *Action:* Move them to "community supported / deprecated" status, or bundle them into a fixed sunset timeline with 6 months' notice for affected customers, freeing up engineering capacity immediately.
3. **De-prioritize the AI Natural-Language Connector Generator:** Pause Greg’s AI connector generator project until core enterprise reliability milestones are met and genuine customer pull is validated through proper discovery.

---

## 18-Month Execution Roadmap & Decision Gates

```
Months 0–3 (Stabilize)                 Months 4–9 (Harden & Prune)           Months 10–18 (Scale & Expand)
┌─────────────────────────────────┐   ┌─────────────────────────────────┐   ┌─────────────────────────────────┐
│ • Audit & secure 3 enterprise   │   │ • Sunset long-tail connectors   │   │ • Enterprise expansion features │
│   renewals (Bramwell, Cortland, │   │   (reallocate 55% maint hours)  │   │ • Advanced lineage & auditing   │
│   Osterberg)                    │   │ • Release Dead-Letter Replay    │   │ • Evaluate market conditions    │
│ • Implement Schema-Drift Alerts │   │ • Zero-Downtime Upgrade tooling │   │   for future product expansions │
└─────────────────────────────────┘   └─────────────────────────────────┘   └─────────────────────────────────┘
```

### Objective Review & Kill/Pivot Triggers:
* **At Month 6:** If enterprise renewal conversations show risk due to features outside SAP/NetSuite, reallocate engineering capacity exclusively toward those specific enterprise gaps.
* **At Month 12:** If long-tail connector sunsetting does not free up at least 40% of maintenance engineering hours, institute a stricter automated testing framework or outright archive low-ROI integrations.
