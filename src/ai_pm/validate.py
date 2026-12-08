"""Validate super-ai-pm capabilities, front matter, required sections, and registry provenance."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from ai_pm import find_repo_root

try:
    import yaml
except ImportError:
    yaml = None

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
COMMIT_SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
RELEASE_TAG_RE = re.compile(r"^v?\d+(\.\d+)*([-.\w]*)$")
FORBIDDEN_BRANCH_REFS = {"main", "master", "head", "develop", "dev"}

MAX_SKILL_LINES = 500
MAX_CORE_SKILLS = 10
MAX_OPTIONAL_SKILLS = 5
VALID_TIERS = {"core", "optional"}
VALID_STATUSES = {"candidate", "approved", "retired"}
VALID_RELATIONS = {"adopted", "adapted", "inspired", "reference-only"}
ACCEPTED_REUSE_LICENSES = {
    "MIT",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
    "Apache-2.0",
    "CC0-1.0",
    "Unlicense",
}
REQUIRED_SECTION_PREFIXES = [
    "when to use",
    "inputs",
    "procedure",
    "output",
    "what stays yours",
    "checks",
]


def is_pinned_ref(ref: object) -> bool:
    if not isinstance(ref, str) or not ref.strip():
        return False
    val = ref.strip()
    if val.lower() in FORBIDDEN_BRANCH_REFS:
        return False
    return bool(COMMIT_SHA_RE.match(val) or RELEASE_TAG_RE.match(val))


def parse_front_matter(text: str) -> tuple[dict | None, str, str | None]:
    if yaml is None:
        return None, text, "PyYAML is required for validation. Install dev dependencies (`uv sync`)."
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text, "Missing YAML front matter opening `---`."
    lines = text.splitlines(keepends=True)
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text, "Missing YAML front matter closing `---`."
    fm_text = "".join(lines[1:end_idx])
    body = "".join(lines[end_idx + 1 :])
    try:
        data = yaml.safe_load(fm_text)
    except yaml.YAMLError as exc:
        return None, body, f"Invalid YAML front matter: {exc}"
    if not isinstance(data, dict):
        return None, body, "YAML front matter must be a mapping."
    return data, body, None


def validate_skill_dir(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    dir_name = skill_dir.name
    if not (1 <= len(dir_name) <= 64 and NAME_RE.match(dir_name)):
        errors.append(f"[{dir_name}] Directory name must be 1-64 lowercase letters, digits, and single hyphens.")

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"[{dir_name}] Missing SKILL.md.")
        return errors

    text = skill_md.read_text(encoding="utf-8")
    line_count = len(text.splitlines())
    if line_count > MAX_SKILL_LINES:
        errors.append(f"[{dir_name}] SKILL.md has {line_count} lines (max {MAX_SKILL_LINES}).")

    fm, body, fm_err = parse_front_matter(text)
    if fm_err or fm is None:
        errors.append(f"[{dir_name}] {fm_err}")
        return errors

    name = fm.get("name")
    if not isinstance(name, str) or name != dir_name:
        errors.append(f"[{dir_name}] Front matter `name` ({name!r}) must match directory name ({dir_name!r}).")

    desc = fm.get("description")
    if not isinstance(desc, str) or not (1 <= len(desc.strip()) <= 1024):
        errors.append(f"[{dir_name}] Front matter `description` must be a non-empty string (1-1024 chars).")

    lic = fm.get("license")
    if not isinstance(lic, str) or not lic.strip():
        errors.append(f"[{dir_name}] Front matter `license` must be set.")

    headings = [m.group(1).strip().lower() for m in HEADING_RE.finditer(body)]
    for prefix in REQUIRED_SECTION_PREFIXES:
        if not any(h.startswith(prefix) for h in headings):
            errors.append(f"[{dir_name}] Missing required section heading starting with `{prefix}`.")

    return errors


def validate_registry(repo_root: Path, skill_dirs: set[str], enforce_pins: bool = True) -> list[str]:
    registry_path = repo_root / "registry" / "registry.json"
    notices_path = repo_root / "THIRD_PARTY_NOTICES.md"
    skills_dir = repo_root / "skills"

    errors: list[str] = []
    if not registry_path.is_file():
        return ["Missing registry/registry.json."]

    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"registry/registry.json is invalid JSON: {exc}"]

    sources = registry.get("sources")
    skills = registry.get("skills")
    if not isinstance(sources, dict) or not isinstance(skills, dict):
        return ["registry/registry.json must contain top-level `sources` and `skills` objects."]

    notices_text = notices_path.read_text(encoding="utf-8") if notices_path.is_file() else ""

    for src_id, src in sources.items():
        if not isinstance(src, dict):
            errors.append(f"[source:{src_id}] Entry must be an object.")
            continue
        src_type = src.get("type")
        if src_type not in {"repository", "article"}:
            errors.append(f"[source:{src_id}] `type` must be `repository` or `article`.")
        if not src.get("url"):
            errors.append(f"[source:{src_id}] Missing `url`.")
        if not src.get("license"):
            errors.append(f"[source:{src_id}] Missing `license`.")
        if src_type == "article" and not src.get("accessed"):
            errors.append(f"[source:{src_id}] Article source must record `accessed` date.")
        if enforce_pins and src_type == "repository":
            ref = src.get("trackedRef")
            if not is_pinned_ref(ref):
                errors.append(
                    f"[source:{src_id}] Repository `trackedRef` ({ref!r}) must be a commit SHA or release tag (never a branch name)."
                )

    for skill_name in sorted(skill_dirs):
        if skill_name not in skills:
            errors.append(f"[{skill_name}] Capability directory is not registered in registry/registry.json.")

    core_count = 0
    optional_count = 0

    for skill_name, meta in skills.items():
        if not isinstance(meta, dict):
            errors.append(f"[registry:{skill_name}] Entry must be an object.")
            continue
        tier = meta.get("tier")
        if tier not in VALID_TIERS:
            errors.append(f"[registry:{skill_name}] Invalid or missing `tier` {tier!r} (expected 'core' or 'optional').")
        status = meta.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"[registry:{skill_name}] Invalid status {status!r}.")
        if status != "retired":
            if tier == "core":
                core_count += 1
            elif tier == "optional":
                optional_count += 1
        if status != "retired" and skill_name not in skill_dirs:
            errors.append(f"[registry:{skill_name}] Registered capability has no directory under skills/{skill_name}/.")
        if not meta.get("license"):
            errors.append(f"[registry:{skill_name}] Missing `license`.")

        for ref in meta.get("sources", []):
            src_id = ref.get("id")
            relation = ref.get("relation")
            if src_id not in sources:
                errors.append(f"[registry:{skill_name}] Unknown source id {src_id!r}.")
                continue
            if relation not in VALID_RELATIONS:
                errors.append(f"[registry:{skill_name}] Invalid relation {relation!r} for source {src_id!r}.")
                continue

            src = sources[src_id]
            src_type = src.get("type")
            src_license = src.get("license")

            if enforce_pins and "revision" in ref and not is_pinned_ref(ref.get("revision")):
                errors.append(
                    f"[registry:{skill_name}] Source {src_id!r} `revision` ({ref.get('revision')!r}) must be a commit SHA or release tag."
                )

            if src_type == "article" and relation in {"adopted", "adapted"}:
                errors.append(f"[registry:{skill_name}] Article source {src_id!r} cannot have relation {relation!r}.")

            if src_license not in ACCEPTED_REUSE_LICENSES and relation in {"adopted", "adapted"}:
                errors.append(
                    f"[registry:{skill_name}] Source {src_id!r} has non-accepted license {src_license!r} "
                    f"and cannot be {relation!r}."
                )

            if relation in {"adopted", "adapted"}:
                pinned = ref.get("revision") or src.get("trackedRef")
                if not is_pinned_ref(pinned):
                    errors.append(f"[registry:{skill_name}] {relation} source {src_id!r} requires a pinned revision.")
                skill_license_file = skills_dir / skill_name / "LICENSE"
                if not skill_license_file.is_file():
                    errors.append(
                        f"[registry:{skill_name}] {relation} capability must include upstream LICENSE in skills/{skill_name}/."
                    )
                if src_id not in notices_text and src.get("url", "") not in notices_text:
                    errors.append(
                        f"[registry:{skill_name}] {relation} source {src_id!r} must be listed in THIRD_PARTY_NOTICES.md."
                    )

    if core_count > MAX_CORE_SKILLS:
        errors.append(f"[registry] Active core capabilities ({core_count}) exceed hard cap of {MAX_CORE_SKILLS}.")
    if optional_count > MAX_OPTIONAL_SKILLS:
        errors.append(
            f"[registry] Active optional capabilities ({optional_count}) exceed hard cap of {MAX_OPTIONAL_SKILLS}."
        )

    return errors


def check_deny_list(repo_root: Path, deny_file: Path) -> list[str]:
    if not deny_file.is_file():
        return [f"Deny list file not found: {deny_file}"]
    terms = [
        line.strip()
        for line in deny_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if not terms:
        return []
    patterns = [(t, re.compile(rf"\b{re.escape(t)}\b", re.IGNORECASE)) for t in terms]
    deny_resolved = deny_file.resolve()
    errors: list[str] = []
    for path in repo_root.rglob("*"):
        if not path.is_file() or path.resolve() == deny_resolved:
            continue
        if any(part in {".git", ".venv", ".cache", "__pycache__"} for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(repo_root)
        for _term, pat in patterns:
            if pat.search(content):
                errors.append(f"[deny-list] Matched restricted term in {rel}.")
    return errors


def validate_repo(repo_root: Path, deny_list: Path | None = None) -> dict[str, object]:
    skills_dir = repo_root / "skills"
    errors: list[str] = []
    skill_dirs: set[str] = set()

    if skills_dir.is_dir():
        for entry in sorted(skills_dir.iterdir()):
            if entry.is_dir() and not entry.name.startswith("."):
                skill_dirs.add(entry.name)
                errors.extend(validate_skill_dir(entry))

    errors.extend(validate_registry(repo_root, skill_dirs, enforce_pins=True))
    if deny_list is not None:
        errors.extend(check_deny_list(repo_root, deny_list))

    return {
        "ok": len(errors) == 0,
        "capabilities_checked": sorted(skill_dirs),
        "error_count": len(errors),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    if yaml is None:
        print(
            "PyYAML is required for `ai-pm validate`. Install dev dependencies (`uv sync` or `pip install pyyaml`).",
            file=sys.stderr,
        )
        return 2

    parser = argparse.ArgumentParser(description="Validate super-ai-pm capabilities and registry.")
    parser.add_argument("--root", type=Path, help="Repository root directory (auto-detected if omitted).")
    parser.add_argument("--deny-list", type=Path, help="Optional local file of restricted full terms (never commit).")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON.")
    args = parser.parse_args(argv)

    try:
        repo_root = find_repo_root(args.root)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    result = validate_repo(repo_root, args.deny_list)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["ok"]:
            print(
                f"OK: validated {len(result['capabilities_checked'])} capability(ies) and registry/registry.json with 0 errors."
            )
        else:
            print(f"FAILED: {result['error_count']} validation error(s):", file=sys.stderr)
            for err in result["errors"]:
                print(f"  - {err}", file=sys.stderr)
    return 0 if result["ok"] else 1
