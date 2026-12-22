"""Prevent GEM Premier 4000/5000 guides from reverting to Beckman Coulter."""

import json
import re
import unittest
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODEL = "GEM Premier 4000 / 5000 Series"
LEGACY_PREFIX = "guides/beckman-coulter-gem-premier-4000-5000-series-"
WITHDRAWN_TAILS = {
    "sample-aspiration-failure",
    "sensor-cartridge-recognition-errors",
    "automatic-calibration-failures",
    "internal-pump-fluidics-blockages",
    "lis-network-communication-failures",
}
WITHDRAWN = {f"{LEGACY_PREFIX}{tail}.html" for tail in WITHDRAWN_TAILS}


class GemPremierIdentityTests(unittest.TestCase):
    def test_guide_catalog_and_published_identity(self):
        werfen = json.loads((ROOT / "data/guides-werfen.json").read_text(encoding="utf-8"))
        beckman = json.loads((ROOT / "data/guides-beckman-coulter.json").read_text(encoding="utf-8"))
        records = [record for record in werfen if record.get("model") == MODEL]
        self.assertEqual(len(records), 4)
        self.assertFalse(any(record.get("model") == MODEL for record in beckman))

        for record in records:
            with self.subTest(url=record["url"]):
                self.assertEqual(record["manufacturer"], "Werfen")
                self.assertTrue(record["url"].startswith(LEGACY_PREFIX))
                self.assertTrue(record["title"].startswith("Werfen GEM Premier"))
                page = (ROOT / record["url"]).read_text(encoding="utf-8")
                title = unescape(re.search(r"<title>(.*?)</title>", page, re.S | re.I).group(1)).strip()
                h1 = unescape(re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.S | re.I).group(1)).strip()
                self.assertTrue(title.startswith("Werfen GEM Premier"))
                self.assertEqual(h1, f"Werfen {MODEL}")
                self.assertNotIn("Beckman Coulter", page)
                self.assertIn('href="/hub-manufacturer.html?slug=werfen"', page)
                self.assertIn(
                    f'href="https://jaketroubleshoots.com/{record["url"]}"', page
                )

    def test_five_legacy_urls_are_not_public_instructions_or_active_records(self):
        catalog = "".join((ROOT / path).read_text(encoding="utf-8") for path in (
            "data/guides-beckman-coulter.json", "data/guides-werfen.json",
            "data/guide-discovery.json", "data/guide-search-terms.json",
            "sitemap.xml",
        ))
        directory = "".join(path.read_text(encoding="utf-8") for path in
                            (ROOT / "directory").glob("*.html"))
        withdrawn = set(json.loads((ROOT / "data/withdrawn-guides.json").read_text(
            encoding="utf-8")))
        self.assertTrue(WITHDRAWN <= withdrawn)
        for url in WITHDRAWN:
            with self.subTest(url=url):
                page = (ROOT / url).read_text(encoding="utf-8")
                self.assertIn('name="robots" content="noindex,follow"', page)
                self.assertIn("<h1 id=\"page-heading\" tabindex=\"-1\">Werfen GEM Premier", page)
                self.assertIn("temporarily withdrawn", page)
                self.assertIn(f'href="https://jaketroubleshoots.com/{url}"', page)
                self.assertNotIn("Step-by-Step Troubleshooting", page)
                self.assertNotIn(url, catalog)
                self.assertNotIn(url, directory)

    def test_combined_model_hub_points_to_werfen(self):
        hubs = json.loads((ROOT / "data/hub-model.json").read_text(encoding="utf-8"))
        hub = next(item for item in hubs if item.get("slug") == "gem-premier-4000-5000-series")
        self.assertEqual(hub["profile"]["manufacturer"], "Werfen")
        self.assertNotIn("Beckman Coulter", json.dumps(hub))


if __name__ == "__main__":
    unittest.main()
