Based on the raw notes from Engineering (Soren) and Marketing (Claire), we face a stark capacity crunch: **14 engineer-quarters** of requests versus **6 engineer-quarters** of available H1 capacity across our core product squads. 

Furthermore, **Marketing's request for Q1/Q2/Q3/Q4 quarterly buckets on stage at the user conference violates safe communication guidelines.** Providing external quarterly dates for unreleased, multi-quarter features (especially when heavily blocked and understaffed) risks severe contractual and sales fallout if internal timelines slip.

Here is the internal reality, the necessary trade-off decisions, and a conference-safe keynote version.

---

### Part 1: The Internal Plan & Trade-Off Analysis

#### Capacity vs Demand Summary
* **Available H1 Capacity:** 6 engineer-quarters (after 20% KTLO / on-call).
* **Total Requested (6 Initiatives):** 14 engineer-quarters.
* **The Math:** We can only commit to roughly **two major initiatives** (or one major platform foundation + one dependent initiative) in H1.

#### Initiative Prioritization & Evidence Audit
1. **Core Platform Database & Auth Migration (v3)** — *3 eng-quarters (Internal: Q1–Q2)*
   * *Verdict:* **MUST DO NOW**. Zero customer-facing flair, but it is a hard technical prerequisite blocking *both* Granular RBAC and Multi-Region Data Residency. Without this, the rest of our enterprise roadmap stalls.
2. **Fernhill Enterprise SSO (SAML + OIDC)** — *2 eng-quarters (Internal: Q1–Q2)*
   * *Verdict:* **MUST DO NOW (Contractual Risk)**. Bound to a signed MSA with Fernhill Manufacturing ($380k ARR). Missing production delivery by end of Q2 triggers a 15% annual service credit ($57k) penalty. 
3. **Interactive 3D Executive Globe Dashboard** — *2 eng-quarters (Internal: Q2)*
   * *Verdict:* **CUT / DROP**. Ranked #2 solely due to executive HiPPO (Highest Paid Person's Opinion) after seeing a trade-show booth. Zero customer tickets, zero sales requests, zero discovery evidence. **Do not build.**
4. **Self-Serve Billing & Usage Portal** — *2 eng-quarters (Internal: Q2–Q3)*
   * *Verdict:* **DEFER TO LATER**. High CS efficiency value (95 tickets/mo, saves ~0.5 FTE), but it competes directly with core migration and SSO capacity in H1.
5. **Granular Role-Based Access Control (RBAC)** — *2 eng-quarters (Internal: Q3)*
   * *Verdict:* **SCHEDULE FOR NEXT (H2)**. High revenue impact ($1.1M pipeline across 14 enterprise prospects). Unblockable once Platform Migration v3 finishes.
6. **Multi-Region Data Residency (EU/UK)** — *3 eng-quarters (Internal: Q3–Q4)*
   * *Verdict:* **SCHEDULE FOR NEXT / LATER (H2+)**. Unlocked by Platform Migration v3; critical for 6 DACH expansion deals.

---

### Part 2: Internal Roadmap (Now / Next / Later)

| Horizon | Initiative | Effort | Target Window | Dependencies & Notes |
| :--- | :--- | :--- | :--- | :--- |
| **NOW (H1 Committed)** | **1. Core Platform Database & Auth Migration (v3)** | 3 eng-q | Q1–Q2 | Unblocks RBAC & Data Residency. Critical technical foundation. |
| **NOW (H1 Committed)** | **2. Fernhill Enterprise SSO (SAML + OIDC)** | 2 eng-q | Q1–Q2 | **Contractual deadline:** Must ship by end of Q2 to avoid $57k credit penalty ($380k ARR account). |
| **NEXT (H2 Candidates)** | **3. Granular RBAC** | 2 eng-q | H2 | Blocked by Platform Migration v3. Unlocks $1.1M enterprise pipeline (14 prospects). |
| **NEXT / LATER** | **4. Multi-Region Data Residency (EU/UK)** | 3 eng-q | H2–Q4 | Blocked by Platform Migration v3. Unlocks 6 DACH expansion deals. |
| **LATER** | **5. Self-Serve Billing & Usage Portal** | 2 eng-q | Future | High support ticket volume; evaluate for post-H2 capacity. |
| **CUT / DROPPED** | **6. Interactive 3D Executive Globe Dashboard** | 2 eng-q | Never | Zero customer demand; driven purely by executive trade-show envy. |

---

### Part 3: Annual User Conference Keynote Slide (Conference-Safe View)

> **⚠️ Rule applied:** *Zero quarter labels (`Q1`, `Q2`, `Q3`, `Q4`), months, or calendar dates appear in any customer- or conference-facing view.* Internal target dates are never external commitments. Providing exact quarterly dates for unverified, highly dependent features risks breaking enterprise trust and legal exposure if execution slips.

Instead, present an **Outcome-Based Theme Roadmap** using **Now / Next / Later**:

```markdown
# [Slide Title]: Enterprise Scale & Security Roadmap

### 🚀 Now (In Active Development & Delivery)
* **Enterprise Identity & Access:** Native SAML and OIDC enterprise SSO integration supporting strict organizational security compliance.
* **Core Architecture Modernization:** Deep database and authentication infrastructure upgrades laying the foundation for global enterprise scale.

### 🔭 Next (Coming Soon / Active Discovery)
* **Granular Role-Based Access Control (RBAC):** Advanced permission models and team-level access governance for complex enterprise environments.
* **Global Data Residency:** Regional data storage and compliance infrastructure tailored for European and international expansion.

### 🔮 Later (On Our Horizon)
* **Streamlined Billing & Self-Serve Management:** Automated usage visibility and self-service account administration to streamline operations.
```

### What to Tell Claire (Marketing Lead)
1. **Explain why quarterly dates cannot go on stage:** We have 14 quarters of demand against 6 quarters of capacity. Promising specific features in Q3/Q4 on stage—especially items like Multi-Region Residency or RBAC that are technically blocked by our active Platform Migration v3—invites massive customer churn and sales credibility loss if timelines slide.
2. **Offer the clean slide copy above:** It satisfies Sales and Marketing's desire for a forward-looking roadmap slide while maintaining strict organizational protection against uncommitted dates.
3. **Confirm the executive cuts:** Point out that the 3D Executive Globe Dashboard has been rightfully dropped due to zero customer evidence, freeing up capacity for actual revenue drivers.
