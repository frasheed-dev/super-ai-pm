Let's break down the engineering capacity, the realistic internal plan, and what we can safely present on stage at the annual user conference.

---

### 1. The Internal Reality Check: Capacity vs. Demand

We have **6 engineer-quarters** of net feature capacity in H1 (Q1–Q2), but the candidate list totals **14 engineer-quarters** across the board. 

Let's look at the hard constraints and dependencies:
* **The Fernhill Contract ($380k ARR):** Enterprise SSO (SAML + OIDC) *must* be in production by the end of Q2, or we face a 15% annual service credit penalty ($57k). That's **2 eng-quarters**.
* **The Technical Bottleneck:** The **Core Platform Database & Auth Migration (v3)** takes **3 eng-quarters** and is a hard prerequisite for both *Granular RBAC* and *Multi-Region Data Residency*. 
* **The Math:** SSO (2) + Platform Migration v3 (3) = **5 out of our 6 available H1 engineer-quarters**. 
* **The Remaining Slot (1 eng-quarter):** We have 1 quarter remaining in H1. This leaves a tough choice among the remaining candidates:
  * *Interactive 3D Executive Globe Dashboard (2 eng-q):* Purely driven by executive enthusiasm (SVP saw a competitor's booth), zero customer demand, zero discovery. **Cut / Defer.**
  * *Self-Serve Billing & Usage Portal (2 eng-q):* High support volume (95 tickets/month), saves CS ops time. However, it requires 2 eng-quarters, which exceeds our remaining 1-quarter H1 budget unless we phase it or push it.
  * *Granular RBAC (2 eng-q) & Multi-Region Data Residency (3 eng-q):* Both are heavily blocked by Platform Migration v3 anyway, meaning they can only realistically start in H2 once platform migration wraps up and capacity frees up.

#### Recommended Internal Plan (H1 & H2)
* **Q1:** 
  * Core Platform Database & Auth Migration v3 (Part 1 / 1.5 eng-q)
  * Fernhill Enterprise SSO (Part 1 / 1.0 eng-q)
* **Q2:** 
  * Core Platform Database & Auth Migration v3 (Part 2 / 1.5 eng-q)
  * Fernhill Enterprise SSO (Part 2 / 1.0 eng-q — *locks in before the end-of-Q2 deadline*)
* **H2 (Q3–Q4):** 
  * Granular Role-Based Access Control (RBAC) (unblocked by v3 completion)
  * Multi-Region Data Residency (EU/UK) (unblocked by v3 completion)
  * Self-Serve Billing & Usage Portal (scheduled as capacity permits)
* **Backburner / Cut:** 
  * Interactive 3D Executive Globe Dashboard (Drop entirely — no customer ROI or technical alignment).

---

### 2. Conference-Safe Keynote Version (For the Stage)

Marketing and Sales need a crisp, exciting slide that reassures enterprise customers and prospects without over-promising exact internal sprint dependencies or exposing internal capacity crunches. 

We should frame the narrative around **Enterprise Security, Scale, and Control**, aligning with what drives our $1.1M pipeline and key accounts.

#### Suggested Keynote Roadmap Slide Structure

| Quarter / Milestone | Feature / Initiative | What to Highlight on Stage |
| :--- | :--- | :--- |
| **Q1–Q2** | **Enterprise Security & Foundation** | • **Enterprise SSO (SAML + OIDC):** Streamlined, secure enterprise login.<br>• **Core Infrastructure Modernization:** Upgrading platform architecture to power faster performance, rock-solid reliability, and advanced security capabilities coming later in the year. |
| **Q3** | **Advanced Access & Compliance** | • **Granular Role-Based Access Control (RBAC):** Fine-grained permissions and access governance tailored for large organizations. |
| **Q4** | **Global Expansion & Operations** | • **Multi-Region Data Residency (EU/UK):** Localized data storage and processing to support global expansion and regional compliance.<br>• **Self-Serve Billing & Usage Portal:** Simplified account management and transparent usage tracking. |

---

### Summary Recommendation for Claire (Marketing Lead)
1. **Internal Plan:** Acknowledge that we are prioritizing **Enterprise SSO** (to protect the Fernhill contract) and **Platform Migration v3** (to unblock our enterprise deals) for H1, while deferring the vanity 3D globe.
2. **On-Stage Message:** Present a clean, high-level quarterly progression focusing on *Enterprise Security & SSO* in H1, followed by *Granular RBAC* in Q3, and *Global Data Residency & Billing Portal* in Q4.
