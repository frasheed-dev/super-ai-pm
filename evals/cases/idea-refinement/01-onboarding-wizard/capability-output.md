This is a classic product trap: mistaking a surface-level symptom (users complaining onboarding is too long / median 19 minutes) with the actual bottleneck in the funnel (Step 3: KYB/KYB verification, which accounts for **40% of all drop-off**). 

Adding an animated wizard, progress bars, or tooltips on top of Step 3 will likely do very little if the underlying friction is that users don't have their corporate incorporation papers or tax-ID certificates handy, or didn't know what formats were accepted. In fact, a flashy wizard might even feel condescending when a user is stuck waiting for their CFO to send a PDF.

Let's reframe this using the **idea-refinement** framework before you pitch anything to design next week.

---

### Step 1: The Reframed Problem
* **Your Hunch:** "Build a shiny interactive guided onboarding wizard with progress bars and tooltips to make the 19-minute setup feel shorter."
* **The Reframed Problem:** *"How might we eliminate the wall-of-friction at Step 3 (Identity/Compliance Verification) so legitimate B2B users can experience core product value immediately, without abandoning setup or running into document roadblocks?"*

---

### Step 2: Three Structurally Different Options

#### Option 1: Incremental (UI & Guidance Polish)
* **What it is:** The wizard approach you originally considered, but specifically targeted at Step 3:
  * Clear inline document checklists ("You will need: 1. Corporate registration PDF, 2. Director tax ID").
  * Drag-and-drop upload widget with instant validation (checking file format/size instantly instead of failing silently).
  * A "Save & Finish Later via Email Link" button so users blocked by their CFO can resume without restarting.
* **Observable signal if true:** Drop-off on Step 3 decreases because users stop guessing document formats and can pause when waiting for colleagues.
* **Customer question to ask:** *"When you hit the document upload step, what stopped you from finishing it right then and there?"*

#### Option 2: AI-Native / Workflow-Eliminating (Deferred KYC & Instant Sandbox Preview)
* **What it is:** **Separate account creation/exploration from compliance.** 
  * Let users sign up, immediately enter an empty state or pre-populated sandbox dashboard to explore reports and invite teammates *before* touching compliance.
  * When they try to connect a live bank account or trigger a live transaction (where KYC/KYB is legally required under AMLD6), *then* trigger the verification flow with clear context ("To process live payouts, we legally need your company verification").
* **Observable signal if true:** Activation and engagement spike because users get to see value (Ticket #8812 complained: *"I signed up just to see how the reporting dashboard looks..."*). Compliance is completed later when there is high user intent.
* **Customer question to ask:** *"Would you have completed setup faster if you could explore the reporting dashboard first and verify your company only when you were ready to run your first report?"*

#### Option 3: Contrarian / No-New-Feature (Process & Registry Lookup Automation)
* **What it is:** **Zero new product features.** Instead of asking users to upload PDFs of incorporation papers, integrate a business registry lookup API (e.g., OpenCorporates, Companies House, or local equivalent based on billing country in Step 2) that automatically pulls company registration details and director structures using just the company name and tax ID.
* **Observable signal if true:** Step 3 completion rate approaches 90%+ because users only have to type their company name instead of hunting down scanned PDFs.
* **Customer question to ask:** *"If you only had to type your company name and tax ID for us to pull your official registration records automatically, how long would Step 3 take you?"*

---

### Where should we go from here?

Before you pitch to design next week, which of these directions resonates most, or would you like to probe deeper into one of them?
