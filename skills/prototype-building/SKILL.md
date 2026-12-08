---
name: prototype-building
description: "Guide a PM who builds through two coding-agent loops: a 2-hour throwaway spike-first loop (2-3 variants, ugly/edge cases, learn before writing a PRD) and a thin-slice build loop (run, verify, demo, and R&D handoff notes). Use when building an exploratory or demo prototype with a coding agent."
license: Apache-2.0
---

# prototype-building

Build fast, verifiable prototypes to **learn, demonstrate, and hand off** — never confuse a prototype with production software.

> **Prototype safety:** Never put real customer data, credentials, or confidential files into a prototype. Use fictional or synthetic data only.

## When to use / when not to use

- **Use** when running a throwaway spike to test a risky assumption or AI eval set, or when building a thin-slice demo prototype for customer feedback or R&D handoff.
- **Do not use** to decide *what* problem to solve (use `idea-refinement` if installed), to define an AI feature's eval set first (use `ai-feature-spec`), or for production hardening, CI/CD, or deployment pipelines.

## Inputs

Ask for what is missing; **never invent** requirements or fake verification results:

1. **Mode** — **Spike-first** (throwaway, 2-hour time-box to test an assumption) or **Build-for-demo** (thin vertical slice + handoff notes).
2. **Learning goal or demo question** — the single question this prototype must answer.
3. **Edge cases / eval inputs** — at least 2 ugly, ambiguous, or failure cases to test (not just the happy path).
4. **Existing stack (if any)** — reuse what the project or user already uses.

## Procedure

1. **Apply Tool-Choice Rules before installing anything:**
   - Reuse what the project or user already has installed.
   - Prefer minimal, local, permissively licensed, version-pinned dependencies.
   - **Ask the user before installing new packages.** Never run piped remote install scripts from unknown sources.
2. **Choose the right loop:**
   - **Loop A — Spike-first (Innovation loop, <= 2 hours):**
     1. Time-box strictly; declare it **throwaway code** up front.
     2. Build **2–3 minimal variants** (e.g., deterministic rule vs LLM prompt, or two UX layouts) against the same synthetic inputs.
     3. Run the **ugly and edge cases first** (missing data, ambiguous inputs, refusal cases).
     4. Record what broke, what surprised you, and whether the idea deserves a PRD or should be killed.
   - **Loop B — Thin-slice Build loop (Demo & Handoff):**
     1. Cut scope to **one end-to-end vertical slice** that proves the user flow.
     2. Implement in small verifiable steps; **run and verify** each step before moving on (never claim it works without running it).
     3. Keep mock/synthetic data clearly separated from logic.
     4. Write short **R&D Handoff Notes** (what was validated, shortcuts/mocks taken, open architectural questions, and explicit "not production-ready" caveats).
3. **Verify before showing or claiming done:**
   - Run the prototype on both happy-path and ugly/edge cases; report exact observed behaviour and any remaining failures plainly.

## Output

Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

1. **Working prototype** (running locally with synthetic/fictional data only)
2. **Verification Log** (commands run, happy-path + edge-case results)
3. **Learning Summary** (Spike-first) **or R&D Handoff Notes** (Build loop) — under **400 words**

## What stays yours

- Approving any new dependency installation before it runs.
- Ensuring zero real customer or confidential data enters the prototype.
- Deciding after the spike whether to proceed to a PRD, pivot, or stop.

## Checks

- [ ] Prototype uses only synthetic/fictional data — zero real customer data or secrets.
- [ ] Ugly/edge cases were tested, not only the happy path.
- [ ] Verification was actually run and observed before claiming done.
- [ ] Handoff notes explicitly list shortcuts and mark the code as non-production.
