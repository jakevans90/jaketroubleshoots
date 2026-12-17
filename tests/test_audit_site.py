import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from audit_site import SiteAuditor, markdown_report  # noqa: E402


class SiteAuditTests(unittest.TestCase):
    def fixture(self):
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        (root / "data").mkdir()
        (root / "guides").mkdir()
        for kind, value in (
            ("asset", [{"name": "Monitor"}]),
            ("manufacturer", [{"name": "Acme"}]),
            ("model", [{"name": "Alpha", "slug": "alpha",
                        "profile": {"manufacturer": "Acme", "assetType": "Monitor"}}]),
        ):
            (root / f"data/hub-{kind}.json").write_text(json.dumps(value), encoding="utf-8")
        (root / "data/guides.json").write_text('["data/guides-acme.json"]', encoding="utf-8")
        record = {
            "title": "Acme Alpha - Error E42", "description": "Acme Alpha Error E42 guide.",
            "assetType": "Monitor", "manufacturer": "Acme", "model": "Alpha",
            "url": "guides/acme-alpha-error-e42.html", "dateAdded": "2026-01-01",
            "steps": [{"title": "Check", "instructions": "Verify the expected indicator."}],
            "documentation": {"CCR": {"Complaint": "x", "Cause": "y", "Resolution": "z"}},
            "helpfulDetails": ["Observed code"],
        }
        (root / "data/guides-acme.json").write_text(json.dumps([record]), encoding="utf-8")
        html = """<!doctype html><html><head>
<title>Acme Alpha - Error E42</title>
<meta name="description" content="Acme Alpha Error E42 guide.">
<link rel="canonical" href="https://jaketroubleshoots.com/guides/acme-alpha-error-e42.html">
</head><body>
<h3>Asset Type</h3><p>Monitor</p><h3>Manufacturer</h3><p>Acme</p><h3>Model</h3><p>Alpha</p>
<h2>What This Guide Helps With</h2><p>Identifies the reported error.</p>
<h2>Step-by-Step Troubleshooting</h2><h4>1. Check</h4>
<p>Verify the indicator. Expected outcome: The indicator is normal.</p>
<h2>If the Problem Persists</h2><p>Remove the device from service.</p>
<h2>Work Order Documentation (CCR Method)</h2>
<p>CCR = Complaint, Cause, Resolution</p>
<h4>Complaint</h4><p>Error E42 reported.</p><h4>Cause</h4><p>Loose cable found.</p>
<h4>Resolution</h4><p>Cable reseated and operation verified.</p>
<h2>Helpful Details to Include</h2><p>Record the error.</p>
<div id="related-guides-grid"></div>
<script src="/related-guides.js"></script><script src="../hub-links.js"></script>
<script src="../feedback.js"></script><script src="../guide-icons.js"></script>
<footer>Guides intended for trained personnel only.</footer></body></html>"""
        (root / record["url"]).write_text(html, encoding="utf-8")
        (root / "sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'
            'https://jaketroubleshoots.com/guides/acme-alpha-error-e42.html'
            '</loc></url></urlset>', encoding="utf-8")
        return temporary, root

    def test_clean_fixture_has_no_findings(self):
        temporary, root = self.fixture()
        with temporary:
            result = SiteAuditor(root).audit()
            self.assertEqual(result["summary"]["totalFindings"], 0, result["findings"])

    def test_detects_canonical_duplicate_record_and_taxonomy_errors(self):
        temporary, root = self.fixture()
        with temporary:
            shard = json.loads((root / "data/guides-acme.json").read_text())
            duplicate = dict(shard[0], assetType="Patient monitor")
            (root / "data/guides-acme.json").write_text(json.dumps([shard[0], duplicate]))
            page = root / shard[0]["url"]
            page.write_text(page.read_text().replace(
                "https://jaketroubleshoots.com/guides/acme-alpha-error-e42.html",
                "http://example.test/wrong"))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("incorrect_canonical_url", issues)
            self.assertIn("duplicate_url", issues)
            self.assertIn("missing_hub_taxonomy_record", issues)

    def test_duplicate_record_is_not_reported_twice_as_same_underlying_defect(self):
        temporary, root = self.fixture()
        with temporary:
            shard = json.loads((root / "data/guides-acme.json").read_text())
            (root / "data/guides-acme.json").write_text(json.dumps([shard[0], shard[0]]))
            issues = [x["issue_type"] for x in SiteAuditor(root).audit()["findings"]]
            self.assertIn("duplicate_title", issues)
            self.assertNotIn("duplicate_manufacturer_model_issue", issues)

    def test_alarm_priority_punctuation_keeps_titles_distinct(self):
        temporary, root = self.fixture()
        with temporary:
            shard = json.loads((root / "data/guides-acme.json").read_text())
            second = dict(shard[0], title="Acme Alpha - Error E42 !!")
            shard[0]["title"] = "Acme Alpha - Error E42 !!!"
            (root / "data/guides-acme.json").write_text(json.dumps([shard[0], second]))
            issues = [x["issue_type"] for x in SiteAuditor(root).audit()["findings"]]
            self.assertNotIn("duplicate_title", issues)

    def test_established_optional_helpful_details_heading_is_accepted(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            page.write_text(page.read_text().replace(
                "Helpful Details to Include", "Helpful Details to Include (If Known)"))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("missing_required_section", issues)

    def test_metadata_only_guide_with_published_steps_and_lowercase_ccr_is_valid(self):
        temporary, root = self.fixture()
        with temporary:
            shard_path = root / "data/guides-acme.json"
            record = json.loads(shard_path.read_text())[0]
            record.pop("steps")
            record.pop("documentation")
            record["ccr"] = {"complaint": "E42 reported", "cause": "Loose cable",
                             "resolution": "Cable reseated and verified"}
            shard_path.write_text(json.dumps([record]))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("missing_required_guide_fields", issues)
            self.assertNotIn("missing_or_malformed_ccr", issues)

            page = root / record["url"]
            page.write_text(page.read_text().replace("Expected outcome:", "Outcome:"))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("missing_required_guide_fields", issues)

            record["ccr"].pop("resolution")
            shard_path.write_text(json.dumps([record]))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("missing_or_malformed_ccr", issues)

    def test_supported_heading_variants_still_require_content(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            content = page.read_text().replace(
                "If the Problem Persists", "If Occlusion Alarms Persist"
            ).replace(
                "Work Order Documentation (CCR Method)", "Work Order Documentation — CCR Method"
            ).replace(
                "Helpful Details to Include", "Helpful Details to Include in Documentation"
            )
            page.write_text(content, encoding="utf-8")
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("missing_required_section", issues)

            page.write_text(content.replace("<p>Record the error.</p>", ""), encoding="utf-8")
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("empty_required_section", issues)

            page.write_text(content.replace("<h2>Step-by-Step Troubleshooting</h2>", ""), encoding="utf-8")
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("missing_required_section", issues)

    def test_model_match_does_not_cross_word_boundary(self):
        temporary, root = self.fixture()
        with temporary:
            models = json.loads((root / "data/hub-model.json").read_text())
            models.append({"name": "ED-Flow", "slug": "ed-flow",
                           "profile": {"manufacturer": "Acme", "assetType": "Monitor"}})
            (root / "data/hub-model.json").write_text(json.dumps(models))
            shard = json.loads((root / "data/guides-acme.json").read_text())
            shard[0]["description"] = "Troubleshooting failed flow sensor calibration."
            (root / "data/guides-acme.json").write_text(json.dumps(shard))
            page = root / shard[0]["url"]
            page.write_text(page.read_text().replace(
                "Acme Alpha Error E42 guide.", shard[0]["description"]))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("unrelated_metadata_wording", issues)

    def test_prime_verb_is_not_a_model_but_wrong_catalog_model_is(self):
        temporary, root = self.fixture()
        with temporary:
            models_path = root / "data/hub-model.json"
            models = json.loads(models_path.read_text())
            models.extend([
                {"name": "Prime", "slug": "prime", "profile": {"manufacturer": "Verathon"}},
                {"name": "Beta 2", "slug": "beta-2", "profile": {"manufacturer": "Acme"}},
            ])
            models_path.write_text(json.dumps(models))
            shard_path = root / "data/guides-acme.json"
            record = json.loads(shard_path.read_text())[0]
            page = root / record["url"]
            for description, expected in (
                ("Troubleshoot fluid lines that will not prime.", False),
                ("Troubleshoot Verathon Prime device errors.", True),
                ("Troubleshoot Acme Beta 2 Error E42.", True),
            ):
                record["description"] = description
                shard_path.write_text(json.dumps([record]))
                page.write_text(page.read_text().replace(
                    'content="Acme Alpha Error E42 guide."', f'content="{description}"'))
                issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
                self.assertEqual("unrelated_metadata_wording" in issues, expected)
                page.write_text(page.read_text().replace(
                    f'content="{description}"', 'content="Acme Alpha Error E42 guide."'))

    def test_legitimate_issue_specific_meta_wording_need_not_be_identical(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            page.write_text(page.read_text().replace(
                "Acme Alpha Error E42 guide.",
                "Troubleshooting Acme Alpha E42 failures caused by setup or sensor issues."))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("meta_description_mismatch", issues)

    def test_insert_code_documentation_example_is_not_a_template_marker(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            page.write_text(page.read_text().replace(
                "</body>", "<p>Error code recorded: [Insert code]</p></body>"))
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertNotIn("placeholder_or_template_instruction", issues)

    def test_historical_model_taxonomy_aliases_are_accepted(self):
        temporary, root = self.fixture()
        with temporary:
            manufacturers = json.loads((root / "data/hub-manufacturer.json").read_text())
            manufacturers.append({"name": "Hamilton"})
            (root / "data/hub-manufacturer.json").write_text(json.dumps(manufacturers))
            models = json.loads((root / "data/hub-model.json").read_text())
            models.append({"name": "C3", "slug": "c3",
                           "profile": {"manufacturer": "Hamilton Medical", "assetType": "Monitor"}})
            (root / "data/hub-model.json").write_text(json.dumps(models))
            findings = SiteAuditor(root).audit()["findings"]
            aliases = [x for x in findings if x["issue_type"] == "model_noncanonical_taxonomy_link"]
            self.assertEqual(aliases, [])

    def test_registered_legacy_manufacturer_shard_name_is_accepted(self):
        temporary, root = self.fixture()
        with temporary:
            manufacturer = [{"name": "Senko Medical", "slug": "senko-medical"}]
            (root / "data/hub-manufacturer.json").write_text(json.dumps(manufacturer))
            shard = json.loads((root / "data/guides-acme.json").read_text())
            shard[0]["manufacturer"] = "Senko Medical"
            (root / "data/guides-acme.json").unlink()
            (root / "data/guides-senko.json").write_text(json.dumps(shard))
            (root / "data/guides.json").write_text('["data/guides-senko.json"]')
            issues = [x["issue_type"] for x in SiteAuditor(root).audit()["findings"]]
            self.assertNotIn("wrong_manufacturer_shard", issues)

    def test_invalid_json_and_unregistered_shard_are_reported(self):
        temporary, root = self.fixture()
        with temporary:
            (root / "data/guides-acme.json").write_text("{")
            (root / "data/guides-extra.json").write_text("[]")
            issues = {x["issue_type"] for x in SiteAuditor(root).audit()["findings"]}
            self.assertIn("invalid_json", issues)
            self.assertIn("unregistered_manufacturer_shard", issues)

    def test_markdown_groups_all_severities_and_required_fields(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            page.write_text(page.read_text().replace("<title>", "<title></title><title>"))
            result = SiteAuditor(root).audit()
            report = markdown_report(result)
            for severity in ("Critical", "High", "Medium", "Low"):
                self.assertIn(f"## {severity}", report)
            self.assertIn("Recommended structural correction", report)
            self.assertIn("Counts by manufacturer", report)
            self.assertIn("Unique affected guide pages", report)
            self.assertIn("Unique confirmed defect groups", report)
            self.assertEqual(result["summary"]["uniqueAffectedGuidePages"], 1)

    def test_report_distinguishes_findings_from_page_level_defects(self):
        temporary, root = self.fixture()
        with temporary:
            page = root / "guides/acme-alpha-error-e42.html"
            page.write_text(page.read_text().replace(
                "<h2>Helpful Details to Include</h2>",
                "<h4>Complaint</h4><p>Another complaint.</p>"
                "<h4>Cause</h4><p>Another cause.</p>"
                "<h4>Resolution</h4><p>Another resolution.</p>"
                "<h2>Helpful Details to Include</h2>"), encoding="utf-8")
            result = SiteAuditor(root).audit()
            duplicates = [x for x in result["findings"] if x["issue_type"] == "duplicate_section_heading"]
            self.assertEqual(len(duplicates), 3)
            self.assertEqual(result["summary"]["uniqueAffectedGuidePages"], 1)
            self.assertEqual(result["summary"]["uniqueConfirmedDefectGroups"], 1)
            self.assertEqual(result["summary"]["byClassification"]["confirmed_problem"], 3)

            page.write_text(page.read_text().replace(
                "<title>Acme Alpha - Error E42</title>",
                "<title>Acme Alpha - E42</title>"), encoding="utf-8")
            result = SiteAuditor(root).audit()
            title_finding = next(x for x in result["findings"] if x["issue_type"] == "title_mismatch_html_json")
            self.assertEqual(title_finding["classification"], "review_candidate")
            self.assertEqual(title_finding["severity"], "Low")
            self.assertEqual(result["summary"]["uniqueConfirmedDefectGroups"], 1)

    def test_wrong_numeric_equipment_model_remains_high_priority(self):
        temporary, root = self.fixture()
        with temporary:
            shard_path = root / "data/guides-acme.json"
            record = json.loads(shard_path.read_text())[0]
            record["model"] = "CARESCAPE R860"
            record["title"] = "Acme CARESCAPE R860 - Error E42"
            shard_path.write_text(json.dumps([record]), encoding="utf-8")
            page = root / record["url"]
            page.write_text(page.read_text().replace(
                "<title>Acme Alpha - Error E42</title>",
                "<title>Acme CARESCAPE R850 - Error E42</title>"
            ).replace("<body>", "<body><h1>Acme CARESCAPE R850</h1>"), encoding="utf-8")
            findings = [item for item in SiteAuditor(root).audit()["findings"]
                        if item["issue_type"] == "conflicting_equipment_model_code"]
            self.assertEqual(len(findings), 2)
            self.assertTrue(all(item["severity"] == "High" for item in findings))


if __name__ == "__main__":
    unittest.main()
