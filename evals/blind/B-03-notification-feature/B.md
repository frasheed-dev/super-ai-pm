Here is a rigorous, testable software requirements specification (SRS) for the **Multi-Channel Notification Feature v1**, structured so that engineering, QA, and compliance can build and verify against it directly without ambiguity.

---

# Requirements Specification: Multi-Channel Notification Feature (v1)

## 1. System Overview & Scope
The notification system delivers time-sensitive workflow events across three channels (**in-app**, **email**, and **SMS**) for B2B workspace users, governed by strict user preference settings, delivery frequency rules, compliance mandates, and absolute opt-out enforcements.

### 1.1 Supported Notification Events
*   **Workflow Events (Configurable / Opt-out eligible):**
    1. Task assigned
    2. Approval requested
    3. Comment mention
    4. Export ready
*   **System / Security Events (Mandatory / Non-opt-out):**
    1. Password reset
    2. MFA code / security alerts

---

## 2. Functional Requirements

### FR-01: Supported Delivery Channels
*   **FR-01.1:** The system shall support three notification delivery channels: **In-app**, **Email**, and **SMS**.
*   **FR-01.2:** SMS notifications shall be strictly restricted to **urgent alerts only** (e.g., time-sensitive approvals). Routine informational events (such as comment mentions or export-ready notices) shall not be dispatched via SMS.

### FR-02: Notification Preferences & User Control
*   **FR-02.1:** Each user shall have a dedicated notification preferences interface allowing them to enable or disable individual channels (**in-app**, **email**, **SMS**) and individual event types.
*   **FR-02.2:** Users shall be able to configure email delivery frequency as either **Instant** or **Daily Digest**.
*   **FR-02.3:** Users selecting **Daily Digest** shall be able to choose their preferred delivery time (hour resolution in 24-hour format, e.g., `07:00`, `12:00`, `18:00`) and their local time zone.
*   **FR-02.4:** If no custom digest delivery time is selected by the user, the system shall default to **08:00** in the workspace's default time zone.
*   **FR-02.5:** System and security alerts (Password reset, MFA code) shall be **mandatory**. The preference UI shall display these channels/events as locked-on, and users shall not have the ability to unsubscribe from them.

### FR-03: Absolute Opt-Out & GDPR Enforcement (Critical Compliance)
*   **FR-03.1:** Any user who has unsubscribed from a specific channel or from all non-security notifications shall **never** receive non-security messages on that channel.
*   **FR-03.2:** The notification dispatch engine shall perform an authorization check against the user's active opt-out preferences immediately prior to queuing or sending any non-security notification.
*   **FR-03.3:** In the event of a conflict between workflow notification triggers and user opt-out preferences, the opt-out preference shall strictly take precedence, preventing message dispatch.

### FR-04: SMS Quiet-Hours Compliance
*   **FR-04.1:** Non-emergency SMS notifications destined for recipients in jurisdictions enforcing quiet-hours restrictions (specifically **21:00 to 08:00** recipient local time) shall not be dispatched during that window.
*   **FR-04.2:** When a non-emergency SMS is triggered during quiet hours (21:00–08:00 local time), the system shall either:
    *   *Option A (Hold):* Queue/hold the message in the dispatch pipeline and release it automatically at **08:01** recipient local time.
    *   *Option B (Fallback):* Route the notification to an alternative active channel (e.g., In-app or Email) according to workspace configuration. *(Recommended default: Hold and release at 08:01 local time).*
*   **FR-04.3:** Security and emergency SMS notifications (such as MFA codes or urgent password resets) are exempt from quiet-hours holding and shall be dispatched immediately upon request.

---

## 3. Non-Functional & Performance Requirements

### NFR-01: Performance & Latency
*   **NFR-01.1 (In-App Speed):** In-app notifications shall be delivered to the client UI within **$\le$ 2 seconds** of the triggering workflow event occurring under normal load.
*   **NFR-01.2 (Instant Email/SMS Latency):** Instant emails and urgent SMS alerts shall be dispatched via the provider gateway within **$\le$ 30 seconds** of the triggering event under normal load.

### NFR-02: Reliability & Scalability
*   **NFR-02.1 (Peak Load Reliability):** The notification pipeline shall maintain reliable message delivery and zero message loss during peak traffic periods (defined as up to **5x normal load**, simulating Monday morning spikes).
*   **NFR-02.2 (Retry & Dead-Letter Queue):** Failed delivery attempts due to transient network or third-party provider errors shall automatically trigger exponential backoff retries (up to 3 retry attempts over 15 minutes). Messages failing all retries shall be routed to a Dead-Letter Queue (DLQ) with corresponding system alerts for engineering.

---

## 4. Quality Assurance & Verification Plan

Tomas (Eng Lead) requested concrete instructions on how QA must verify every requirement, particularly opt-out rules and SMS quiet hours. The QA verification matrix is defined below:

### QA-01: Verification of Absolute Opt-Out (GDPR Compliance)
*   **Test Case ID:** `TC-OPT-01`
*   **Test Setup:** Create test user $U_1$ and configure preferences to **Unsubscribed** for Email (or opt out of all non-security notifications).
*   **Action:** Trigger a non-security workflow event (e.g., Task Assigned, Comment Mention).
*   **Verification Assertion:** 
    1. Inspect the email delivery service mock/stub logs. Confirm **0** email payloads were generated or dispatched to $U_1$.
    2. Inspect application database audit logs to ensure the opt-out flag was evaluated and logged prior to message drop.
*   **Test Case ID:** `TC-OPT-02 (Mandatory Override Test):**
*   **Action:** Trigger a security event (e.g., Password Reset) for $U_1$ (who is opted out of marketing/notifications).
*   **Verification Assertion:** Confirm the password reset email/SMS **is successfully dispatched**, verifying that mandatory security notices bypass opt-out rules correctly.

### QA-02: Verification of SMS Quiet-Hours Routing
*   **Test Case ID:** `TC-SMS-QH-01`
*   **Test Setup:** Configure test recipient location/timezone to a jurisdiction respecting quiet hours (e.g., Germany, CET). Mock system clock to **22:30 local time**.
*   **Action:** Trigger a non-emergency SMS alert (e.g., Approval Requested).
*   **Verification Assertion:**
    1. Verify the SMS dispatch queue holds the message and no outbound carrier API call is made at 22:30.
    2. Advance the mock system clock to **08:01 recipient local time**.
    3. Verify the message is automatically released from the queue and successfully dispatched to the SMS gateway.
*   **Test Case ID:** `TC-SMS-QH-02 (Emergency Bypass):`
*   **Action:** With system clock set to **22:30 local time**, trigger an emergency security SMS (e.g., MFA code).
*   **Verification Assertion:** Verify the SMS is dispatched **immediately** without waiting for the 08:00 window.

### QA-03: Verification of User-Defined Daily Email Digests
*   **Test Case ID:** `TC-DIGEST-01`
*   **Test Setup:** Configure test user $U_2$ to **Daily Digest** with a custom local delivery time of **12:00 CET**.
*   **Action:** Generate 3 unread workflow notifications for $U_2$ between 13:00 yesterday and 11:30 today.
*   **Verification Assertion:** Verify that exactly one digest email bundling all 3 notifications is dispatched at **12:00 CET** on the scheduled day, and zero instant emails are sent during the interim period.
