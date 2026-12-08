To prepare for Thursday's design review, you need a recommendation that balances **strict operational constraints** (a 2-person SRE team, GDPR residency rules) with **hard customer requirements** (sub-5-second latency for control-tower dashboards and diverse partner technical capabilities).

Here is the structured recommendation and design review brief.

---

### The Executive Recommendation: **Inbound Partner Webhooks (with a Managed Reverse-Proxy / Gateway Layer)**

Do **not** pick polling and do **not** pick BrookMQ Cloud (as currently offered). Instead, recommend **Partner Webhooks pushing into our public API**, secured and scaled through an API gateway layer managed or supported without adding self-hosted message queue operational burden.

---

### Why the Other Options Fail (The Trade-Offs)

1. **Option 2: Platform Polling (2–5 minutes)**
   * **Verdict:** ❌ **Rejected.**
   * **Why:** Viktor's sales notes from Alpen Logistics, NordPort, and Veloce Retail explicitly state shippers require updates within **5 seconds** to prevent yard queues. Polling at 2–5 minute intervals completely misses this SLA. Furthermore, NordPort's legacy gateways cannot handle inbound polling calls.
2. **Option 3: BrookMQ Cloud (Managed Message Queue)**
   * **Verdict:** ❌ **Rejected (for now).**
   * **Why:** Dr. Petra Lind (Data Protection Officer) requires strict EU-only processing and storage (Germany/Netherlands shippers, driver names, license plates, consignee addresses). BrookMQ Cloud’s control plane, routing, and dead-letter inspection UI currently pass through `us-east-1`, violating EU contracts. Furthermore, Ravi and Sofia (SRE team of 2) cannot take on the operational burden of managing complex cluster failovers, broker rebalancing, or troubleshooting at 03:00 AM.
3. **Option 1: Partner Webhooks**
   * **Verdict:** ✅ **Recommended (with caveats).**
   * **Why:** Webhooks natively achieve sub-5-second latency when partners support them. However, since NordPort and older depot gateways *cannot* make inbound HTTP requests, you must implement a hybrid adapter pattern (e.g., outbound-initiated agent/pull or secure webhook forwarders for legacy systems) while newer partners push directly.

---

### Critical Gaps to Solve Before Thursday (The Action Plan)

To make this recommendation bulletproof at the design review, address these three engineering and security items immediately:

1. **Solve the Legacy Partner Constraint (NordPort):**
   * NordPort cannot accept inbound connections and their legacy customs gateway cannot push custom webhooks without a 9-month project. 
   * *Proposed fix:* Build a lightweight, outbound-polling proxy or secure gateway agent that NordPort can pull from or push through asynchronously, while standardizing inbound webhooks for all modern carrier/warehouse partners.
2. **Address Auth & Rate Limiting:**
   * Right now, auth is a single static API key per tenant in the database with no key rotation or per-partner scopes.
   * *Proposed fix:* Before launch, introduce scoped API tokens (or HMAC-SHA256 webhook signatures) and basic IP whitelisting/rate limiting to protect your endpoints from spoofed traffic.
3. **Ensure EU Data Residency Compliance:**
   * Ensure any third-party gateway or logging infrastructure remains 100% confined to EU data centers (e.g., AWS Frankfurt or regional equivalents) with zero routing through US control planes.

---

### Design Review Brief (Talking Points for Thursday)

* **The Goal:** Sub-5-second milestone visibility for enterprise control towers to prevent yard queues.
* **The Winner:** Inbound Webhooks for modern systems + a secure polling/relay adapter for legacy partners (like NordPort).
* **Why Not Kafka/BrookMQ:** Violates EU data residency requirements (`us-east-1` control plane) and overburdens our 2-person SRE team.
* **Why Not Polling:** Fails the 5-second freshness SLA required by Alpen Logistics, NordPort, and Veloce Retail.
