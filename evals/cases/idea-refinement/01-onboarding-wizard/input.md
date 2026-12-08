# Raw Notes — B2B Onboarding Drop-Off Investigation

**[PM Scratchpad — Monday]**
New workspace sign-ups keep complaining that onboarding takes too long (median 19 minutes across 6 steps). I'm pretty sure building a shiny interactive **guided onboarding wizard** with progress bars and tooltips will fix it, and I'd like to pitch that to design next week. Here's the data I pulled together first.

**[Funnel Analytics Extract — Last 60 Days (410 New Business Sign-Ups)]**
- Step 1 (Account email & password): 94% complete
- Step 2 (Company profile & billing country): 88% complete
- Step 3 (**Business & Identity Verification — KYC/KYB document upload**): **40% of all onboarding drop-off happens right here** (only 52% of users who reach Step 3 finish it).
- Step 4 (Invite teammates): 89% of Step 3 completers finish
- Step 5 (Connect first data source): 82% complete
- Step 6 (First report generated): 91% complete

*Analytics gap:* We only track page-exit events on Step 3. We have **zero session recordings, zero exit-survey responses, and zero interviews** explaining *why* users abandon Step 3 — we don't know if they don't have the company registration PDF handy, if the upload widget errors on mobile, if they're worried about privacy, or if they were just browsing and hit a wall.

**[Compliance Note — Risk & Legal Officer (Miriam)]**
Reminder: Step 3 (KYC/KYB identity verification before activating live payment/payout features) is **legally mandated under EU AMLD6 / financial-services onboarding regulations**. We cannot remove or waive identity verification before an account processes live transactions.

**[Support Tickets — Recent Onboarding Complaints (Sample)]**
- Ticket #8812: *"Your onboarding feels endless — I signed up just to see how the reporting dashboard looks and immediately got asked to upload corporate incorporation papers and a director passport."*
- Ticket #8839: *"Took me three days to finish setup because I had to chase our CFO for the tax-ID certificate."*
- Ticket #8851: *"I didn't know which document formats were accepted on the verification screen, gave up."*

**[Competitor Note — Sales Intel]**
Competitor **VerdaPay** recently launched a multi-step animated onboarding wizard with a chatbot sidebar; their marketing blog claims it "streamlines setup," though we have no data on whether it improved their activation rate.
