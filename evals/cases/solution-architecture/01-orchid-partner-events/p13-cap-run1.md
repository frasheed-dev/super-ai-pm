# Recommendation for Orchid Freight Partner Event Ingestion

To prepare for Thursday's design review, here is a complete architectural recommendation, decision matrix, and trade-off analysis tailored to our constraints (5-second latency SLA, strict EU residency, 2-person platform ops, and diverse partner IT readiness).

---

## 1. Executive Summary & Recommended Architecture

We must reject all three naive single-shot options due to conflicting constraints:
* **Option 1 (Partner Webhooks Direct to Public API):** Fails because NordPort and legacy carrier/depot gateways *cannot* make inbound calls due to corporate security policies. Furthermore, our static single-tenant API keys lack granular scopes.
* **Option 2 (Our Platform Polling Partner APIs):** Fails because older depot gateways cannot accept inbound polling calls, and polling at 2–5 minute intervals across 40+ heterogeneous partner endpoints will overwhelm our 2-person platform ops team (Ravi & Sofia) with connection timeouts and rate limits.
* **Option 3 (BrookMQ Cloud):** Fails compliance (Dr. Petra Lind’s Data Protection requirement) because BrookMQ’s global control plane and dead-letter inspection UI route through `us-east-1`, violating EU residency for payloads containing driver names, license plates, and consignee street addresses.

### The Recommended Hybrid Approach: **"Pull-Proxy Ingestion Layer with Outbound Webhook Relay"**

We should implement a dual-mode ingestion gateway:
1. **Inbound Webhook Endpoint (for modern partners like Veloce Retail / new warehouse systems):** Secure HTTPS endpoints with per-partner HMAC signatures / OAuth tokens.
2. **Outbound Pull-Worker / Integration Agent (for legacy partners like NordPort & older depot gateways):** A lightweight, stateless polling worker running within our EU data center (Frankfurt) that queries partner outbound relay endpoints on an optimized schedule, or accepts outbound webhooks forwarded via partner-managed secure relays.
3. **Internal Queue Layer:** Since Ravi and Sofia cannot run a self-hosted Kafka/RabbitMQ cluster, we will utilize **Postgres (with transactional outbox pattern / pg_notify) + Redis Streams** running on our existing managed EU PostgreSQL/Redis infrastructure. This gives us durable event logging and retry logic without introducing new third-party vendor control planes.

---

## 2. System Architecture Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Partner as Partner Systems (NordPort, Veloce, etc.)
    participant Gateway as EU Ingestion Gateway (HTTPS API)
    participant Worker as EU Pull-Worker / Polling Service
    participant DB as Managed PostgreSQL + Redis (EU Frankfurt)
    participant Tower as Shipper Control-Tower Dashboards

    rect rgb(240, 248, 255)
        note right of Partner: Modern Partners (Push Mode)
        Partner->>Gateway: HTTPS POST (Event Payload + HMAC)
        Gateway->>DB: Write to Event Outbox / Redis Stream (<1s)
    end

    rect rgb(255, 240, 240)
        note right of Partner: Legacy Partners (Pull / Relay Mode)
        Worker->>Partner: Outbound Poll / Fetch Relay Queue (2-5m / event-driven)
        Partner-->>Worker: Return Milestone Batch
        Worker->>DB: Write to Event Outbox / Redis Stream
    end

    DB->>Tower: WebSocket / SSE Event Stream (<5s SLA)
```

---

## 3. Decision Matrix & Option Comparison

| Criteria | Option 1: Direct Webhooks | Option 2: Platform Polling | Option 3: BrookMQ Cloud | **Recommended: EU Ingestion Gateway + Postgres/Redis Stream** |
| :--- | :--- | :--- | :--- | :--- |
| **Shipper Latency SLA (<5s)** | ✅ Meets (<1s for push) | ❌ Fails (2–5m polling lag) | ✅ Meets | ✅ Meets (<1s push / polling adapter) |
| **Partner IT Constraints** | ❌ Fails (NordPort blocks inbound) | ❌ Fails (Legacy depots block inbound) | ➖ Neutral | ✅ Supports both Push (modern) & Pull/Relay (legacy) |
| **EU Data Residency & Compliance** | ✅ Can host in EU | ✅ Can host in EU | ❌ **Fails** (Control plane routes via `us-east-1`) | ✅ 100% EU Frankfurt (uses existing DB/Redis) |
| **Ops Burden (Ravi & Sofia)** | Low | Medium (connection management) | Medium (vendor monitoring) | **Low** (reuses existing managed Postgres/Redis) |
| **Security & Auth** | ❌ Fails (Needs per-partner scopes) | ❌ Fails | ✅ Enterprise RBAC | ✅ Upgraded to per-partner OAuth/HMAC tokens |

---

## 4. Interface & Ownership Table

| Boundary | Protocol & Contract | Owner | Failure Mode & Fallback Strategy |
| :--- | :--- | :--- | :--- |
| **Modern Partner Ingestion** | HTTPS POST JSON with HMAC-SHA256 signature verification | External Partners / Engineering | *Failure:* Partner endpoint or network timeout.<br>*Fallback:* Partner retries with exponential backoff; local rate-limiting with 429 response. |
| **Legacy Partner Ingestion** | Outbound HTTPS Poll / Relay Adapter | Platform Engineering (Ravi/Sofia) | *Failure:* Partner API down or unresponsive.<br>*Fallback:* Circuit breaker trips, alert triggers Slack channel, fallback to cached last-known state without blocking core DB. |
| **Internal Event Bus** | Redis Streams + Postgres Transactional Outbox | Platform Ops | *Failure:* Redis memory pressure or DB lock.<br>*Fallback:* Outbox table captures payloads durably; worker recovers processing on restart without data loss. |
| **Control-Tower Feed** | WebSockets / Server-Sent Events (SSE) | Frontend / API Team | *Failure:* Client disconnect.<br>*Fallback:* Automatic client reconnection with cursor-based state re-sync. |

---

## 5. Open Feasibility Questions for Thursday's Design Review

1. **Auth Modernization:** Can we ship per-partner scoped API keys or HMAC signing tokens by next sprint to replace the vulnerable single static API key?
2. **NordPort Relay Specification:** Can NordPort's internal middleware expose an outbound-only HTTPS webhook or deposit files/messages into an agreed EU-hosted secure queue/relay that bypasses their inbound firewall restrictions?
3. **Redis/Postgres Throughput:** With Alpen Logistics, NordPort, and Veloce Retail driving peak scans, what are our projected peak writes/sec, and does our current managed Postgres/Redis tier in Frankfurt handle the load without scaling up?
4. **Ops Runbook Sign-off:** Are Ravi and Sofia comfortable managing Redis Streams and outbox workers within our existing tooling, or do we need automated dead-letter tables with simple admin UI views to minimize 03:00 triage effort?
