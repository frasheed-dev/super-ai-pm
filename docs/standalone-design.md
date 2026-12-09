# Standalone Chat-App Bundle Design (`docs/standalone-design.md`)

**Date:** 2026-12-09  
**Status:** Proposed for Owner approval (Task `12.4`) — **no capability text is modified (D12)**; all standalone bundles are deterministically generated from `skills/` and `registry/registry.json` by `ai-pm export` (stdlib-only, zero network/AI calls per P5) and attached to GitHub Releases by CI so end users never need a terminal.

---

## 1. Real Size Measurements (`skills/*/SKILL.md` as of `527dda2`)

Measured directly from the 15 shipped capability files (UTF-8 character count):

| Capability | Chars | Lines | Tier | Status | Fits M365 Agent Builder (8,000-char limit)? |
|---|---:|---:|---|---|---|
| `ai-feature-spec` | 5,968 | 72 | core | `approved` | Yes |
| `customer-engagement` | 5,037 | 70 | core | `approved` | Yes |
| `solution-architecture` | 4,413 | 63 | core | `candidate` | Yes |
| `srs-and-requirements` | 4,398 | 65 | core | `candidate` | Yes |
| `roadmap-and-release-planning` | 4,148 | 64 | core | `candidate` | Yes |
| `user-documentation` | 4,037 | 62 | core | `candidate` | Yes |
| `prototype-building` | 4,003 | 66 | core | `candidate` | Yes |
| `critical-review` | 3,986 | 64 | core | `approved` | Yes |
| `idea-refinement` | 3,979 | 60 | optional | `candidate` | Yes |
| `executive-communication` | 3,857 | 60 | core | `candidate` | Yes |
| `backlog-and-epics` | 3,838 | 63 | core | `candidate` | Yes |
| `feedback-synthesis` | 3,801 | 62 | optional | `candidate` | Yes |
| `presentation-storyline` | 3,782 | 59 | optional | `candidate` | Yes |
| `product-strategy` | 3,759 | 61 | optional | `candidate` | Yes |
| `stakeholder-alignment` | 3,571 | 57 | optional | `candidate` | Yes |

### Pack Size Totals (Raw + ~3,500-Char Overhead for Preamble & Router)

Packs are defined in `registry/registry.json` under a new top-level `"packs"` mapping:

| Pack | Capabilities Included | Count | Raw Chars | Est. Playbook Chars | Under 60,000-Char Budget? |
|---|---|---:|---:|---:|---|
| `ai-feature` | `ai-feature-spec`, `critical-review`, `prototype-building` | 3 | 13,957 | ~17,457 | **Yes** |
| `strategy` | `roadmap-and-release-planning`, `product-strategy`, `idea-refinement`, `critical-review`, `stakeholder-alignment` | 5 | 19,443 | ~22,943 | **Yes** |
| `customer` | `customer-engagement`, `executive-communication`, `stakeholder-alignment`, `feedback-synthesis`, `presentation-storyline` | 5 | 20,048 | ~23,548 | **Yes** |
| `build` | `solution-architecture`, `prototype-building`, `srs-and-requirements`, `backlog-and-epics`, `user-documentation` | 5 | 20,689 | ~24,189 | **Yes** |
| `optional` | All 5 Optional capabilities | 5 | 18,892 | ~22,392 | **Yes** |
| `core` | All 10 Core capabilities | 10 | 43,685 | ~47,185 | **Yes** |
| `all` (monolithic) | All 15 capabilities | 15 | 62,577 | ~66,077 | **NO — exceeds 60,000** |

**Design consequence of real measurement:** A single monolithic 15-capability playbook (~66 KB) would breach the 60,000-character budget. Therefore, `universal/` ships **per-pack playbooks** (`core`, `optional`, `customer`, `build`, `ai-feature`, `strategy`) — every single one well under 60,000 characters — and `--pack all` emits both `ai-pm-playbook-core.md` (~47k chars) and `ai-pm-playbook-optional.md` (~22k chars) rather than a single oversized file.

---

## 2. Bundle Types (Deterministic Output from `ai-pm export`)

All bundles are generated deterministically (sorted keys, LF line endings, fixed ZIP timestamps `1980-01-01 00:00:00`) so identical repo inputs produce byte-identical outputs.

### 2.1 `universal/` (Works in Any Chat App)
```text
dist/universal/
├── START-HERE.md                   # 3 paths + privacy notice + version/status table
├── bootstrap-prompt.txt            # <= 400 chars (paste when attaching a playbook)
├── stub-instructions.txt           # <= 1,500 chars (paste into Custom Instructions / Project / Agent)
├── ai-pm-playbook-core.md          # 10 Core (~47k chars)
├── ai-pm-playbook-optional.md      # 5 Optional (~22k chars)
├── ai-pm-playbook-customer.md      # 5 customer/exec/stakeholder (~24k chars)
├── ai-pm-playbook-build.md         # 5 arch/SRS/backlog/docs (~24k chars)
├── ai-pm-playbook-ai-feature.md    # 3 AI eval/review/spike (~17k chars)
├── ai-pm-playbook-strategy.md      # 5 roadmap/strategy/ideation (~23k chars)
└── single/                         # 15 single-capability pasteable .md files (3.6k–6.0k chars each)
    ├── customer-engagement.md
    └── ...
```

**Playbook internal structure (`ai-pm-playbook-<pack>.md`):**
- **Header & Versioning:** `super-ai-pm <version> (<git-sha>) | Pack: <pack> | Capabilities: <N> (<X> approved, <Y> candidate)`
- **Section A — Preamble (≤2,500 chars):** Role framing, how to read the router, and operating rules:
  1. Announce which single capability you are applying (or state plainly that none fits).
  2. Ask at most 3 clarifying questions when critical inputs are missing.
  3. Never invent facts, metrics, SLAs, or delivery dates; never turn internal targets into external commitments.
  4. State clearly what the human must verify, decide, or approve.
  5. Answer inline in chat; do not create or write files unless explicitly asked.
- **Section B — Router Table:** Generated directly from each included capability's YAML front matter and `## When to use / when not to use` section:
  `| Capability | Status | Use when | Not for |`
- **Section C — Full Capabilities:** Each capability delimited clearly (`<!-- BEGIN CAPABILITY: <name> (<status>) -->` ... `<!-- END CAPABILITY: <name> -->`).

### 2.2 `claude/` (Claude Web & Desktop — Native Skill ZIPs)
```text
dist/claude/
├── START-HERE.md                   # Upload steps (Customize > Skills + Code execution toggle) + privacy notice
├── customer-engagement.zip         # Contains customer-engagement/SKILL.md (+ LICENSE if present)
├── critical-review.zip
└── ... (one ZIP per included capability)
```
- **ZIP structure rule (from `docs/standalone-apps.md`):** Each ZIP wraps `<name>/SKILL.md` inside a top-level `<name>/` folder (matching `name:` in front matter) so `Customize > Skills > Upload a skill` accepts it cleanly.
- Includes explicit prerequisite note: **Settings > Capabilities > Code execution and file creation** must be enabled (controlled by org admins on Team/Enterprise).

### 2.3 `gemini/` (Google Gemini App — Manual Skill Form Files)
```text
dist/gemini/
├── START-HERE.md                   # Step-by-step paste guide + Workspace 2027 rollout caveat + privacy notice
└── <name>/
    ├── name.txt                    # lowercase-hyphen capability name
    ├── description.txt             # front-matter description verbatim
    └── instructions.md             # SKILL.md body (front matter stripped)
```
- Includes the verified timeline caveat from `docs/standalone-apps.md`: Gems → Skills rolled out to personal accounts from Nov 2026; Google Workspace / school accounts roll out into 2027 (use `universal/` Path 1 if Skills are not yet visible in your Workspace account).

### 2.4 Microsoft 365 Copilot Note (from `docs/standalone-apps.md`)
Because Microsoft Learn explicitly warns **against placing directive instructions inside Knowledge/SharePoint files** (XPIA prompt-injection classifiers may strip or block them) and caps Agent Builder instructions at **8,000 characters**:
- **Recommended path for M365 Copilot Agent Builder:** Use `universal/single/<capability>.md` (every capability is 3,571–5,968 chars — well under 8,000 chars!) to create one focused declarative agent per high-frequency capability, OR use `universal/` Path 1 in chat where file upload is permitted.

---

## 3. `START-HERE.md` — Three User Paths (Zero Terminal Needed)

1. **Path 1 — Attach & Prompt (works in every chat app with file upload):**
   Attach `ai-pm-playbook-<pack>.md` (e.g., `core` or `customer`), paste `bootstrap-prompt.txt` (≤400 chars), then paste your messy notes and request.
2. **Path 2 — Persistent Workspace (Claude Projects, ChatGPT Projects/Custom GPTs, Gemini Skills):**
   Paste `stub-instructions.txt` (≤1,500 chars — fits even ChatGPT Free tier's 1,500-char cap) into the app's instructions field and attach `ai-pm-playbook-<pack>.md` as persistent knowledge. *(For Claude native Skills, upload individual `.zip` files from `claude/` instead; for M365 Copilot Agent Builder, use Path 3 per agent.)*
3. **Path 3 — Paste-Only / Single-Capability (apps without uploads, or M365 Copilot Agent Builder):**
   Copy a single file from `universal/single/<capability>.md` (3.6k–6.0k chars) directly into the chat or agent instructions box.

---

## 4. Hard Size Budgets (Enforced in CI)

Derived directly from `docs/standalone-apps.md`:

| Artifact | Hard Budget | Rationale |
|---|---:|---|
| `bootstrap-prompt.txt` | ≤ 400 chars | One-paragraph copy-paste into any chat box |
| `stub-instructions.txt` | ≤ 1,500 chars | Fits ChatGPT Free tier's 1,500-char Custom Instructions ceiling |
| Playbook Preamble (Section A) | ≤ 2,500 chars | Keeps routing overhead minimal |
| Any single capability (`single/*.md`) | ≤ 8,000 chars | Fits Microsoft 365 Copilot Agent Builder's 8,000-char instruction ceiling |
| Any `ai-pm-playbook-<pack>.md` | ≤ 60,000 chars | Stays fast and reliable across chat app context windows & upload parsers |

CI (`bundles.yml`, Task `12.7`) will hard-fail any PR or release build that breaches any budget above.

---

## 5. Privacy Notice & Versioning

- **Privacy notice (embedded in every `START-HERE.md` and README block):**
  > *Your inputs and any attached `super-ai-pm` bundle are processed by your chosen chat app's provider under that account's terms. Use an organisation-approved account for work data; never paste customer or employer information into a personal account unless explicitly permitted.*
- **Versioning:** Every generated playbook, `START-HERE.md`, and ZIP manifest header stamps `super-ai-pm <version> (<short-commit>)` and lists each capability's current registry status (`approved` vs `candidate`, noting D11/alpha status where applicable).

---

## 6. Acceptance Criterion

A non-developer with **no terminal and no IDE** downloads the release ZIP from GitHub Releases, follows `START-HERE.md` in an app confirmed in Task `12.1`, and gets one `super-ai-pm` capability working on a fictional test prompt in **≤ 10 minutes** (verified in Task `12.10`).

---

## 7. Open Questions for Owner Approval (Task `12.4`)

1. **Pack list:** Approve the 6 packs (`core`, `optional`, `customer`, `build`, `ai-feature`, `strategy`) and splitting `--pack all` into `core` + `optional` to stay under the 60,000-char budget?
2. **App priority (from your Task `12.1` list):** Which 1–2 standalone apps should get dedicated 1-page guides (`docs/standalone/<app>.md`) and Task `12.8` evals first (e.g., Claude, Gemini, M365 Copilot, ChatGPT)?
