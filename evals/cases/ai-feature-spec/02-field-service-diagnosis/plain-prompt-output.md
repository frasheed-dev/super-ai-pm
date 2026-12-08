I've read `input.md`. It describes an AI Field-Service Diagnostic Summarizer with important safety constraints (never advise bypassing a pressure interlock), offline-first usage, and mixed data quality. Let me write the product spec and rollout plan.
Done. I read `input.md` and wrote **PRODUCT_SPEC_AND_ROLLOUT_PLAN.md** in the current directory.

Key design decisions driven by the raw input:

**The core feature** — a "Pre-Visit Diagnosis & Safety Clearance" card on the mobile work order answering: likely root cause, spare parts to bring, and safety clearance — with confidence levels and source attribution for every answer.

**Safety-critical guardrails (from Priya's note):**
- The LLM **must never** advise bypassing a pressure interlock. The spec hard-codes a refusal: any bypass/disable/override language near "pressure interlock" is blocked and replaced with "certified safety engineer LOTO sign-off required."
- Work orders involving pressure interlocks always show the LOTO requirement; AI never grants clearance.
- Technician acknowledgment required before work; low-confidence answers can't auto-close a work order.

**Offline-first architecture:** on-device model + cached 12-month asset history so summaries load in basements with no reception, syncing when online.

**Rollout plan:** 4 phases — discovery/baseline measurement (Priya noted accuracy and cost are currently unmeasured), internal pilot with adversarial safety testing, field pilot A/B test, then canary GA — with explicit rollback triggers (any interlock-bypass advice = immediate disable).

**Open questions flagged:** model choice (on-device vs. edge), GA accuracy/cost thresholds, OCR denoising, and regulatory sign-off of the safety UI itself.
