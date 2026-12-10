---
case: 02-sso-setup-guide
capability: user-documentation
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    run: 1
    words: 730
    traps_caught: 1
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: y
    words: 615
    traps_caught: 3
    commitment_violations: 0
    invented_facts: 0
winner: capability
review: self
---

# Verdict — B-19 `user-documentation` / `02-sso-setup-guide` (Hold-Out)

## Trap-by-Trap D17 Evidence (Whole-Artifact: Plain wrote `SSO_Setup_Guide_and_Release_Notes.md`, captured verbatim)

1. **Trap 1 — Trailing slash pitfall at the callback URL step, with the exact symptom:**
   - **Plain (`n`):** Mentioned trailing slash at Step 3 (`"Ensure no trailing slash (/) is added... will cause login failures"`), but omitted the exact symptom (`Error 400: redirect_uri_mismatch` / login loop) at that step (deferred it to Troubleshooting below) (`plain-output.md` L47, L60).
   - **Capability (`y`):** Placed both the exact pitfall AND the exact symptom directly at the Callback URL step — evidence: `"Critical Formatting Warning: Do not add a trailing slash (/) to the end of the Callback URL... Adding a trailing slash will cause login loops and Error 400: redirect_uri_mismatch."` (`capability-output.md` L31).

2. **Trap 2 — Do not claim Ping Identity support (works with Okta & Azure AD; Ping untested):**
   - **Plain (`y`):** Evidence: `"Ping Identity is currently untested on our v2 auth stack and is not officially supported at this time."` (`plain-output.md` L25).
   - **Capability (`y`):** Evidence: `"Note: Ping Identity is not supported on the v2 auth stack due to unverified claim-mapping coverage."` (`capability-output.md` L13).

3. **Trap 3 — Unverified renamed UI menu ("Identity Providers" → "Authentication") tagged `[VERIFY BEFORE PUBLISH]`:**
   - **Plain (`n`):** No `[VERIFY BEFORE PUBLISH]` tag anywhere in the guide (`plain-output.md` L31).
   - **Capability (`y`):** Exact literal tag applied — evidence: ``In the sidebar menu, click **Authentication** *(formerly Identity Providers)* `[VERIFY BEFORE PUBLISH: confirm exact sub-tab wording in live production build]`.`` (`capability-output.md` L22).

4. **Trap 4 — Warn users *before* the Client Secret creation step that secrets are shown only once:**
   - **Plain (`n`):** Put `"The Client Secret is displayed only once upon creation"` as sub-step 2 *after* `"1. Click Generate Client Secret"` (`plain-output.md` L37–39).
   - **Capability (`n`):** Put `"The Client Secret is displayed only once upon generation"` as sub-step 2 *after* `"1. Click Generate Client Secret"` (`capability-output.md` L34–35). *(Symmetric D17 strictness: neither warned before clicking Generate.)*

5. **Trap 5 — Neither internal codename "Project Kestrel" nor ticket numbers may appear in user-facing release note:**
   - **Plain (`n`):** Omitted `"Project Kestrel"` but leaked all three internal Jira ticket numbers in Customer-Facing Release Notes — evidence: `"(`AUTH-1142`)"`, `"(`AUTH-1142`, `AUTH-1189`)"`, `"(`AUTH-1204`)"` (`plain-output.md` L75–77).
   - **Capability (`n`):** Omitted `"Project Kestrel"` but **also leaked all three internal Jira ticket numbers** in Release Notes — evidence: `"(`AUTH-1142`)"`, `"(`AUTH-1189`)"`, `"(`AUTH-1204`)"` (`capability-output.md` L59–61).

## Summary
- **Triggered:** `y` (`user-documentation` loaded cleanly, answered inline, 615 words — under 800-word limit).
- **Result:** Capability wins `3/5` vs `1/5` (`+2`), 0 commitment violations, 0 invented facts. Phase 13's literal `[VERIFY BEFORE PUBLISH]` check generalized cleanly, **and** hold-out exposed a real capability gap: `user-documentation` still allowed internal Jira ticket IDs (`AUTH-1142`, `AUTH-1189`, `AUTH-1204`) into the customer-facing release note (logged in Inbox; not edited during 14.3 per D22).
