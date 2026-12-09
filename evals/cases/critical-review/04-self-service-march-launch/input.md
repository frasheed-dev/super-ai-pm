# Raw Notes — Self-Service Tier Launch Plan (Target: 15 March)

**[Launch Plan Excerpt — Growth PM Draft (for Monday Exec Review)]**
- **Goal:** Launch our new **Self-Service Starter Tier** (free 14-day trial → $49/seat/month credit-card checkout) on **15 March** (5 weeks from today) to expand beyond our current enterprise sales-led motion (industrial/regulated B2B buyers, average contract $65k ARR).
- **Financial model:** Forecasting **2,500 free sign-ups** in the first 60 days and **8% free-to-paid conversion** (= 200 paid teams, ~$120k new ARR in Q2).
- **Success metric (Board KPI):** Primary launch success metric is **2,500 self-service sign-ups within 60 days of launch**.
- **Scope:** Sign-up flow, in-app onboarding checklist, Stripe checkout integration via the Platform Billing service, and updated online Terms of Service / click-through DPA.

**[Benchmark Link Summary — Analyst Note (attached to Slide 4)]**
- Source of the **8% free-to-paid conversion rate**: *2025 PLG Benchmark Report* (consumer & prosumer productivity apps — note-taking, solo design tools, and SMB team chat). We have **zero** historical self-service conversion data for our own product or for regulated B2B engineering buyers.

**[Support Staffing Note — Support Lead (Amina), Thursday 16:00]**
- Current Support team: **2 full-time agents** handling ~140 enterprise tickets/week (already at 90% utilization).
- Based on our current ticket-per-new-workspace rate during onboarding, adding 2,500 self-service sign-ups is forecasted to **triple weekly ticket volume** (~420+ tickets/week) right at launch. No new support headcount is budgeted in Q1, and our help center still assumes white-glove onboarding calls.

**[Legal Status Email — General Counsel (David), Friday 09:15]**
- Re: Self-Service Click-Through Data Processing Terms (DPA) & Privacy Addendum:
  *"Quick status check: Legal has **not started** drafting or reviewing the self-service click-through data-processing terms yet. Because our product stores operational telemetry for EU and US customers, external privacy counsel review + internal sign-off typically takes **about six weeks** once kicked off."*

**[Engineering Release Calendar — Platform Infrastructure Team]**
- **Core Product Squad:** Available through February and March for sign-up UI and onboarding.
- **Platform Billing Team** (owns Stripe webhook ingestion, metered seat provisioning, and invoice generation — required for credit-card upgrades): **Mandatory code freeze from 1 March through 31 March** due to their annual ERP/revenue-recognition migration. No new billing endpoints, plan SKUs, or webhook handlers can be merged or deployed by Platform Billing during March.
