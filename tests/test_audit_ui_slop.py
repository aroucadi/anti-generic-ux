#!/usr/bin/env python3
"""
test_audit_ui_slop.py — Unit tests for audit_ui_slop.py.

Zero external dependencies; uses Python standard library unittest.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.audit_ui_slop import (
    audit_file,
    EXIT_SUCCESS,
    EXIT_FINDINGS_FOUND,
    EXIT_CLI_ERROR,
)


class TestAuditUiSlop(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.dir_path = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_clean_file_passes(self) -> None:
        file = self.dir_path / "CleanComponent.tsx"
        file.write_text(
            '<div className="bg-slate-900 text-amber-100 font-serif">\n'
            '  <button className="px-4 py-2 focus-visible:ring-2 focus-visible:outline-none" onClick={handleSave}>\n'
            "    Save Document\n"
            "  </button>\n"
            "</div>\n",
            encoding="utf-8",
        )
        findings = audit_file(file)
        self.assertEqual(len(findings), 0)

    def test_detects_purple_gradient(self) -> None:
        file = self.dir_path / "SlopHero.tsx"
        file.write_text(
            '<div className="bg-gradient-to-r from-purple-600 to-indigo-600">\n'
            "  <h1>Generic AI App</h1>\n"
            "</div>\n",
            encoding="utf-8",
        )
        findings = audit_file(file)
        self.assertTrue(any(f["rule_id"] == "UX-SLOP-001" for f in findings))

    def test_detects_fake_control(self) -> None:
        file = self.dir_path / "FakeButtons.tsx"
        file.write_text(
            '<a href="#">Read Docs</a>\n'
            '<button onClick={() => {}}>Submit</button>\n',
            encoding="utf-8",
        )
        findings = audit_file(file)
        self.assertTrue(any(f["rule_id"] == "UX-SLOP-002" for f in findings))

    def test_detects_placeholder_copy(self) -> None:
        file = self.dir_path / "Placeholder.tsx"
        file.write_text(
            '<p>Lorem ipsum dolor sit amet</p>\n'
            '<span>Feature coming soon</span>\n',
            encoding="utf-8",
        )
        findings = audit_file(file)
        self.assertTrue(any(f["rule_id"] == "UX-SLOP-003" for f in findings))

    def test_detects_missing_focus_ring(self) -> None:
        file = self.dir_path / "NoFocus.tsx"
        file.write_text(
            '<button className="px-4 py-2 bg-blue-500 text-white rounded">Submit</button>\n',
            encoding="utf-8",
        )
        findings = audit_file(file)
        self.assertTrue(any(f["rule_id"] == "UX-SLOP-004" for f in findings))


if __name__ == "__main__":
    unittest.main()
