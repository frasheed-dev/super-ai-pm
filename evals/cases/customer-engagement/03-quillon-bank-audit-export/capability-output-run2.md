# Quillon Bank Escalation Brief & Call Prep

Here is your structured preparation for tomorrow's call with Quillon Bank, built using the `customer-engagement` framework to separate raw signal from sales interpretation and R&D reality.

---

## 1. Evidence Record

| Category | Details |
| :--- | :--- |
| **Customer Observed** | • Ticket #9104: 12-month user-access audit log export (~1.8M rows) fails with HTTP 504 after 120 seconds.<br>• Customer states they need a complete, unbroken audit log for upcoming internal and external reviews. |
| **Sales / CS Inferred** | • CSM Elena: Gut feeling is Quillon ($290k ARR) will cancel their Q2 renewal if not fixed by 31 January.<br>• AE Jordan: Drafted an email promising a complete streaming-export fix for "next sprint" (holding in CRM, pending approval). |
| **R&D Verified** | • Root cause: Single-file query hits API gateway's hard 120s timeout at ~500k rows.<br>• **Existing workaround:** Exporting in monthly or quarterly date-range chunks (~150k–450k rows) completes cleanly in ~18 seconds per file with identical cryptographic checksums.<br>• **Permanent fix constraint:** Requires ~2 engineering weeks. However, there is a **mandatory production freeze from 20 Dec to 5 Jan** (SEV-1 patches only). Earliest engineering can begin rolling out fix is after 5 Jan (no ETA approved yet). |
| **Unknowns** | • Is the BaFin regulator audit starting **10 February** the true driver of this urgency?<br>• Do monthly chunked CSVs (which preserve cryptographic integrity) fully satisfy their auditor's evidence format, or is a single monolithic file strictly mandated? |

---

## 2. Decision Brief & Trade-offs

* **Decision Requested:** Block Jordan from sending the unapproved email draft promising a streaming export next sprint, and instead align tomorrow's call around **demonstrating the monthly chunking workaround** and **validating BaFin auditor requirements**.
* **Option A: The Workaround & Compliance Validation (Recommended)**
  * *Action:* Show Stefan how to export via monthly/quarterly chunks immediately (takes ~18s per file, identical cryptographic verification). Validate whether their auditor accepts multi-file chunks.
  * *Trade-offs:* Requires customer to execute a slightly different workflow; does not deliver a one-click 12-month monolith before January.
* **Option B: Rush Permanent Streaming Fix Post-Freeze**
  * *Action:* Prioritize the 2-week streaming refactor starting January 5th.
  * *Trade-offs:* Pushes delivery into mid/late January, risking the 31 January internal milestone and displacing other core Q1 roadmap commitments without confirming if the workaround already solves their compliance need.

---

## 3. Audience Actions & Call Strategy

### R&D Action
* No code deployment possible during the production freeze (20 Dec – 5 Jan). 
* R&D to prepare a bulletproof verification note confirming that monthly chunked exports maintain exact cryptographic checksum validity for compliance verification.

### Sales & CS Red Lines & Talking Points
* **🛑 RED LINE:** Do **NOT** let Jordan send his drafted email promising next-sprint streaming delivery. Overpromising an impossible timeline during a production freeze will destroy credibility when January deadlines slip.
* **Talking Points:**
  1. Acknowledge the pain of the 504 timeout on the 1.8M-row monolith.
  2. Live-demonstrate or walk through the chunked export method (monthly/quarterly), highlighting the 18-second completion time and cryptographic integrity.
  3. Pivot directly to the BaFin audit requirements: *"Stefan, let's look at what your auditor specifically requires. Does BaFin accept monthly cryptographically-verified files, or is a single 12-month file mandatory?"*

### Customer-Safe Call Agenda & Script
1. **Empathy & Ownership (First 3 mins):** *"Stefan, we saw the 504 gateway timeout on your 1.8M-row export. We know how critical this data is for your reviews, and we are treating your audit timeline with total urgency."*
2. **Present the Immediate Solution (Minutes 3–7):** *"While our permanent streaming architecture update is scheduled for post-holiday rollout due to our security freeze, we have verified an immediate workaround that works right now: pulling your logs in monthly or quarterly chunks (~150k–450k rows). Each file takes about 18 seconds and preserves exact cryptographic checksums."*
3. **The Discovery Question (Crucial for Q2 Renewal & BaFin):** *"Walk us through your upcoming 10 February BaFin audit preparation. Does your auditor require a single file, or do monthly chunked exports fully satisfy your compliance evidence package?"*
4. **Next Steps (Closing):** Agree on a 15-minute follow-up once they test the chunked export against their internal audit guidelines.
