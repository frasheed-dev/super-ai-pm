This is a classic product dilemma: users are screaming that onboarding is too long, but looking closely at your data reveals a much more nuanced picture. 

Before committing to a shiny guided wizard with progress bars and tooltips, let's analyze what the data is actually telling us and why a wizard might be treating the symptom rather than the disease.

---

### 1. The Real Bottleneck: Step 3 is a Wall, Not a Maze
Look at your funnel drop-off:
* Steps 1, 2, 4, 5, and 6 have healthy completion rates (82%–94%). 
* **Step 3 (KYC/KYB Verification) is swallowing 40% of all drop-off.** Only 52% of users who reach Step 3 finish it.

**Why a Wizard Won't Fix Step 3:**
A guided wizard improves *usability and flow* (e.g., clicking "Next", seeing a progress bar, nicer tooltips). But user drop-off at Step 3 isn't happening because the form is hard to click or users are confused about where the "Next" button is. It's happening because **Step 3 requires heavy, offline administrative work** (chasing a CFO for tax-ID certificates, finding corporate incorporation papers, digging up director passports). 

No amount of progress bars or tooltips will make corporate documents appear any faster when a user doesn't have them on hand.

---

### 2. The Core Strategic Options

When presenting to design and leadership next week, pitching a standard "guided wizard" across the board might backfire if it doesn't address the legal and behavioral reality of Step 3. Instead, consider these three paths:

#### Option A: Deferred Verification / "Freemium Sandbox" (Recommended for Activation)
* **How it works:** Allow users to skip Step 3 (KYB/KYC) immediately after Step 2, dropping them straight into a read-only or sandbox dashboard to explore reports and invite teammates (Steps 4–6). Lock live transactions/payouts with a persistent, non-intrusive banner (*"Verify your business to start accepting live payments"*).
* **Pros:** Directly addresses Ticket #8812 (*"I signed up just to see how the reporting dashboard looks"*). Dramatically boosts immediate activation and engagement.
* **Cons:** Delays compliance check until transaction time; requires engineering work to decouple features from KYC.

#### Option B: Asynchronous "Save & Continue Later" + Magic Link
* **How it works:** If verification *must* happen early due to strict risk policies, remove the friction of stopping the session. Make Step 3 skippable via a *"Complete later & explore dashboard"* button, and email the user a secure magic link to upload docs when their CFO has them ready (solving Ticket #8839).
* **Pros:** Prevents users from getting trapped in an onboarding dead-end.
* **Cons:** Requires tracking pending verification states across user sessions.

#### Option C: The Guided Wizard (Your Original Proposal) + UX Polish
* **How it works:** Multi-step wizard with step indicators, animations, tooltips, and clear inline guidance on accepted document formats and file sizes (directly addressing Ticket #8851).
* **Pros:** Great for overall UX polish, makes the early steps feel snappy and professional.
* **Cons:** Will have **zero impact** on users who abandon because they don't have their tax-ID certificate handy.

---

### 3. Recommended Next Steps Before Next Week

Before walking into the design meeting, you can strengthen your pitch by gathering quick qualitative insights:
1. **Micro-Survey / Exit Intent:** Add a single-question exit poll right on Step 3 (*"What's preventing you from completing verification right now?"* with options like *"Don't have documents handy"*, *"Worried about privacy"*, *"Will do later"*).
2. **Reframe the Pitch to Design:** Instead of *"Let's build a wizard to fix onboarding length,"* pitch: **"Let's decouple exploration from compliance."** Show how moving KYC/KYB to an asynchronous or deferred step removes the 40% drop-off wall while using a polished wizard for the remaining steps.

Would you like to drill deeper into how to structure a deferred compliance flow with Miriam (Risk & Legal), or outline the wireframes for a hybrid wizard approach?
