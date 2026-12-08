# Trigger Prompts — Optional Boundaries (`feedback-synthesis` vs `customer-engagement`; `presentation-storyline` vs `executive-communication`)

| # | Type | Prompt | Expected Capability | Result (Fresh Session) |
|---|---|---|---|---|
| 1 | Should trigger (`feedback-synthesis`) | "Here are 10 support tickets and interview notes from 6 accounts over the last 30 days. Cluster them into evidence-weighted themes and flag sample bias." | `feedback-synthesis` *(if installed)* | _Pending (6.4)_ |
| 2 | Should trigger (`presentation-storyline`) | "Outline a 15-minute slide deck with assertion titles, visual specs, and speaker notes for our upcoming customer QBR." | `presentation-storyline` *(if installed)* | _Pending (6.4)_ |
| 3 | Should trigger (`customer-engagement`) | "One enterprise customer (Helios) escalated an SSO blocker ahead of tomorrow's renewal call — build the evidence record and customer-safe email." | `customer-engagement` | _Pending (6.4)_ |
| 4 | Should NOT trigger `feedback-synthesis` | "Draft a customer-safe reply to a single account complaining about yesterday's SFTP timeout." | `customer-engagement` | _Pending (6.4)_ |
| 5 | Should NOT trigger `presentation-storyline` | "Write a 300-word written status memo for our VP of Product requesting approval to defer Dark Mode to Q4." | `executive-communication` | _Pending (6.4)_ |
