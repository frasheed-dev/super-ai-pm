#!/usr/bin/env python3
"""Prevent private workspace files (.docs/, DEV_DASHBOARD*, *.local.md) from being committed."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def is_private_path(rel_path: str) -> bool:
    norm = rel_path.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    norm = norm.lstrip("/")
    parts = [p for p in norm.split("/") if p]
    filename = parts[-1] if parts else norm
    if any(p.lower() == ".docs" for p in parts):
        return True
    if filename.upper().startswith("DEV_DASHBOARD"):
        return True
    if filename.lower().endswith(".local.md"):
        return True
    return False


def get_git_paths(all_tracked: bool, cwd: Path) -> list[str]:
    cmd = ["git", "ls-files"] if all_tracked else ["git", "diff", "--cached", "--name-only"]
    proc = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git command failed: {' '.join(cmd)}")
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check for private workspace paths.")
    parser.add_argument(
        "--all-tracked",
        action="store_true",
        help="Check all git-tracked files instead of only staged files.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="Repository root directory.",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Explicit relative paths to check (skips git lookup when provided).",
    )
    args = parser.parse_args(argv)

    try:
        paths = args.paths if args.paths else get_git_paths(args.all_tracked, args.root)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    violations = [p for p in paths if is_private_path(p)]
    if violations:
        print("FAILED: private workspace path(s) must never be committed:", file=sys.stderr)
        for v in violations:
            print(f"  - {v}", file=sys.stderr)
        return 1

    print(f"OK: checked {len(paths)} path(s), 0 private paths found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
