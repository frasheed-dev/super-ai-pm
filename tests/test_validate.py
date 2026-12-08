"""Comprehensive validator tests (negative and positive cases)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from ai_pm.validate import validate_repo

VALID_BODY = """
# sample-cap

## When to use / when not to use
Use for sample tasks.

## Inputs
Ask for missing facts.

## Procedure
1. Do the step.

## Output
Answer in chat by default; save a file only when asked, after confirming the path and whether to overwrite.

## What stays yours
Final approval.

## Checks
- [ ] Verified.
"""


def make_skill_md(
    name: str = "sample-cap",
    description: str = "Sample capability for testing.",
    license_id: str | None = "Apache-2.0",
    body: str = VALID_BODY,
) -> str:
    lines = ["---", f"name: {name}", f'description: "{description}"']
    if license_id is not None:
        lines.append(f"license: {license_id}")
    lines.append("---")
    return "\n".join(lines) + "\n" + body


def make_minimal_repo(tmp_path: Path, skills_meta: dict | None = None, sources: dict | None = None) -> Path:
    (tmp_path / "skills" / "sample-cap").mkdir(parents=True)
    (tmp_path / "registry").mkdir(parents=True)
    (tmp_path / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(), encoding="utf-8")
    (tmp_path / "THIRD_PARTY_NOTICES.md").write_text("# Third-Party Notices\n", encoding="utf-8")

    reg = {
        "sources": sources if sources is not None else {},
        "skills": skills_meta
        if skills_meta is not None
        else {
            "sample-cap": {
                "tier": "core",
                "status": "candidate",
                "license": "Apache-2.0",
                "sources": [],
                "modifications": "Original",
                "lastReviewed": "2026-12-08",
            }
        },
    }
    (tmp_path / "registry" / "registry.json").write_text(json.dumps(reg, indent=2), encoding="utf-8")
    return tmp_path


def test_valid_minimal_tree_passes(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    res = validate_repo(repo)
    assert res["ok"], res["errors"]


def test_missing_front_matter_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text("# No front matter\n" + VALID_BODY, encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("front matter" in e.lower() for e in res["errors"])


def test_name_mismatch_directory_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(name="other-name"), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("must match directory name" in e for e in res["errors"])


@pytest.mark.parametrize("desc", ["", "x" * 1025])
def test_invalid_description_length_fails(tmp_path: Path, desc: str) -> None:
    repo = make_minimal_repo(tmp_path)
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(description=desc), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("description" in e for e in res["errors"])


def test_missing_license_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(license_id=None), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("license" in e for e in res["errors"])


@pytest.mark.parametrize(
    "heading",
    [
        "## When to use / when not to use",
        "## Inputs",
        "## Procedure",
        "## Output",
        "## What stays yours",
        "## Checks",
    ],
)
def test_missing_required_section_fails(tmp_path: Path, heading: str) -> None:
    repo = make_minimal_repo(tmp_path)
    body = VALID_BODY.replace(heading, "## Replaced Heading")
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(body=body), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("Missing required section" in e for e in res["errors"])


def test_skill_over_500_lines_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    long_body = VALID_BODY + "\n".join(f"line {i}" for i in range(510))
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(make_skill_md(body=long_body), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("max 500" in e for e in res["errors"])


def test_unregistered_skill_dir_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    (repo / "skills" / "unregistered").mkdir()
    (repo / "skills" / "unregistered" / "SKILL.md").write_text(make_skill_md(name="unregistered"), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("not registered" in e for e in res["errors"])


def test_registered_skill_missing_dir_fails(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    reg = json.loads((repo / "registry" / "registry.json").read_text(encoding="utf-8"))
    reg["skills"]["ghost-cap"] = {"tier": "core", "status": "candidate", "license": "Apache-2.0", "sources": []}
    (repo / "registry" / "registry.json").write_text(json.dumps(reg), encoding="utf-8")
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("no directory" in e for e in res["errors"])


def test_unknown_source_and_invalid_relation_fail(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    reg = json.loads((repo / "registry" / "registry.json").read_text(encoding="utf-8"))
    reg["skills"]["sample-cap"]["sources"] = [{"id": "missing-src", "relation": "inspired"}]
    (repo / "registry" / "registry.json").write_text(json.dumps(reg), encoding="utf-8")
    assert any("Unknown source id" in e for e in validate_repo(repo)["errors"])

    reg["sources"]["good-src"] = {"type": "repository", "url": "https://example.com/r", "license": "MIT", "trackedRef": "abcdef1"}
    reg["skills"]["sample-cap"]["sources"] = [{"id": "good-src", "relation": "copied"}]
    (repo / "registry" / "registry.json").write_text(json.dumps(reg), encoding="utf-8")
    assert any("Invalid relation" in e for e in validate_repo(repo)["errors"])


def test_article_adapted_fails(tmp_path: Path) -> None:
    sources = {"art-1": {"type": "article", "url": "https://example.com/a", "accessed": "2026-12-08", "license": "all-rights-reserved"}}
    skills = {"sample-cap": {"tier": "core", "status": "candidate", "license": "Apache-2.0", "sources": [{"id": "art-1", "relation": "adapted"}]}}
    repo = make_minimal_repo(tmp_path, skills_meta=skills, sources=sources)
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("Article source" in e for e in res["errors"])


def test_non_accepted_license_adapted_fails(tmp_path: Path) -> None:
    sources = {"nc-repo": {"type": "repository", "url": "https://example.com/nc", "license": "CC-BY-NC-SA-4.0", "trackedRef": "abcdef1"}}
    skills = {"sample-cap": {"tier": "core", "status": "candidate", "license": "Apache-2.0", "sources": [{"id": "nc-repo", "relation": "adapted"}]}}
    repo = make_minimal_repo(tmp_path, skills_meta=skills, sources=sources)
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("non-accepted license" in e for e in res["errors"])


def test_adapted_missing_license_and_notice_fails(tmp_path: Path) -> None:
    sources = {"mit-repo": {"type": "repository", "url": "https://example.com/mit", "license": "MIT", "trackedRef": "abcdef1"}}
    skills = {"sample-cap": {"tier": "core", "status": "candidate", "license": "Apache-2.0 AND MIT", "sources": [{"id": "mit-repo", "relation": "adapted"}]}}
    repo = make_minimal_repo(tmp_path, skills_meta=skills, sources=sources)
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("upstream LICENSE" in e for e in res["errors"])
    assert any("THIRD_PARTY_NOTICES.md" in e for e in res["errors"])


def test_branch_name_tracked_ref_fails(tmp_path: Path) -> None:
    sources = {"unpinned": {"type": "repository", "url": "https://example.com/u", "license": "MIT", "trackedRef": "main"}}
    repo = make_minimal_repo(tmp_path, sources=sources)
    res = validate_repo(repo)
    assert not res["ok"]
    assert any("commit SHA or release tag" in e for e in res["errors"])


def test_core_and_optional_caps_and_retired_excluded(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path, skills_meta={})
    (repo / "skills" / "sample-cap" / "SKILL.md").unlink()
    (repo / "skills" / "sample-cap").rmdir()

    def add_cap(name: str, tier: str, status: str = "candidate") -> dict:
        if status != "retired":
            (repo / "skills" / name).mkdir(parents=True, exist_ok=True)
            (repo / "skills" / name / "SKILL.md").write_text(make_skill_md(name=name), encoding="utf-8")
        return {"tier": tier, "status": status, "license": "Apache-2.0", "sources": []}

    # 10 Core + 5 Optional + 2 retired -> must PASS
    skills = {}
    for i in range(10):
        skills[f"core-{i}"] = add_cap(f"core-{i}", "core")
    for i in range(5):
        skills[f"opt-{i}"] = add_cap(f"opt-{i}", "optional")
    skills["old-core"] = add_cap("old-core", "core", status="retired")
    skills["old-opt"] = add_cap("old-opt", "optional", status="retired")
    (repo / "registry" / "registry.json").write_text(json.dumps({"sources": {}, "skills": skills}), encoding="utf-8")
    assert validate_repo(repo)["ok"]

    # 11th Core -> must FAIL
    skills["core-10"] = add_cap("core-10", "core")
    (repo / "registry" / "registry.json").write_text(json.dumps({"sources": {}, "skills": skills}), encoding="utf-8")
    assert any("exceed hard cap of 10" in e for e in validate_repo(repo)["errors"])

    # Remove 11th Core, add 6th Optional -> must FAIL
    del skills["core-10"]
    (repo / "skills" / "core-10" / "SKILL.md").unlink()
    (repo / "skills" / "core-10").rmdir()
    skills["opt-5"] = add_cap("opt-5", "optional")
    (repo / "registry" / "registry.json").write_text(json.dumps({"sources": {}, "skills": skills}), encoding="utf-8")
    assert any("exceed hard cap of 5" in e for e in validate_repo(repo)["errors"])


def test_deny_list_full_term_vs_substring(tmp_path: Path) -> None:
    repo = make_minimal_repo(tmp_path)
    deny = tmp_path / "deny.txt"
    # "acme" should NOT match "acmecorp" (substring), SHOULD match standalone "acme"
    deny.write_text("acme\n", encoding="utf-8")
    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(
        make_skill_md(body=VALID_BODY + "\nMentioning acmecorp is not a full-term hit.\n"),
        encoding="utf-8",
    )
    assert validate_repo(repo, deny_list=deny)["ok"]

    (repo / "skills" / "sample-cap" / "SKILL.md").write_text(
        make_skill_md(body=VALID_BODY + "\nMentioning Acme directly is a full-term hit.\n"),
        encoding="utf-8",
    )
    res = validate_repo(repo, deny_list=deny)
    assert not res["ok"]
    assert any("deny-list" in e for e in res["errors"])
