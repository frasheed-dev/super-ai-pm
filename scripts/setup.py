#!/usr/bin/env python3
"""Scan and optionally install prerequisites for super-pm.

Standard-library only so it can run on any machine with Python 3.11+.

Usage:
  python scripts/setup.py                  # Check contributor prerequisites (default)
  python scripts/setup.py --profile user   # Check skill-user prerequisites only
  python scripts/setup.py --install        # Install missing Python packages and supported system tools
  python scripts/setup.py --json           # Machine-readable status output
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MIN_PYTHON = (3, 11)


def _run(cmd: list[str], capture: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=REPO_ROOT,
        text=True,
        capture_output=capture,
        check=False,
    )


def _first_line(text: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line:
            return line
    return ""


def _probe_binary(name: str, version_args: list[str]) -> dict[str, object]:
    path = shutil.which(name)
    if not path and platform.system() == "Windows":
        winget_root = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet"
        candidates = [
            winget_root / "Links" / f"{name}.exe",
            *winget_root.glob(f"Packages/*/{name}.exe"),
        ]
        for candidate in candidates:
            if candidate.is_file():
                path = str(candidate)
                break
    if not path:
        return {"name": name, "found": False, "version": None, "path": None}
    proc = _run([path, *version_args])
    output = _first_line(proc.stdout or proc.stderr)
    return {"name": name, "found": True, "version": output or "unknown", "path": path}


def _venv_python() -> Path | None:
    candidates = [
        REPO_ROOT / ".venv" / "Scripts" / "python.exe",
        REPO_ROOT / ".venv" / "bin" / "python",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def _has_python_module(module_name: str) -> tuple[bool, str | None]:
    if importlib.util.find_spec(module_name) is not None:
        return True, sys.executable
    venv_py = _venv_python()
    if venv_py is not None:
        proc = _run([str(venv_py), "-c", f"import {module_name}"])
        if proc.returncode == 0:
            return True, str(venv_py)
    return False, None


def _agent_skill_dirs() -> list[dict[str, object]]:
    home = Path.home()
    targets = [
        ("GitHub Copilot", home / ".copilot" / "skills"),
        ("Google Antigravity", home / ".gemini" / "config" / "skills"),
        ("OpenCode", home / ".config" / "opencode" / "skills"),
    ]
    return [
        {"agent": agent, "path": str(path), "exists": path.exists()}
        for agent, path in targets
    ]


def collect_status(profile: str) -> dict[str, object]:
    py_ok = sys.version_info >= MIN_PYTHON
    py_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

    git = _probe_binary("git", ["--version"])
    uv = _probe_binary("uv", ["--version"])
    pre_commit = _probe_binary("pre-commit", ["--version"])
    gitleaks = _probe_binary("gitleaks", ["version"])
    node = _probe_binary("node", ["--version"])
    npx = _probe_binary("npx", ["--version"])
    has_yaml, yaml_py = _has_python_module("yaml")

    checks = [
        {
            "name": "python>=3.11",
            "required": True,
            "found": py_ok,
            "detail": f"Python {py_version} ({sys.executable})",
        },
        {
            "name": "git",
            "required": True,
            "found": bool(git["found"]),
            "detail": git["version"] or "not found",
        },
        {
            "name": "uv",
            "required": False,
            "found": bool(uv["found"]),
            "detail": uv["version"] or "not found (optional; pip fallback supported)",
        },
        {
            "name": "pyyaml",
            "required": profile == "contributor",
            "found": has_yaml,
            "detail": f"available in {yaml_py}" if has_yaml else "not installed (needed for scripts/validate.py)",
        },
        {
            "name": "pre-commit",
            "required": profile == "contributor",
            "found": bool(pre_commit["found"]),
            "detail": pre_commit["version"] or "not found (needed for pre-commit hooks)",
        },
        {
            "name": "gitleaks",
            "required": profile == "contributor",
            "found": bool(gitleaks["found"]),
            "detail": gitleaks["version"] or "not found (needed for secret scanning)",
        },
        {
            "name": "node/npx",
            "required": False,
            "found": bool(node["found"] and npx["found"]),
            "detail": f"node {node['version']}, npx {npx['version']}"
            if (node["found"] and npx["found"])
            else "not found (optional; only needed for npx skills)",
        },
    ]

    missing_required = [c["name"] for c in checks if c["required"] and not c["found"]]
    return {
        "os": platform.system(),
        "profile": profile,
        "ready": len(missing_required) == 0,
        "missing_required": missing_required,
        "checks": checks,
        "agent_skill_dirs": _agent_skill_dirs(),
    }


def install_missing(status: dict[str, object]) -> int:
    missing = set(status["missing_required"])
    if not missing:
        print("All required packages and tools are already installed.")
        return 0

    exit_code = 0
    uv_path = shutil.which("uv")

    if "pyyaml" in missing:
        if uv_path and (REPO_ROOT / "pyproject.toml").is_file():
            print("Installing Python dev dependencies via `uv sync`...")
            proc = _run([uv_path, "sync"], capture=False)
            if proc.returncode != 0:
                exit_code = 1
        else:
            print("Installing PyYAML via `pip`...")
            proc = _run([sys.executable, "-m", "pip", "install", "pyyaml>=6.0.2"], capture=False)
            if proc.returncode != 0:
                exit_code = 1

    if "pre-commit" in missing:
        if uv_path:
            print("Installing pre-commit via `uv tool install pre-commit`...")
            proc = _run([uv_path, "tool", "install", "pre-commit"], capture=False)
        else:
            print("Installing pre-commit via `pip`...")
            proc = _run([sys.executable, "-m", "pip", "install", "pre-commit>=4.0.0"], capture=False)
        if proc.returncode != 0:
            exit_code = 1

    if "gitleaks" in missing:
        system = platform.system()
        if system == "Windows" and shutil.which("winget"):
            print("Installing gitleaks via `winget`...")
            proc = _run(
                [
                    "winget",
                    "install",
                    "--id",
                    "Gitleaks.Gitleaks",
                    "-e",
                    "--accept-source-agreements",
                    "--accept-package-agreements",
                ],
                capture=False,
            )
            if proc.returncode != 0:
                exit_code = 1
        elif system == "Darwin" and shutil.which("brew"):
            print("Installing gitleaks via `brew`...")
            proc = _run(["brew", "install", "gitleaks"], capture=False)
            if proc.returncode != 0:
                exit_code = 1
        else:
            print(
                "Could not auto-install `gitleaks` on this platform. "
                "Install it from your OS package manager or https://github.com/gitleaks/gitleaks/releases",
                file=sys.stderr,
            )
            exit_code = 1

    if "git" in missing or "python>=3.11" in missing:
        print("`git` and `Python >= 3.11` must be installed manually via your OS package manager.", file=sys.stderr)
        exit_code = 1

    return exit_code


def print_report(status: dict[str, object]) -> None:
    print(f"super-pm environment check (OS: {status['os']}, profile: {status['profile']})\n")
    for item in status["checks"]:
        tag = "OK  " if item["found"] else ("MISS" if item["required"] else "OPT ")
        req = "required" if item["required"] else "optional"
        print(f"  [{tag}] {item['name']:<14} ({req:<8}) - {item['detail']}")

    print("\nUser-scope agent skill directories (created on install):")
    for entry in status["agent_skill_dirs"]:
        state = "exists" if entry["exists"] else "not created yet"
        print(f"  - {entry['agent']:<20} {entry['path']} ({state})")

    if status["ready"]:
        print("\nStatus: READY")
    else:
        missing = ", ".join(status["missing_required"])
        print(f"\nStatus: MISSING REQUIRED ({missing})")
        print("Run `python scripts/setup.py --install` to install missing dependencies.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check or install super-pm prerequisites.")
    parser.add_argument(
        "--profile",
        choices=["user", "contributor"],
        default="contributor",
        help="Check skill-user prerequisites only, or full contributor prerequisites (default).",
    )
    parser.add_argument(
        "--install",
        action="store_true",
        help="Install missing Python packages and supported system tools.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args()

    status = collect_status(args.profile)
    if args.install:
        rc = install_missing(status)
        status = collect_status(args.profile)
        if args.json:
            print(json.dumps(status, indent=2))
        else:
            print()
            print_report(status)
        return 0 if (rc == 0 and status["ready"]) else 1

    if args.json:
        print(json.dumps(status, indent=2))
    else:
        print_report(status)
    return 0 if status["ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
