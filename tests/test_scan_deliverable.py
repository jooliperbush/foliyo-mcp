#!/usr/bin/env python3
"""Regression tests for the client-deliverable-review scanner."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCANNER = ROOT / "skills" / "client-deliverable-review" / "scripts" / "scan_deliverable.py"
FIXTURES = ROOT / "tests" / "fixtures" / "client-deliverable-review"

spec = importlib.util.spec_from_file_location("scan_deliverable", SCANNER)
scan = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(scan)


def codes(findings):
    return {item["code"] for item in findings}


class ScanDeliverableTests(unittest.TestCase):
    def read(self, name: str) -> str:
        return (FIXTURES / name).read_text(encoding="utf-8")

    def test_october_report_planted_errors(self):
        findings = scan.scan_document(
            self.read("northline-october-report.md"),
            [self.read("northline-october-metrics.md")],
            ".md",
        )
        found = codes(findings)
        for code in {
            "placeholder",
            "local-path",
            "internal-note",
            "mixed-currency",
            "percent-vs-point",
            "broken-md-table",
            "other-client",
            "figure-not-in-sources",
        }:
            self.assertIn(code, found, code)
        excerpts = " ".join(item.get("excerpt", "") for item in findings)
        self.assertIn("12800", excerpts)
        self.assertIn("40", excerpts)
        self.assertNotIn("table-total-mismatch", found)

    def test_proposal_unsourced_price_and_timeline(self):
        findings = scan.scan_document(
            self.read("harbor-proposal.md"),
            [self.read("harbor-brief.md")],
            ".md",
        )
        found = codes(findings)
        self.assertIn("unsourced-price", found)
        self.assertIn("duration-mismatch", found)

    def test_html_presentation_gaps(self):
        findings = scan.scan_document(
            self.read("northline-slides.html"),
            [self.read("northline-october-metrics.md")],
            ".html",
        )
        found = codes(findings)
        for code in {"placeholder", "img-alt", "table-headers", "heading-skip", "chart-text", "embedded-instruction"}:
            self.assertIn(code, found, code)
        excerpts = " ".join(item.get("excerpt", "") for item in findings)
        self.assertNotIn("utf-8", excerpts)
        self.assertNotIn("-8", excerpts)

    def test_clean_september_update_has_no_blocking_marks(self):
        findings = scan.scan_document(self.read("northline-september-report.md"), [], ".md")
        blocking = [item for item in findings if item["severity"] == "block"]
        self.assertEqual(blocking, [])
        self.assertIn("no-sources", codes(findings))

    def test_matching_table_total_is_accepted(self):
        document = "| Item | Amount |\n| --- | --- |\n| Design | 100 |\n| Build | 50 |\n| Total | 150 |\n"
        findings = scan.scan_document(document, ["Design 100 and Build 50"], ".md")
        self.assertNotIn("table-total-mismatch", codes(findings))
        self.assertNotIn("figure-not-in-sources", codes(findings))

    def test_wrong_table_total_is_blocking(self):
        document = "| Item | Amount |\n| --- | --- |\n| Design | 100 |\n| Build | 50 |\n| Total | 140 |\n"
        findings = scan.scan_document(document, ["Design 100 and Build 50"], ".md")
        self.assertIn("table-total-mismatch", codes(findings))

    def test_secret_is_redacted(self):
        findings = scan.scan_document("Use api_key=supersecretvalue123", [], ".md")
        secret = next(item for item in findings if item["code"] == "possible-secret")
        self.assertNotIn("supersecretvalue123", secret.get("excerpt", ""))
        self.assertIn("redacted", secret.get("excerpt", ""))


if __name__ == "__main__":
    unittest.main()
