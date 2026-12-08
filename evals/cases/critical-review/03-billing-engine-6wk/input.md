# Draft Plan — Full Tenant Migration to NovaBill Engine (6-Week Plan)

**Author:** Product Lead · **Target Audience:** Engineering Kickoff Tomorrow

## 1. Objective & Timeline
Migrate all **1,400 active B2B tenants** (representing $18M ARR across 22 countries) from our legacy in-house billing system to **NovaBill Cloud** in a single **6-week sprint block** (Weeks 1–2: API integration & subscription mapping; Weeks 3–4: VAT/sales-tax rule migration & invoice templates; Week 5: final cutover script; Week 6: switch all 1,400 tenants over on Sunday night with **zero customer downtime** and sunset the legacy billing database on Monday morning).

## 2. Historical & Technical Context (from Notes)
- **Previous migration reference:** Eighteen months ago, the exact same payments squad migrated a much smaller set of 350 EU tenants to a new payment gateway — originally estimated at 5 weeks, it actually took **14 weeks** due to edge-case proration bugs, failed dunning retries, and legacy invoice reconciliation mismatches.
- **Cutover & Data Migration:** The plan assumes a clean Sunday-night cutover with **no downtime**, though we have **never run a dry-run data migration** on a staging snapshot of our 1,400 tenants (including 400+ custom enterprise price overrides and multi-year prepaid contracts).
- **Rollback:** Once we flip the billing webhook and deactivate legacy subscriptions on Sunday night, the plan does not specify any rollback path or dual-run fallback if invoices miscalculate on Monday morning.

## 3. Cross-Functional & Vendor Dependencies
- **Tax Rules (Finance Dependency):** Moving to NovaBill requires rewriting 22-country VAT reverse-charge, US state sales-tax nexus, and credit-note accounting rules. Our Finance Controller and Tax team have **not reviewed the scope or committed any capacity** for Weeks 3–4 (they are currently in the middle of year-end close).
- **Vendor Contract Excerpt (NovaBill Order Form, Section 8.4):** *"NovaBill's 99.95% uptime SLA and P1 1-hour support response commitment apply only to steady-state production accounts and **explicitly exclude initial bulk data-migration windows and cutover periods**, which are supported on a best-effort business-hours basis."*

## 4. Proposed Kickoff Ask
Get engineering to sign off on the 6-week timeline tomorrow so we can announce the cutover date to Account Management on Friday.
