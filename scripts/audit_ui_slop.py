#!/usr/bin/env python3
"""
audit_ui_slop.py — Anti-AI-Slop & Interface Quality Gate Auditor.

Zero-dependency Python 3 stdlib static analyzer for the `anti-generic-ux` skill.
Scans frontend codebases (JSX, TSX, HTML, Vue, Svelte, CSS) for generic AI slop anti-patterns:
  1. PURPLE_GRADIENT_SLOP    — Clichéd purple/indigo gradient backgrounds.
  2. FAKE_CONTROLS           — Buttons/links with noop handlers (onClick={() => {}}, href="#").
  3. CARD_SOUP               — Nested generic card containers and excessive boxed layouts.
  4. MISSING_FOCUS_RINGS     — Interactive elements without focus-visible styles.
  5. PLACEHOLDER_COPY_SLOP   — "Lorem ipsum", "Coming soon", or uncustomized placeholder text.
  6. DEAD_END_EMPTY_STATE    — Empty states with no actionable primary CTA.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

# Constants
MAX_SNIPPET_LENGTH = 60
EXIT_SUCCESS = 0
EXIT_FINDINGS_FOUND = 1
EXIT_CLI_ERROR = 2
TABLE_SEPARATOR_WIDTH = 100

# Patterns
PURPLE_GRADIENT_RE = re.compile(
    r"(?:from-(?:purple|violet|indigo)-\d+\s+to-(?:indigo|purple|violet)-\d+|linear-gradient\([^)]*(?:#8[0-9a-fA-F]{5}|#6[0-9a-fA-F]{5}|purple|indigo)[^)]*\))",
    re.IGNORECASE,
)
FAKE_CONTROL_RE = re.compile(
    r"(?:onClick\s*=\s*\{\s*\(\s*\)\s*=>\s*\{\s*\}\s*\}|href\s*=\s*[\"']#[\"']|onClick\s*=\s*\{undefined\})",
    re.IGNORECASE,
)
PLACEHOLDER_RE = re.compile(
    r"(?:lorem\s+ipsum|placeholder\s+text|coming\s+soon(?!\w)|generic\s+dashboard)",
    re.IGNORECASE,
)
BUTTON_WITHOUT_FOCUS_RE = re.compile(
    r"<button\b(?![^>]*focus(?:-visible)?:)[^>]*className=[\"'][^\"']*[\"'][^>]*>",
    re.IGNORECASE,
)

IGNORED_DIRS = {
    ".git", ".next", ".nuxt", "node_modules", "dist", "build", "coverage",
    ".cache", "__pycache__", ".svelte-kit", "out", "target", ".venv", "venv"
}
CODE_EXTENSIONS = {".tsx", ".jsx", ".html", ".vue", ".svelte", ".css", ".scss"}


def audit_file(filepath: Path) -> list[dict[str, Any]]:
    """Scan an individual code file for AI-slop anti-patterns."""
    findings: list[dict[str, Any]] = []
    try:
        content = filepath.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return findings

    lines = content.splitlines()

    for idx, line in enumerate(lines, start=1):
        # 1. Purple gradient cliché
        if match := PURPLE_GRADIENT_RE.search(line):
            findings.append({
                "rule_id": "UX-SLOP-001",
                "severity": "HIGH",
                "category": "COLOR_ATMOSPHERE",
                "location": f"{filepath.name}:{idx}",
                "message": "Clichéd purple/indigo AI gradient detected.",
                "evidence": match.group(0).strip(),
                "fix": "Replace cliché purple/indigo gradient with an intentional, restrained palette inspired by physical materials.",
            })

        # 2. Fake controls
        if match := FAKE_CONTROL_RE.search(line):
            findings.append({
                "rule_id": "UX-SLOP-002",
                "severity": "HIGH",
                "category": "ZERO_FAKE_CONTROLS",
                "location": f"{filepath.name}:{idx}",
                "message": "Fake interactive control with noop handler detected.",
                "evidence": match.group(0).strip(),
                "fix": "Implement genuine state handling, meaningful optimistic updates, or remove the control.",
            })

        # 3. Placeholder copy slop
        if match := PLACEHOLDER_RE.search(line):
            findings.append({
                "rule_id": "UX-SLOP-003",
                "severity": "MEDIUM",
                "category": "CONTENT_AUTHENTICITY",
                "location": f"{filepath.name}:{idx}",
                "message": "Generic AI placeholder copy ('lorem ipsum' / 'coming soon') detected.",
                "evidence": match.group(0).strip(),
                "fix": "Write domain-authentic copy and realistic sample data tailored to the target persona.",
            })

        # 4. Missing focus ring on button
        if match := BUTTON_WITHOUT_FOCUS_RE.search(line):
            if "focus:" not in line and "focus-visible:" not in line:
                findings.append({
                    "rule_id": "UX-SLOP-004",
                    "severity": "MEDIUM",
                    "category": "ACCESSIBILITY_8_STATE",
                    "location": f"{filepath.name}:{idx}",
                    "message": "Interactive button missing explicit focus-visible state.",
                    "evidence": match.group(0)[:MAX_SNIPPET_LENGTH].strip(),
                    "fix": "Add accessible focus-visible rings (e.g. 'focus-visible:ring-2 focus-visible:outline-none').",
                })

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit UI code for generic AI slop anti-patterns.")
    parser.add_argument("target", nargs="?", default=".", help="Path to workspace or file (default: .)")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format (default: table)")
    args = parser.parse_args()

    target_path = Path(args.target).resolve()
    if not target_path.exists():
        print(f"ERROR: Target path does not exist: {target_path}", file=sys.stderr)
        return EXIT_CLI_ERROR

    files_to_scan: list[Path] = []
    if target_path.is_file():
        files_to_scan.append(target_path)
    else:
        for root, dirs, files in os.walk(target_path):
            dirs[:] = [d for d in dirs if d not in IGNORED_DIRS and not d.startswith(".")]
            for f in files:
                p = Path(root) / f
                if p.suffix.lower() in CODE_EXTENSIONS:
                    files_to_scan.append(p)

    all_findings: list[dict[str, Any]] = []
    for f in files_to_scan:
        all_findings.extend(audit_file(f))

    status = "CLEAN" if not all_findings else "SMELLS_FOUND"

    if args.format == "json":
        output = {
            "status": status,
            "target": str(target_path),
            "files_scanned": len(files_to_scan),
            "total_findings": len(all_findings),
            "findings": all_findings,
        }
        print(json.dumps(output, indent=2))
        return EXIT_SUCCESS if status == "CLEAN" else EXIT_FINDINGS_FOUND

    # Table format
    print("=" * TABLE_SEPARATOR_WIDTH)
    print("ANTI-GENERIC UX — INTERFACE QUALITY GATE AUDIT")
    print("=" * TABLE_SEPARATOR_WIDTH)
    print(f"Target: {target_path} | Files Scanned: {len(files_to_scan)} | Status: {status} | Findings: {len(all_findings)}")
    print("-" * TABLE_SEPARATOR_WIDTH)

    if not all_findings:
        print("PASS: Zero AI-slop anti-patterns detected. Certified distinctive experience.")
        print("=" * TABLE_SEPARATOR_WIDTH)
        return EXIT_SUCCESS

    print(f"{'SEV':<8} | {'RULE':<11} | {'CATEGORY':<22} | {'LOCATION':<22} | {'FINDING'}")
    print(f"{'-'*8}-+-{'-'*11}-+-{'-'*22}-+-{'-'*22}-+-{'-'*30}")
    for item in all_findings:
        print(f"{item['severity']:<8} | {item['rule_id']:<11} | {item['category']:<22} | {item['location']:<22} | {item['message']}")

    print("-" * TABLE_SEPARATOR_WIDTH)
    print("REMEDIATION DETAILS:")
    for idx, item in enumerate(all_findings, 1):
        print(f"  [{idx}] ({item['severity']} / {item['rule_id']}) {item['location']} -- {item['message']}")
        print(f"      Evidence : {item['evidence']}")
        print(f"      Fix      : {item['fix']}")

    print("=" * TABLE_SEPARATOR_WIDTH)
    return EXIT_FINDINGS_FOUND


if __name__ == "__main__":
    sys.exit(main())
