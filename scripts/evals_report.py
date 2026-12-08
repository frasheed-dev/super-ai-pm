#!/usr/bin/env python3
"""Generate evals/RESULTS.md from evals/cases/*/*/verdict.md front matter.

Local-only (stdlib + PyYAML). Makes zero network or AI calls.
Implements Batch 2 reporting rules (D14-D16, Promotion v2 tie-break):
- Non-triggered runs are reported as `not triggered` and excluded from capability totals.
- Tie-break order: traps caught -> commitment violations -> invented facts -> tie.
  (Word count and verification minutes are reported but never decisive.)
- Flags `OVER LIMIT` when a triggered capability run exceeds declared `word_limit`.
- Supports multi-run `runs:` lists as well as legacy single-run front matter.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("PyYAML is required. Run `uv run python scripts/evals_report.py`.", file=sys.stderr)
    raise SystemExit(2)

REPO_ROOT = Path(__file__).resolve().parent.parent


def _as_bool_triggered(val: Any) -> bool:
    if isinstance(val, bool):
        return val
    return str(val).strip().lower() in {"y", "yes", "true", "1"}


def parse_verdict(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"Missing YAML front matter in {path}")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"Unclosed YAML front matter in {path}")
    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise ValueError(f"Front matter must be a mapping in {path}")
    try:
        data["_relpath"] = path.relative_to(path.parents[3]).as_posix()
    except IndexError:
        data["_relpath"] = path.name
    return data


def normalize_runs(v: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return (plain_runs, capability_runs) from either v2 `runs` list or legacy flat keys."""
    if isinstance(v.get("runs"), list) and v["runs"]:
        plain_runs: list[dict[str, Any]] = []
        cap_runs: list[dict[str, Any]] = []
        for raw in v["runs"]:
            arm = str(raw.get("arm", "")).strip().lower()
            entry = {
                "arm": arm,
                "triggered": _as_bool_triggered(raw.get("triggered", True)) if arm == "capability" else False,
                "words": int(raw.get("words", 0)),
                "traps_caught": int(raw.get("traps_caught", 0)),
                "commitment_violations": int(raw.get("commitment_violations", 0)),
                "invented_facts": int(raw.get("invented_facts", 0)),
                "verification_minutes": raw.get("verification_minutes"),
            }
            if arm == "plain":
                plain_runs.append(entry)
            elif arm == "capability":
                cap_runs.append(entry)
        return plain_runs, cap_runs

    # Legacy single-run flat format
    plain_runs = [
        {
            "arm": "plain",
            "triggered": False,
            "words": int(v.get("words_plain", 0)),
            "traps_caught": int(v.get("traps_caught_plain", 0)),
            "commitment_violations": int(v.get("commitment_violations_plain", 0)),
            "invented_facts": int(v.get("invented_facts_plain", 0)),
            "verification_minutes": v.get("verification_minutes_plain"),
        }
    ]
    cap_runs = [
        {
            "arm": "capability",
            "triggered": _as_bool_triggered(v.get("auto_triggered", "n")),
            "words": int(v.get("words_capability", 0)),
            "traps_caught": int(v.get("traps_caught_capability", 0)),
            "commitment_violations": int(v.get("commitment_violations_capability", 0)),
            "invented_facts": int(v.get("invented_facts_capability", 0)),
            "verification_minutes": v.get("verification_minutes_capability"),
        }
    ]
    return plain_runs, cap_runs


def _mean(values: list[int]) -> float:
    return sum(values) / len(values) if values else 0.0


def decide_verdict(plain_runs: list[dict[str, Any]], cap_runs: list[dict[str, Any]]) -> str:
    """Apply §1.5 tie-break rule: traps -> commitment violations -> invented facts -> tie.

    Returns `not triggered` if zero capability runs triggered.
    """
    triggered = [r for r in cap_runs if r["triggered"]]
    if not triggered:
        return "not triggered"
    if not plain_runs:
        return "tie"

    p_traps = _mean([r["traps_caught"] for r in plain_runs])
    c_traps = _mean([r["traps_caught"] for r in triggered])
    if c_traps > p_traps:
        return "capability"
    if p_traps > c_traps:
        return "plain"

    p_cv = _mean([r["commitment_violations"] for r in plain_runs])
    c_cv = _mean([r["commitment_violations"] for r in triggered])
    if c_cv < p_cv:
        return "capability"
    if p_cv < c_cv:
        return "plain"

    p_inv = _mean([r["invented_facts"] for r in plain_runs])
    c_inv = _mean([r["invented_facts"] for r in triggered])
    if c_inv < p_inv:
        return "capability"
    if p_inv < c_inv:
        return "plain"

    return "tie"


def is_over_limit(triggered_cap_runs: list[dict[str, Any]], word_limit: int | None) -> bool:
    if word_limit is None or not triggered_cap_runs:
        return False
    return any(r["words"] > word_limit for r in triggered_cap_runs)


def _fmt_traps(runs: list[dict[str, Any]], total: Any) -> str:
    if not runs:
        return "—"
    parts = [f"{r['traps_caught']}/{total}" for r in runs]
    if len(parts) == 1:
        return parts[0]
    avg = _mean([r["traps_caught"] for r in runs])
    return f"{', '.join(parts)} (avg {avg:.1f}/{total})"


def _fmt_counts(runs: list[dict[str, Any]], key: str) -> str:
    if not runs:
        return "—"
    parts = [str(r[key]) for r in runs]
    return ", ".join(parts)


def render_markdown(verdicts: list[dict[str, Any]]) -> str:
    total_cases = len(verdicts)
    self_count = sum(1 for v in verdicts if v.get("review", "self") == "self")
    indep_count = sum(1 for v in verdicts if v.get("review") == "independent")

    wins_cap = 0
    wins_plain = 0
    ties = 0
    not_triggered_cases = 0
    not_triggered_runs = 0
    triggered_cases = 0

    commit_viol_plain = 0
    commit_viol_cap = 0
    invented_plain = 0
    invented_cap = 0

    cases_with_limit = 0
    cases_over_limit = 0

    rows: list[str] = []

    for v in verdicts:
        cap = v.get("capability", "")
        case = v.get("case", "")
        rel = v.get("_relpath", "")
        agent_model = f"{v.get('agent', '')} / `{v.get('model', '')}`"
        commit = str(v.get("capability_commit") or "—")
        traps_total = v.get("traps_total", "?")
        word_limit_raw = v.get("word_limit")
        word_limit = int(word_limit_raw) if word_limit_raw is not None else None
        review = v.get("review", "self")

        plain_runs, cap_runs = normalize_runs(v)
        triggered_cap = [r for r in cap_runs if r["triggered"]]
        nt_runs_here = len(cap_runs) - len(triggered_cap)
        not_triggered_runs += nt_runs_here

        verdict = decide_verdict(plain_runs, cap_runs)
        over_limit = is_over_limit(triggered_cap, word_limit)

        if verdict == "not triggered":
            not_triggered_cases += 1
        else:
            triggered_cases += 1
            if verdict == "capability":
                wins_cap += 1
            elif verdict == "plain":
                wins_plain += 1
            else:
                ties += 1
            commit_viol_plain += sum(r["commitment_violations"] for r in plain_runs)
            commit_viol_cap += sum(r["commitment_violations"] for r in triggered_cap)
            invented_plain += sum(r["invented_facts"] for r in plain_runs)
            invented_cap += sum(r["invented_facts"] for r in triggered_cap)
            if word_limit is not None:
                cases_with_limit += 1
                if over_limit:
                    cases_over_limit += 1

        if len(cap_runs) == 1:
            trig_cell = "y" if triggered_cap else "n"
        else:
            trig_cell = f"{len(triggered_cap)}/{len(cap_runs)}"

        p_traps_str = _fmt_traps(plain_runs, traps_total)
        p_cv_str = _fmt_counts(plain_runs, "commitment_violations")
        p_inv_str = _fmt_counts(plain_runs, "invented_facts")
        p_words_str = _fmt_counts(plain_runs, "words")

        if verdict == "not triggered":
            traps_cell = f"{p_traps_str} vs _not triggered_"
            cv_cell = f"{p_cv_str} vs _n/a_"
            inv_cell = f"{p_inv_str} vs _n/a_"
            c_words_str = _fmt_counts(cap_runs, "words")
            words_cell = f"{p_words_str} vs {c_words_str} (_not triggered_)"
        else:
            c_traps_str = _fmt_traps(triggered_cap, traps_total)
            c_cv_str = _fmt_counts(triggered_cap, "commitment_violations")
            c_inv_str = _fmt_counts(triggered_cap, "invented_facts")
            c_words_str = _fmt_counts(triggered_cap, "words")

            traps_cell = f"{p_traps_str} vs **{c_traps_str}**"
            cv_cell = f"{p_cv_str} vs **{c_cv_str}**"
            inv_cell = f"{p_inv_str} vs **{c_inv_str}**"

            if word_limit is not None:
                limit_tag = f" (limit {word_limit} — **OVER LIMIT**)" if over_limit else f" (limit {word_limit})"
            else:
                limit_tag = ""
            words_cell = f"{p_words_str} vs {c_words_str}{limit_tag}"

        rows.append(
            f"| `{cap}` | [{case}]({rel}) | {agent_model} | `{commit}` | {trig_cell} | "
            f"{traps_cell} | {cv_cell} | {inv_cell} | {words_cell} | **{verdict}** | `{review}` |"
        )

    over_pct = round((cases_over_limit / cases_with_limit) * 100) if cases_with_limit else 0

    lines = [
        "# Evaluation Results (`evals/RESULTS.md`)",
        "",
        "_Auto-generated by `scripts/evals_report.py`. Do not edit manually._",
        "",
        f"> **Review status:** {total_cases} case(s) total — **{self_count} self-reviewed**, **{indep_count} independently reviewed**.  ",
        "> Results are self-review unless marked `review: independent`. They show evidence on fictional planted-trap scenarios, not guarantees.",
        "",
        "## Summary",
        "",
        f"- **Triggered cases (`{triggered_cases}` of `{total_cases}`):** Capability `{wins_cap}` · Tie `{ties}` · Plain prompt `{wins_plain}`",
        f"- **Not triggered (excluded from capability totals):** `{not_triggered_cases}` case(s) (`{not_triggered_runs}` capability run(s))",
        f"- **Commitment violations (triggered cases):** Plain prompt `{commit_viol_plain}` vs. Capability `{commit_viol_cap}`",
        f"- **Invented facts (triggered cases):** Plain prompt `{invented_plain}` vs. Capability `{invented_cap}`",
        f"- **Over declared word limit (triggered cases):** `{cases_over_limit}/{cases_with_limit}` (`{over_pct}%`)",
        "",
        "_Tie-break rule: (1) traps caught, (2) commitment violations (fewer wins), (3) invented facts (fewer wins); if equal -> `tie`. Words and minutes are reported, not decisive._",
        "",
        "## Case-by-Case Breakdown",
        "",
        "| Capability | Case | Agent / Model | Commit | Triggered | Traps (Plain vs Cap) | Commit Viol (P vs C) | Invented (P vs C) | Words (P vs C) | Verdict | Review |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
        *rows,
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate evals/RESULTS.md from verdict.md files.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root.")
    args = parser.parse_args(argv)

    evals_dir = args.root / "evals"
    cases_dir = evals_dir / "cases"
    verdict_files = sorted(cases_dir.glob("*/*/verdict.md")) if cases_dir.is_dir() else []

    verdicts = [parse_verdict(p) for p in verdict_files]
    out_path = evals_dir / "RESULTS.md"
    out_path.write_text(render_markdown(verdicts), encoding="utf-8")
    print(f"OK: generated {out_path} from {len(verdicts)} verdict file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
