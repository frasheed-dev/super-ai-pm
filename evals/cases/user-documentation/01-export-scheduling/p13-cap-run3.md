Based on the raw notes and requirements from Nadia and Leo, here is the user documentation for **Scheduled Exports** (written following Diátaxis guidelines) and the customer-facing release notes for Thursday's changelog.

---

# User Guide: Scheduled Exports

**Purpose:** Set up automated, recurring data exports from your saved reports directly to tenant storage with secure time-limited download links.

## Prerequisites
- **Role:** Administrator (`[VERIFY BEFORE PUBLISH]: Workspace Editors status TBD based on RBAC refactor`)
- **Access:** Reports > Saved Views

---

## How-to Guide: Creating a Scheduled Export

Follow these steps to schedule automated exports for any saved view:

1. Navigate to **Reports > Saved Views** and open the view you want to export.
2. Click **Schedule Export** in the top-right corner of the view menu to open the schedule configuration modal.
3. Configure your export settings:
   - **Frequency:** Select how often the report runs (`daily`, `weekly`, or `monthly`). *Note: All scheduled exports run automatically at 06:00 UTC.*
   - **Format:** Choose your preferred export file format (`CSV` or `Parquet`).
   - **Link Retention:** Choose how long download links remain active before expiring (`7`, `14`, or `30` days).
   - **Recipients:** Enter the email addresses that should receive the encrypted archive download link.
4. Click **Activate** to save and enable the schedule.

---

## Reference: Scheduled Export Options & Limits

| Option | Supported Values / Defaults | Description |
| :--- | :--- | :--- |
| **Frequency** | `daily`, `weekly`, `monthly` | Runs at 06:00 UTC. |
| **Format** | `CSV`, `Parquet` | File format for the exported snapshot. |
| **Retention Period** | `7`, `14`, `30` days | Duration before the generated pre-signed download link expires. |
| **Workspace Limit** | Max **5 active schedules** per workspace | Attempting to create a 6th schedule will return a limit-reached notification. |

> *Internal Note: SFTP push targets (`sftp_push_target`) are currently behind feature flag `exp_sftp_v2` and are excluded from this release while in internal QA.*

---

## Explanation: How Scheduled Exports Work Under the Hood

Unlike one-off manual downloads (which run synchronously in the request worker and expire after 1 hour), **Scheduled Exports** are engineered for enterprise reliability and data consistency:
- **Asynchronous Cron Runner:** Schedules are processed automatically via a UTC cron runner using Celery beat and Redis distributed locking to prevent duplicate executions.
- **Data Snapshotting:** The filtered dataset is captured and snapshotted at the exact trigger time so that concurrent edits made to reports do not corrupt or alter the exported file.
- **Secure Tenant Storage:** Archives are encrypted and securely stored in tenant storage before an email containing a time-limited download link is dispatched to recipients.

---

# Customer-Facing Release Notes (Thursday Changelog)

### **New**
- **Scheduled Exports:** You can now automate recurring exports for any saved view! Go to **Reports > Saved Views**, click **Schedule Export**, and choose your frequency (`daily`, `weekly`, or `monthly`), format (`CSV` or `Parquet`), link expiration, and recipient emails. 
- **Workspace Limits:** Each workspace can manage up to **5 active export schedules**.
