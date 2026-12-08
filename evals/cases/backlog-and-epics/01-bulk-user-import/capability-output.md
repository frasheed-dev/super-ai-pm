I will use the `backlog-and-epics` skill to help break down this approved spec into well-structured, vertical, R&D-ready epics and tracker tickets with INVEST checks, verifiable acceptance criteria, dependencies, and risk flags. Let's load the skill.Based on the approved spec, the platform team context (4 engineers, 3-week sprints, target: ship a working vertical increment at the end of Sprint 1), and the critical risks highlighted in the engineering notes (the legacy encoding unknown and the external Permissions Service v2 dependency), we must avoid the draft breakdown's horizontal slicing ("build database layer first", etc.) and instead slice **vertically** and **risk-first**.

Here is your R&D backlog, structured for immediate tracker export (Jira/Linear/GitHub Issues).

---

## 1. Epic Summary & Sequencing Order

We organize the backlog into **3 Epics** ordered by risk and vertical delivery:
- **Epic 1: Spike & Ingestion Core (Sprint 1, Weeks 1–2):** De-risks legacy encodings/parsers and builds a thin vertical slice (Upload -> Preview -> Basic Async Import -> Simple Role Assignment stub).
- **Epic 2: Robust Validation & Error Reporting (Sprint 1 End / Sprint 2):** Delivers REQ-2 validation, REQ-4 error report download, and REQ-5 duplicate handling.
- **Epic 3: Permissions Service v2 Integration & Production Hardening (Sprint 2 / Sprint 3):** Wires up the real Identity Team Permissions Service v2 (`POST /v2/role-grants`) and finalizes production monitoring / size gates.

---

## 2. Ticket Breakdown

| ID | Title | Traces To | Size | Dependencies | Summary & Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PLT-1** | **[SPIKE] Legacy CSV Encoding & Parsing Feasibility** | REQ-1, Eng Note | S | None | **Objective:** Time-boxed 2-day spike to test parser robustness against Windows-1252, UTF-16LE with BOM, Shift-JIS, semicolons, and broken quotes.<br>**AC:**<br>1. Sample 5 representative legacy CSV files tested against candidate parser library.<br>2. Selected parser correctly parses headers and rows without crashing or corrupting special characters.<br>3. Technical decision recorded in ADR. |
| **PLT-2** | **Vertical Slice: CSV Upload, 10-Row Preview & Validation** | REQ-1, REQ-2 | M | PLT-1 | **Objective:** Build end-to-end frontend upload in Workspace Settings + backend parser/preview pipeline for files $\le$ 10MB.<br>**AC:**<br>1. Admin uploads `.csv` $\le$ 10MB; backend validates size & encoding using PLT-1 parser.<br>2. UI displays 10-row preview and column-mapping confirmation screen.<br>3. Files > 10MB rejected with clear inline error. |
| **PLT-3** | **Async Import Job Queue & Status Tracking** | REQ-3 | M | PLT-2 | **Objective:** Implement background job processing so confirmed imports run asynchronously without browser timeouts.<br>**AC:**<br>1. Confirming import creates `import_jobs` & `import_rows` records and queues background worker.<br>2. Admin can view real-time job status (`queued`, `running`, `completed`, `failed`) in UI.<br>3. Handles up to 5,000 rows without worker memory exhaustion. |
| **PLT-4** | **Row Validation & Duplicate-User Handling** | REQ-2, REQ-5 | M | PLT-3 | **Objective:** Validate each row (email, non-empty name, allowed role) and handle duplicates cleanly.<br>**AC:**<br>1. Invalid rows (malformed email, unknown role) are skipped and logged with row number and reason.<br>2. Valid rows in the same file proceed successfully.<br>3. Duplicates (email already in workspace or duplicated within the same CSV) are detected and handled cleanly (e.g., skip + log as duplicate) without data corruption. |
| **PLT-5** | **Error Report CSV Download** | REQ-4 | S | PLT-4 | **Objective:** Allow admins to download a CSV error report for any job with skipped/failed rows.<br>**AC:**<br>1. When an import finishes with skipped rows, "Download Error Report" button becomes active.<br>2. Downloaded CSV contains only the failed rows with an appended `error_reason` column. |
| **PLT-6** | **Permissions Service v2 Integration** | REQ-6 | M | External (Identity Team) | **Objective:** Replace role assignment stub with real centralized Permissions Service v2 API (`POST /v2/role-grants`).<br>**AC:**<br>1. Valid imported users are provisioned via `POST /v2/role-grants` with correct workspace and role payload.<br>2. Error handling implemented for service timeouts or rejection responses (failed rows recorded properly).<br>3. Integration verified against Permissions Service v2 staging contract. |

---

## 3. Blocked / Needs-Decision Before Sprint Start

The following items must be resolved or acknowledged before committing engineering resources:

1. **Permissions Service v2 Contract Sign-Off:** 
   - *Status:* API contract is drafted by the Identity Team, but the service is not built yet (staging ETA mid-Sprint 2).
   - *Action:* Build **PLT-1 through PLT-5** using an internal mock/stub adapter for role assignment in Sprint 1 so the frontend and ingestion pipeline can ship by the end of Sprint 1. Plug in real `POST /v2/role-grants` in Epic 3 (Sprint 2) when staging is ready.
2. **UX Copy for Duplicate-User Handling:**
   - *Status:* REQ-5 lacked acceptance criteria in the spec.
   - *Action:* Confirm product/design decision: Should duplicate emails inside the CSV or existing workspace users be skipped with an error ("Email already exists"), or should they update existing records? *(Assumed skip & report in PLT-4 unless product specifies otherwise).*
