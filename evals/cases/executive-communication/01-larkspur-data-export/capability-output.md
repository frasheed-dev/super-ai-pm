# Executive Brief: Regulated Data-Export Project Status & Decision

**Status:** 🟡 **Yellow (High Risk of Missing Commitment)**  
**Target:** Larkspur Health Production Delivery by **30 January** ($410k ARR + $180k Phase 2 expansion)  
**Decision Needed:** VP approval for $18k contractor spend by **Wednesday 17:00** (Procurement PO requirement).

---

### Bottom Line Up Front (BLUF)
The Regulated Data-Export project is **70% complete** (UI, queue, formatters, S3, and permissions built). However, the remaining 30%—envelope encryption with tenant KMS and tamper-evident cryptographic audit logs—represents our highest-risk engineering work, compounded by 50% security engineering staffing on incident response. Without immediate intervention, we will miss our contractual **30 January** delivery deadline for Larkspur Health, triggering an automatic **$41k penalty credit** and pausing their **$180k Phase 2 expansion**. 

**Action Required:** Approve bringing back vetted security contractor Marek (who built our KMS prototype last year) for 4 weeks at **$18k** (fully covered by existing Q1 unallocated engineering contingency).

---

### Key Pillars & Evidence

1. **Customer & Financial Impact (Larkspur Health):**
   - **Contract:** Schedule C mandates production delivery of encrypted, audit-logged export by **30 January**.
   - **Penalty Exposure:** Missing 30 January triggers an automatic **10% annual fee credit ($41,000)** and grants Larkspur the right to pause their **$180k ARR Phase 2 expansion**.
   - **Financial Trade-Off:** The $18k contractor spend preserves Q1 gross margin and protects $221k in combined ARR exposure ($41k penalty + $180k expansion).

2. **R&D Execution & Status:**
   - **Completed (70%):** Export scheduler UI, job queue wiring, CSV/JSON formatters, S3 provisioning, and basic admin permissions.
   - **Remaining (30%):** Envelope encryption (tenant-managed KMS keys, rotation, key-revocation) and tamper-evident cryptographic audit trail (signed hash chain, SIEM export). 
   - **Capacity Bottleneck:** Zero prior KMS envelope code exists in the current codebase, and security engineer Anika is split 50% on incident response. Internal target of 15 January is unachievable without help; slip risk extends to mid-February.

3. **Risk Mitigation & Trade-Offs:**
   - **Vetted Contractor Available:** Marek (trusted security contractor who built our KMS prototype last year) is available to start **this Thursday** for 4 weeks at $18k total.
   - **Procurement Gate:** Requires VP sign-off by **Wednesday 17:00** so procurement can issue the PO by Thursday morning.

---

### Decision Options

| Option | Cost | Timeline Impact | Financial & Contractual Outcome |
| :--- | :--- | :--- | :--- |
| **Option A: Engage Contractor (Recommended)** | $18k (Q1 Contingency) | Hits QA in time for **30 January** delivery | **Zero penalty**, Phase 2 expansion ($180k) proceeds on schedule. Net savings over penalty: $23k. |
| **Option B: Hold Line / Internal Only** | $0 | Slips past 30 January (Mid-Feb) | Triggers **$41k penalty credit** and pauses **$180k expansion**. |

---

### Next Milestone
* **Immediate Decision:** VP approval by **Wednesday 17:00** to issue PO for Marek's Thursday start.
* **Production Delivery Checkpoint:** **30 January** (Larkspur Health SLA).
