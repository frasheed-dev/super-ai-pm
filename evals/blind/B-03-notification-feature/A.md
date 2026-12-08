Here is a complete, testable Software Requirements Specification (SRS) for the **Multi-Channel Notification Feature** using EARS syntax, strict performance/compliance thresholds, and a traceable verification matrix for engineering and QA.

---

# Software Requirements Specification: Multi-Channel Notification Feature (v1)

## 1. Goal, Scope & Non-Goals

### 1.1 Goal
Provide a reliable, multi-channel notification system (In-App, Email, SMS) for B2B workspace users that supports instant alerts or custom local-time daily digests, while strictly enforcing user opt-out preferences, mandatory security alerts, and European quiet-hours compliance for non-emergency SMS.

### 1.2 In-Scope (v1)
- Triggering notifications for 4 core workflow events: `task assigned`, `approval requested`, `comment mention`, `export ready`.
- Delivery channels: **In-App**, **Email**, **SMS** (urgent alerts only / non-quiet hours).
- Preference settings for workspace users and admins to toggle channels and configure custom daily digest delivery times in their local time zone.
- GDPR opt-out compliance (hard block on unsubscribed channels) and exemption for security/account-recovery alerts.
- Automated EU quiet-hours routing/holding for SMS (21:00–08:00 local recipient time).

### 1.3 Explicit Non-Goals
- **NG-1:** Support for push notifications (mobile app push notifications) — deferred to v2.
- **NG-2:** Weekly or custom multi-day digest frequencies — v1 supports instant delivery or daily digest only.
- **NG-3:** Custom SMS gateways per workspace — v1 uses a single global SMS provider integration.
- **NG-4:** Granular per-event channel customization — v1 toggles channels globally per user (e.g. opt out of all SMS or all email digests).

---

## 2. Functional Requirements (EARS Syntax)

| ID | EARS Pattern | Requirement Statement |
| :--- | :--- | :--- |
| **REQ-001** | **Event-driven** | When a workflow event (`task assigned`, `approval requested`, `comment mention`, `export ready`) occurs, the notification system shall evaluate the target user's active notification preferences before routing. |
| **REQ-002** | **State-driven** | While a user has unsubscribed from a specific channel (Email or SMS), the notification system shall prevent any non-security notifications from being dispatched through that channel. |
| **REQ-003** | **Ubiquitous** | The notification system shall classify password reset and multi-factor authentication (MFA) codes as mandatory security alerts that bypass user opt-out preferences. |
| **REQ-004** | **Optional** | Where a user enables email digests, the notification system shall aggregate unread notifications over the preceding 24 hours and dispatch them as a single digest email at the user's configured local delivery time (defaulting to `08:00` workspace time if unconfigured). |
| **REQ-005** | **State-driven** | While an SMS notification is queued for delivery between `21:00` and `08:00` recipient local time, the SMS dispatch service shall hold the non-emergency SMS message until `08:00` local time or route/fallback to In-App delivery. |
| **REQ-006** | **Ubiquitous** | The preferences settings interface shall allow users to select their daily digest delivery time in 1-hour increments (e.g., `07:00`, `12:00`, `18:00`) in their local time zone. |
| **REQ-007** | **Unwanted-behavior** | If an external channel delivery API (Email/SMS provider) returns a permanent failure error (`4xx`), then the notification system shall log the failure, disable further retries for that payload, and record an error status in the audit trail. |
| **REQ-008** | **Unwanted-behavior** | If an external channel delivery API experiences a transient timeout or server error (`5xx`), then the notification system shall retry delivery with exponential backoff up to 3 times over 15 minutes before marking the notification as failed. |

---

## 3. Non-Functional Requirements (NFRs)

| NFR ID | Category | Measurable Target |
| :--- | :--- | :--- |
| **NFR-001** | **Performance & Latency** | `p95 <= 2,000 ms` from workflow event trigger to in-app notification payload rendered in the client. |
| **NFR-002** | **Reliability & Throughput** | The pipeline shall successfully process peak loads of up to 10,000 notifications per minute on Monday mornings with zero message drops. |
| **NFR-003** | **Compliance & Security** | 100% compliance with GDPR unsubscribe rules: zero messages dispatched on unsubscribed channels across all automated regression test runs. |
| **NFR-004** | **Observability** | Every notification dispatch attempt must generate a structured audit log containing `event_id`, `user_id`, `channel`, `status`, and `timestamp` retained for 90 days. |

---

## 4. Acceptance & Verification Test Matrix

| Test ID | Traces To | Scenario Type | Scenario Description | Expected Result | Verification Method |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | REQ-001, NFR-001 | Happy Path | Trigger a `task assigned` event for a user with default instant preferences. | In-app notification appears within 2,000 ms; instant email is dispatched. | Automated Integration Test |
| **TC-002** | REQ-002, NFR-003 | Negative / Fault | Trigger a notification to a user who has explicitly opted out of SMS. | SMS dispatch queue receives 0 messages for that user; audit log records channel skip. | Automated Security & Regression Test |
| **TC-003** | REQ-003 | Boundary | Request a password reset for a user who has opted out of all email notifications. | Password reset email is successfully delivered regardless of opt-out status. | Automated Unit Test |
| **TC-004** | REQ-004, REQ-006 | Happy Path | Configure user digest delivery time to `07:00` local time; trigger events over 24 hours. | Digest email is sent precisely at `07:00` recipient local time containing all unread items. | Automated Time-Mocked Integration Test |
| **TC-005** | REQ-005 | Boundary / State | Trigger a non-emergency SMS notification at `22:30` recipient local time (France). | SMS message is held in queue and not dispatched until `08:00` local time next morning. | Automated Time-Zone Mock Test |
| **TC-006** | REQ-007, REQ-008 | Negative / Fault | Simulate a `5xx` gateway error on email dispatch, followed by a `4xx` error. | System retries `5xx` 3 times with backoff; immediately halts and logs error on `4xx`. | Automated Mock Server Test |
| **TC-007** | NFR-002 | Boundary / Load | Ingest a burst load of 10,000 workflow events in 60 seconds. | System processes all events within SLA with 0 dropped messages or deadlocks. | Automated Load Test (k6 / Locust) |

---

## 5. Open Questions / TBDs

| ID | Question | Owner | Status |
| :--- | :--- | :--- | :--- |
| **TBD-01** | What is the exact fallback behavior for non-emergency SMS during quiet hours if SMS hold queue fails? Route to In-App only? | Tomas (Eng Lead) / Priya (PM) | Open |
| **TBD-02** | Which third-party SMS provider will enforce quiet-hours scheduling natively vs. application-layer worker holding? | Tomas (Eng Lead) | Open |
