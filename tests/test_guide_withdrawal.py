"""A withdrawn guide keeps its URL but cannot re-enter active discovery."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_content_directory import DirectoryBuildError, build_outputs as directory_outputs
from build_guide_discovery import build_outputs as discovery_outputs
from guide_status import withdrawn_urls
from withdrawal_notice import validate_notice
from audit_site import SiteAuditor
from generate_sitemap import BASE_URL, sitemap_urls


class GuideWithdrawalTests(unittest.TestCase):
    WITHDRAWN = "guides/example-withdrawn.html"
    ACTIVE = "guides/example-active.html"

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "data").mkdir()
        (self.root / "guides").mkdir()
        self.write_json("data/withdrawn-guides.json", [self.WITHDRAWN])
        self.write_json("data/guides.json", ["data/guides-example.json"])
        self.write_json("data/guides-example.json", [])
        self.write_json("data/preventive-maintenance.json", [])
        self.write_json("data/biomed-basics.json", [])
        for url in (self.ACTIVE, self.WITHDRAWN):
            (self.root / url).write_text("<title>Fixture</title>", encoding="utf-8")

    def write_json(self, relative, value):
        (self.root / relative).write_text(json.dumps(value), encoding="utf-8")

    def guide(self, url):
        return dict(title="Example guide", description="Example", assetType="Monitor",
                    manufacturer="Example", model="Example", url=url, dateAdded="2026-01-01")

    def test_generators_reject_accidental_reregistration(self):
        self.write_json("data/guides-example.json", [self.guide(self.WITHDRAWN)])
        with self.assertRaisesRegex(ValueError, "Withdrawn guide cannot be published"):
            discovery_outputs(self.root)
        with self.assertRaisesRegex(DirectoryBuildError, "Withdrawn guide cannot appear"):
            directory_outputs(self.root)

    def test_notice_remains_accessible_but_is_not_discovered_or_sitemapped(self):
        self.write_json("data/guides-example.json", [self.guide(self.ACTIVE)])
        cards = json.loads(discovery_outputs(self.root)["data/guide-discovery.json"])
        self.assertEqual([card["url"] for card in cards], [self.ACTIVE])
        directory = "\n".join(directory_outputs(self.root).values())
        self.assertIn(self.ACTIVE, directory)
        self.assertNotIn(self.WITHDRAWN, directory)
        self.assertTrue((self.root / self.WITHDRAWN).is_file())
        self.assertIn(f"{BASE_URL}/{self.ACTIVE}", sitemap_urls(self.root))
        self.assertNotIn(f"{BASE_URL}/{self.WITHDRAWN}", sitemap_urls(self.root))

    def test_audit_requires_notice_and_noindex_without_guide_template(self):
        (self.root / self.ACTIVE).unlink()
        (self.root / self.WITHDRAWN).write_text(
            '<title>Withdrawn</title><meta name="robots" content="noindex,follow">'
            '<h1>Temporarily withdrawn</h1>', encoding="utf-8")
        auditor = SiteAuditor(self.root)
        auditor._audit_html()
        self.assertEqual(auditor.findings, [])
        (self.root / self.WITHDRAWN).write_text('<title>Unsafe guide</title>', encoding="utf-8")
        auditor = SiteAuditor(self.root)
        auditor._audit_html()
        self.assertEqual({finding.issue_type for finding in auditor.findings},
                         {"withdrawn_guide_indexable", "withdrawn_guide_notice_missing"})

    def test_invalid_withdrawal_register_fails_closed(self):
        self.write_json("data/withdrawn-guides.json", [self.WITHDRAWN, self.WITHDRAWN])
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate"):
            withdrawn_urls(self.root)

    def test_real_withdrawals_have_notices_and_no_public_catalog_entries(self):
        withdrawn = withdrawn_urls(ROOT)
        self.assertEqual(withdrawn, frozenset({
            "guides/beckman-coulter-gem-premier-4000-5000-series-automatic-calibration-failures.html",
            "guides/beckman-coulter-gem-premier-4000-5000-series-internal-pump-fluidics-blockages.html",
            "guides/beckman-coulter-gem-premier-4000-5000-series-lis-network-communication-failures.html",
            "guides/beckman-coulter-gem-premier-4000-5000-series-sample-aspiration-failure.html",
            "guides/beckman-coulter-gem-premier-4000-5000-series-sensor-cartridge-recognition-errors.html",
            "guides/drager-perseus-bellows-not-cycling.html",
            "guides/ge-aisys-cs2-flow-control-malfunction.html",
            "guides/nihon-kohden-bsm-6000-series-spo2-sensor-errors.html",
            "guides/physio-control-lifepak-12-battery.html",
            "guides/physio-control-lifepak-12-not-charging-to-energy-level.html",
            "guides/physio-control-lifepak-15-touchscreen.html",
            "guides/stryker-intouch-bed-motor-actuator-failure.html",
        }))
        discovery = (ROOT / "data/guide-discovery.json").read_text(encoding="utf-8")
        search = (ROOT / "data/guide-search-terms.json").read_text(encoding="utf-8")
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        for url in withdrawn:
            content = (ROOT / url).read_bytes()
            validate_notice(ROOT, url, content)
            page = content.decode("utf-8")
            self.assertIn('name="robots" content="noindex,follow"', page)
            self.assertIn("temporarily withdrawn", page)
            self.assertNotIn("Step-by-Step Troubleshooting", page)
            self.assertNotIn(url, discovery)
            self.assertNotIn(url, search)
            self.assertNotIn(url, sitemap)


if __name__ == "__main__":
    unittest.main()
