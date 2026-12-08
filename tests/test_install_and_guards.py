"""Tests for installer behavior, privacy guard, and DCO checker."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from ai_pm.install import LEGACY_MARKER_FILE, MARKER_FILE, main as install_main

REPO_ROOT = Path(__file__).resolve().parent.parent


def make_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    (repo / "skills" / "cap-a").mkdir(parents=True)
    (repo / "skills" / "cap-a" / "SKILL.md").write_text("---\nname: cap-a\ndescription: A\nlicense: Apache-2.0\n---\n", encoding="utf-8")
    (repo / "registry").mkdir(parents=True)
    reg = {
        "sources": {},
        "skills": {
            "cap-a": {"tier": "core", "status": "candidate", "license": "Apache-2.0", "sources": []},
        },
    }
    (repo / "registry" / "registry.json").write_text(json.dumps(reg), encoding="utf-8")
    return repo


def test_installer_dry_run_writes_nothing_and_prints_banner(tmp_path: Path, capsys) -> None:
    repo = make_repo(tmp_path)
    dest = tmp_path / "dest"
    rc = install_main(["--root", str(repo), "--dest", str(dest), "--dry-run"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "Pre-alpha: these capabilities are candidates under evaluation" in out
    assert not dest.exists()


def test_installer_approved_only_excludes_candidates(tmp_path: Path, capsys) -> None:
    repo = make_repo(tmp_path)
    dest = tmp_path / "dest"
    rc = install_main(["--root", str(repo), "--dest", str(dest), "--approved-only", "--dry-run"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "No eligible capabilities found" in out


def test_installer_fresh_collision_force_update_uninstall(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    dest = tmp_path / "dest"

    # Unmanaged collision -> skipped-collision, exit 1
    (dest / "cap-a").mkdir(parents=True)
    (dest / "cap-a" / "custom.txt").write_text("keep me", encoding="utf-8")
    rc = install_main(["--root", str(repo), "--dest", str(dest)])
    assert rc == 1
    assert (dest / "cap-a" / "custom.txt").is_file()

    # Uninstall refuses unmanaged
    rc = install_main(["--root", str(repo), "--dest", str(dest), "--uninstall"])
    assert rc == 1
    assert (dest / "cap-a" / "custom.txt").is_file()

    # --force overwrites and writes new marker
    rc = install_main(["--root", str(repo), "--dest", str(dest), "--force"])
    assert rc == 0
    assert (dest / "cap-a" / MARKER_FILE).is_file()
    assert not (dest / "cap-a" / "custom.txt").exists()

    # Managed update succeeds
    rc = install_main(["--root", str(repo), "--dest", str(dest)])
    assert rc == 0

    # Uninstall removes managed dir and leaves unrelated sibling untouched
    (dest / "other-unrelated").mkdir()
    rc = install_main(["--root", str(repo), "--dest", str(dest), "--uninstall"])
    assert rc == 0
    assert not (dest / "cap-a").exists()
    assert (dest / "other-unrelated").is_dir()


def test_installer_migrates_legacy_marker(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    dest = tmp_path / "dest"
    (dest / "cap-a").mkdir(parents=True)
    (dest / "cap-a" / LEGACY_MARKER_FILE).write_text('{"managedBy": "super-pm"}\n', encoding="utf-8")

    rc = install_main(["--root", str(repo), "--dest", str(dest)])
    assert rc == 0
    assert (dest / "cap-a" / MARKER_FILE).is_file()
    assert not (dest / "cap-a" / LEGACY_MARKER_FILE).exists()


def test_privacy_guard_rejects_private_and_accepts_normal(tmp_path: Path) -> None:
    script = REPO_ROOT / "scripts" / "check_private_paths.py"
    for bad in (".docs/x.md", "DEV_DASHBOARD.md", "DEV_DASHBOARD_r2.md", "notes.local.md"):
        proc = subprocess.run([sys.executable, str(script), bad], text=True, capture_output=True)
        assert proc.returncode == 1, f"Expected rejection for {bad}"

    proc_ok = subprocess.run([sys.executable, str(script), "README.md", "skills/a/SKILL.md"], text=True, capture_output=True)
    assert proc_ok.returncode == 0

    # Staged .docs/x.md in a temp git repo must fail
    g = tmp_path / "git_priv"
    g.mkdir()
    subprocess.run(["git", "init", "-b", "main"], cwd=g, check=True, capture_output=True)
    (g / ".docs").mkdir()
    (g / ".docs" / "x.md").write_text("private\n", encoding="utf-8")
    subprocess.run(["git", "add", "-f", ".docs/x.md"], cwd=g, check=True, capture_output=True)
    proc_staged = subprocess.run([sys.executable, str(script), "--root", str(g)], text=True, capture_output=True)
    assert proc_staged.returncode == 1


def test_dco_checker_on_temp_git_repo(tmp_path: Path) -> None:
    script = REPO_ROOT / "scripts" / "check_dco.py"
    g = tmp_path / "git_dco"
    g.mkdir()
    subprocess.run(["git", "init", "-b", "main"], cwd=g, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=g, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=g, check=True)

    (g / "a.txt").write_text("one\n", encoding="utf-8")
    subprocess.run(["git", "add", "a.txt"], cwd=g, check=True)
    subprocess.run(["git", "commit", "-m", "chore: unsigned commit"], cwd=g, check=True, capture_output=True)
    proc_fail = subprocess.run([sys.executable, str(script), "--root", str(g)], text=True, capture_output=True)
    assert proc_fail.returncode == 1

    (g / "b.txt").write_text("two\n", encoding="utf-8")
    subprocess.run(["git", "add", "b.txt"], cwd=g, check=True)
    subprocess.run(["git", "commit", "-s", "-m", "chore: signed commit"], cwd=g, check=True, capture_output=True)
    proc_pass = subprocess.run([sys.executable, str(script), "--root", str(g)], text=True, capture_output=True)
    assert proc_pass.returncode == 0
