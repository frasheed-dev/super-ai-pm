"""Unit tests for `ai-pm export` (standalone chat-app bundle generator, Task 12.5)."""

from __future__ import annotations

import hashlib
import json
import shutil
import socket
import zipfile
from pathlib import Path

import pytest

from ai_pm import cli, export

REPO_ROOT = Path(__file__).resolve().parent.parent


def _tree_hashes(root: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            rel = p.relative_to(root).as_posix()
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def test_deterministic_export_all_targets_and_no_network(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _no_network(*args, **kwargs):
        raise RuntimeError("Network calls are forbidden in ai-pm export (P5)")

    monkeypatch.setattr(socket, "socket", _no_network)

    for target in ("universal", "claude", "gemini", "m365-copilot"):
        out1 = tmp_path / f"{target}-1"
        out2 = tmp_path / f"{target}-2"
        rc1 = cli.main(["export", "--target", target, "--pack", "all", "--out", str(out1), "--root", str(REPO_ROOT), "--commit", "deadbee"])
        rc2 = cli.main(["export", "--target", target, "--pack", "all", "--out", str(out2), "--root", str(REPO_ROOT), "--commit", "deadbee"])
        assert rc1 == 0
        assert rc2 == 0
        assert _tree_hashes(out1) == _tree_hashes(out2), f"Non-deterministic output for target={target}"


def test_universal_router_lists_every_capability_once_and_labels_status(tmp_path: Path) -> None:
    out = tmp_path / "universal"
    rc = export.main(["--target", "universal", "--pack", "all", "--out", str(out), "--root", str(REPO_ROOT), "--commit", "abc1234", "--json"])
    assert rc == 0

    # --pack all splits into core + optional to stay <= 60,000 chars
    core_pb = (out / "ai-pm-playbook-core.md").read_text(encoding="utf-8")
    opt_pb = (out / "ai-pm-playbook-optional.md").read_text(encoding="utf-8")
    assert len(core_pb) <= export.MAX_PLAYBOOK_CHARS
    assert len(opt_pb) <= export.MAX_PLAYBOOK_CHARS
    assert "candidate" in core_pb
    assert "approved" in core_pb

    # Check router table lists every included capability exactly once
    reg = json.loads((REPO_ROOT / "registry" / "registry.json").read_text(encoding="utf-8"))
    for label, pb_text in (("core", core_pb), ("optional", opt_pb)):
        router_section = pb_text.split("## Router Table", 1)[1].split("\n---\n", 1)[0]
        for cap in reg["packs"][label]:
            assert router_section.count(f"| `{cap}` |") == 1, f"{cap} not listed exactly once in {label} router"

    # Check private paths are never present in exported outputs
    for p in out.rglob("*"):
        if p.is_file():
            rel = p.relative_to(out).as_posix()
            assert ".docs" not in rel
            assert "DEV_DASHBOARD" not in rel


def test_claude_zip_structure_valid(tmp_path: Path) -> None:
    out = tmp_path / "claude"
    rc = export.main(["--target", "claude", "--pack", "ai-feature", "--out", str(out), "--root", str(REPO_ROOT), "--commit", "abc1234"])
    assert rc == 0
    zpath = out / "ai-feature-spec.zip"
    assert zpath.is_file()
    with zipfile.ZipFile(zpath, "r") as zf:
        assert zf.testzip() is None
        names = zf.namelist()
        assert "ai-feature-spec/SKILL.md" in names
        content = zf.read("ai-feature-spec/SKILL.md").decode("utf-8")
        assert content.startswith("---\n")


def test_gemini_and_m365_front_matter_stripped_and_within_limits(tmp_path: Path) -> None:
    for target in ("gemini", "m365-copilot"):
        out = tmp_path / target
        rc = export.main(["--target", target, "--pack", "all", "--out", str(out), "--root", str(REPO_ROOT), "--commit", "abc1234"])
        assert rc == 0
        instr = (out / "customer-engagement" / "instructions.md").read_text(encoding="utf-8")
        assert not instr.lstrip().startswith("---\n")
        assert "status: approved" in instr
        name_txt = (out / "roadmap-and-release-planning" / "name.txt").read_text(encoding="utf-8").strip()
        desc_txt = (out / "roadmap-and-release-planning" / "description.txt").read_text(encoding="utf-8").strip()
        assert len(name_txt) <= export.MAX_M365_NAME_CHARS
        assert len(desc_txt) <= export.MAX_M365_DESC_CHARS
        assert len(instr) <= export.MAX_M365_INSTR_CHARS


def test_refuses_unsafe_output_paths(tmp_path: Path) -> None:
    rc_docs = export.main(["--target", "universal", "--pack", "ai-feature", "--out", str(tmp_path / ".docs" / "out"), "--root", str(REPO_ROOT)])
    assert rc_docs == 2
    rc_root = export.main(["--target", "universal", "--pack", "ai-feature", "--out", str(REPO_ROOT), "--root", str(REPO_ROOT)])
    assert rc_root == 2


def test_size_budget_enforcement_fails_above_limit(tmp_path: Path) -> None:
    # Build minimal fixture repo with an oversized capability (> 8,000 chars)
    fake_repo = tmp_path / "repo"
    (fake_repo / "registry").mkdir(parents=True)
    (fake_repo / "skills" / "oversized-cap").mkdir(parents=True)
    shutil.copytree(REPO_ROOT / "templates", fake_repo / "templates")

    (fake_repo / "registry" / "registry.json").write_text(
        json.dumps(
            {
                "sources": {},
                "skills": {"oversized-cap": {"tier": "core", "status": "candidate", "license": "Apache-2.0"}},
                "packs": {"core": ["oversized-cap"]},
            }
        ),
        encoding="utf-8",
    )
    huge_body = "# oversized-cap\n\n## When to use / when not to use\n- **Use** always\n\n" + ("x" * 8500)
    (fake_repo / "skills" / "oversized-cap" / "SKILL.md").write_text(
        "---\nname: oversized-cap\ndescription: Oversized test.\nlicense: Apache-2.0\n---\n\n" + huge_body,
        encoding="utf-8",
    )
    rc = export.main(["--target", "universal", "--pack", "core", "--out", str(tmp_path / "out"), "--root", str(fake_repo)])
    assert rc == 1
