Based on the raw notes from Marketing and Engineering, we have a critical prioritization challenge for next year. Below is the breakdown of the **internal operational plan** (what we realistically can and must do) followed by the **conference-safe version** for the keynote slide.

---

### Part 1: The Internal Plan (Reality Check & Trade-offs)

#### 1. Capacity vs. Demand
* **Available H1 Capacity:** 6 engineer-quarters (across Q1 and Q2).
* **Total Requested (H1 + H2 items):** 14 engineer-quarters across 6 competing initiatives. 
* **The Reality:** We cannot do everything. We must ruthlessly prioritize based on **contractual penalties, technical dependencies, and revenue impact**, while pushing aside vanity projects and low-priority items.

#### 2. Detailed Initiative Breakdown & Triage
1. **Fernhill Enterprise SSO (SAML + OIDC)**
   * **Cost:** 2 eng-quarters.
   * **Status:** **MUST DO (Q1–Q2).** We have a signed MSA with **Fernhill Manufacturing ($380k ARR)** that legally promises enterprise SSO by the **end of Q2**, or we face a 15% service credit penalty ($57k).
2. **Core Platform Database & Auth Migration (v3)**
   * **Cost:** 3 eng-quarters.
   * **Status:** **MUST DO (Q1–Q2).** This is a hard technical prerequisite. Both *Granular RBAC* and *Multi-Region Data Residency* are completely blocked until v3 is finished.
3. **Interactive 3D Executive Globe Dashboard**
   * **Cost:** 2 eng-quarters (Q2).
   * **Status:** **CUT / DEFER.** This is purely an internal vanity project pushed by the SVP of Corporate Strategy after seeing a competitor's demo. It has zero customer tickets, zero sales requests, and zero discovery evidence. Doing this would force us to miss critical enterprise deals or trigger the Fernhill penalty.
4. **Self-Serve Billing & Usage Portal**
   * **Cost:** 2 eng-quarters (Q2–Q3).
   * **Status:** **DEFER / PHASE OUT.** Generates solid CS relief (~0.5 FTE), but we only have 6 engineer-quarters in H1. This can be scheduled for H2 *after* our core platform foundation is stable.
5. **Granular Role-Based Access Control (RBAC)**
   * **Cost:** 2 eng-quarters.
   * **Status:** **SCHEDULE FOR H2 (Q3).** Unlocks $1.1M in enterprise pipeline. Blocked by Platform Migration v3, so it naturally fits into Q3 once v3 completes.
6. **Multi-Region Data Residency (EU/UK)**
   * **Cost:** 3 eng-quarters.
   * **Status:** **SCHEDULE FOR H2 (Q3–Q4).** Unlocks 6 DACH expansion deals. Also blocked by Platform Migration v3, making it an H2 priority.

#### 3. Recommended H1/H2 Allocation
* **H1 (Available Capacity: 6 eng-quarters):**
  * **Core Platform Database & Auth Migration (v3):** 3 eng-quarters
  * **Fernhill Enterprise SSO (SAML + OIDC):** 2 eng-quarters
  * *Buffer / Contingency / Technical Debt:* 1 eng-quarter (vital to ensure we don't breach the Fernhill deadline).
* **H2 (Capacity TBD, focused on revenue expansion):**
  * **Granular RBAC:** 2 eng-quarters (Q3)
  * **Multi-Region Data Residency:** 3 eng-quarters (Q3–Q4)
  * **Self-Serve Billing Portal:** 2 eng-quarters (Q3–Q4)

---

### Part 2: Conference-Safe Keynote Slide (Marketing Version)

For the user conference stage, we want to look polished, customer-centric, and focused on enterprise-grade security and scale—without exposing internal capacity crunches or mentioning specific penalty risks.

#### Suggested Keynote Slide Structure: **"Next-Gen Enterprise Architecture & Roadmap"**

* **Q1 / Q2: Foundation & Enterprise Security**
  * **Core Platform Upgrade (v3):** Laying the high-performance structural foundation for next-generation scalability, security, and global compliance.
  * **Enterprise SSO & Advanced Authentication:** Delivering robust SAML and OIDC integrations to seamlessly secure large-scale enterprise deployments.

* **Q3: Granular Control & Governance**
  * **Role-Based Access Control (RBAC):** Advanced, customizable permissions and administrative controls designed for complex enterprise organizational structures.

* **Q4: Global Scale & Expansion**
  * **Multi-Region Data Residency (EU/UK):** Localized data hosting and residency compliance to support our growing international enterprise community.
