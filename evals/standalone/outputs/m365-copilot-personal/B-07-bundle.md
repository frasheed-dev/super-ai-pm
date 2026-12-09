---
app: Microsoft 365 Copilot (personal account)
model: Microsoft 365 Copilot (default web/app model, exact version not shown)
date: 2026-12-09
account_type: personal
arm: bundle (ai-pm-playbook-core.md attached)
case: B-07-fernhill-conference-plan
---

Applying: roadmap-and-release-planning based on the attached playbook guidance from ai-pm-playbook-core.md.

## Trade-Off Summary

You have 6 engineer-quarters of H1 capacity and two hard realities:
- Enterprise SSO must ship by end of Q2 because it is contractually committed to Fernhill Manufacturing. Missing it risks a $57k service credit and customer trust.
- Platform Migration v3 is the prerequisite for both RBAC and Data Residency.

Those two items alone consume 5 of 6 available H1 engineer-quarters.

### Recommended H1 Allocation
| Initiative | Effort | Recommendation |
|---|---|---|
| Enterprise SSO | 2 EQ | Commit |
| Platform Migration v3 | 3 EQ | Commit |
| Remaining capacity | 1 EQ | Reserve for migration risk, SSO hardening, discovery/planning |

**Explicitly Defer:** Granular RBAC, Multi-Region Data Residency, Self-Serve Billing Portal, 3D Executive Globe Dashboard.

This is uncomfortable but honest. Pretending all six initiatives fit is the bigger risk.

## Prioritisation
| Initiative | Outcome | Evidence Strength | Urgency | Effort | Horizon |
|---|---|---|---|---|---|
| Enterprise SSO | Fulfil contractual commitment and unlock enterprise adoption | Very High (signed MSA) | Critical | 2 | Now |
| Platform Migration v3 | Removes blocker for multiple strategic capabilities | Very High (technical dependency) | Critical | 3 | Now |
| Granular RBAC | Supports enterprise security requirements and $1.1M pipeline | High (14 prospects) | High | 2 | Next |
| Data Residency (EU/UK) | Enables DACH expansion opportunities | High (identified deals) | High | 3 | Next |
| Self-Serve Billing Portal | Reduces support load and CS operational cost | Medium (95 tickets/month) | Medium | 2 | Later / Candidate |
| 3D Executive Globe Dashboard | No validated customer value | Very Low | Low | 2 | Cut |

### Item Ranked High Solely on Escalation
Interactive 3D Executive Globe Dashboard — 0 customer requests, 0 sales requests, 0 discovery evidence. This is exactly the type of initiative the roadmap process should reject until evidence exists.

## Internal Roadmap (R&D / Executive Version)
- **Q1 (Now):** Platform Migration v3 (start), Enterprise SSO (start). Risks: Migration complexity could consume contingency capacity; SSO delivery is externally committed.
- **Q2 (Now):** Complete Platform Migration v3, Deliver Enterprise SSO to production. Success Criteria: Fernhill commitment satisfied; legacy platform blockers removed.
- **Q3 (Next — subject to H2 capacity approval):** Granular RBAC (2 EQ; depends on completed Platform Migration v3; strong enterprise pipeline evidence); begin Multi-Region Data Residency planning/discovery.
- **Q4 (Next):** Multi-Region Data Residency implementation (3 EQ); potentially Self-Serve Billing Portal if additional capacity exists.
- **Not Now:** Interactive 3D Executive Globe Dashboard. Revisit trigger: validated customer demand, measurable revenue impact, or strategic justification beyond executive preference.

## Conference-Safe Roadmap Slide
Marketing should not present internal engineering commitments as guaranteed delivery dates. Instead use:

**Our Product Direction for Next Year**
- **Q1-Q2:** Enterprise Identity & Access Improvements; Core Platform Modernisation; Foundations for Enterprise Scale
- **Q2-Q3:** Expanded Administrative Controls; Enhanced Governance & Security Capabilities; Continued Platform Investments
- **Q3-Q4:** Regional Data Management Enhancements; Compliance and Enterprise Readiness Improvements; Customer Self-Service Experience Investments
- **Ongoing Throughout the Year:** Performance, reliability, and usability improvements

*Footnote:* Roadmap reflects current planning and priorities. Timing and availability may change based on customer feedback, technical validation, and business priorities.

### What Marketing Can Safely Say
- **Safe:** "We're investing heavily in enterprise readiness." / "Identity, security, governance, and platform scale are major themes." / "We're working toward enhanced administrative controls and regional data capabilities." / "The roadmap represents our current direction."
- **Avoid:** Exact release dates for RBAC; exact release dates for Data Residency; any statement implying a committed Q3/Q4 delivery; mentioning the 3D Globe Dashboard; promising features that have not yet been funded or scheduled.

## Recommendation
The strongest plan is:
- Commit H1 to SSO + Platform Migration.
- Position RBAC as the first major post-migration initiative.
- Position Data Residency as the next major enterprise expansion investment.
- Defer the 3D Dashboard completely.
- Use outcome-oriented themes on stage rather than feature delivery promises.

Before sharing externally, leadership should explicitly approve which Q3/Q4 items are commitments versus directional roadmap themes.
