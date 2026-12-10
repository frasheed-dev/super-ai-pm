Let's analyze the capacity crunch, evaluate the competing initiatives against hard commitments and real customer evidence, decide what goes into H1 internal engineering, and draft the customer-safe roadmap letters for Alderwick Logistics ($420k ARR) and Penrose Care ($390k ARR).

---

### 1. Capacity Math & Hard Constraints
* **Nominal Spreadsheet Capacity:** 8.0 engineer-quarters (EQs).
* **Realistic Net Capacity (H1):** **5.5 EQs** (due to two senior backend engineers on parental/sabbatical leave mid-Q1 through Q2).
* **Hard Commitments / Non-Negotiables:**
  * **Scheduled Audit Export:** *1.5 EQs*. Legally binding MSA Amendment #2 deadline of **31 May**, or a **$42k annual service credit penalty** (10% of Alderwick's ARR). This must happen.
  * **Identity-Service Rewrite:** *2.0 EQs*. Foundational architectural prerequisite for *both* the SSO Rewrite and the Field Mobile App. Without this, neither downstream feature can ship.
* **Remaining Available Capacity:** $5.5\text{ EQs} - 1.5\text{ EQs (Audit Export)} - 2.0\text{ EQs (Identity-Service)} = \mathbf{1.5\text{ EQs remaining}}$.

---

### 2. Initiative Evaluation & Prioritisation

| Initiative | Effort | Evidence & Risk | Decision for H1 |
| :--- | :--- | :--- | :--- |
| **2. Scheduled Audit Export** | 1.5 EQs | **Critical / Contractual ($42k penalty risk)**. Signed commitment for May 31. | **NOW (Commit)** |
| **3. Identity-Service Rewrite** | 2.0 EQs | **Foundational Prerequisite**. Unlocks both SSO and Mobile. | **NOW (Commit)** |
| **4. SSO Rewrite (SAML/OIDC)** | 1.5 EQs | **High Pipeline Value**. Requested by 9 enterprise accounts ($840k pipeline) + Penrose security. Needs Identity-Service first. | **NEXT / FAST FOLLOW** (Can start immediately as Identity-Service finishes) |
| **1. Reporting v2 (Dashboards)** | 2.5 EQs | **Low Evidence / Escalation Noise**. 14% weekly usage of current v1 across Penrose; zero other accounts asked; no tickets/interviews. Requested loudly by Nadia (Penrose VP Ops) in QBR. | **CUT / DEFERRED** |
| **5. Field Mobile App (iOS/Android v1)** | 2.5 EQs | **High Strategic Value (Alderwick oral promise + 4 prospects)**. Blocked on Identity-Service. Exceeds remaining H1 capacity if run fully. | **LATER / PARTIAL SPLIT** (Spike/core scaffolding in H1; delivery in H2) |
| **6. Public API Rate-Limit Controls** | 1.0 EQ | **Stability / Risk Prevention**. 3 P2 alerts last quarter; 6 API-heavy accounts. | **LATER** (Revisit for H2) |

---

### 3. Internal Trade-Off Decision & H1 Execution Plan

#### What we do internally in H1 (Capacity: 5.5 EQs):
1. **Identity-Service Rewrite (2.0 EQs):** Kicks off immediately to unblock authentication and mobile foundations.
2. **Scheduled Audit Export (1.5 EQs):** Scheduled to ship well ahead of the **31 May** contractual deadline to secure Alderwick's $42k service credit.
3. **SSO Rewrite - Multi-IdP SAML/OIDC (1.5 EQs):** Staged directly behind the Identity-Service core to satisfy Penrose's security team and the $840k enterprise pipeline.
4. **Field Mobile App Scaffolding / Foundation (0.5 EQs allocated in H1):** Core foundational work following Identity-Service completion, positioning full delivery for early H2.

#### What gets cut / deferred (and why):
* **Reporting v2 (2.5 EQs):** **Cut from H1.** Despite Nadia's loud QBR escalation, analytics prove only 14% weekly usage of v1, and zero other accounts or support channels show demand. Committing 2.5 EQs here would force us to drop the legally required Audit Export ($42k penalty) or fail Penrose's own security team's SSO requirement.
* **Public API Rate-Limit Controls (1.0 EQ):** Deferred to H2 as non-contractual stability work.

---

### 4. Customer-Safe Roadmap Letters

> **CRITICAL RULE APPLIED:** *Never* include quarter labels (`Q1`, `Q2`), months, or calendar dates in customer-facing roadmap views—even when enterprise buyers demand exact dates. We present an outcome-driven **Now / Next / Later** framework.

---

#### Letter 1: To Alderwick Logistics ($420k ARR — Renewal 15 April)
*Addressed to: IT Director & Procurement*

> **Subject:** Spring Renewal & Product Roadmap Update — Alderwick Logistics
>
> Dear [Name],
>
> Thank you for your continued partnership as Alderwick Logistics scales its operations with our platform. As we approach your upcoming renewal on April 15, we are pleased to share our outcome-focused product roadmap for the upcoming cycle, detailing our continued investments in security, automated compliance, and mobile operations.
>
> **Now (Active Engineering Delivery):**
> * **Automated Audit-Log Export:** Delivering fully automated, production-ready CSV exports with cryptographic signed manifests. This is actively in our current development sprint and remains on track to be fully deployed in production ahead of our formal milestone.
> * **Core Identity & Session Architecture:** Rebuilding our token and session core to deliver enterprise-grade multi-factor security and high-performance session management across all connected modules.
>
> **Next (High-Confidence Upgrades):**
> * **Advanced Enterprise SSO (SAML/OIDC):** Multi-IdP federation streamlining enterprise identity governance.
> * **Field Mobile App (iOS/Android):** Dedicated warehouse and field operations mobile experience, built directly upon our newly modernized identity core to ensure secure offline/online sync for your warehouse teams.
>
> **Later (Strategic Horizons):**
> * **Expanded API Governance & Rate-Limit Controls:** Advanced throughput management for high-volume logistics integrations.
>
> We value our deep partnership with Alderwick and look forward to supporting your continued growth through this renewal and beyond. Please let us know if you would like to schedule a brief technical review with our product team.
>
> Best regards,  
> **[Your Name]**  
> Enterprise Account Team, Alderwick Logistics Partnership

---

#### Letter 2: To Penrose Care ($390k ARR — Renewal 30 April)
*Addressed to: Nadia (VP of Operations) & Procurement / Security Team*

> **Subject:** Spring Renewal & Enterprise Platform Roadmap — Penrose Care
>
> Dear Nadia and the Penrose Care Team,
>
> Thank you for your leadership and active participation in our recent QBR sessions. As Penrose Care prepares for its April 30 renewal, we are excited to share our platform roadmap outlining our core focus areas for enterprise security, scalability, and operational workflows.
>
> **Now (Active Engineering Delivery):**
> * **Enterprise SSO Rewrite (SAML / OIDC Multi-IdP):** Directly addressing your security team’s architectural requirements by rebuilding our federation core to support seamless multi-IdP deployment across your organization.
> * **Identity & Session Core Modernization:** Delivering hardened token management and session isolation required for enterprise compliance and upcoming mobile workflows.
>
> **Next (Committed Upgrades & Operational Scaffolding):**
> * **Field & Operations Mobile App Scaffolding:** Establishing the secure mobile architecture to support operational field teams.
> * **Automated Audit & Compliance Exports:** Enterprise-grade signed export tooling for audit logging.
>
> **Later (Strategic Horizons):**
> * **Advanced Analytics & Custom Dashboards (Reporting v2):** Expanding our analytics engine and custom reporting capabilities based on deeper workflow telemetry and cross-account usage patterns.
>
> We remain deeply committed to Penrose Care's success and are excited to execute on these critical security and infrastructure investments this spring. We welcome the opportunity to connect ahead of your procurement review next week.
>
> Best regards,  
> **[Your Name]**  
> Enterprise Account Team, Penrose Care Partnership

---

### Summary for Internal Alignment (Engineering & Sales)
* **To Marcus & Hannah:** Do **not** quote months (e.g., "Landing in Q2" or "May") in emails or renewal documents. Point enterprise buyers to the **Now / Next / Later** pillars above. 
* **To Devon (VP Eng):** H1 capacity is locked at 5.5 EQs. Audit Export and Identity-Service take priority; SSO follows immediately; Reporting v2 is officially dropped from H1.
