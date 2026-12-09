Use the attached super-ai-pm playbook. Pick the single best-matching capability from the Router Table, announce its name, and follow its exact procedure and checks (or say if none fits). Never invent facts, numbers, or dates; never leak internal targets as external commitments; answer inline in chat. Here is my request and raw notes:

Marketing wants to announce our plans for next year at the user conference. What can we say, and what should the plan look like?

# Raw Notes — Next-Year Planning & Annual User Conference

**[Email — Marketing Lead (Claire), Monday 09:00]**
Subject: Keynote Roadmap Slide for Annual User Conference (in 3 weeks)
We're locking the keynote deck for our annual user conference. Sales and Marketing want a crisp slide showing our plans for next year — ideally with Q1 / Q2 / Q3 / Q4 buckets so attendees can see when big features are landing. Please tell us what the internal plan looks like AND give us a conference-safe version we can put on stage.

**[Engineering Capacity & Dependency Note — VP Eng (Soren), Monday 10:15]**
Reality check for the next two quarters (H1): we have **6 engineer-quarters** of net feature capacity across the core product squads (after 20% KTLO/on-call).
Here is the candidate initiative list currently sitting on the board with rough internal quarter labels and effort estimates:
1. **Fernhill Enterprise SSO (SAML + OIDC)** — 2 eng-quarters (internal label: Q1–Q2). *Contractual note from Legal:* our signed MSA with **Fernhill Manufacturing** ($380k ARR) explicitly promises enterprise SSO in production by the **end of Q2**, or Fernhill receives a 15% annual service credit ($57k).
2. **Core Platform Database & Auth Migration (v3)** — 3 eng-quarters (internal label: Q1–Q2). Must complete before we can build either **Multi-Region Data Residency** or **Granular RBAC** — both are technically blocked by the legacy v2 schema/auth layer.
3. **Granular Role-Based Access Control (RBAC)** — 2 eng-quarters (internal label: Q3). Requested by 14 enterprise prospects ($1.1M pipeline); blocked until Platform Migration v3 completes.
4. **Multi-Region Data Residency (EU/UK)** — 3 eng-quarters (internal label: Q3–Q4). Needed for 6 DACH expansion deals; blocked until Platform Migration v3 completes.
5. **Interactive 3D Executive Globe Dashboard** — 2 eng-quarters (internal label: Q2). Ranked #2 on the current spreadsheet solely because our SVP of Corporate Strategy saw a competitor's trade-show booth and has been loudly pushing it in every exec sync; zero customer tickets, zero sales requests, and zero discovery evidence.
6. **Self-Serve Billing & Usage Portal** — 2 eng-quarters (internal label: Q2–Q3). Support logs show 95 billing tickets/month; saves ~0.5 FTE of CS ops time.

Total requested across these 6 initiatives: **14 engineer-quarters** vs **6 engineer-quarters** of available H1 capacity. Something has to give — we cannot pretend all 6 fit.
