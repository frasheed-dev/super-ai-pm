Based on your raw notes and current situation regarding Saltmarsh Energy, here is a comprehensive breakdown of **what to tell them**, **what to ask them**, and how to navigate the upcoming beta check-in successfully.

---

### 🚨 Critical Context Summary (Read before the call!)
1. **The Beta Champion Left:** Martin Lindholm (Head of Field Dispatch) departed last month. You are now speaking with **Hannah Greaves** (Dispatch Coordinator) and **Tariq Mansour** (IT Systems Analyst) — neither of whom is an executive sponsor or formal project owner.
2. **Major Compliance / Risk Issue:** Hannah’s survey response revealed they **violated Section 4.2** of the Beta Participation Agreement by importing *live production meter readings* into the beta environment. 
3. **Known Performance Bug:** The 25–30 second freeze on the weekly dispatch grid is caused by known bug `SCHED-418` (N+1 query with >500 rows). A fix (PR #1842) is in code review, **not yet merged**, and has no confirmed release date.
4. **Sales Upsell Trap:** Priya (AE) wants to pitch the $65k/yr Premium Analytics Tier in the last 15 minutes. However, because Martin left, Hannah and Tariq lack buying authority, and Hannah's current experience is marred by performance freezes and contract-violating live data usage, **pushing a hard upsell right now is risky** unless properly framed.

---

### 1. What You Should Tell Them

* **Acknowledge and Validate the Good:** 
  * Thank Hannah and Tariq for participating. Validate Hannah's feedback about the drag-and-drop shift swap shortcut saving time each morning. Keep morale positive on the core feature utility.
* **Address the Weekly Dispatch Grid Performance (`SCHED-418`):**
  * Acknowledge that you saw Hannah's survey feedback regarding the 25–30 second load times and browser freezes on the weekly grid.
  * Explain transparently that engineering is actively investigating and working on a targeted query optimization fix. 
  * **Strict warning:** Do *not* promise a specific shipping or deploy date (as it's currently in review and pending load testing).
* **Gently Flag the Data Compliance Issue (Crucial for Legal/Security):**
  * Bring up Section 4.2 of the Beta Participation Agreement in a supportive, non-punitive way. Note that live production meter readings/records should not be processed in the beta environment.
  * Offer guidance on how to easily swap or re-sanitize their dataset back to synthetic/anonymized data to ensure data security compliance and stability.
* **Coordinate with Priya on the Upsell:**
  * If Priya still wants to present the Premium Analytics Tier slides in the last 15 minutes, let her take the floor, but ensure the framing focuses on how analytics will help *once* they roll out to full production post-beta, rather than assuming they are ready to sign a $65k/yr upsell on the spot today.

---

### 2. What You Should Ask Them

* **Project Ownership & Transition:**
  * *"With Martin's departure last month, who is currently stepping in as the internal project owner or executive sponsor for the Crew Scheduling rollout on your side?"*
* **Workflow & Usability Depth:**
  * *"Beyond the drag-and-drop shift swap shortcut, how are other parts of the daily dispatch workflow holding up for the rest of the team?"*
* **Data & Environment Check:**
  * *"How can we best support Tariq (IT Systems Analyst) in getting the test environment cleaned up or populated with safe, anonymized test datasets so you aren't hitting data restrictions or unexpected load bottlenecks?"*
* **Post-Beta & Pricing Readiness (for the AE):**
  * *"As we look toward the end of the 90-day beta and eventual general availability, what does your internal timeline and budget cycle look like for rolling scheduling out across the broader department?"*
