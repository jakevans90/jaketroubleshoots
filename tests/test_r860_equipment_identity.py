"""Keep the four CARESCAPE R860 guide identity labels aligned with the catalog."""

import json
import re
import unittest
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUIDES = (
    "ge-r860-flow-sensor-error.html",
    "ge-r860-exhalation-valve-failure.html",
    "ge-r860-touchscreen-freezes.html",
    "ge-r860-internal-battery-failure.html",
)


class R860EquipmentIdentityTests(unittest.TestCase):
    def test_published_identity_matches_authoritative_catalog(self):
        catalog = json.loads((ROOT / "data/guides-ge-healthcare.json").read_text(encoding="utf-8"))
        records = {record["url"]: record for record in catalog}

        for filename in GUIDES:
            relative = f"guides/{filename}"
            with self.subTest(guide=relative):
                record = records[relative]
                page = (ROOT / relative).read_text(encoding="utf-8")
                title = unescape(re.search(r"<title>(.*?)</title>", page, re.S | re.I).group(1)).strip()
                h1 = unescape(re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.S | re.I).group(1)).strip()

                self.assertEqual(record["model"], "CARESCAPE R860")
                self.assertEqual(title, record["title"])
                self.assertEqual(h1, f'{record["manufacturer"]} {record["model"]} {record["assetType"]}')
                self.assertNotIn("R850", page)


if __name__ == "__main__":
    unittest.main()
