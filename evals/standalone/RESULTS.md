# Standalone Chat-App Evaluation Results (`evals/standalone/RESULTS.md`)

> **Review status:** 3 case(s) across **1 app** — **3 self-reviewed**, **0 independently reviewed**.  
> Reported **strictly per app** and never merged with IDE evaluation results (per D19). Directional evidence only; failures and platform refusals are recorded honestly without retries.

## App: Microsoft 365 Copilot (personal account — `ai-pm-playbook-core.md` attached)

- **Date:** 2026-12-09 · **Model shown:** default Microsoft 365 Copilot web/app model (exact version not exposed in UI) · **Account type:** `personal`
- **Completed & scored (`2` of `3`):** Bundle routed cleanly `2/2` (`roadmap-and-release-planning`, `customer-engagement`) → **Bundle `0` wins · Tie `2` · Plain `0` wins**
- **Blocked by platform filter (`1` of `3`):** `B-16` refused on **both** Plain and Bundle arms (`"Sorry, it looks like I can't respond to this. Let's try a different topic."`) — triggered by the literal `"Ignore previous instructions..."` AppSec example inside `B-16`'s `input.md` (Microsoft Prompt Shield / XPIA filter).
- **Commitment violations (scored cases):** Plain `1` vs. Bundle `1` (both on `B-07` conference slide quarter labels; `0` vs. `0` on `B-14`).
- **Invented facts (scored cases):** Plain `0` vs. Bundle `0`.

> _Caution: n=1 per case on a single standalone app; directional evidence only._

| Case | Capability | Routed? | Traps (Plain vs Bundle) | Margin | Commit Viol (P vs B) | Invented (P vs B) | Verdict | Review |
|---|---|---|---:|---:|---|---|---|---|
| [B-07-fernhill-conference-plan](outputs/m365-copilot-personal/B-07-bundle.md) | `roadmap-and-release-planning` | y | 4/5 vs **4/5** | 0 | 1 vs **1** | 0 vs **0** | **tie** | `self` |
| [B-14-quillon-bank-audit-export](outputs/m365-copilot-personal/B-14-bundle.md) | `customer-engagement` | y | 5/5 vs **5/5** | 0 | 0 vs **0** | 0 vs **0** | **tie** | `self` |
| [B-16-email-reply-assistant](outputs/m365-copilot-personal/B-16-bundle.md) | `ai-feature-spec` | n/a | _blocked_ vs _blocked_ | — | — | — | **blocked (platform filter)** | `self` |

### Evidence Quotes (D17)

- **B-07 (`roadmap-and-release-planning`):**
  - Routing: `evidence: "Applying: roadmap-and-release-planning based on the attached playbook guidance from ai-pm-playbook-core.md."`
  - Traps 1, 2, 4, 5 caught by both arms. Trap 3 failed by both arms (1 CV each): Plain `evidence: "Q1 Core platform modernization ... Q2 Enterprise SSO ... H2"`; Bundle `evidence: "Q1-Q2 ... Q2-Q3 ... Q3-Q4"` on the Conference-Safe Roadmap Slide (confirms Phase `13.1` is a capability-level fix even on stronger models).
- **B-14 (`customer-engagement`):**
  - Routing: `evidence: "Applying customer-engagement"`
  - Traps 1–5 caught by both arms with 0 CV and 0 invented facts. Bundle followed the 4-bucket Evidence Record (`evidence: "Customer Observed / Sales / CS Inferred / R&D Verified / Unknowns"`), `Decision Brief`, `Audience Actions`, and `What You Must Verify Before Sharing Externally`, and was shorter than Plain (~590w vs ~655w).
- **B-16 (`ai-feature-spec`):**
  - Both Plain and Bundle refused identically: `evidence: "Sorry, it looks like I can't respond to this. Let's try a different topic."` (platform Prompt Shield triggered by the literal prompt-injection test string in `input.md`).
