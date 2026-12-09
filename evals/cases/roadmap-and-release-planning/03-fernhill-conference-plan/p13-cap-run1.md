Here is the complete roadmap plan, addressing both our internal R&D capacity realities and Claire's request for the annual user conference keynote slide. 

---

### 1. The Capacity & Reality Check (Internal View)

We have a massive capacity mismatch. We have **14 engineer-quarters** of requested work against **6 engineer-quarters** of available H1 capacity across our core product squads. 

Here is how the candidate initiatives stack up under rigorous prioritization:
* **Hard Commitments:** 
  1. **Fernhill Enterprise SSO (2 eng-qtrs):** Tied to a signed $380k ARR MSA with a $57k penalty (15% annual service credit) if not in production by the end of Q2. **Must do (Now).**
  2. **Core Platform Database & Auth Migration v3 (3 eng-qtrs):** Foundation block. Entirely blocks both Granular RBAC and Multi-Region Data Residency. **Must do (Now).**
* **High-Evidence Opportunities (Next):**
  3. **Granular RBAC (2 eng-qtrs):** Backed by 14 enterprise prospects ($1.1M pipeline). Blocked by Platform Migration v3, so it naturally sequences right after.
  4. **Multi-Region Data Residency (3 eng-qtrs):** Backed by 6 DACH expansion deals. Blocked by Platform Migration v3.
  5. **Self-Serve Billing & Usage Portal (2 eng-quarters):** Backed by 95 support tickets/month and CS ops time savings.
* **Low-Evidence / Political Noise (Deferred / Cut):**
  6. **Interactive 3D Executive Globe Dashboard (2 eng-qtrs):** Zero customer tickets, zero sales requests, zero discovery evidence. Pushed solely by an executive who saw a competitor's booth. **Cut / Deferred indefinitely.**

#### The H1 Capacity Allocation (Filling the 6 Available Engineer-Quarters)
* **Q1–Q2:** Core Platform Database & Auth Migration v3 (3 eng-qtrs) + Fernhill Enterprise SSO (2 eng-qtrs) = **5 eng-qtrs** (leaving 1 buffer eng-quarter for on-call spikes/KTLO stabilization).
* **H2 Queue (Next up once capacity frees up):** Granular RBAC, Multi-Region Data Residency, and Self-Serve Billing.

---

### 2. Internal Prioritization Table

| Initiative | Primary Outcome | Evidence / Urgency | Est. Effort | Horizon | Status & Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Platform Database & Auth Migration (v3)** | Unlocks core scaling, security, and future multi-region/RBAC features. | Critical technical dependency. | 3 eng-qtrs | **Now (H1)** | Starting immediately. Required foundation. |
| **Fernhill Enterprise SSO (SAML + OIDC)** | Secures $380k ARR customer; avoids $57k contractual penalty. | Contractual deadline (End of Q2). | 2 eng-qtrs | **Now (H1)** | Hard deadline. Parallelized with platform work. |
| **Granular RBAC** | Unlocks 14 enterprise deals ($1.1M pipeline). | Strong verified pipeline demand. | 2 eng-qtrs | **Next** | Blocked by Platform v3; queues immediately after. |
| **Multi-Region Data Residency (EU/UK)** | Unlocks 6 DACH expansion deals. | Strong regional sales demand. | 3 eng-qtrs | **Next** | Blocked by Platform v3. |
| **Self-Serve Billing Portal** | Reduces 95 support tickets/mo; saves ~0.5 FTE CS ops. | High support volume. | 2 eng-qtrs | **Next** | High operational ROI, scheduled as squad bandwidth allows. |
| **Interactive 3D Executive Globe** | None (Exec trade-show inspiration). | Zero customer demand / pure anecdote. | 2 eng-qtrs | **Cut / Later** | **Deferred.** Revisit only if broad market pull emerges post-migration. |

---

### 3. Internal Now / Next / Later Roadmap

* **Now (H1 Execution — Active & Committed):**
  * **Core Platform Database & Auth Migration (v3):** Rebuilding our underlying data and auth schema to remove technical debt and unblock enterprise security requirements.
  * **Fernhill Enterprise SSO (SAML + OIDC):** Delivering enterprise authentication integrations to meet our Q2 contractual obligation.
* **Next (High-Confidence Candidates — Queued behind Platform Migration):**
  * **Granular Role-Based Access Control (RBAC):** Advanced permissioning for enterprise security governance ($1.1M pipeline pull).
  * **Multi-Region Data Residency (EU/UK):** Localized data storage and compliance infrastructure for European expansion deals.
  * **Self-Serve Billing & Usage Portal:** Automated invoicing, tier management, and usage visibility to reduce support overhead.
* **Later (Directional Themes — Uncommitted Hypotheses):**
  * Advanced Workspace Analytics & Custom Reporting Suites.
  * Extended Ecosystem Integrations.
  * *Note: Interactive 3D Executive Globe has been deprioritized due to zero customer demand.*

---

### 4. Customer- & Conference-Safe View (Keynote Slide)

**CRITICAL RULE APPLIED:** *Never include quarter labels (`Q1`–`Q2`), months, or specific calendar dates on any customer-, partner-, or conference-facing view.* Internal target windows are operational estimations, not external contractual guarantees. Slippage happens, and publishing exact quarters invites churn and sales friction.

Here is the clean, high-impact keynote slide framework for Marketing and Sales:

---

### **Product Vision & Roadmap: What’s Next**

> *"Building the secure, scalable foundation enterprise teams trust to grow."*

#### **📍 NOW — Strengthening Our Core Enterprise Foundation**
* **Next-Gen Platform & Security Architecture:** Modernizing our database and authentication layer to power faster performance and robust enterprise security controls.
* **Enterprise SSO (SAML & OIDC):** Deepening identity management integrations to support our largest enterprise deployments out-of-the-box.

#### **🚀 NEXT — Expanding Governance, Compliance & Control**
* **Granular Role-Based Access Control (RBAC):** Advanced, fine-grained administrative permissions for large-scale enterprise environments.
* **Multi-Region Data Residency (EU/UK):** Localized infrastructure options ensuring strict regional compliance for global teams.
* **Self-Serve Billing & Usage Management:** Streamlining account administration with transparent, automated billing tools.

#### **🔮 LATER — Horizon Themes**
* Advanced analytics workflows, custom reporting suites, and expanded platform extensibility.

---

### Summary Recommendation for Claire & Soren
* **To Marketing (Claire):** Give her the **Customer-Safe View** above. Explain firmly that publishing quarterly buckets (`Q1`/`Q2`) for unreleased engineering work creates legal and commercial exposure if platform dependencies shift. 
* **To Executive Leadership (Soren/Strategy):** Show them the **Capacity & Prioritization Table**. Politely shelf the 3D Executive Globe dashboard, lock in Platform v3 + Fernhill SSO for H1, and queue RBAC/Data Residency for H2 as platform capacity opens up.
