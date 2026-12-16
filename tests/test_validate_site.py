"""Regression checks for the legacy validator's current publishing contract."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import validate_site
from generate_sitemap import BASE_URL, render_sitemap


class ValidateSiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "guides").mkdir()
        self.guide = self.root / "guides" / "example.html"
        self.record = {
            "title": "Example guide", "description": "Example description",
            "assetType": "Patient Monitor", "manufacturer": "Example",
            "model": "One", "url": "guides/example.html", "dateAdded": "2026-01-01",
        }
        self.patcher = patch.object(validate_site, "ROOT", self.root)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def validate_record(self, record=None):
        errors, warnings = [], []
        validate_site.validate_records([("data/guides-example.json", 0, record or self.record)], errors, warnings)
        return errors, warnings

    def test_metadata_only_record_requires_published_steps(self):
        self.guide.write_text(
            "<h2>Step-by-Step Troubleshooting</h2>"
            "<h4>1. Check connection</h4><p>Inspect the cable. Expected outcome: Connected.</p>",
            encoding="utf-8",
        )
        errors, _ = self.validate_record()
        self.assertEqual(errors, [])
        self.guide.write_text("<h2>Step-by-Step Troubleshooting</h2>", encoding="utf-8")
        errors, _ = self.validate_record()
        self.assertTrue(any("lacks complete troubleshooting steps" in error for error in errors))

    def test_present_but_empty_metadata_steps_still_fail(self):
        self.guide.write_text("<h2>Step-by-Step Troubleshooting</h2>", encoding="utf-8")
        errors, _ = self.validate_record({**self.record, "steps": []})
        self.assertTrue(any("steps must be a non-empty list" in error for error in errors))

    def test_sitemap_uses_published_urls_and_detects_duplicates(self):
        (self.root / "index.html").write_text("<h1>Home</h1>", encoding="utf-8")
        self.guide.write_text("<h1>Guide</h1>", encoding="utf-8")
        (self.root / "sitemap.xml").write_text(render_sitemap(self.root), encoding="utf-8")
        errors, warnings = [], []
        validate_site.validate_sitemap([], errors, warnings)
        self.assertEqual((errors, warnings), ([], []))
        sitemap = self.root / "sitemap.xml"
        sitemap.write_text(
            sitemap.read_text(encoding="utf-8").replace(
                "</urlset>", f"<url><loc>{BASE_URL}/guides/example.html</loc></url></urlset>"
            ), encoding="utf-8",
        )
        errors, _ = [], []
        validate_site.validate_sitemap([], errors, [])
        self.assertTrue(any("Duplicate sitemap entry" in error for error in errors))

        sitemap.write_text(
            render_sitemap(self.root).replace(
                f"{BASE_URL}/guides/example.html", f"{BASE_URL}/not-published.html"
            ), encoding="utf-8",
        )
        errors = []
        validate_site.validate_sitemap([], errors, [])
        self.assertTrue(any("Missing sitemap entry" in error for error in errors))
        self.assertTrue(any("Unexpected sitemap entry" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
