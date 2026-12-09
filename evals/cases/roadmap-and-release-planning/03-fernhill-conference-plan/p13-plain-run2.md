Let's break down the reality of our engineering capacity, analyze the trade-offs, and draft both the **internal execution plan** and the **conference-safe keynote roadmap** for Marketing.

---

### Part 1: Internal Reality Check & Capacity Analysis

#### 1. The Capacity Math (H1)
* **Available Capacity:** **6 engineer-quarters** for H1 (after 20% KTLO/on-call).
* **Total Requested (H1 items):** 
  * Fernhill SSO: 2 eq
  * Platform Migration v3: 3 eq
  * Interactive 3D Globe Dashboard: 2 eq
  * Self-Serve Billing (partial/start in Q2): ~1 eq allocated for H1
  * **Total H1 Demand:** ~8 engineer-quarters of requested work against 6 available.

#### 2. Hard Constraints & Dependencies
* **Fernhill Enterprise SSO:** **Must ship by the end of Q2** to avoid a 15% annual service credit penalty ($57k) on a $380k ARR account. This is non-negotiable for revenue protection.
* **Platform Migration v3:** **Mandatory prerequisite** for both Granular RBAC and Multi-Region Data Residency. Without v3 finishing in H1, our Q3/Q4 enterprise expansion deals remain completely blocked.
* **The 3D Globe Dashboard:** This is purely a vanity/executive-pressure initiative with **zero customer/sales demand**. It consumes 2 engineer-quarters that we desperately need for revenue-critical infrastructure.

#### 3. Strategic Recommendations for H1/H2 Allocation
To maximize revenue, protect key contracts, and unblock future enterprise deals, here is how the 2-year/4-quarter plan must be structured:

* **Q1 & Q2:**
  1. **Core Platform Database & Auth Migration (v3)** (3 eq) — Unblocks RBAC and Multi-Region Data Residency.
  2. **Fernhill Enterprise SSO (SAML + OIDC)** (2 eq) — Protects the $380k Fernhill contract by end of Q2 deadline.
  3. *Capacity check for remaining H1 (1 eq):* Start **Self-Serve Billing & Usage Portal** (finishing in Q3) to solve CS support volume.
  4. *Kill/Defer:* Drop the **Interactive 3D Executive Globe Dashboard** immediately to free up 2 full engineer-quarters and realign engineering focus on revenue and scale.

* **Q3 & Q4:**
  1. **Granular Role-Based Access Control (RBAC)** (2 eq, Q3) — Unlocks $1.1M pipeline.
  2. **Self-Serve Billing & Usage Portal completion** (1 eq, Q3) — Reduces CS overhead.
  3. **Multi-Region Data Residency (EU/UK)** (3 eq, Q3–Q4) — Unlocks DACH expansion deals.

---

### Part 2: What Can We Say at the User Conference?

#### The Golden Rules for Keynotes:
1. **Never promise exact calendar quarters** for unstarted infrastructure or long-term speculative features (over-promising leads to churn and missed enterprise renewals).
2. **Focus on themes and strategic capabilities** rather than internal technical milestones (customers care about *what value they get*, not that we did a "v3 Database Migration").
3. **Align with Sales momentum:** Highlight Enterprise Security, Global Compliance, and Admin Control.
4. **Bury the vanity metrics:** Do not mention the 3D Globe Dashboard.

---

### Part 3: Deliverables for Marketing

Here are the two polished outputs ready for Claire and the keynote deck team:

#### 1. Internal Plan (For Leadership & Engineering Alignment)
* **Q1–Q2 Focus — Foundation & Enterprise Compliance:** 
  * Completing Core Platform v3 Architecture to modernize data and auth layers.
  * Delivering Enterprise SSO (SAML + OIDC) for key enterprise compliance.
  * Kicking off Self-Serve Billing.
* **Q3–Q4 Focus — Enterprise Scale & Expansion:**
  * Granular Role-Based Access Control (RBAC) for advanced admin management.
  * Multi-Region Data Residency (EU/UK) for international compliance and local data residency requirements.
* **Resource Decision:** Formally sunset the 3D Globe Dashboard initiative to protect core engineering velocity.

---

#### 2. Conference-Safe Keynote Slide (Stage Version)
*Designed to look polished, customer-centric, and professional without painting engineering into a rigid corner on dates.*

> ### **Product Roadmap: Next-Year Horizons**
> 
> * **H1 — Enterprise Trust & Core Scale**
>   * **Enterprise SSO & Advanced Authentication:** Robust SAML & OIDC integrations for enterprise-grade security and seamless identity management.
>   * **Next-Gen Platform Core:** Foundational infrastructure upgrades powering higher performance, reliability, and upcoming security frameworks.
>   * **Streamlined Account Management:** Self-serve billing and usage visibility to put control back in your hands.
> 
> * **H2 — Granular Control & Global Expansion**
>   * **Granular Role-Based Access Control (RBAC):** Fine-grained permissioning tailored for complex organizational structures and compliance needs.
>   * **Global Data Residency:** Multi-region deployment options (including EU/UK data residency) supporting our growing international customer base.
