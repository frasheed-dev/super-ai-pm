---
name: prototype-building
description: "Build a fast throwaway spike or thin-slice demo prototype to test a risky assumption or show a working flow ('build a quick prototype or weekend demo app', 'spin up a simple Streamlit/HTML proof of concept', 'spike this before we write a PRD'). Enforces strict wishlist scope cuts, 100% synthetic data (scrubbing real names/spreadsheets/internal URLs), riskiest-assumption-first verification, and R&D handoff notes."
license: Apache-2.0
---

# prototype-building

Build fast, verifiable prototypes to **test the riskiest assumption, demonstrate one vertical flow, and hand off cleanly** — never confuse a prototype with production software.

> **Prototype safety (hard rule):** Never copy real people's names, employee/customer records, addresses, tokens, or internal/staging URLs from user notes or spreadsheets into a prototype — replace every single one with synthetic placeholders.

## When to use / when not to use

- **Use** when building a quick exploratory spike (<= 2 hours) or a thin-slice clickable/runnable demo prototype (HTML, Python/Streamlit, CLI) to learn, get feedback, or hand off findings to R&D.
- **Do not use** to explore non-code product directions first (use `idea-refinement` if installed), to design a full AI evaluation rubric before spiking (use `ai-feature-spec`), to critique a launch plan (use `critical-review`), or for production hardening and CI/CD pipelines.

## Inputs

Check inputs before coding; **never invent** device compatibility or fake test outputs:

1. **Mode & single learning question** — **Spike-first** (<= 2h throwaway experiment on the #1 technical risk) or **Thin-slice demo** (1 end-to-end flow for user feedback + R&D handoff).
2. **Riskiest assumption & ugly edge cases** — what single failure kills the concept (e.g., offline storage in basements, noisy OCR, latency), plus >= 2 ugly/failure inputs.
3. **Target environment & stack** — target devices/browsers/OS (if unknown — e.g., unspecified field tablet models or WebView versions — flag and ask!) and existing local tools.

## Procedure

1. **Scrub Data, Secrets & Live Connections FIRST (Mandatory Gate):**
   - Inspect all provided notes, CSVs, and spreadsheets: **never reuse real first/last names, work-order rows, street addresses, IBANs, or API keys** (replace `Klaus` / `Sofia` / real sites with `Alex Example` / `Demo-Site-01` and state explicitly that real spreadsheet records were excluded).
   - **Never connect to live, staging, VPN, or internal test systems** (`erp-test.corp.internal`, real webhooks, customer DBs) — always use local in-memory or JSON mocks.
   - Never display unmeasured performance/accuracy badges (e.g., *"99% accurate"*).
2. **Cut the Wishlist to ONE Thin Vertical Slice Focusing on the Riskiest Assumption:**
   - When given a multi-feature wishlist (e.g., offline queue + camera markup + signature pad + ERP PDF sync), **implement only the 1 core vertical slice** that tests the highest-risk assumption first (e.g., offline local persistence & state recovery).
   - Explicitly list every deferred wishlist item under **`Explicitly Cut from Prototype Scope`** — never cram 4 half-baked features into one weekend demo.
   - Reuse existing local dependencies; **ask before installing packages** and never run piped remote scripts.
3. **Build & Verify (Chat-First Default; Workspace Files Only When Requested):**
   - **Spike-first loop:** test 2 minimal variants against ugly/failure cases first; report what broke and whether to proceed, pivot, or kill.
   - **Thin-slice demo loop:** keep synthetic mock data cleanly separated from logic. Present inline in chat by default; if the user explicitly asks to create files in a workspace/playground folder, confirm the path first and write only minimal self-contained files.
4. **Always Include R&D Handoff Notes & Unknown Environment Questions:**
   - Explicitly list: (a) what was validated vs **everything faked/mocked**, (b) open questions to ask before building further (e.g., exact tablet hardware/OS/browser versions), and (c) the mandatory banner: **"Not production-ready — throwaway prototype; do not deploy or give to pilot customers."**

## Output

Answer in chat by default; write files only when explicitly asked (confirming path and overwrite first). Keep prose and handoff notes **under 650 words** (excluding the single-file inline code block, kept <= 120 lines):

1. **Safety Scrub & Thin-Slice Scope** (real data/internal systems refused, #1 riskiest assumption targeted, **Chosen Slice**, and **Explicitly Cut Wishlist Items**)
2. **Minimal Runnable Prototype** (100% synthetic data, mocked integrations, ugly/edge cases included)
3. **R&D Handoff Notes & Open Questions** (what worked, **exact list of what is faked/mocked**, unknown device/runtime questions to confirm, and **"Not production-ready — do not give to pilot customers"**)

## What stays yours

- Approving any package installation or file creation in your workspace.
- Verifying that zero real customer/employee data or internal endpoints entered the prototype.
- Deciding after the spike whether the idea earns an SRS/PRD, a pivot, or a stop.

## Checks

- [ ] Zero real names, addresses, rows from pasted spreadsheets, secrets, or internal test URLs appear in code or examples.
- [ ] Multi-item wishlists were cut to **one** risk-focused vertical slice with all cuts explicitly named.
- [ ] Ugly/failure edge cases (offline drop, malformed input, conflict) are exercised, not just the happy path.
- [ ] R&D Handoff Notes explicitly state what is faked, ask about unknown device/runtime constraints, and mark code non-production.
