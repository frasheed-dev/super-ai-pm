#!/usr/bin/env python3
"""Verify Developer Certificate of Origin (Signed-off-by) on non-merge commits in a range."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

DCO_RE = re.compile(r"^Signed-off-by:\s+.+\s+<[^>\s]+@[^>\s]+>\s*$", re.MULTILINE)
ZERO_SHA = "0" * 40


def _git(args: list[str], cwd: Path) -> str:
    proc = subprocess.run(["git", *args], cwd=cwd, text=True, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"git {' '.join(args)} failed")
    return proc.stdout


def check_commits(repo_root: Path, base: str | None, head: str) -> list[tuple[str, str]]:
    if not base or base == ZERO_SHA:
        rev_spec = ["-n", "1", head]
    else:
        rev_spec = [f"{base}..{head}"]

    raw_shas = _git(["rev-list", "--no-merges", *rev_spec], repo_root)
    shas = [line.strip() for line in raw_shas.splitlines() if line.strip()]

    missing: list[tuple[str, str]] = []
    for sha in shas:
        body = _git(["show", "-s", "--format=%B", sha], repo_root)
        subject = body.splitlines()[0] if body.splitlines() else ""
        if not DCO_RE.search(body):
            missing.append((sha[:10], subject))
    return missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check DCO Signed-off-by lines on git commits.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Git repository root.")
    parser.add_argument("--base", help="Base commit SHA (if omitted or all-zeros, checks only --head).")
    parser.add_argument("--head", default="HEAD", help="Head commit SHA or ref (default: HEAD).")
    args = parser.parse_args(argv)

    try:
        missing = check_commits(args.root, args.base, args.head)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if missing:
        print("FAILED: missing DCO `Signed-off-by: Name <email>` on commit(s):", file=sys.stderr)
        for sha, subject in missing:
            print(f"  - {sha} {subject}", file=sys.stderr)
        return 1

    print("OK: all checked non-merge commits carry a valid DCO Signed-off-by line.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
