"""super-ai-pm: local-only CLI dispatcher and governance utilities."""

from __future__ import annotations

import os
from pathlib import Path

__version__ = "0.1.0a0"


def find_repo_root(root_override: Path | None = None) -> Path:
    """Locate the super-ai-pm repository root containing registry/registry.json."""
    if root_override is not None:
        candidate = root_override.expanduser().resolve()
        if (candidate / "registry" / "registry.json").is_file():
            return candidate
        raise FileNotFoundError(f"No registry/registry.json found under --root: {candidate}")

    env_root = os.environ.get("AI_PM_ROOT")
    if env_root:
        candidate = Path(env_root).expanduser().resolve()
        if (candidate / "registry" / "registry.json").is_file():
            return candidate
        raise FileNotFoundError(f"No registry/registry.json found under AI_PM_ROOT: {candidate}")

    for start in (Path.cwd().resolve(), Path(__file__).resolve().parent.parent.parent):
        for parent in (start, *start.parents):
            if (parent / "registry" / "registry.json").is_file():
                return parent

    raise FileNotFoundError(
        "Could not locate super-ai-pm repository root (registry/registry.json). "
        "Run from inside a clone, pass --root <path>, or set AI_PM_ROOT."
    )
