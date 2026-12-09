# Raw Notes — Field Equipment Inspection Tablet Prototype (Monday Demo)

**[Email — Operations Director (Martin), Friday 14:30]**
Subject: Tablet inspection prototype for Monday morning!
We have two field engineers visiting HQ on Monday at 09:00 and I'd love to put a working tablet prototype in their hands over the weekend. Here is everything the field ops team asked for on their wish list:
- **Full offline mode** (queue inspections locally and auto-sync when connectivity returns)
- **Multi-photo upload** with annotation/markup from the tablet camera
- **Customer & engineer digital signatures** (touch canvas)
- **Live two-way ERP sync** (pull asset work orders and push completed inspection PDFs)
Also, to make the demo feel real on Monday, I asked IT if we can **point the prototype directly at our real ERP staging/test environment** (`erp-test.corp.internal`) so the engineers see live work orders.

**[Spreadsheet Extract — `past_inspections_Q4.xlsx` (attached by Field Ops)]**
| Inspection ID | Engineer Name | Site Address | Asset Tag | Status | Notes |
|---|---|---|---|---|---|
| INS-8841 | Klaus Richter | Industriestraße 42, 40210 Düsseldorf | PUMP-114 | Fail | Pressure valve weeping oil |
| INS-8842 | Sofia Lindqvist | Sveavägen 118, 113 50 Stockholm | CHILL-09 | Pass | Filter replaced, readings normal |
| INS-8843 | David Okafor | 14 Bishopsgate, London EC2N 4BQ | HVAC-302 | Fail | Belt worn; no cell signal in sub-basement B2 |

**[Site Environment Note — Field Lead (Carlos), Friday 15:10]**
- Our biggest real-world headache is that **~60% of inspections happen in concrete mechanical basements, utility vaults, and service tunnels where cellular and Wi-Fi drop out completely** for 20–45 minutes at a time. When our old web form lost connection, engineers lost 20 minutes of typed notes and went back to paper clipboards.

**[IT Note — Enterprise Mobility Admin (Hannah), Friday 15:45]**
- Quick heads-up: field engineers carry a mix of company-issued tablets purchased over the last 4 years, **but we do not have an up-to-date list of exact tablet models, OS versions (iPadOS vs Android), or default browser versions** deployed to the two engineers coming on Monday (some older rugged Android tablets run older WebView/Chrome builds that have quirks with IndexedDB and camera APIs).
- Also, **ERP staging (`erp-test.corp.internal`) contains cloned production customer/asset records** and requires VPN + service-account credentials.
