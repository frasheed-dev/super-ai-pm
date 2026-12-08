"""Copy-based installer for super-ai-pm capabilities (Python standard library only).

Default scope: user-level agent skills directory (`core` tier, including `candidate`
capabilities during pre-alpha with a warning banner; pass `--approved-only` to opt out).
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from ai_pm import find_repo_root

MARKER_FILE = ".ai-pm-managed.json"
LEGACY_MARKER_FILE = ".super-pm-managed.json"  # Backward compatibility with pre-rename installs

TARGETS: dict[str, Path] = {
    "copilot": Path.home() / ".copilot" / "skills",
    "antigravity": Path.home() / ".gemini" / "config" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skills",
}


def load_registry(repo_root: Path) -> dict:
    registry_path = repo_root / "registry" / "registry.json"
    if not registry_path.is_file():
        raise FileNotFoundError(f"Registry not found at {registry_path}")
    return json.loads(registry_path.read_text(encoding="utf-8"))


def select_capabilities(
    repo_root: Path,
    registry: dict,
    requested: list[str] | None,
    approved_only: bool,
    tier: str,
) -> tuple[list[str], list[str]]:
    """Return (selected_names, candidate_names_in_selection)."""
    skills_dir = repo_root / "skills"
    skills_meta = registry.get("skills", {})
    allowed_statuses = {"approved"} if approved_only else {"approved", "candidate"}
    allowed_tiers = {"core", "optional"} if tier == "all" else {tier}

    if requested:
        selected: list[str] = []
        for name in requested:
            meta = skills_meta.get(name)
            if not meta:
                raise ValueError(f"Unknown capability: {name}")
            if meta.get("status") not in allowed_statuses:
                raise ValueError(
                    f"Capability `{name}` has status `{meta.get('status')}` "
                    "(omit --approved-only to install candidate capabilities)."
                )
            selected.append(name)
    else:
        selected = sorted(
            name
            for name, meta in skills_meta.items()
            if meta.get("status") in allowed_statuses
            and meta.get("tier", "core") in allowed_tiers
            and (skills_dir / name / "SKILL.md").is_file()
        )

    candidates = [n for n in selected if skills_meta.get(n, {}).get("status") == "candidate"]
    return selected, candidates


def resolve_destinations(target: str | None, dest: Path | None) -> list[tuple[str, Path]]:
    if dest is not None:
        return [("custom", dest.expanduser().resolve())]
    if target == "all":
        return list(TARGETS.items())
    if target in TARGETS:
        return [(target, TARGETS[target])]
    raise ValueError("Specify --target {copilot|antigravity|opencode|all} or --dest <path>.")


def _is_managed(dst: Path) -> bool:
    return (dst / MARKER_FILE).is_file() or (dst / LEGACY_MARKER_FILE).is_file()


def install_capability(
    repo_root: Path,
    name: str,
    dest_root: Path,
    dry_run: bool,
    force: bool,
) -> dict[str, str]:
    src = repo_root / "skills" / name
    dst = dest_root / name
    marker = dst / MARKER_FILE

    if dst.exists():
        if not _is_managed(dst) and not force:
            return {
                "capability": name,
                "dest": str(dst),
                "action": "skipped-collision",
                "detail": "Existing directory not managed by ai-pm (pass --force to overwrite).",
            }
        action = "would-update" if dry_run else "updated"
    else:
        action = "would-install" if dry_run else "installed"

    if not dry_run:
        dest_root.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        legacy = dst / LEGACY_MARKER_FILE
        if legacy.exists():
            legacy.unlink()
        marker.write_text(
            json.dumps({"managedBy": "ai-pm", "capability": name}, indent=2) + "\n",
            encoding="utf-8",
        )

    return {"capability": name, "dest": str(dst), "action": action, "detail": ""}


def uninstall_capability(name: str, dest_root: Path, dry_run: bool) -> dict[str, str]:
    dst = dest_root / name
    if not dst.exists():
        return {"capability": name, "dest": str(dst), "action": "not-present", "detail": ""}
    if not _is_managed(dst):
        return {
            "capability": name,
            "dest": str(dst),
            "action": "skipped-unmanaged",
            "detail": "Refusing to remove directory not managed by ai-pm.",
        }
    if not dry_run:
        shutil.rmtree(dst)
    return {
        "capability": name,
        "dest": str(dst),
        "action": "would-uninstall" if dry_run else "uninstalled",
        "detail": "",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install or uninstall super-ai-pm capabilities.")
    parser.add_argument("--root", type=Path, help="Repository root directory (auto-detected if omitted).")
    parser.add_argument(
        "--target",
        choices=["copilot", "antigravity", "opencode", "all"],
        help="Target agent user-scope skills directory.",
    )
    parser.add_argument("--dest", type=Path, help="Custom destination directory (overrides --target).")
    parser.add_argument(
        "--skill",
        "--capability",
        dest="requested",
        action="append",
        help="Specific capability name to install/uninstall (repeatable).",
    )
    parser.add_argument(
        "--tier",
        choices=["core", "optional", "all"],
        default="core",
        help="Capability tier to install: `core` (default, <=10), `optional`, or `all`.",
    )
    parser.add_argument(
        "--approved-only",
        action="store_true",
        help="Install only `approved` capabilities (exclude `candidate` capabilities).",
    )
    parser.add_argument(
        "--include-candidates",
        action="store_true",
        help="Deprecated no-op alias (candidates are installed by default during pre-alpha).",
    )
    parser.add_argument("--uninstall", action="store_true", help="Uninstall ai-pm managed capabilities.")
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without modifying files.")
    parser.add_argument("--force", action="store_true", help="Overwrite unmanaged same-named directories.")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    args = parser.parse_args(argv)

    try:
        repo_root = find_repo_root(args.root)
        registry = load_registry(repo_root)
        destinations = resolve_destinations(args.target, args.dest)
        if args.uninstall:
            selected = args.requested or sorted(registry.get("skills", {}).keys())
            candidates: list[str] = []
        else:
            selected, candidates = select_capabilities(
                repo_root, registry, args.requested, args.approved_only, args.tier
            )
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if not selected and not args.uninstall:
        if args.json:
            print(json.dumps({"ok": True, "dry_run": args.dry_run, "candidates": [], "results": []}, indent=2))
        else:
            print("No eligible capabilities found (with --approved-only, only `approved` capabilities install).")
        return 0

    results: list[dict[str, str]] = []
    collisions = 0
    for target_name, dest_root in destinations:
        for name in selected:
            res = (
                uninstall_capability(name, dest_root, args.dry_run)
                if args.uninstall
                else install_capability(repo_root, name, dest_root, args.dry_run, args.force)
            )
            res["target"] = target_name
            if res["action"].startswith("skipped-"):
                collisions += 1
            results.append(res)

    if args.json:
        print(
            json.dumps(
                {"ok": collisions == 0, "dry_run": args.dry_run, "candidates": candidates, "results": results},
                indent=2,
            )
        )
    else:
        if candidates and not args.uninstall:
            print(
                f"Pre-alpha: these capabilities are candidates under evaluation: {', '.join(candidates)}"
            )
        mode = "DRY RUN " if args.dry_run else ""
        for r in results:
            suffix = f" ({r['detail']})" if r["detail"] else ""
            print(f"[{mode}{r['action']}] {r['target']}: {r['capability']} -> {r['dest']}{suffix}")

    return 0 if collisions == 0 else 1
