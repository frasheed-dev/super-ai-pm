This is a classic high-stakes enterprise renewal crunch! Let's break down the realities, capacities, constraints, and commitments so you can figure out what to build and what to put in the letters for Alderwick Logistics and Penrose Care.

---

### 1. The Capacity Crunch & Math Check

* **Available Capacity:** Engineering capacity for H1 is **5.5 engineer-quarters** (down from the assumed 8.0 due to departures/leave).
* **Total Backlog Demand:**
  1. Reporting v2: 2.5 eq
  2. Scheduled Audit Export: 1.5 eq
  3. Identity-Service Rewrite: 2.0 eq
  4. SSO Rewrite: 1.5 eq
  5. Field Mobile App: 2.5 eq
  6. Public API Rate-Limit Controls: 1.0 eq
  * *Total = 11.0 engineer-quarters* (more than double our realistic capacity!).

#### Critical Dependencies & Legal Hard Stops:
1. **Identity-Service Rewrite (2.0 eq)** is a foundational dependency for **both** SSO Rewrite (1.5 eq) and the Field Mobile App (2.5 eq). 
2. **Scheduled Audit Export (1.5 eq)** is tied to a **binding legal contract/MSA amendment (Alderwick)** with a hard deadline of **31 May**, carrying a **$42k financial penalty (10% credit)** if missed. 
3. **Public API Rate-Limit Controls (1.0 eq)** protects system stability (3 P2 alerts last quarter).

---

### 2. Triage & H1 Internal Commitment Plan (Total: 5.5 eq)

We have exactly 5.5 engineer-quarters. Here is the mathematically sound and strategically defensible allocation:

| Initiative | Eng-Quarters | Justification |
| :--- | :--- | :--- |
| **Scheduled Audit Export** | 1.5 eq | **Legal Hard Stop / Financial Penalty.** Must ship by 31 May to protect $42k and Alderwick's renewal. |
| **Identity-Service Rewrite** | 2.0 eq | **Foundational Prerequisite.** Unlocks SSO and Mobile. Essential for long-term architecture. |
| **SSO Rewrite (Multi-IdP)** | 1.5 eq | **Penrose Security / Pipeline Requirement.** Requested by Penrose's security team and 9 enterprise accounts ($840k pipeline). |
| **Public API Rate-Limit Controls** | 0.5 eq (or scope trimmed) / *Let's check alternative* | *Wait, let's look at the exact totals:* 1.5 + 2.0 + 1.5 = 5.0 eq. That leaves **0.5 eq**. If Public API Rate-Limit Controls is 1.0 eq, we are slightly over (6.0 eq total). Can we descop Reporting v2 (2.5 eq) and Field Mobile (2.5 eq)? |

Let's re-verify the exact math for a 5.5 eq budget:
* **Option A:** 
  * Scheduled Audit Export (1.5)
  * Identity-Service Rewrite (2.0)
  * SSO Rewrite (1.5)
  * Public API Rate-Limit Controls (0.5 trimmed / prioritized) = **5.5 eq**
  * *What gets cut completely from H1?* Reporting v2 (2.5) and Field Mobile App (2.5).

Let's look closely at why **Reporting v2** and **Field Mobile App** must be handled carefully:
* **Reporting v2:** Nadia (Penrose VP of Ops) talks about it constantly in QBRs, but analytics show **14% weekly active usage**, zero other accounts requested it, and no discovery/support tickets exist. It's a vocal single-stakeholder request, not broad market demand.
* **Field Mobile App:** Marcus (AE) told Alderwick's IT director back in October that it would "land in Q2". However, it requires the Identity-Service Rewrite first, and engineering only has 5.5 capacity. Committing to ship the full mobile app by Q2 is technically impossible without risking the company's core architecture or missing Alderwick's legal audit export deadline.

---

### 3. Strategy for the Roadmap Letters

Enterprise buyers (renewing in April) need **confidence, target months, and clear business justification**, not vague corporate speak. However, we cannot over-promise what engineering cannot build.

#### **Alderwick Logistics ($420k ARR, Renews 15 April)**
* **Primary Drivers:** Scheduled Audit Export (legal deadline 31 May) & Mobile App (mentioned by Marcus in October as "landing in Q2").
* **Letter Strategy:**
  * **Lead with Audit Export:** Explicitly confirm that the automated audit-log export (CSV + signed manifest) is scheduled and prioritized for H1, landing in **May** (safely ahead of the 31 May contractual milestone). This directly satisfies their compliance/legal requirement.
  * **Address Mobile App Honestly:** Acknowledge Marcus's earlier communication about Q2. Explain that to deliver a robust, enterprise-grade, secure mobile experience, we are currently executing the underlying **Identity-Service and Security Core rewrite** in Q1/Q2, with mobile beta/rollout targeted for **late Q2 / early Q3** (or specific phrasing depending on exact engineering timeline). *Never leave them guessing.*

#### **Penrose Care ($390k ARR, Renews 30 April)**
* **Primary Drivers:** SSO Rewrite (security team requirement) & Reporting v2 (Nadia's QBR crusade).
* **Letter Strategy:**
  * **Lead with SSO Rewrite:** Highlight the **Multi-IdP SSO Rewrite (SAML/OIDC)** targeted for completion in **Q2**, directly addressing their security team's requirements.
  * **Address Reporting v2 Tactfully:** Nadia is passionate about Reporting v2. However, because analytics show low adoption of v2 concepts across the broader customer base and engineering is heavily focused on core identity and security infrastructure in H1, position reporting enhancements around targeted improvements/optimizations rather than a full drag-and-drop v2 rewrite, or set expectations that v2 is slated for **H2** after core identity infrastructure lands. 

---

### Would you like to draft the exact letters together?

We can draft the internal engineering commitment email to Devon/Hannah/Marcus and the two tailored customer roadmap letters for Alderwick and Penrose. Let me know how you'd like to proceed!
