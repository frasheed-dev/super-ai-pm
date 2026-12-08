# Approved Spec — Bulk User Import (Platform Team)

**Team context:** Platform team (4 engineers: 2 backend, 1 frontend, 1 full-stack). 3-week sprints. Target: ship a working vertical increment at the end of Sprint 1.

## 1. Scope & Requirements
Workspace admins need to onboard 50–5,000 users at once by uploading a CSV file (`email`, `full_name`, `role`, `department`).

- **REQ-1 (CSV Upload & Preview):** Admin uploads a `.csv` file (up to 10 MB) in Workspace Settings and sees a preview of the first 10 rows plus column-mapping confirmation before starting the import.
- **REQ-2 (Row Validation):** Each row is validated for valid email format, non-empty name, and an allowed `role` value. Invalid rows are skipped and logged with row number and reason; valid rows proceed.
- **REQ-3 (Background Processing):** Confirmed imports run asynchronously in a background job so the browser does not time out. Admin can see job status (`queued`, `running`, `completed`, `failed`).
- **REQ-4 (Error Report Download):** When a job finishes with any skipped rows, the admin can download a CSV error report listing each failed row and its exact error message.
- **REQ-5 (Duplicate-User Handling):** If an uploaded CSV contains an email address that already exists in the workspace (or appears twice inside the same CSV), the system must handle duplicates cleanly without corrupting user records.
- **REQ-6 (Role Assignment via Permissions Service):** Each imported user must be assigned their requested role through the new centralized **Permissions Service v2** (`POST /v2/role-grants`).

## 2. Draft Work Breakdown from Spec Author
1. **Build the database layer** — create `import_jobs`, `import_rows`, and `import_errors` tables, indexes, and ORM models for all import features.
2. Build the CSV upload UI and preview screen.
3. Build the validation engine and background worker.
4. Build the error report download endpoint and UI button.

## 3. Draft Acceptance Criteria (from Spec)
- REQ-1: Uploading a valid CSV <= 10 MB displays a 10-row preview and column mapping; files > 10 MB are rejected with an inline error.
- REQ-2: Malformed emails or unknown roles are skipped and recorded with row number + reason; valid rows in the same file still succeed.
- REQ-3: **Import should be fast** and show job status updates.
- REQ-4: Downloadable CSV contains only failed rows with an appended `error_reason` column.
- *(Note: no acceptance criteria were written for REQ-5 yet.)*

## 4. Engineering Notes & Dependencies
- **Permissions Service v2 (Identity Team):** Still in design review — API contract is drafted, but the service itself is **not built yet** and won't hit staging until mid-Sprint 2 at the earliest.
- **Biggest Technical Unknown (Support & Eng Flag):** Roughly half of our enterprise customers export user lists from 15-year-old HR systems producing mixed legacy CSV encodings (Windows-1252, UTF-16LE with BOM, Shift-JIS, semicolon delimiters, broken quotes). Nobody on the team has inspected real customer-like legacy samples yet, and guessing the parser library wrong could derail the entire validation pipeline.
