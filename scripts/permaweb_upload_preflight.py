#!/usr/bin/env python3
"""Flag likely credential filenames before a Permaweb upload.

This local-only helper inspects file and directory names, never file contents.
It does not upload, delete, modify, or access the network.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SKIPPED_DIRECTORIES = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".next",
    ".turbo",
    ".cache",
    "coverage",
}
SAFE_ENV_EXAMPLES = {".env.example", ".env.sample", ".env.template"}
PRIVATE_KEY_SUFFIXES = {".pem", ".p12", ".pfx", ".key"}
PRIVATE_KEY_NAMES = {"id_rsa", "id_ed25519", "id_ecdsa", "id_dsa"}


def classify_file(path: Path) -> Optional[Tuple[str, str]]:
    name = path.name.lower()

    if (name == ".env" or name.startswith(".env.")) and name not in SAFE_ENV_EXAMPLES:
        return "BLOCK", "environment file may contain secret values"
    if path.suffix.lower() in PRIVATE_KEY_SUFFIXES:
        return "BLOCK", "private-key or certificate file extension"
    if name in PRIVATE_KEY_NAMES:
        return "BLOCK", "SSH private-key filename"
    if name.endswith(".secret") or name in {"credentials.json", "secrets.json"}:
        return "BLOCK", "filename commonly used for credentials or secrets"
    if name.startswith(("wallet", "jwk", "keypair", "private-key", "private_key")) and path.suffix.lower() in {
        ".json",
        ".txt",
        ".bin",
    }:
        return "BLOCK", "wallet or key-material filename"

    return None


def inspect_path(target: Path) -> Tuple[List[Dict[str, str]], int]:
    findings: List[Dict[str, str]] = []
    scanned_files = 0

    if target.is_file():
        candidates = [target]
    else:
        candidates = []
        for current, directory_names, file_names in os.walk(target, followlinks=False):
            current_path = Path(current)
            kept_directories: List[str] = []
            for directory_name in directory_names:
                directory_path = current_path / directory_name
                if directory_path.is_symlink():
                    findings.append(
                        {
                            "status": "REVIEW",
                            "path": directory_path.relative_to(target).as_posix(),
                            "reason": "symlink was not traversed",
                        }
                    )
                elif directory_name in SKIPPED_DIRECTORIES:
                    findings.append(
                        {
                            "status": "REVIEW",
                            "path": directory_path.relative_to(target).as_posix(),
                            "reason": "dependency or generated directory was not scanned",
                        }
                    )
                else:
                    kept_directories.append(directory_name)
            directory_names[:] = kept_directories
            candidates.extend(current_path / file_name for file_name in file_names)

    for candidate in candidates:
        if candidate.is_symlink():
            relative = candidate.name if target.is_file() else candidate.relative_to(target).as_posix()
            findings.append(
                {"status": "REVIEW", "path": relative, "reason": "symlink was not inspected"}
            )
            continue

        scanned_files += 1
        classification = classify_file(candidate)
        if classification:
            status, reason = classification
            relative = candidate.name if target.is_file() else candidate.relative_to(target).as_posix()
            findings.append({"status": status, "path": relative, "reason": reason})

    return findings, scanned_files


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check upload candidate filenames for likely credentials without reading file contents."
    )
    parser.add_argument("path", type=Path, help="A candidate file or directory to inspect")
    parser.add_argument("--json", action="store_true", help="Print a machine-readable JSON report")
    args = parser.parse_args()

    target = args.path.expanduser()
    if not target.exists():
        parser.error(f"path does not exist: {target}")
    if target.is_symlink():
        parser.error(f"path is a symlink; pass its target explicitly: {target}")
    if not target.is_file() and not target.is_dir():
        parser.error(f"path is neither a file nor a directory: {target}")

    target = Path(os.path.abspath(target))
    findings, scanned_files = inspect_path(target)
    blocked = sum(item["status"] == "BLOCK" for item in findings)
    report = {
        "target": str(target),
        "scanned_files": scanned_files,
        "blocked_findings": blocked,
        "findings": findings,
        "limitations": [
            "Only filenames and directory names were inspected; file contents were not read.",
            "A clean result does not prove that the upload contains no secrets or personal data.",
            "Review the final upload selection manually before signing or paying.",
        ],
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Upload preflight: {target}")
        print(f"Files inspected: {scanned_files}")
        for item in findings:
            print(f"{item['status']}: {item['path']} — {item['reason']}")
        if not findings:
            print("No filename-based secret indicators or skipped directories found.")
        print("File contents were not read. Manually review the final upload selection.")

    return 2 if blocked else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
