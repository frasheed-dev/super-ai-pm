#!/usr/bin/env python3
"""Compatibility shim for `ai-pm validate`."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from ai_pm.validate import main

if __name__ == "__main__":
    raise SystemExit(main())
