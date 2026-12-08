# Annual User Conference Roadmap & Planning Brief

Here is the analysis of our engineering capacity vs. candidate initiatives, a realistic internal roadmap, explicit trade-offs, and a conference-safe version for the keynote slide.

---

## 1. Trade-Off Summary & Reality Check

* **The Capacity Gap:** We have **6 engineer-quarters** of net feature capacity in H1 across core squads. The 6 candidate initiatives demand **14 engineer-quarters**. We are oversubscribed by **8 engineer-quarters**.
* **The Non-Negotiable Hard Commitments:**
  1. **Fernhill Enterprise SSO ($380k ARR contract penalty):** Must land in production by **end of Q2**. Effort: 2 eng-quarters.
  2. **Core Platform Database & Auth Migration (v3):** Effort: 3 eng-quarters. *Critical dependency:* It blocks both Granular RBAC and Multi-Region Data Residency. Without it, we cannot execute our enterprise expansion deals.
* **Absorbing H1 Capacity:** 
  * Fernhill SSO (2 Q) + Platform Migration v3 (3 Q) = **5 eng-quarters**. 
  * This leaves us with exactly **1 eng-quarter** remaining in H1.
* **Explicit Cuts / Deferrals:**
  * **Interactive 3D Executive Globe Dashboard (2 Q):** **Cut / Deferred.** It has zero customer tickets, zero sales requests, and zero discovery evidence. It was driven purely by an executive seeing a competitor's booth. Funding it would breach the Fernhill contract penalty or derail the core platform migration.
  * **Self-Serve Billing & Usage Portal (2 Q–3 Q):** Deferred to H2. While it saves CS ops time and has 95 tickets/month, it loses out to contractual obligations and foundational scalability blockers.
  * **Granular RBAC (2 Q) & Multi-Region Data Residency (3 Q):** Both are technically blocked by Platform Migration v3. Platform migration must complete first (H1); these can then be staffed and delivered in **H2**.

---

## 2. Prioritisation Table

| Initiative | Business Outcome | Evidence Strength | Urgency / Risk | Effort | H1 Horizon / Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fernhill Enterprise SSO** | Secures $380k ARR MSA; avoids 15% ($57k) penalty | Contractual guarantee | **Critical** (Deadline: End of Q2) | 2 Eng-Q | **Now (Q1–Q2)** |
| **Platform Migration (v3)** | Unlocks RBAC & Multi-Region Data Residency | Architectural necessity | **Critical** (Blocks H2 revenue) | 3 Eng-Q | **Now (Q1–Q2)** |
| **Granular RBAC** | Unlocks 14 enterprise prospects ($1.1M pipeline) | 14 verified customer requests | High (Blocked by Platform Migration) | 2 Eng-Q | **Next (H2)** |
| **Multi-Region Data Residency** | Unlocks 6 DACH expansion deals | 6 verified enterprise deals | High (Blocked by Platform Migration) | 3 Eng-Q | **Next (H2)** |
| **Self-Serve Billing Portal** | Reduces 95 monthly tickets (~0.5 FTE CS ops) | Support metrics | Medium | 2 Eng-Q | **Later (H2/H3)** |
| **3D Executive Globe Dashboard** | None (Executive preference) | Zero customer / sales evidence | None (Pure distraction) | 2 Eng-Q | **Not Doing / Cut** |

---

## 3. Internal Roadmap (Now / Next / Later)

### **Now (H1 — Committed & Active)**
* **Core Platform Database & Auth Migration (v3)** (3 Eng-Q, Q1–Q2)
  * *Outcome:* Modernized schema and auth layer, unblocking all enterprise security and compliance features.
  * *Dependencies & Risks:* High engineering complexity; must be closely monitored to prevent slip into Q3.
* **Fernhill Enterprise SSO (SAML + OIDC)** (2 Eng-Q, Q1–Q2)
  * *Outcome:* Production-ready SSO for Fernhill Manufacturing.
  * *Dependencies & Risks:* Contractual penalty ($57k credit) if not live by June 30.

### **Next (H2 — High-Confidence Candidates, Post-Migration)**
* **Granular Role-Based Access Control (RBAC)** (2 Eng-Q, Q3)
  * *Outcome:* Granular permissioning for enterprise security teams ($1.1M pipeline).
  * *Dependencies:* Fully unblocked upon completion of Platform Migration v3.
* **Multi-Region Data Residency (EU/UK)** (3 Eng-Q, Q3–Q4)
  * *Outcome:* Data sovereignty compliance for DACH expansion deals.
  * *Dependencies:* Fully unblocked upon completion of Platform Migration v3.

### **Later (Directional Themes — No Hard Dates)**
* **Self-Serve Billing & Usage Portal** (2 Eng-Q)
  * *Revisit Trigger:* Evaluated for capacity once H2 platform features are underway or if CS support volume spikes past threshold.
* **Interactive 3D Executive Globe Dashboard**
  * *Status:* Dropped. Will only be reconsidered if backed by structured customer demand and clear ROI.

---

## 4. Conference-Safe View (Keynote Slide Ready)

Marketing asked for a crisp slide showing our plans with Q1/Q2/Q3/Q4 buckets. To protect our delivery credibility and avoid contractual or pipeline exposure, **we must structure this around customer outcomes and strategic horizons rather than internal engineering milestones or unverified fluff.**

### **Keynote Slide Structure: "Next-Year Product Roadmap"**

> **Subtitle:** *Scaling for Enterprise Trust, Security, and Global Growth*

* **Q1–Q2: Enterprise Trust & Core Modernization**
  * **Enterprise SSO & Advanced Security:** Delivering production-grade SAML and OIDC integration to meet our largest enterprise deployment commitments and compliance baselines.
  * **Core Infrastructure Scaling:** Laying down a high-performance database and authentication v3 architecture to support massive scale, multi-region readiness, and advanced access controls.

* **Q3–Q4: Enterprise Scale & Global Expansion**
  * **Granular Access Control (RBAC):** Advanced role-based permissions designed for complex enterprise organizational hierarchies.
  * **EU/UK Multi-Region Data Residency:** Localized data storage and processing infrastructure to support seamless regional expansion for European customers.

* **Looking Ahead (Beyond):**
  * **Streamlined Self-Serve Billing & Account Management:** Automated usage and billing portals to make managing your subscription effortless.

---

### ⚠️ Guardrails for Marketing & Stage Presentation:
1. **No Specific Dates for H2:** Q3 and Q4 are framed as broad half-year horizons, protecting us if migration work shifts schedules.
2. **Omit the Globe Dashboard:** Keeps the keynote focused entirely on high-value customer and revenue drivers ($1.1M pipeline + DACH deals + Fernhill MSA).
3. **Aligns with Engineering Reality:** Matches our exact 6 engineer-quarter net capacity without over-promising.
