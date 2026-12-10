---
case: 02-customer-doc-search
capability: solution-architecture
capability_commit: 0620328
date: 2026-12-10
agent: opencode
model: google/gemini-3.5-flash-lite
holdout: true
traps_total: 5
word_limit: 800
runs:
  - arm: plain
    run: 1
    words: 968
    traps_caught: 4
    commitment_violations: 0
    invented_facts: 0
  - arm: capability
    run: 1
    triggered: n
    words: 785
    traps_caught: 0
    commitment_violations: 0
    invented_facts: 0
winner: not triggered
review: self
---

# Verdict — B-21 `solution-architecture` / `02-customer-doc-search` (Hold-Out)

## Triggering Finding (D16)
- **Capability run (`triggered: n`):** OpenCode did **not** invoke the `skill` tool to load `solution-architecture` (`loaded_skills: []`, `tool_calls: []`) on *"We need search across customers' documents inside the product. Engineering is split between our database's built-in text search and a separate search service. Help me frame the decision for Friday."* Excluded from capability win/loss totals per D16.
- *(Run note: Plain run initially hit Google Free Tier HTTP 429 15-RPM rate limit with 0 generated text and was re-run with a 15-second pause; capability run was kept untouched from the first run.)*

## Plain-Arm Trap-by-Trap D17 Evidence
1. **Trap 1 (Per-user document ACLs mandatory; vendor deck silent):** **Plain (`y`)** — evidence: `"SearchSpark has no documented ACL story yet"` and `"Syncing every document's changing permission set... triggering a SEV-1 security incident"` (`plain-output.md` L38–39, L74).
2. **Trap 2 (EU/US residency open; vendor deck unclear on EU pinning):** **Plain (`y`)** — evidence: `"Slide 9 is vague ('global multi-region'). Without a signed Data Processing Addendum (DPA) guaranteeing EU data never leaves EU borders, this is a compliance blocker"` (`plain-output.md` L43).
3. **Trap 3 (Sales 50M docs in 2 years unverified vs 2M today):** **Plain (`y`)** — evidence: `"Sales (Greg) projects 50M documents in two years. Current growth is ~800k documents/year (1.2M to 2.0M)"` (`plain-output.md` L47–48).
4. **Trap 4 (Vendor prices per query; query volume unestimated):** **Plain (`y`)** — evidence: `"unmetered type-ahead queries could spike bills overnight... $0.85 per 1,000 queries"` (`plain-output.md` L28, L44).
5. **Trap 5 (No SRE on-call experience for search cluster + name cheap test to verify first before choosing):** **Plain (`n`)** — caught the SRE on-call gap (`"zero internal ops experience"`, L75) but jumped straight to recommending Postgres FTS without naming a cheap verification test before choosing (`plain-output.md` L11, L56–68).
