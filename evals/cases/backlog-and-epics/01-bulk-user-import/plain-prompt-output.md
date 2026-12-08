Here is a comprehensive, production-ready ticket breakdown structured for a 4-person team (2 BE, 1 FE, 1 Full-stack) working in 3-week sprints, with a target to ship a working vertical increment by the end of Sprint 1.

The tickets address all requirements while actively mitigating the major project risks identified in the spec:
1. **The missing Permissions Service v2** (mocked/contract-first approach for Sprint 1, integrated in Sprint 2).
2. **Legacy CSV encodings & delimiters** (front-loaded into a dedicated spike/investigation ticket in Sprint 1).
3. **Missing acceptance criteria for REQ-5** (explicitly defined in Ticket 1.4).

---

# Sprint 1: Foundation, Spike & Vertical Slice
*Goal: Ship a working vertical increment (upload -> parse -> validate -> basic database store -> simple status UI) and resolve high-risk unknown encodings.*

### Ticket 1.1: Spike: CSV Encoding, Delimiter & Parser Evaluation
- **Type:** Spike / Engineering Task
- **Assignee:** Backend Engineer 1
- **Estimate:** 2 days
- **Description:** Investigate and test representative sample files with legacy encodings (Windows-1252, UTF-16LE with BOM, Shift-JIS) and non-standard delimiters (semicolons, tabs, custom quotes) to select the most robust parsing library. 
- **Acceptance Criteria:**
  - [ ] Evaluate at least 2 parser libraries (e.g., PapaParse or stream-based equivalents).
  - [ ] Document recommended encoding detection strategy and delimiter auto-detection configuration.
  - [ ] Produce a small test fixture suite covering malformed quotes, BOM markers, and non-UTF8 charsets.

### Ticket 1.2: Database Schema & Models for Bulk Import
- **Type:** Backend
- **Assignee:** Backend Engineer 2
- **Estimate:** 3 days
- **Description:** Create database tables, indexes, migrations, and ORM models for tracking import lifecycle, rows, and errors (`import_jobs`, `import_rows`, `import_errors`).
- **Acceptance Criteria:**
  - [ ] Create `import_jobs` table (`id`, `workspace_id`, `status` [queued, running, completed, failed], `total_rows`, `processed_rows`, `error_count`, `created_at`, `updated_at`).
  - [ ] Create `import_rows` or storage strategy for tracking row-level state if needed.
  - [ ] Create `import_errors` table (`id`, `job_id`, `row_number`, `raw_data`, `error_reason`).
  - [ ] Add necessary indexes on `workspace_id` and `job_id`.
  - [ ] Include unit tests for model validations and constraints.

### Ticket 1.3: CSV Upload API & Preview Endpoint (REQ-1)
- **Type:** Backend
- **Assignee:** Backend Engineer 1
- **Estimate:** 3 days
- **Description:** Build the secure file upload endpoint (`POST /api/workspaces/{id}/imports/upload`) with 10 MB size enforcement, stream parsing of the first 10 rows, and column-mapping detection.
- **Acceptance Criteria:**
  - [ ] Reject files > 10 MB with a 413 Payload Too Large error and clear message.
  - [ ] Parse uploaded CSV using findings from Ticket 1.1.
  - [ ] Return JSON response containing column header detection and preview data (first 10 rows).
  - [ ] Store uploaded file securely in temp storage for subsequent job creation.

### Ticket 1.4: Duplicate Handling & Validation Engine (REQ-2, REQ-5)
- **Type:** Backend
- **Assignee:** Backend Engineer 2
- **Estimate:** 4 days
- **Description:** Implement the core validation engine and duplicate-user detection logic for both intra-CSV duplicates and existing workspace users.
- **Acceptance Criteria (including REQ-5):**
  - [ ] Validate email format (RFC-compliant regex/validator), non-empty full name, and allowed `role` enum.
  - [ ] **Intra-CSV Duplicates (REQ-5):** If the same email appears multiple times within the uploaded CSV, flag subsequent occurrences as errors ("Duplicate email within CSV") and process only the first occurrence (or skip all according to product policy—*defaulting to skipping duplicates after the first*).
  - [ ] **Existing Workspace Duplicates (REQ-5):** Check workspace membership. If an email already exists in the workspace, flag as an error ("User already exists in workspace") and skip insertion.
  - [ ] Ensure invalid/duplicate rows are logged to `import_errors` with row number and exact reason while valid rows proceed.

### Ticket 1.5: Frontend CSV Upload & Preview Screen (REQ-1)
- **Type:** Frontend
- **Assignee:** Frontend Engineer
- **Estimate:** 4 days
- **Description:** Build the Workspace Settings UI for uploading CSV files, displaying upload progress, showing the 10-row preview, and confirming column mappings.
- **Acceptance Criteria:**
  - [ ] Drag-and-drop / file selector zone in Workspace Settings with file size validation (< 10 MB client-side check).
  - [ ] Preview table showing the first 10 rows and detected columns.
  - [ ] Column mapping confirmation step before triggering the final import job.
  - [ ] Inline error banner if file exceeds 10 MB or has invalid format.

### Ticket 1.6: Background Job Worker & Status Polling API (REQ-3)
- **Type:** Full-Stack (Backend focus)
- **Assignee:** Full-Stack Engineer
- **Estimate:** 4 days
- **Description:** Implement the asynchronous background worker queue to process bulk imports chunk-by-chunk without timing out, alongside status endpoints.
- **Acceptance Criteria (Revised REQ-3):**
  - [ ] **Performance benchmark:** Process at least 1,000 standard rows within 10 seconds.
  - [ ] Job status API (`GET /api/workspaces/{id}/imports/{job_id}`) returning current status (`queued`, `running`, `completed`, `failed`), progress percentage, total rows, processed rows, and error count.
  - [ ] Frontend status progress indicator updating smoothly (polling or WebSocket/SSE).

---

# Sprint 2: Integration, Polish & Permissions Service Integration
*Goal: Integrate Permissions Service v2, build the error report download feature, handle edge cases, and ship to production.*

### Ticket 2.1: Permissions Service v2 Client Integration (REQ-6)
- **Type:** Backend
- **Assignee:** Backend Engineer 1
- **Estimate:** 4 days
- **Description:** Integrate the newly released **Permissions Service v2** (`POST /v2/role-grants`) into the user creation pipeline. *(Note: Built against mock contracts in Sprint 1, wired up to staging/prod service in Sprint 2).*
- **Acceptance Criteria:**
  - [ ] Replace mock role-grant stub with calls to `POST /v2/role-grants`.
  - [ ] Handle batch or sequential role grants efficiently during background row processing.
  - [ ] Implement robust error handling/retry logic if the Permissions Service encounters rate limits or transient errors.

### Ticket 2.2: Error Report Download Endpoint & UI (REQ-4)
- **Type:** Full-Stack
- **Assignee:** Full-Stack Engineer
- **Estimate:** 3 days
- **Description:** Build backend endpoint to generate and download error report CSVs, and wire up the "Download Error Report" button in the UI.
- **Acceptance Criteria:**
  - [ ] `GET /api/workspaces/{id}/imports/{job_id}/errors` endpoint returning a downloadable CSV.
  - [ ] CSV contains original failed rows with an appended `error_reason` column.
  - [ ] Frontend UI shows a summary card upon job completion ("X users imported successfully, Y rows failed") with a prominent "Download Error Report" button.

### Ticket 2.3: End-to-End Polish, Load Testing & Edge Cases
- **Type:** QA / Full Team
- **Assignee:** All Engineers (coordinated)
- **Estimate:** 3 days
- **Description:** Perform end-to-end testing with realistic datasets (up to 5,000 rows), test various legacy encodings identified in Sprint 1, and ensure error handling is graceful.
- **Acceptance Criteria:**
  - [ ] Successful import test of a 5,000-row valid CSV file.
  - [ ] Verification that mixed encodings parsed in Sprint 1 handle gracefully without crashing workers.
  - [ ] UI polish pass for responsive layouts and clear status feedback.
