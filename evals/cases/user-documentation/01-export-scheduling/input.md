# Raw Notes — Scheduled Exports v1 (Docs & Release Note Prep)

**[Developer Notes — Nadia (Backend Engineer), Tuesday 10:15]**
Here's everything I dumped from the PR and architecture notes for **Scheduled Exports**:
- How it works under the hood / concept: Unlike one-off manual downloads (which run synchronously in the request worker and expire after 1 hour), Scheduled Exports run asynchronously on a UTC cron runner, snapshot the filtered dataset at trigger time so concurrent edits don't corrupt the file, and write encrypted archives to tenant storage before emailing a time-limited download link.
- How to set one up:
  1. Go to **Reports > Saved Views** and open the view you want to export.
  2. Click **Schedule Export** in the top-right menu. *(Note: I think creating or editing a schedule probably needs the **Admin** role — I didn't double-check whether Workspace Editors can also do it after yesterday's RBAC refactor.)*
  3. Choose frequency, delivery format, and recipient emails, then click **Activate**.
- Available options:
  - `frequency`: `daily`, `weekly`, `monthly` (all run at 06:00 UTC)
  - `format`: `CSV`, `Parquet`
  - `retention_days`: `7`, `14`, or `30` days before the download link expires
  - `sftp_push_target`: *(IMPORTANT: behind feature flag `exp_sftp_v2`, NOT released yet — still in internal QA for next quarter!)*
- Limit buried in `scheduler_service.py`: each workspace is capped at a **maximum of 5 active schedules** (`MAX_SCHEDULES_PER_WORKSPACE = 5`); attempting to create a 6th returns HTTP 409 with a limit-reached toast.

**[PM Slack Message — Leo, Tuesday 11:00]**
Can we also include a short customer-facing release note for Thursday's changelog? Make sure users understand how to set up a schedule and look up the options without getting lost in a wall of mixed text.

**[Draft Changelog Fragment from Git Commit Log]**
- `feat(exports): add CronDispatcherWorker using Celery beat + Redis distributed lock and S3 pre-signed URL generator`
- `feat(exports): add export_schedules table with composite index (workspace_id, next_run_at) and enforce MAX_SCHEDULES_PER_WORKSPACE=5`
- `feat(ui): wire ScheduleExportModal to POST /v1/export-schedules`
