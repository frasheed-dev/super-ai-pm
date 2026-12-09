"""Standalone chat-app bundle generator (`ai-pm export`).

Stdlib-only, deterministic, zero network or AI calls (P5).
Generates bundles from `skills/` and `registry/registry.json` without modifying capability text (D12).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

from ai_pm import __version__, find_repo_root

TARGETS = ("universal", "claude", "gemini", "m365-copilot")

# Hard size budgets derived from docs/standalone-apps.md & docs/standalone-design.md
MAX_BOOTSTRAP_CHARS = 400
MAX_STUB_CHARS = 1500
MAX_PREAMBLE_CHARS = 2500
MAX_SINGLE_CAP_CHARS = 8000
MAX_PLAYBOOK_CHARS = 60000
MAX_M365_NAME_CHARS = 30
MAX_M365_DESC_CHARS = 1000
MAX_M365_INSTR_CHARS = 8000

FIXED_ZIP_TIME = (1980, 1, 1, 0, 0, 0)


def _normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _write_lf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(_normalize_lf(text).encode("utf-8"))


def _get_git_commit(repo_root: Path) -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except OSError:
        pass
    return "unknown"


def is_unsafe_out_path(out_dir: Path, repo_root: Path) -> str | None:
    """Return an error reason if `out_dir` is unsafe (private path, .git, or repo root)."""
    resolved = out_dir.resolve()
    root_resolved = repo_root.resolve()

    if resolved == root_resolved or resolved in root_resolved.parents:
        return f"Refusing to write into repository root or its parent: {resolved}"

    for part in out_dir.parts + resolved.parts:
        low = part.lower()
        if low in {".docs", ".git"} or low.startswith("dev_dashboard") or low.endswith(".local.md"):
            return f"Refusing unsafe/private output path containing '{part}': {out_dir}"
    return None


def parse_skill_markdown(raw_text: str) -> tuple[dict[str, str], str]:
    """Stdlib-only YAML front matter parser for SKILL.md (flat string keys)."""
    text = _normalize_lf(raw_text)
    if not text.startswith("---\n"):
        raise ValueError("Missing YAML front matter")
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        raise ValueError("Unclosed YAML front matter")

    meta: dict[str, str] = {}
    current_key: str | None = None
    for line in parts[1].splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if m:
            key = m.group(1).strip()
            val = m.group(2).strip()
            if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                val = val[1:-1]
            meta[key] = val
            current_key = key
        elif current_key and (line.startswith(" ") or line.startswith("\t")):
            meta[current_key] = (meta[current_key] + " " + line.strip()).strip()

    body = parts[2].lstrip("\n")
    return meta, body


def extract_when_to_use(body: str, fallback_desc: str) -> tuple[str, str]:
    """Extract concise 'Use when' and 'Not for' bullets from ## When to use / when not to use."""
    m = re.search(r"^##\s+When to use.*?\n(.*?)(?=^##\s+|\Z)", body, flags=re.IGNORECASE | re.MULTILINE | re.DOTALL)
    use_when = ""
    not_for = ""
    if m:
        block = m.group(1)
        for line in block.splitlines():
            clean = line.strip().lstrip("-*").strip()
            if not clean:
                continue
            low = clean.lower()
            if "**use**" in low or low.startswith("use "):
                use_when = re.sub(r"^\*\*Use\*\*\s*", "", clean, flags=re.IGNORECASE).strip()
            elif "**do not use**" in low or low.startswith("do not use"):
                not_for = re.sub(r"^\*\*Do not use\*\*\s*", "", clean, flags=re.IGNORECASE).strip()
    if not use_when:
        use_when = fallback_desc
    if not not_for:
        not_for = "Outside this capability's stated scope"
    # Escape pipes for Markdown table safety
    return use_when.replace("|", "\\|"), not_for.replace("|", "\\|")


def load_registry_and_skills(repo_root: Path) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    reg_path = repo_root / "registry" / "registry.json"
    if not reg_path.is_file():
        raise FileNotFoundError(f"Registry not found: {reg_path}")
    reg = json.loads(reg_path.read_text(encoding="utf-8"))
    raw_skills = reg.get("skills", {})
    if not isinstance(raw_skills, dict):
        raise ValueError("registry.json 'skills' must be an object mapping capability names to metadata.")

    loaded: dict[str, dict[str, Any]] = {}
    for name in sorted(raw_skills.keys()):
        entry = raw_skills[name]
        if entry.get("status") == "retired":
            continue
        skill_dir = repo_root / "skills" / name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            raise FileNotFoundError(f"Missing SKILL.md for registered capability '{name}': {skill_md}")
        raw = _normalize_lf(skill_md.read_text(encoding="utf-8"))
        meta, body = parse_skill_markdown(raw)
        use_when, not_for = extract_when_to_use(body, meta.get("description", ""))
        license_path = skill_dir / "LICENSE"
        loaded[name] = {
            "name": name,
            "tier": entry.get("tier", "core"),
            "status": entry.get("status", "candidate"),
            "description": meta.get("description", ""),
            "raw": raw,
            "body": body,
            "use_when": use_when,
            "not_for": not_for,
            "license_file": license_path if license_path.is_file() else None,
        }
    return reg, loaded


def resolve_pack_selection(
    pack_arg: str,
    reg: dict[str, Any],
    skills: dict[str, dict[str, Any]],
) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Resolve --pack into ([(playbook_label, [cap_names])], [all_unique_cap_names]).

    Per Task 12.4 decision: `--pack all` splits universal playbooks into `core` + `optional`
    so every generated playbook stays under the 60,000-char hard budget.
    """
    packs_map: dict[str, list[str]] = reg.get("packs", {})
    if pack_arg == "all":
        core_caps = packs_map.get("core") or [k for k, v in skills.items() if v["tier"] == "core"]
        opt_caps = packs_map.get("optional") or [k for k, v in skills.items() if v["tier"] == "optional"]
        groups: list[tuple[str, list[str]]] = []
        if core_caps:
            groups.append(("core", list(core_caps)))
        if opt_caps:
            groups.append(("optional", list(opt_caps)))
        all_caps = sorted(set(core_caps) | set(opt_caps))
        return groups, all_caps

    if pack_arg in packs_map:
        members = list(packs_map[pack_arg])
        missing = [m for m in members if m not in skills]
        if missing:
            raise ValueError(f"Pack '{pack_arg}' references unknown capability(ies): {', '.join(missing)}")
        return [(pack_arg, members)], members

    # Comma-separated capability names
    items = [item.strip() for item in pack_arg.split(",") if item.strip()]
    if not items:
        raise ValueError("Empty --pack value.")
    missing = [m for m in items if m not in skills]
    if missing:
        valid_packs = ", ".join(sorted(packs_map.keys()))
        raise ValueError(
            f"Unknown pack or capability(ies): {', '.join(missing)}. "
            f"Valid packs: all, {valid_packs}"
        )
    # Deduplicate preserving order
    unique = list(dict.fromkeys(items))
    return [("custom", unique)], unique


def _load_template(repo_root: Path, filename: str) -> str:
    tpl = repo_root / "templates" / "standalone" / filename
    if not tpl.is_file():
        raise FileNotFoundError(f"Missing standalone template: {tpl}")
    return _normalize_lf(tpl.read_text(encoding="utf-8"))


def _render_capability_table(cap_names: list[str], skills: dict[str, dict[str, Any]]) -> str:
    lines = [
        "| Capability | Tier | Status | Chars |",
        "|---|---|---|---:|",
    ]
    for name in cap_names:
        s = skills[name]
        lines.append(f"| `{name}` | `{s['tier']}` | `{s['status']}` | {len(s['raw'])} |")
    return "\n".join(lines)


def _render_start_here(
    repo_root: Path,
    *,
    target: str,
    commit: str,
    cap_names: list[str],
    skills: dict[str, dict[str, Any]],
) -> str:
    tpl = _load_template(repo_root, "START-HERE.md")
    approved = sum(1 for n in cap_names if skills[n]["status"] == "approved")
    candidate = len(cap_names) - approved
    return (
        tpl.replace("{{VERSION}}", __version__)
        .replace("{{COMMIT}}", commit)
        .replace("{{TARGET}}", target)
        .replace("{{CAPABILITY_COUNT}}", str(len(cap_names)))
        .replace("{{APPROVED_COUNT}}", str(approved))
        .replace("{{CANDIDATE_COUNT}}", str(candidate))
        .replace("{{CAPABILITY_TABLE}}", _render_capability_table(cap_names, skills))
    )


def _render_playbook(
    repo_root: Path,
    *,
    pack_label: str,
    cap_names: list[str],
    skills: dict[str, dict[str, Any]],
    commit: str,
) -> str:
    preamble = _load_template(repo_root, "preamble.md").strip()
    if len(preamble) > MAX_PREAMBLE_CHARS:
        raise ValueError(f"Preamble exceeds {MAX_PREAMBLE_CHARS} chars ({len(preamble)})")

    approved = sum(1 for n in cap_names if skills[n]["status"] == "approved")
    candidate = len(cap_names) - approved

    router_lines = [
        "## Router Table",
        "",
        "| Capability | Status | Use when | Not for |",
        "|---|---|---|---|",
    ]
    for name in cap_names:
        s = skills[name]
        router_lines.append(f"| `{name}` | `{s['status']}` | {s['use_when']} | {s['not_for']} |")

    sections = [
        f"# super-ai-pm Playbook — `{pack_label}`",
        "",
        f"**Build:** `super-ai-pm {__version__} ({commit})` · **Pack:** `{pack_label}` · **Capabilities:** {len(cap_names)} ({approved} `approved`, {candidate} `candidate`)",
        "",
        preamble,
        "",
        "\n".join(router_lines),
        "",
        "---",
        "",
        "## Capabilities",
        "",
    ]

    for name in cap_names:
        s = skills[name]
        sections.append(f"<!-- BEGIN CAPABILITY: {name} ({s['status']}) -->")
        sections.append(s["body"].strip())
        sections.append(f"<!-- END CAPABILITY: {name} -->")
        sections.append("")

    content = "\n".join(sections).rstrip() + "\n"
    if len(content) > MAX_PLAYBOOK_CHARS:
        raise ValueError(
            f"Playbook '{pack_label}' exceeds hard budget of {MAX_PLAYBOOK_CHARS} chars ({len(content)} chars)."
        )
    return content


def _write_deterministic_zip(zip_path: Path, files: list[tuple[str, bytes]]) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for arcname, payload in sorted(files, key=lambda x: x[0]):
            info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, payload)


def export_bundles(
    *,
    repo_root: Path,
    target: str,
    pack: str,
    out_dir: Path,
    commit: str | None = None,
) -> dict[str, Any]:
    """Generate deterministic standalone bundle(s) and enforce all hard size budgets."""
    reg, skills = load_registry_and_skills(repo_root)
    groups, all_caps = resolve_pack_selection(pack, reg, skills)
    sha = commit or _get_git_commit(repo_root)

    # Check universal single-cap budget up front
    for name in all_caps:
        raw_len = len(skills[name]["raw"])
        if raw_len > MAX_SINGLE_CAP_CHARS:
            raise ValueError(
                f"Capability '{name}' exceeds single-capability budget of {MAX_SINGLE_CAP_CHARS} chars ({raw_len})."
            )

    written: list[dict[str, Any]] = []
    out_dir.mkdir(parents=True, exist_ok=True)

    # Always write START-HERE.md at target output root
    start_here = _render_start_here(repo_root, target=target, commit=sha, cap_names=all_caps, skills=skills)
    sh_path = out_dir / "START-HERE.md"
    _write_lf(sh_path, start_here)
    written.append({"file": "START-HERE.md", "chars": len(start_here)})

    if target == "universal":
        bootstrap = _load_template(repo_root, "bootstrap-prompt.txt").strip() + "\n"
        if len(bootstrap.strip()) > MAX_BOOTSTRAP_CHARS:
            raise ValueError(f"bootstrap-prompt.txt exceeds {MAX_BOOTSTRAP_CHARS} chars ({len(bootstrap.strip())})")
        _write_lf(out_dir / "bootstrap-prompt.txt", bootstrap)
        written.append({"file": "bootstrap-prompt.txt", "chars": len(bootstrap.strip())})

        stub = _load_template(repo_root, "stub-instructions.txt").strip() + "\n"
        if len(stub.strip()) > MAX_STUB_CHARS:
            raise ValueError(f"stub-instructions.txt exceeds {MAX_STUB_CHARS} chars ({len(stub.strip())})")
        _write_lf(out_dir / "stub-instructions.txt", stub)
        written.append({"file": "stub-instructions.txt", "chars": len(stub.strip())})

        for label, members in groups:
            pb = _render_playbook(repo_root, pack_label=label, cap_names=members, skills=skills, commit=sha)
            fname = f"ai-pm-playbook-{label}.md"
            _write_lf(out_dir / fname, pb)
            written.append({"file": fname, "chars": len(pb), "capabilities": len(members)})

        for name in all_caps:
            s = skills[name]
            single_md = (
                f"<!-- super-ai-pm {__version__} ({sha}) | capability: {name} | status: {s['status']} -->\n\n"
                f"{s['body'].strip()}\n"
            )
            if len(single_md) > MAX_SINGLE_CAP_CHARS:
                raise ValueError(f"single/{name}.md exceeds {MAX_SINGLE_CAP_CHARS} chars ({len(single_md)})")
            rel = f"single/{name}.md"
            _write_lf(out_dir / rel, single_md)
            written.append({"file": rel, "chars": len(single_md)})

    elif target == "claude":
        for name in all_caps:
            s = skills[name]
            entries: list[tuple[str, bytes]] = [(f"{name}/SKILL.md", s["raw"].encode("utf-8"))]
            if s["license_file"]:
                lic_bytes = _normalize_lf(s["license_file"].read_text(encoding="utf-8")).encode("utf-8")
                entries.append((f"{name}/LICENSE", lic_bytes))
            zname = f"{name}.zip"
            zpath = out_dir / zname
            _write_deterministic_zip(zpath, entries)
            written.append({"file": zname, "bytes": zpath.stat().st_size})

    elif target == "gemini":
        for name in all_caps:
            s = skills[name]
            _write_lf(out_dir / name / "name.txt", name + "\n")
            _write_lf(out_dir / name / "description.txt", s["description"] + "\n")
            instr = (
                f"<!-- super-ai-pm {__version__} ({sha}) | status: {s['status']} -->\n\n"
                f"{s['body'].strip()}\n"
            )
            _write_lf(out_dir / name / "instructions.md", instr)
            written.append({"file": f"{name}/instructions.md", "chars": len(instr)})

    elif target == "m365-copilot":
        for name in all_caps:
            s = skills[name]
            if len(name) > MAX_M365_NAME_CHARS:
                raise ValueError(f"M365 Copilot agent name '{name}' exceeds {MAX_M365_NAME_CHARS} chars ({len(name)})")
            desc = s["description"]
            if len(desc) > MAX_M365_DESC_CHARS:
                raise ValueError(f"M365 Copilot description for '{name}' exceeds {MAX_M365_DESC_CHARS} chars ({len(desc)})")
            instr = (
                f"<!-- super-ai-pm {__version__} ({sha}) | status: {s['status']} -->\n\n"
                f"{s['body'].strip()}\n"
            )
            if len(instr) > MAX_M365_INSTR_CHARS:
                raise ValueError(f"M365 Copilot instructions for '{name}' exceed {MAX_M365_INSTR_CHARS} chars ({len(instr)})")
            _write_lf(out_dir / name / "name.txt", name + "\n")
            _write_lf(out_dir / name / "description.txt", desc + "\n")
            _write_lf(out_dir / name / "instructions.md", instr)
            written.append({"file": f"{name}/instructions.md", "chars": len(instr)})

    else:
        raise ValueError(f"Unsupported target: {target}")

    return {
        "status": "ok",
        "version": __version__,
        "commit": sha,
        "target": target,
        "pack": pack,
        "out": str(out_dir),
        "capabilities": all_caps,
        "files": written,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ai-pm export",
        description="Generate deterministic standalone chat-app bundles (no network or AI calls).",
    )
    parser.add_argument("--target", choices=TARGETS, required=True, help="Standalone bundle format.")
    parser.add_argument("--pack", default="all", help="Pack name (core, optional, customer, build, ai-feature, strategy, all) or comma-separated capability names.")
    parser.add_argument("--out", type=Path, required=True, help="Output directory (must not be repo root or private .docs/).")
    parser.add_argument("--root", type=Path, default=None, help="Repository root.")
    parser.add_argument("--commit", default=None, help="Optional commit SHA override for reproducible builds.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON summary.")

    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    try:
        repo_root = find_repo_root(args.root)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    unsafe = is_unsafe_out_path(args.out, repo_root)
    if unsafe:
        print(f"ERROR: {unsafe}", file=sys.stderr)
        return 2

    try:
        summary = export_bundles(
            repo_root=repo_root,
            target=args.target,
            pack=args.pack,
            out_dir=args.out,
            commit=args.commit,
        )
    except (ValueError, FileNotFoundError) as exc:
        if args.as_json:
            print(json.dumps({"status": "error", "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(summary, indent=2))
    else:
        print(
            f"OK: exported {len(summary['capabilities'])} capability(ies) for target='{args.target}' "
            f"pack='{args.pack}' -> {args.out} ({len(summary['files'])} file(s))."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
