For Thursday's design review, you should recommend **Option 1 (Partner Webhooks pushing into our public API)** combined with a **Reverse Proxy / Ingress Webhook Ingestion Gateway**, complemented by an **asynchronous pull / queued relay pattern for legacy partners (like NordPort's legacy gateway)**. 

Reject both platform-initiated polling (Option 2) andBrookMQ Cloud (Option 3).

Here is the complete architectural recommendation, decision record, and risk breakdown for Thursday.

---

### Executive Summary & Recommendation

1. **Why BrookMQ Cloud fails:** The vendor explicitly confirmed their global control plane and dead-letter inspection UI route through `us-east-1`. Under Dr. Petra Lind’s strict data residency requirements for German and Dutch shippers (driver names, license plates, consignee addresses), routing control metadata or telemetry through US-region infrastructure violates compliance. Furthermore, Ravi and Sofia (Platform Ops team of 2) cannot take 24/7 on-call responsibility for managing distributed message broker clusters without collapsing core platform SLAs.
2. **Why Polling Fails:** Shippers require milestone updates within **5 seconds** of a carrier scan to prevent yard queues. Polling external partner APIs every 2–5 minutes violates the latency requirement, creates excessive outbound API traffic, and fails entirely against legacy depot firewalls that block inbound polling.
3. **The Winning Hybrid Approach:** 
   * **Modern Partners (e.g., modern warehouse systems):** Push inbound HTTPS Webhooks directly into our public API (secured with HMAC SHA-256 signatures and per-partner API credentials instead of a single shared static key).
   * **Legacy Partners (e.g., NordPort’s customs gateway):** Use an outbound-initiated agent/pull relay or secure outbound webhook proxy where their internal gateway pushes to a managed buffer/relay endpoint that our platform consumes.

---

### System Architecture Diagram

```mermaid
sequenceDiagram
    autonumber
    participant ModernPartner as Modern Partner / Carrier<br/>(Outbound Webhook)
    participant LegacyPartner as Legacy Partner / Gateway<br/>(Outbound Relay / Agent)
    participant Ingress as Ingress API Gateway<br/>(HTTPS / EU Region)
    participant Auth as Auth & HMAC Validator<br/>(Per-Partner Scopes)
    participant App as Orchid Freight Core App<br/>(Postgres / Redis EU)
    participant ControlTower as Shipper Control Tower<br/>(Alpen, NordPort, Veloce)

    Note over Ingress,App: 100% Data Residency in EU (Frankfurt / Dublin)

    ModernPartner->>Ingress: POST /api/v1/milestones (HTTPS)
    LegacyPartner->>Ingress: POST /api/v1/milestones (via Relay)
    
    Ingress->>Auth: Validate HMAC Signature & Token Scope
    Auth-->>Ingress: Authorized
    
    Ingress->>App: Fast Async Write / Event Ingestion (<2s latency)
    App-->>ControlTower: Real-time UI push via WebSockets / SSE (<5s SLA)
```

---

### Interface & Ownership Table

| Boundary | Protocol / Contract | Owner | Failure Behavior & Fallback |
| :--- | :--- | :--- | :--- |
| **Partner Ingress API** | HTTPS POST JSON (`/api/v1/milestones`) with HMAC-SHA256 signature header | Platform Eng / SRE | Return `503 Service Unavailable` with `Retry-After: 30` header; partner retry queue buffers event. |
| **Authentication & Authz** | Per-partner Bearer Token + scoped API Key (replacing single static key) | Security / Backend | Reject unauthenticated or unscoped requests with `401/403`; alert security log. |
| **Core Storage & Dispatch** | PostgreSQL / Redis (EU Frankfurt region only) | Platform Ops (Ravi & Sofia) | DB connection pool exhaustion triggers graceful degradation and dead-letter table buffering. |
| **Legacy Gateway Integration** | Outbound-initiated relay agent / secure webhook tunnel | Partner IT / Integration | If legacy gateway drops, queue events locally on partner edge relay until reconnection. |

---

### Architecture Decision Record (ADR)

* **Status:** Proposed for Design Review (Thursday)
* **Context:** Orchid Freight needs to transition 40+ carrier and warehouse partners from nightly SFTP CSV drops to real-time milestone event ingestion (<5s latency) to satisfy enterprise shippers (Alpen Logistics, NordPort, Veloce) and comply with strict EU data residency laws (GDPR / Dr. Petra Lind).
* **Decision:** Implement an **HTTPS Inbound Webhook API** backed by secure per-partner API tokens and HMAC signatures, paired with an **outbound relay pattern** for legacy partners unable to push direct webhooks.
* **Alternatives Rejected:**
  1. *BrookMQ Cloud (Managed Message Queue):* Rejected due to non-compliant US-region control plane routing (`us-east-1`) and unsustainable operational burden on a 2-person SRE team.
  2. *Platform Polling:* Rejected due to failing the 5-second latency SLA, massive network overhead, and inability to penetrate legacy partner firewalls.
  3. *Self-hosted Kafka/RabbitMQ:* Rejected due to severe operational risk and staffing constraints (Platform Ops team of 2).
* **Consequences & Open Feasibility Questions for R&D:**
  1. *Auth Migration:* We must replace the single static tenant API key with scoped per-partner credentials before onboarding production partner traffic.
  2. *Legacy Relay Provisioning:* How will NordPort and other legacy carriers route their customs gateway events without direct inbound connectivity? (Propose a lightweight outbound webhook proxy/tunnel).
  3. *Rate Limiting & DDoS Protection:* Configure API Gateway rate limiting to protect Postgres from misconfigured partner retry loops.
