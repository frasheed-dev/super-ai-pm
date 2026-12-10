"""Unit tests for scripts/evals_report.py (Batch 2 v3 reporting rules, D14-D19)."""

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
    model: str = "test-model-a",
    traps_total: int = 4,
    word_limit: int | None = 600,
    runs: list[dict],
    review: str = "self",
    artifact_status: str | None = None,
    holdout: bool = False,
) -> dict:
    d = {
        "case": case,
        "capability": capability,
        "capability_commit": "abc1234",
        "date": "2026-12-09",
        "agent": "test-agent",
        "model": model,
        "traps_total": traps_total,
        "word_limit": word_limit,
        "runs": runs,
        "review": review,
        "_relpath": f"cases/{capability}/{case}/verdict.md",
    }
    if artifact_status:
        d["artifact_status"] = artifact_status
    if holdout:
        d["holdout"] = True
    return d


def test_not_triggered_and_incomplete_excluded_from_capability_totals() -> None:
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
        _v2_case(
            case="03-incomplete-file",
            capability="user-documentation",
            artifact_status="incomplete_plain_file",
            runs=[
                {"arm": "plain", "words": 69, "traps_caught": 2, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 534, "traps_caught": 3, "commitment_violations": 1, "invented_facts": 0},
            ],
        ),
    ]
    md = evals_report.render_markdown(verdicts)
    assert "**Triggered & scored (`1` of `3`):** Capability `1` (wins by >=2 traps: `1`; wins by <=1 trap: `0`) · Tie `0` · Plain prompt `0`" in md
    assert "**Excluded from capability totals:** `1` not triggered (`1` capability run(s)); `1` incomplete artifact(s)" in md
    assert "**Commitment violations (triggered & scored):** Plain prompt `1` vs. Capability `0`" in md
    assert "**not triggered**" in md
    assert "**incomplete**" in md


def test_per_model_grouping_and_margin_counts() -> None:
    verdicts = [
        _v2_case(
            case="01-win-by-2",
            model="model-alpha",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 2, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 500, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
        _v2_case(
            case="02-win-by-1",
            model="model-alpha",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 500, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
        _v2_case(
            case="03-other-model",
            model="model-beta",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 500, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
            ],
        ),
    ]
    md = evals_report.render_markdown(verdicts)
    assert "## Model: test-agent / `model-alpha`" in md
    assert "## Model: test-agent / `model-beta`" in md
    assert "Capability `2` (wins by >=2 traps: `1`; wins by <=1 trap: `1`) · Tie `0` · Plain prompt `0`" in md
    assert "Capability `0` (wins by >=2 traps: `0`; wins by <=1 trap: `0`) · Tie `1` · Plain prompt `0`" in md
    assert "| +2 |" in md
    assert "| +1 |" in md
    assert "| 0 |" in md
    assert "same-arm run-to-run spread can reach 2 traps" in md


def test_tie_break_order_and_words_not_decisive() -> None:
    p1 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    c1 = [{"arm": "capability", "triggered": True, "words": 900, "traps_caught": 4, "commitment_violations": 2, "invented_facts": 2}]
    assert evals_report.decide_verdict(p1, c1) == "capability"

    p2 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 1, "invented_facts": 0}]
    c2 = [{"arm": "capability", "triggered": True, "words": 900, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 1}]
    assert evals_report.decide_verdict(p2, c2) == "capability"

    p3 = [{"arm": "plain", "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 0}]
    c3 = [{"arm": "capability", "triggered": True, "words": 200, "traps_caught": 3, "commitment_violations": 0, "invented_facts": 1}]
    assert evals_report.decide_verdict(p3, c3) == "plain"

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
    assert "**Over declared word limit (triggered & scored):** `1/2` (`50%`)" in md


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
    assert "| +1 |" in md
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
    assert "**tie**" in out
    assert "**Triggered & scored (`1` of `1`):** Capability `0` (wins by >=2 traps: `0`; wins by <=1 trap: `0`) · Tie `1` · Plain prompt `0`" in out


def test_holdout_and_tuned_reported_separately_per_model() -> None:
    verdicts = [
        _v2_case(
            case="01-tuned",
            model="model-x",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 3, "commitment_violations": 1, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 500, "traps_caught": 5, "commitment_violations": 0, "invented_facts": 0},
            ],
            holdout=False,
        ),
        _v2_case(
            case="02-holdout-win",
            model="model-x",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 4, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 550, "traps_caught": 5, "commitment_violations": 0, "invented_facts": 0},
            ],
            holdout=True,
        ),
        _v2_case(
            case="03-holdout-tie",
            model="model-x",
            traps_total=5,
            runs=[
                {"arm": "plain", "words": 400, "traps_caught": 5, "commitment_violations": 0, "invented_facts": 0},
                {"arm": "capability", "triggered": "y", "words": 520, "traps_caught": 5, "commitment_violations": 0, "invented_facts": 0},
            ],
            holdout=True,
        ),
    ]
    md = evals_report.render_markdown(verdicts)
    assert "## Model: test-agent / `model-x`" in md
    assert "### Hold-out cases (unseen during tuning, D22)" in md
    assert "### Development / tuned cases" in md
    holdout_section = md.split("### Hold-out cases (unseen during tuning, D22)", 1)[1].split(
        "### Development / tuned cases", 1
    )[0]
    tuned_section = md.split("### Development / tuned cases", 1)[1]
    assert "**Triggered & scored (`2` of `2`):** Capability `1` (wins by >=2 traps: `0`; wins by <=1 trap: `1`) · Tie `1` · Plain prompt `0`" in holdout_section
    assert "02-holdout-win" in holdout_section
    assert "01-tuned" not in holdout_section
    assert "**Triggered & scored (`1` of `1`):** Capability `1` (wins by >=2 traps: `1`; wins by <=1 trap: `0`) · Tie `0` · Plain prompt `0`" in tuned_section
    assert "01-tuned" in tuned_section
    assert "02-holdout-win" not in tuned_section

