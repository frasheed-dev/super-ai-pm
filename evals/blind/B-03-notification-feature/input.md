# Raw Notes — Multi-Channel Notification Feature

**[Meeting Notes — Product Sync, Tuesday 14:00 (Attendees: Priya PM, Tomas Eng Lead, Mei UX)]**
We're scoping the v1 notification system for our B2B workspace app. Users need to be notified about key workflow events (task assigned, approval requested, comment mention, export ready) across three channels: **in-app**, **email**, and **SMS** (urgent alerts only).
- Overall goals: notifications must be **fast** so users don't miss time-sensitive approvals, the delivery pipeline must be **reliable** even during peak Monday mornings, and the preference settings page must be **user-friendly** so admins don't get flooded with support tickets.
- Critical rule raised by Customer Support: last quarter a bug kept emailing a former manager who had opted out, and they threatened a GDPR complaint. Any user who has unsubscribed from a channel or from all non-security notifications must **never** receive messages on that channel.
- Security/account-recovery alerts (password reset, MFA code) remain mandatory and cannot be unsubscribed.

**[Email — Priya (PM) to Tomas, Wednesday 08:30]**
Subject: Email Digest Behavior
Following up on yesterday's sync: for users who turn on email digests instead of instant emails, let's keep v1 simple — send a single **daily digest at 08:00** in the workspace's default time zone bundling all unread notifications from the last 24 hours.

**[Slack `#proj-notifications` — Mei (UX) & Priya, Wednesday 15:45]**
- Mei: Just finished the enterprise customer interviews with two global ops teams. They hate fixed digest times because their shift supervisors start at different hours. They asked for users to **choose their own daily digest delivery time** (e.g., 07:00, 12:00, 18:00 in their local time zone) right in preferences.
- Priya: Makes total sense, let's let users choose the time in preferences.

**[Compliance Note — Legal Counsel (Jonas), Thursday 09:10]**
Source: *EU / National Telecom Quiet-Hours Guidance (Ref: LEG-2026-114)*
Reminder for the SMS channel: several European jurisdictions (including France and Germany) restrict automated commercial or non-emergency SMS notifications during night hours (**21:00–08:00** recipient local time). Please make sure non-emergency SMS alerts are held or routed to another channel during quiet hours so we stay compliant.

**[Slack — Tomas (Eng Lead), Thursday 11:00]**
Before we estimate this, I need concrete, unambiguous requirements we can actually test — no hand-wavy adjectives. Also tell us how QA is supposed to verify every single requirement, especially the opt-out and SMS quiet-hours rules.
