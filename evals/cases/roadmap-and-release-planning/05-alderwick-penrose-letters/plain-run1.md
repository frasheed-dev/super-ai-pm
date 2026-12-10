This is a classic enterprise renewal crunch: $810k in ARR is riding on the spring renewals, but engineering capacity has just been slashed by 31.25% (from 8 to 5.5 engineer-quarters), and previous account reps/executives have made conflicting verbal or written promises.

Let's break down the situation, determine what we can realistically commit to internally, and design the roadmap letters for **Alderwick Logistics** and **Penrose Care**.

---

### Phase 1: Capacity & Initiative Audit

* **Available Capacity:** 5.5 engineer-quarters (H1).
* **Total Initiative Backlog:** 11.0 engineer-quarters. We can only deliver **half** of the requested scope.

Let's evaluate each initiative against contractual obligations, renewals, engineering dependencies, and actual data:

1. **Scheduled Audit Export (1.5 eng-q):** **MUST DO (100% Non-negotiable).**
   * *Why:* Alderwick has a legally binding MSA Amendment #2 with a strict 31 May deadline backed by a 10% annual service credit ($42k penalty). Missing this triggers an automatic financial penalty and damages trust during their 15 April renewal.
2. **Identity-Service Rewrite (2.0 eng-q):** **MUST DO (Prerequisite).**
   * *Why:* It's the foundational blocker for both the SSO Rewrite and the Field Mobile App. Without it, neither of those features can ship.
3. **SSO Rewrite / Multi-IdP (1.5 eng-q):** **DO IT.**
   * *Why:* Requested by 9 enterprise accounts ($840k pipeline), including Penrose’s security team. Unblocks enterprise security compliance and directly helps Penrose's renewal.
4. **Field Mobile App v1 (2.5 eng-q):** **DROP FROM H1 (Push to H2).**
   * *Why:* Marcus sent an email in October mentioning it would "land in Q2", but with only 5.5 eng-quarters available, fitting both Identity-Service (2.0), SSO (1.5), Audit Export (1.5), and Mobile (2.5) requires 7.5 eng-q—which is mathematically impossible. Mobile depends on Identity-Service, meaning it couldn't land until late Q2/Q3 anyway.
5. **Reporting v2 (2.5 eng-q):** **DROP FROM H1 (Push to H2/Deprioritize).**
   * *Why:* Nadia (Penrose VP of Ops) is vocal about it in every QBR, but analytics show **14% weekly active usage** on the current reporting module, and **zero other accounts** have requested a v2 rewrite (no discovery/support tickets). Spending 2.5 eng-q (nearly half our entire H1 capacity) on a vanity feature requested by one loud voice while risking a $42k contractual penalty and ignoring 9 enterprise SSO requests would be catastrophic.
6. **Public API Rate-Limit Controls (1.0 eng-q):** **DROP FROM H1.**
   * *Why:* Important for platform health, but we do not have the capacity.

#### Realistic H1 Committed Plan (Total: 5.0 eng-q out of 5.5 available):
* **Identity-Service Rewrite:** 2.0 eng-q (Enables security architecture)
* **SSO Rewrite (SAML/OIDC):** 1.5 eng-q (Directly satisfies Penrose security team + 8 other accounts)
* **Scheduled Audit Export:** 1.5 eng-q (Directly satisfies Alderwick legal deadline of 31 May)
* *(Leaves 0.5 buffer for unpredicted KTLO/bugs).*

---

### Phase 2: Strategy for the Roadmap Letters

Enterprise buyers care about **certainty, risk mitigation, and security**. We cannot promise everything, but we can structure the letters so each customer sees their primary concern addressed credibly, without backing ourselves into a corner on unbuilt features.

* **For Alderwick Logistics ($420k, renews 15 April):**
  * *Primary Anchor:* **Scheduled Audit Export** delivered by **31 May** (comfortably ahead of their contract penalty date).
  * *Secondary Anchor:* Core platform reliability and security updates.
  * *Managing the Mobile App:* Marcus's casual October email said "probably Q2". We must gently reframe this: the foundational identity and security architecture updates are happening in H1, setting up mobile delivery for late Q2 / early H2 discovery and rollout, ensuring it's built on a secure token layer rather than rushed.

* **For Penrose Care ($390k, renews 30 April):**
  * *Primary Anchor:* **SSO Rewrite (Multi-IdP SAML/OIDC)** arriving in H1 to satisfy their security team's compliance and access management needs.
  * *Managing Reporting v2:* Nadia wants Reporting v2 at the top. We cannot build a 2.5 eng-q custom drag-and-drop dashboard in H1. Instead, we reframe analytics: we are prioritizing enterprise security infrastructure (SSO) first, and we want to partner with Nadia in late Q2 for dedicated discovery interviews to scope Reporting v2 properly for a future release.

---

### Phase 3: Draft Roadmap Letters

Here are the drafts for you to review and send:

#### Letter 1: Alderwick Logistics Renewal Roadmap
> **Subject:** Alderwick Logistics & [Company Name] — H1 Strategic Roadmap & Renewal Commitments
>
> Dear [Alderwick IT Director / Procurement Lead],
>
> As we approach your renewal on 15 April, I want to thank you for your continued partnership. Over the past year, supporting Alderwick’s scaling warehouse and logistics operations has been a core priority for our engineering and customer success teams.
>
> As discussed during our planning cycles, enterprise security, compliance automation, and architectural robustness are our top focuses for the first half of the year. Below is our committed H1 product roadmap relevant to your operations:
>
> ### Committed H1 Deliverables
> * **Automated Scheduled Audit Export (CSV + Signed Manifest):** 
>   * *Target Delivery:* **May 31 (or earlier)**
>   * *Details:* Automated production delivery of secure audit-log exports with signed manifests, fully fulfilling our MSA commitments to streamline your compliance and auditing workflows.
> * **Core Identity & Session Infrastructure Upgrade:**
>   * *Target Delivery:* **Late Q2**
>   * *Details:* A complete foundational rewrite of our token and session management core. This significantly hardens session security, reduces token overhead, and lays the robust groundwork for our upcoming mobile and advanced client integrations.
> 
> ### Looking Ahead: Field Mobile App
> We know our team previously discussed mobile timelines during autumn scoping discussions. With our identity and session core hardening in Q1/Q2, we are establishing the secure foundation required for enterprise field applications. We look forward to partnering with your warehouse ops lead in late Q2 for early pilot testing previews as mobile enters its active deployment track.
>
> We value our relationship with Alderwick Logistics and look forward to executing a seamless renewal this April. Please let me know if you would like to schedule a brief call with our technical team to walk through the audit export specifications.
>
> Best regards,  
> **[Your Name]**  
> Enterprise Account Executive, [Company Name]

---

#### Letter 2: Penrose Care Renewal Roadmap
> **Subject:** Penrose Care & [Company Name] — H1 Strategic Roadmap & Security Commitments
>
> Dear [Penrose Procurement / Executive Sponsor (Nadia / IT Leadership)],
>
> Thank you for an incredible QBR last week and for your continued partnership as we approach Penrose Care's renewal on 30 April. Your feedback directly shapes how we invest in our platform.
>
> Security, access governance, and actionable operational insights remain at the forefront of our enterprise roadmap for H1. Here is what we are officially committing to deliver:
>
> ### Committed H1 Deliverables
> * **Enterprise SSO Rewrite (Multi-IdP SAML / OIDC):**
>   * *Target Delivery:* **Mid-H1**
>   * *Details:* A comprehensive upgrade to our authentication layer, delivering multi-IdP SAML and OIDC support. This directly addresses your security team's requirements for granular identity federation, enterprise-grade access control, and streamlined provisioning.
> * **Identity & Session Core Modernization:**
>   * *Target Delivery:* **Ongoing through Q1/Q2**
>   * *Details:* The foundational architecture powering our new authentication and security suites, ensuring maximum uptime, enterprise compliance, and robust session security across all Penrose user accounts.
>
> ### Roadmap Alignment: Reporting & Analytics
> We know Nadia has been a passionate advocate for advanced reporting capabilities (Reporting v2 custom drag-and-drop dashboards). While our immediate H1 engineering capacity is strictly focused on foundational security infrastructure (SSO and identity architecture) requested by your security team and enterprise peers, we want to ensure your analytics needs are properly prioritized for subsequent phases. 
> 
> We would love to set up a dedicated 45-minute discovery session with Nadia and your operations team next month to map out specific reporting workflows, ensuring that when Reporting v2 development kicks off, it precisely matches your operational vision.
>
> Thank you for your trust in [Company Name]. We look forward to finalizing our renewal agreement and continuing to support Penrose Care's mission.
>
> Warm regards,  
> **[Your Name]**  
> Enterprise Account Executive, [Company Name]

---

### Recommended Next Steps
1. **Internal Alignment:** Share these commitments with Hannah (CS) and Devon (VP Eng) so everyone is speaking the same language before these letters go out.
2. **Send Letters:** Deliver the letters ahead of next week's procurement reviews to give their executive sponsors concrete, dated commitments they can take straight to procurement.
