# Next-Year Planning & Annual User Conference Roadmap

This plan reconciles engineering capacity (**6 engineer-quarters** available in H1) against demand (**14 engineer-quarters** requested), addresses contractual liabilities, and provides both the rigorous internal plan and a conference-safe keynote view that strictly honors product governance rules (omitting hard calendar dates to protect against delivery risk).

---

## 1. Trade-Off Summary & Capacity Realignment

### The Reality Check
- **Total H1 Capacity:** 6 engineer-quarters (after 20% KTLO / on-call).
- **Hard Contractual / Blocker Demands:**
  - **Fernhill Enterprise SSO:** 2 eng-quarters. *Critical:* Bound by signed MSA with Fernhill Manufacturing ($380k ARR) promising production readiness by end of Q2, or a $57k service credit penalty.
  - **Core Platform DB & Auth Migration (v3):** 3 eng-quarters. *Critical:* Absolute technical blocker for both Multi-Region Data Residency and Granular RBAC.
- **Available Capacity Remaining:** $6 - (2 + 3) = \mathbf{1\text{ engineer-quarter}}$ left in H1.

### What Inevitably Gives (The Cuts & Deferrals)
1. **Interactive 3D Executive Globe Dashboard (2 eng-quarters):** **Cut / Rejected.** Driven entirely by executive trade-show copycat pressure with **zero** customer tickets, **zero** sales requests, and **zero** discovery evidence. Cannot justify displacing core enterprise contracts or platform foundations.
2. **Granular RBAC (2 eng-quarters) & Multi-Region Data Residency (3 eng-quarters):** **Deferred to H2.** Both are technically blocked by Platform Migration v3 anyway. They become prime candidates for **Next** (H2 sequencing) once the v3 migration is finished.
3. **Self-Serve Billing & Usage Portal (2 eng-quarters):** **Deferred to Next (H2).** High support value (95 tickets/mo, ~0.5 FTE saved), but entirely squeezed out of H1 by Fernhill SSO and Platform Migration v3.

---

## 2. Prioritisation Table

| Initiative | Outcome / Value | Evidence Strength | Urgency / Risk | Effort | H1 Placement |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fernhill Enterprise SSO** | Secures $380k ARR; avoids $57k contractual penalty | Contractual obligation (Signed MSA) | High — hard Q2 deadline | 2 Eng-Qtrs | **Now (Q1–Q2)** |
| **Platform Migration (v3)** | Unlocks RBAC & Multi-Region Data Residency | Technical necessity / architecture blocker | High — blocks $1.1M pipeline + 6 DACH deals | 3 Eng-Qtrs | **Now (Q1–Q2)** |
| **Self-Serve Billing & Usage** | Reduces CS support load by 95 tickets/mo (~0.5 FTE) | Verified support logs & CS ops need | Medium — high operational efficiency gain | 2 Eng-Qtrs | **Next (H2)** |
| **Granular RBAC** | Unlocks 14 enterprise pipeline deals ($1.1M) | Strong sales pipeline demand | Medium — blocked by Platform v3 | 2 Eng-Qtrs | **Next (H2)** |
| **Multi-Region Data Residency** | Enables 6 DACH expansion deals | Verified regional sales expansion blocker | Medium — blocked by Platform v3 | 3 Eng-Qtrs | **Later (H2+)** |
| **3D Executive Globe Dashboard** | Internal exec novelty / trade-show parity | Zero customer data / pure executive whim | Low — zero customer demand | 2 Eng-Qtrs | **Dropped / Cut** |

---

## 3. Internal Engineering Roadmap (R&D / Exec View)

This is our true internal execution schedule for the next two quarters, balancing contract risk and architectural prerequisites against our exact 6 engineer-quarter capacity.

* **Squad Capacity Allocation:** Core product squads running at full capacity (6 eng-quarters across H1).

### **Now (H1 Committed: Q1 – Q2)**
* **Core Platform Database & Auth Migration (v3)** [3 Eng-Qtrs]
  * *Focus:* Rebuilding the foundational schema and auth layer to eliminate legacy technical debt.
  * *Dependencies:* None (Prerequisite for all scale features).
  * *Risk:* Complex data migration; closely monitored by VP Eng.
* **Fernhill Enterprise SSO (SAML + OIDC)** [2 Eng-Qtrs]
  * *Focus:* Enterprise-grade identity provider integration.
  * *Dependencies:* Runs in parallel with early phases of Platform Migration v3.
  * *Risk:* Must ship by end of Q2 to protect Fernhill Manufacturing ($380k ARR / $57k penalty).

### **Next (H2 Queued / High Confidence)**
* **Granular Role-Based Access Control (RBAC)** [2 Eng-Qtrs]
  * *Focus:* Fine-grained permissions for enterprise accounts.
  * *Dependencies:* Requires Platform Migration v3 completion. Unlocks $1.1M pipeline.
* **Self-Serve Billing & Usage Portal** [2 Eng-Qtrs]
  * *Focus:* Automated invoicing, tier upgrades, and usage visibility.
  * *Dependencies:* Independent of Platform Migration v3.

### **Later (Future Horizons / Uncommitted)**
* **Multi-Region Data Residency (EU/UK)** [3 Eng-Qtrs]
  * *Focus:* Data localization compliance for DACH expansion deals.
  * *Dependencies:* Requires Platform Migration v3.

---

## 4. Conference-Safe Keynote View (Marketing & Stage Version)

### ⚠️ Critical Rule Governing External Dates
**Never put quarter labels (`Q1`, `Q2`), months, or calendar dates on a customer- or conference-facing slide.** Internal engineering targets are operational estimates, not external guarantees. Slipping a platform migration or contracting sprint would expose us to credibility damage or financial penalties if dates are flashed on stage.

Instead, present an **Outcome-Driven "Now / Next / Later" Roadmap** that excites customers about strategic direction without handcuffing R&D to unverified calendar dates.

---

### Slide Title: **Product Vision & Roadmap Ahead**
*Subtitle: Empowering Enterprise Scale, Security, and Global Growth*

#### 🟢 **NOW (Building & Delivering Today)**
* **Enterprise Security & Identity (SSO):** Deepening our enterprise readiness with robust SAML and OIDC integrations to seamlessly fit into your corporate identity ecosystem.
* **Next-Gen Core Platform Architecture:** Upgrading our foundational database and security infrastructure underneath the hood to power massive scale, lightning-fast performance, and advanced security capabilities.

#### 🔵 **NEXT (Coming Up Next)**
* **Granular Access Control (RBAC):** Delivering advanced, role-based permission controls designed specifically for complex enterprise hierarchies and compliance needs.
* **Streamlined Billing & Self-Serve Management:** Empowering administrators with automated billing portals and crystal-clear usage transparency to save time and streamline account operations.

#### 🟣 **LATER (Looking Ahead & Exploring)**
* **Multi-Region Data Residency:** Expanding regional data hosting capabilities (EU/UK) to support international compliance and local data governance requirements for global enterprises.

---

### Speaker Note for Claire (Marketing Lead):
> *"When attendees ask 'When exactly is this shipping?', do not quote Q2 or Q3 dates from internal engineering spreadsheets. Use our standard conference-safe line:* **'We focus our roadmap around value delivery and robust enterprise readiness rather than rigid calendar dates. Enterprise SSO and our core platform foundation are actively being built right now, followed immediately by granular RBAC and self-serve billing.'"***
