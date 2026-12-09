"""Thin CLI dispatcher for `ai-pm`."""

from __future__ import annotations

import argparse
import sys

from ai_pm import __version__, doctor, export, install, validate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ai-pm",
        description="Local-only CLI for installing, validating, and checking super-ai-pm capabilities.",
    )
    parser.add_argument("--version", action="version", version=f"ai-pm {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("install", add_help=False, help="Install capabilities into an agent user folder.")
    sub.add_parser("uninstall", add_help=False, help="Uninstall ai-pm managed capabilities.")
    sub.add_parser("validate", add_help=False, help="Validate capabilities, registry, and caps.")
    sub.add_parser("doctor", add_help=False, help="Check or install local environment prerequisites.")
    sub.add_parser("export", add_help=False, help="Export standalone chat-app bundles (universal, claude, gemini, m365-copilot).")

    args, remainder = parser.parse_known_args(argv)
    if args.command == "install":
        return install.main(remainder)
    if args.command == "uninstall":
        return install.main(["--uninstall", *remainder])
    if args.command == "validate":
        return validate.main(remainder)
    if args.command == "doctor":
        return doctor.main(remainder)
    if args.command == "export":
        return export.main(remainder)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
