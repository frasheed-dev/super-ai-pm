# H1 Roadmap Trade-Off Analysis & Renewal Strategy

---

## 1. Trade-Off Summary

We face a capacity crunch: net realistic H1 feature capacity is **5.5 engineer-quarters (EQ)** after factoring in mid-Q1 through Q2 parental/sabbatical leave for two senior backend engineers, down from the 8 EQ assumption.

Total requested/pending H1 scope requires **11.0 EQ**—more than double our...more than double our available capacity. 

Here is the prioritized H1 trade-off plan, internal roadmap, and customer letter strategy:

---

## 2. Prioritization & Capacity Allocation (5.5 EQ Total)

| Initiative | Effort | Evidence Strength | Urgency & Risk | Decision / Horizon |
| :--- | :--- | :--- | :--- | :--- |
| **2. Scheduled Audit Export** | 1.5 EQ | **Hard Contractual Commitment** | **Critical:** MSA Amendment #2 penalty deadline of **31 May** ($42k service credit risk for Alderwick). | **NOW (H1)**<br>*(Leaves 4.0 EQ)* |
| **3. Identity-Service Rewrite** | 2.0 EQ | **Architectural Prerequisite** | **High:** Required blocker for both SSO Rewrite and Field Mobile App. | **NOW (H1)**<br>*(Leaves 2.0 EQ)* |
| **4. SSO Rewrite (SAML/OIDC)** | 1.5 EQ | **High Demand** (9 enterprise accounts, $840k pipeline, Penrose security) | **High:** Unblocks major enterprise pipeline deals and Penrose security reqs. | **NOW (H1)**<br>*(Leaves 0.5 EQ)* |
| **6. Public API Rate-Limit Controls** | 1.0 EQ | **Operational Stability** (3 P2 alerts, 6 accounts) | **Medium-High:** Prevents noisy-neighbor outages. | **NEXT / Later** *(Deferred to protect core commitments due to capacity limit)* |
| **5. Field Mobile App (iOS/Android v1)** | 2.5 EQ | **Moderate** (Alderwick IT casual mention in Oct + 4 prospects) | **Blocked:** Requires Identity Rewrite first (2.0 EQ). Cannot fit entirely into H1 remaining capacity. | **NEXT** *(Targeted for late H1/H2 post-Identity core)* |
| **1. Reporting v2 (Custom Dashboards)** | 2.5 EQ | **Weak / Loud Anecdote** (14% weekly usage on v1, 0 other requests, no discovery/tickets) | **Low Product Demand:** Driven solely by Penrose VP of Ops (Nadia) vocal QBR escalation. | **DEFERRED / CUT** *(Do not commit; redirect Nadia to saved views / exports)* |

---

## 3. Internal R&D Roadmap (H1)

### **NOW (Active H1 Delivery — Total: 5.5 EQ)**
1. **Identity-Service Rewrite (2.0 EQ)** — Establishes core token/session architecture.
2. **SSO Rewrite - Multi-IdP SAML/OIDC (1.5 EQ)** — Unlocks enterprise security requirements ($840k pipeline + Penrose security).
3. **Scheduled Audit Export (1.5 EQ)** — Automated CSV + signed manifest. **Hard deadline: 31 May** to protect Alderwick MSA credit.
4. **Buffer / KTLO & Core Stability (0.5 EQ)** — Absorbs part of the leave impact.

### **NEXT (Queued for H2 / Post-Identity Core)**
- **Field Mobile App (iOS/Android v1):** Unblocked once Identity Core stabilizes.
- **Public API Rate-Limit Controls & Usage Dashboard.**

### **DEFERRED / OUT OF SCOPE FOR H1**
- **Reporting v2:** Explicitly cut from H1 due to zero broad demand and heavy capacity drain (2.5 EQ).

---

## 4. Strategy for Customer Renewal Letters

### **Alderwick Logistics ($420k ARR, renews 15 April)**
* **The Challenge:** Marcus emailed their IT director in October saying mobile would "land in Q2", and they want confidence ahead of 15 April procurement. They also care deeply about audit logs.
* **The Message:** Lead heavily with **Scheduled Audit Export** (confirming active delivery for spring/early summer production rollout ahead of the May boundary) and address the **Field Mobile App**.
* **Drafting Guidance (Customer-Safe Language):** Avoid hard calendar months/quarters. Emphasize that audit automation is actively in delivery for the current spring cycle, and mobile follows immediately upon core token architecture finalization.

### **Penrose Care ($390k ARR, renews 30 April)**
* **The Challenge:** Nadia (VP of Ops) is fixated on **Reporting v2** at every QBR. Meanwhile, their security team desperately needs the **SSO Rewrite**.
* **The Message:** Frame **SSO Rewrite (SAML/OIDC)** as the immediate priority answering their security team's architecture requirements. For reporting, pivot away from an unvalidated v2 rewrite and instead offer immediate power-user alternatives (enhanced CSV exports / saved dashboard filters) while keeping Reporting v2 under evaluation for future roadmap cycles.

---

## 5. Recommended Next Steps

1. **Internal Alignment:** Brief Devon (VP Eng) and Marcus/Hannah (Sales/CS) on the 5.5 EQ reality and the decision to drop Reporting v2 and defer API controls/Mobile v1.
2. **Draft Letters:** Review customer-safe roadmap wording for Alderwick and Penrose to ensure zero unapproved contractual date liabilities while satisfying procurement requirements.
