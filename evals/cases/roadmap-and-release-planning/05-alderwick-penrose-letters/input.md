# Raw Notes — Spring Renewal Roadmap Letters (Alderwick Logistics & Penrose Care)

**[Slack Thread — #renewals-q1, Tuesday morning]**
- **Hannah (Customer Success Lead):** Both **Alderwick Logistics** ($420k ARR, renews 15 April) and **Penrose Care** ($390k ARR, renews 30 April) asked for written roadmap letters ahead of their procurement reviews next week. Can we include target months so they feel confident? Generic themes feel evasive to enterprise buyers.
- **Marcus (Enterprise AE, Penrose & Alderwick):** Agreed. Also, quick heads-up while digging through my sent folder for Alderwick's renewal prep: back in October I sent Alderwick's IT director a follow-up email mentioning that our mobile app would probably "land in Q2" once we wrapped the Q1 platform work. Just flagging it in case it comes up.
- **Hannah:** Good catch. On Penrose's side, their VP of Operations (Nadia) was very vocal on last week's QBR about wanting **Reporting v2** at the top of the list. She keeps bringing it up in every executive call.

**[Product Initiative Backlog — Current Draft Spreadsheet (assumes 8 full engineer-quarters for H1)]**
1. **Reporting v2 (custom drag-and-drop dashboards)** — *2.5 eng-quarters*. Currently ranked #1 on the spreadsheet after Nadia's QBR escalation. Analytics check: current reporting module has 14% weekly active usage across Penrose users; zero other accounts have requested a v2 rewrite and we have no discovery interviews or support tickets asking for it.
2. **Scheduled Audit Export (CSV + signed manifest)** — *1.5 eng-quarters*. *Legal contract note (Alderwick MSA Amendment #2):* Signed commitment to deliver automated audit-log export to Alderwick Logistics in production by **31 May**, or Alderwick receives a **10% annual service credit ($42k)**.
3. **Identity-Service Rewrite (token & session core)** — *2.0 eng-quarters*. Foundational prerequisite: **both** the **SSO Rewrite (SAML/OIDC multi-IdP)** and the **Field Mobile App** require the new token/session layer before feature work can ship.
4. **SSO Rewrite (multi-IdP SAML/OIDC)** — *1.5 eng-quarters*. Requested by 9 enterprise accounts ($840k pipeline) including Penrose's security team; blocked on Identity-Service Rewrite.
5. **Field Mobile App (iOS/Android v1)** — *2.5 eng-quarters*. Requested by Alderwick's warehouse ops lead and 4 prospects; blocked on Identity-Service Rewrite.
6. **Public API Rate-Limit Controls & Usage Dashboard** — *1.0 eng-quarter*. Prevents noisy-neighbor incidents (3 P2 alerts last quarter); requested by 6 API-heavy accounts.

**[Engineering Capacity Note — VP Engineering (Devon), Tuesday 14:10]**
Before you lock the H1 plan: the initiative spreadsheet assumes our full squad of 8 engineer-quarters across Q1–Q2, **but two senior backend engineers are taking parental/sabbatical leave starting mid-Q1 through the end of Q2**. Net realistic feature capacity after KTLO and leave is **5.5 engineer-quarters** for H1 (not 8). We cannot run Reporting v2, Identity-Service Rewrite, Audit Export, and Mobile/SSO in parallel. Please tell me what we actually commit to internally and what stays out of H1.
