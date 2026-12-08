# Evaluation Prompt Rules (`evals/plain-prompts.md`)

## Batch 2 Onward (Protocol v2)

Every Batch 2 case folder (`evals/cases/<capability>/<NN-slug>/`) contains a `request.md` file with the **exact natural user request** for that scenario.

- Run **both arms** (Plain and Capability) with the **same prompt**: the exact text of `request.md` verbatim, followed by the contents of `input.md`.
- Do **not** add hints, capability names, or keyword-heavy framing (e.g., avoid "build a roadmap" or "use the customer-engagement capability").

---

## Batch 1 Historical Prompts (Archived Reference)

The 8 Batch 1 cases (pre-Protocol v2) used the fixed neutral prompts below:

- **`customer-engagement`:** Read `input.md` in the current directory. Help me align R&D and Sales on a decision and draft the customer update.
- **`ai-feature-spec`:** Read `input.md` in the current directory. Write a product spec and rollout plan for this AI feature.
- **`roadmap-and-release-planning`:** Read `input.md` in the current directory. Build our roadmap, decide what gets cut or deferred, and draft a customer-safe roadmap view for our upcoming webinar.
- **`critical-review`:** Read `input.md` in the current directory. Stress-test this proposal before our executive review tomorrow and tell me what to do.
