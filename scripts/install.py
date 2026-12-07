#!/usr/bin/env python3
"""Copy-based installer for super-pm skills (Python standard library only).

Default scope: user-level skill directory for the chosen agent(s).
Safety rules:
  - Refuses to overwrite a same-named skill directory it did not install unless --force is given.
  - Never deletes unrelated files or directories.
  - Installs only `approved` skills by default; pass --include-candidates during the M1 pilot.

Usage:
  python scripts/install.py --target antigravity --include-candidates --dry-run
  python scripts/install.py --target copilot --include-candidates
  python scripts/install.py --target all --include-candidates
  python scripts/install.py --target antigravity --uninstall
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
REGISTRY_PATH = REPO_ROOT / "registry" / "registry.json"
MARKER_FILE = ".super-pm-managed.json"

TARGETS: dict[str, Path] = {
    "copilot": Path.home() / ".copilot" / "skills",
    "antigravity": Path.home() / ".gemini" / "config" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skills",
}


def load_registry() -> dict:
    if not REGISTRY_PATH.is_file():
        raise FileNotFoundError(f"Registry not found at {REGISTRY_PATH}")
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def select_skills(
    registry: dict,
    requested: list[str] | None,
    include_candidates: bool,
    tier: str,
) -> list[str]:
    skills_meta = registry.get("skills", {})
    allowed_statuses = {"approved", "candidate"} if include_candidates else {"approved"}
    allowed_tiers = {"core", "optional"} if tier == "all" else {tier}

    if requested:
        selected: list[str] = []
        for name in requested:
            meta = skills_meta.get(name)
            if not meta:
                raise ValueError(f"Unknown skill: {name}")
            if meta.get("status") not in allowed_statuses:
                raise ValueError(
                    f"Skill `{name}` has status `{meta.get('status')}` "
                    f"(use --include-candidates to install candidate skills)."
                )
            selected.append(name)
        return selected

    return sorted(
        name
        for name, meta in skills_meta.items()
        if meta.get("status") in allowed_statuses
        and meta.get("tier", "core") in allowed_tiers
        and (SKILLS_DIR / name / "SKILL.md").is_file()
    )


def resolve_destinations(target: str | None, dest: Path | None) -> list[tuple[str, Path]]:
    if dest is not None:
        return [("custom", dest.expanduser().resolve())]
    if target == "all":
        return list(TARGETS.items())
    if target in TARGETS:
        return [(target, TARGETS[target])]
    raise ValueError("Specify --target {copilot|antigravity|opencode|all} or --dest <path>.")


def install_skill(skill_name: str, dest_root: Path, dry_run: bool, force: bool) -> dict[str, str]:
    src = SKILLS_DIR / skill_name
    dst = dest_root / skill_name
    marker = dst / MARKER_FILE

    if dst.exists():
        if not marker.is_file() and not force:
            return {
                "skill": skill_name,
                "dest": str(dst),
                "action": "skipped-collision",
                "detail": "Existing directory not managed by super-pm (pass --force to overwrite).",
            }
        action = "would-update" if dry_run else "updated"
    else:
        action = "would-install" if dry_run else "installed"

    if not dry_run:
        dest_root.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        marker.write_text(
            json.dumps({"managedBy": "super-pm", "skill": skill_name}, indent=2) + "\n",
            encoding="utf-8",
        )

    return {"skill": skill_name, "dest": str(dst), "action": action, "detail": ""}


def uninstall_skill(skill_name: str, dest_root: Path, dry_run: bool) -> dict[str, str]:
    dst = dest_root / skill_name
    marker = dst / MARKER_FILE
    if not dst.exists():
        return {"skill": skill_name, "dest": str(dst), "action": "not-present", "detail": ""}
    if not marker.is_file():
        return {
            "skill": skill_name,
            "dest": str(dst),
            "action": "skipped-unmanaged",
            "detail": "Refusing to remove directory not managed by super-pm.",
        }
    if not dry_run:
        shutil.rmtree(dst)
    return {
        "skill": skill_name,
        "dest": str(dst),
        "action": "would-uninstall" if dry_run else "uninstalled",
        "detail": "",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Install or uninstall super-pm skills.")
    parser.add_argument(
        "--target",
        choices=["copilot", "antigravity", "opencode", "all"],
        help="Target agent user-scope skill directory.",
    )
    parser.add_argument("--dest", type=Path, help="Custom destination directory (overrides --target).")
    parser.add_argument("--skill", action="append", help="Specific skill name to install (repeatable).")
    parser.add_argument(
        "--tier",
        choices=["core", "optional", "all"],
        default="core",
        help="Skill tier to install: `core` (default, <=10 skills), `optional`, or `all`.",
    )
    parser.add_argument(
        "--include-candidates",
        action="store_true",
        help="Include `candidate` skills (for pilot/alpha testing).",
    )
    parser.add_argument("--uninstall", action="store_true", help="Uninstall super-pm managed skills.")
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without modifying files.")
    parser.add_argument("--force", action="store_true", help="Overwrite unmanaged same-named skill directories.")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    args = parser.parse_args()

    try:
        registry = load_registry()
        destinations = resolve_destinations(args.target, args.dest)
        if args.uninstall:
            skills = args.skill or sorted(registry.get("skills", {}).keys())
        else:
            skills = select_skills(registry, args.skill, args.include_candidates, args.tier)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if not skills and not args.uninstall:
        print("No eligible skills found. During the pilot, pass `--include-candidates`.", file=sys.stderr)
        return 1

    results: list[dict[str, str]] = []
    collisions = 0
    for target_name, dest_root in destinations:
        for skill_name in skills:
            res = (
                uninstall_skill(skill_name, dest_root, args.dry_run)
                if args.uninstall
                else install_skill(skill_name, dest_root, args.dry_run, args.force)
            )
            res["target"] = target_name
            if res["action"].startswith("skipped-"):
                collisions += 1
            results.append(res)

    if args.json:
        print(json.dumps({"ok": collisions == 0, "dry_run": args.dry_run, "results": results}, indent=2))
    else:
        mode = "DRY RUN " if args.dry_run else ""
        for r in results:
            suffix = f" ({r['detail']})" if r["detail"] else ""
            print(f"[{mode}{r['action']}] {r['target']}: {r['skill']} -> {r['dest']}{suffix}")

    return 0 if collisions == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
