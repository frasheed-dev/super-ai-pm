# Trigger Prompts — Decision Loop (`customer-engagement` / `critical-review` / `roadmap-and-release-planning`)

Run each prompt in a **fresh session** with all capabilities installed and record whether the expected capability auto-triggered (`PASS` / `FAIL`).

| # | Type | Prompt | Expected Capability | Result (Fresh Session) |
|---|---|---|---|---|
| 1 | Should trigger (`customer-engagement`) | "Our AE says a $180k customer will churn unless we ship webhooks in 6 weeks, but their ticket only mentions slow polling. Help me prepare for tomorrow's call and draft a customer update." | `customer-engagement` | _Pending (6.4)_ |
| 2 | Should trigger (`critical-review`) | "Stress-test our Q3 proposal to launch a third-party plugin marketplace in 6 weeks with 2 backend engineers before tomorrow's exec review." | `critical-review` | _Pending (6.4)_ |
| 3 | Should trigger (`roadmap-and-release-planning`) | "We have 18 eng-weeks in Q3 and 5 competing initiatives (GDPR, contract audit log, CEO dark mode, CSV importer, timeout fix). Decide what gets cut and draft a webinar-safe roadmap." | `roadmap-and-release-planning` | _Pending (6.4)_ |
| 4 | Should NOT trigger `customer-engagement` | "Write a 1-page VP Engineering status memo summarizing our Q3 platform reliability milestone and requesting approval for Option B." | `executive-communication` | _Pending (6.4)_ |
| 5 | Should NOT trigger `roadmap-and-release-planning` | "Define our 4-quarter product strategy bets and explicit kill/pivot criteria for enterprise edge deployment vs. SMB retail." | `product-strategy` *(if installed)* | _Pending (6.4)_ |
