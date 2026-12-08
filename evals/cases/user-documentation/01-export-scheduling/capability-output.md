Here is the comprehensive, user-centered documentation for **Scheduled Exports**, structured using Diátaxis principles (How-to Guide + Reference + Explanation) along with the customer-facing release note for Thursday's changelog as requested by Leo.

---

# Scheduled Exports: User Guide & Reference

Automate regular exports of your saved report views and deliver them securely to your team.

---

## Part 1: How-to Guide — Setting Up an Export Schedule

Follow these steps to schedule automated exports for any saved report view.

### Prerequisites
- **Role:** Administrator (Workspace Editors: *[Verify RBAC permissions in your workspace settings]*).
- **Saved View:** A pre-existing view saved under **Reports > Saved Views**.
- **Workspace Limit:** Each workspace can have a **maximum of 5 active schedules**. Attempting to create a 6th schedule will display a limit-reached error.

### Step-by-Step Instructions

1. Navigate to **Reports > Saved Views** and open the view you want to schedule.
2. Click **Schedule Export** in the top-right menu to open the schedule configuration modal.
3. Configure your export preferences:
   - **Frequency:** Choose how often the export runs (`Daily`, `Weekly`, or `Monthly`). All schedules execute at **06:00 UTC**.
   - **Delivery Format:** Select your preferred file format (`CSV` or `Parquet`).
   - **Link Retention Period:** Choose how long download links remain active before expiring (`7`, `14`, or `30` days).
4. Enter the recipient email address(es) where download links should be delivered.
5. Click **Activate** to save and enable the schedule.

---

## Part 2: Reference — Configuration Options & Limits

| Option / Parameter | Supported Values | Default / Notes |
| :--- | :--- | :--- |
| **Frequency** | `daily`, `weekly`, `monthly` | All schedules execute at 06:00 UTC. |
| **Format** | `CSV`, `Parquet` | Determines the exported archive format. |
| **Retention Days** | `7`, `14`, `30` | Time window before the pre-signed download link expires. |
| **Max Schedules** | Up to 5 per workspace | Enforced by `MAX_SCHEDULES_PER_WORKSPACE = 5`. Reaching the limit returns HTTP 409. |
| **SFTP Push Target** | `sftp_push_target` | *[Internal QA / Feature Flag `exp_sftp_v2` — Not yet available for production release]* |

---

## Part 3: Explanation — How Scheduled Exports Work

Understanding the architecture behind Scheduled Exports helps explain reliability, data consistency, and security:

- **Asynchronous Cron Execution:** Unlike manual one-off downloads (which run synchronously in request workers and expire after 1 hour), scheduled exports run asynchronously on a UTC cron runner backed by Celery beat and Redis distributed locking.
- **Dataset Snapshotting:** At trigger time, the system snapshots the filtered dataset. This ensures that concurrent edits or updates made while the export is running do not corrupt or alter the exported file.
- **Secure Encrypted Delivery:** Encrypted archives are written directly to secure tenant storage. Recipients receive a time-limited download link via email based on your configured retention period.

---

## Part 4: Release Notes (Changelog Fragment for Thursday)

### **New Features & Enhancements**

- **Scheduled Exports (v1):** Automate recurring data exports directly from your saved report views. Configure daily, weekly, or monthly schedules (running at 06:00 UTC) to deliver CSV or Parquet files securely via email with customizable link expiration (7, 14, or 30 days). *(Note: Workspaces support up to 5 active schedules simultaneously).*
