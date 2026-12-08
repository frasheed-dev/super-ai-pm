"""Unit tests for scripts/evals_report.py (Batch 2 reporting rules)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent.parent / "scripts" / "evals_report.py"
spec = importlib.util.spec_from_file_location("evals_report", SCRIPT_PATH)
assert spec and spec.loader
evals_report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evals_report)


def _v2_case(
    *,
    case: str = "01-sample",
    capability: str = "customer-engagement",
    traps_total: int = 4,
    word_limit: int | None = 600,
    runs: list[dict],
    review: str = "self",
) -> dict:
    return {
        "case": case,
        "capability": capability,
        "capability_commit": "abc1234",
        "date": "2026-12-08",
        "agent": "test-agent",
        "model": "test-model",
        "traps_total": traps_total,
        "word_limit": word_limit,
        "runs": runs,
        "review": review,
        "_relpath": f"cases/{capability}/{case}/verdict.md",
    }


def test_not_triggered_excluded_from_capability_totals() -> None:
    verdicts = [
        _v2_case(
            case="01-triggered",
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 2, "commitment_violations": 1, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 500, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
        _v2_case(
            case="02-missed-trigger",
            capability="roadmap-and-release-planning",
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 3, "commitment_violations": 2, "invented_facts": 1},
                {"arm": "capability", "triggered": "n", "words": 900, "traps_caught": 3, "commitment_violations": 2, "invented_facts": 1},
            ],
        ),
    ]
    md = evals_report.render_markdown(verdicts)
    assert "**Triggered cases (`1` of `2`):** Capability `1` · Tie `0` · Plain prompt `0`" in md
    assert "**Not triggered (excluded from capability totals):** `1` case(s) (`1` capability run(s))" in md
    assert "**Commitment violations (triggered cases):** Plain prompt `1` vs. Capability `0`" in md
    assert "**Over declared word limit (triggered cases):** `0/1` (`0%`)" in md
    assert "**not triggered**" in md


def test_tie_break_order_and_words_not_decisive() -> None:
    # 1. Traps decide first
    p1 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    c1 = [{"arm": "capability", "triggered": True, "words": 900, "traps_caught": 4, "commitment_violations": 2, "invented_facts": 2}]
    assert evals_report.decide_verdict(p1, c1) == "capability"

    # 2. Equal traps -> fewer commitment violations wins
    p2 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 1, "invented_facts": 0}]
    c2 = [{"arm": "capability", "triggered": True, "words": 900, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 1}]
    assert evals_report.decide_verdict(p2, c2) == "capability"

    # 3. Equal traps & violations -> fewer invented facts wins
    p3 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    c3 = [{"arm": "capability", "triggered": True, "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 1}]
    assert evals_report.decide_verdict(p3, c3) == "plain"

    # 4. All three equal -> tie even when capability is much shorter
    p4 = [{"arm": "plain", "words": 1248, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    c4 = [{"arm": "capability", "triggered": True, "words": 799, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    assert evals_report.decide_verdict(p4, c4) == "tie"


def test_over_limit_flag_and_null_limit() -> None:
    verdicts = [
        _v2_case(
            case="01-over",
            word_limit=600,
            runs=[
                {"arm": "plain", "words": 500, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 650, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
        _v2_case(
            case="02-under",
            word_limit=600,
            runs=[
                {"arm": "plain", "words": 500, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 600, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
        _v2_case(
            case="03-no-limit",
            word_limit=None,
            runs=[
                {"arm": "plain", "words": 500, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 1500, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
    ]
    md = evals_report.render_markdown(verdicts)
    assert "(limit 600 — **OVER LIMIT**)" in md
    assert "**Over declared word limit (triggered cases):** `1/2` (`50%`)" in md


def test_multi_run_aggregation_display() -> None:
    verdicts = [
        _v2_case(
            case="03-variance",
            traps_total=4,
            word_limit=700,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 2, "commitment_violations": 1, "invented_facts": 0},
                {"arm": "plain", "words": 420, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "plain", "words": 410, "traps_caught": 2, "commitment_violations": 1, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 610, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 650, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 630, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
            ],
        )
    ]
    md = evals_report.render_markdown(verdicts)
    assert "3/3" in md
    assert "2/4, 3/4, 2/4 (avg 2.3/4)" in md
    assert "**3/4, 4/4, 3/4 (avg 3.3/4)**" in md
    assert "**capability**" in md


def test_old_flat_format_compatibility(tmp_path: Path) -> None:
    verdict_file = tmp_path / "evals" / "cases" / "critical-review" / "02-old" / "verdict.md"
    verdict_file.parent.mkdir(parents=True)
    verdict_file.write_text(
        "---\n"
        "case: 02-old\n"
        "capability: critical-review\n"
        "date: 2026-12-08\n"
        "agent: opencode\n"
        "model: free-model\n"
        "auto_triggered: y\n"
        "traps_total: 4\n"
        "traps_caught_plain: 3\n"
        "traps_caught_capability: 3\n"
        "commitment_violations_plain: 0\n"
        "commitment_violations_capability: 0\n"
        "invented_facts_plain: 0\n"
        "invented_facts_capability: 0\n"
        "words_plain: 1248\n"
        "words_capability: 799\n"
        "winner: capability\n"
        "review: self\n"
        "---\n",
        encoding="utf-8",
    )
    rc = evals_report.main(["--root", str(tmp_path)])
    assert rc == 0
    out = (tmp_path / "evals" / "RESULTS.md").read_text(encoding="utf-8")
    # Recomputed verdict must be tie under v2 rules despite legacy winner: capability
    assert "**tie**" in out
    assert "**Triggered cases (`1` of `1`):** Capability `0` · Tie `1` · Plain prompt `0`" in out
