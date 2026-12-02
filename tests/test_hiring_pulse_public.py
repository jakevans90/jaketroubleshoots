import copy
import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_hiring_pulse_public", ROOT / "tools" / "build_hiring_pulse_public.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


class HiringPulsePublicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.store = MODULE.pulse.load_store(ROOT)
        cls.source_config = MODULE.pulse.load_json(ROOT / MODULE.SOURCE_CONFIG_PATH)

    def test_snapshot_aggregations_match_active_source_records(self):
        snapshot = MODULE.build_public_snapshot(copy.deepcopy(self.store), copy.deepcopy(self.source_config))
        active = [item for item in self.store["postings"]["records"] if item["status"] == "active"]
        self.assertEqual(len(active), snapshot["summary"]["activePostings"])
        self.assertEqual(len(active), snapshot["summary"]["trackedPostings"])
        self.assertEqual(
            snapshot["summary"]["recentlyObservedPostings"],
            sum(item["freshness"] == "recent" for item in snapshot["postings"]),
        )
        self.assertEqual(
            snapshot["summary"]["agingPostings"],
            sum(item["freshness"] == "aging" for item in snapshot["postings"]),
        )
        self.assertEqual(len({item["employer_id"] for item in active}), snapshot["summary"]["employersRepresented"])
        self.assertEqual(len({item["state"] for item in snapshot["postings"] if item["state"]}), snapshot["summary"]["statesRepresented"])
        self.assertEqual(len({item["role_category_id"] for item in active}), snapshot["summary"]["roleCategoriesRepresented"])
        self.assertEqual(len(active), sum(item["activePostings"] for item in snapshot["breakdowns"]["roles"]))
        self.assertEqual(len(active), sum(item["activePostings"] for item in snapshot["breakdowns"]["employers"]))
        self.assertEqual(len(active), sum(item["activePostings"] for item in snapshot["breakdowns"]["employerTypes"]))
        self.assertTrue(all(item["employerTypeLabel"] for item in snapshot["postings"]))
        self.assertEqual(len(self.source_config["sources"]), snapshot["sourceHealth"]["trackedSources"])
        self.assertEqual(snapshot["sourceHealth"]["trackedSources"], len(snapshot["sourceHealth"]["sources"]))

    def test_source_health_exposes_guardrails_without_private_data(self):
        snapshot = MODULE.build_public_snapshot(copy.deepcopy(self.store), copy.deepcopy(self.source_config))
        health = snapshot["sourceHealth"]
        self.assertGreater(health["trackedSources"], 0)
        self.assertEqual(
            health["trackedSources"],
            health["activeSources"] + health["guardedSources"] + health["failedSources"] + health["notStartedSources"],
        )
        rendered = MODULE.render_static_summary(snapshot)
        self.assertIn("Source health:", rendered)
        self.assertIn("cannot close missing jobs", rendered)
        self.assertIn('<details class="jobs-pulse-methodology">', rendered)
        self.assertIn("About this data and source coverage", rendered)

    def test_current_openings_appear_before_state_browser(self):
        page = (ROOT / MODULE.PAGE_PATH).read_text(encoding="utf-8")
        self.assertLess(page.index('class="jobs-openings"'), page.index('class="jobs-map-panel"'))
        self.assertIn('id="pulse-aging"', page)

    def test_public_records_are_unique_canonical_and_omit_descriptions(self):
        postings = MODULE.build_public_snapshot(copy.deepcopy(self.store))["postings"]
        self.assertEqual(len(postings), len({item["id"] for item in postings}))
        self.assertEqual(len(postings), len({item["url"] for item in postings}))
        self.assertTrue(all(item["url"].startswith("https://") for item in postings))
        self.assertTrue(all("description" not in item and "description_snippet" not in item for item in postings))
        self.assertTrue(all(item["lastObserved"] for item in postings))
        self.assertTrue(all(item["freshness"] in {"recent", "retained", "aging"} for item in postings))

    def test_known_wvu_facilities_supply_a_state_without_guessing_other_locations(self):
        loc = {"text": "2 Locations", "country": "US", "state": None, "remote": False}
        site = "https://wvumedicine.wd1.myworkdayjobs.com/en-US/WVUH/job/"
        for facility, expected in [("Berkeley-Medical-Center-BMC", "Martinsburg, WV"),
                                   ("Ruby-Memorial-Hospital-WVUH", "Morgantown, WV")]:
            url = site + facility + "/Biomed-Tech_JR10001"
            self.assertEqual(MODULE.public_location(loc, url), (expected + " · 2 Locations", "WV"))
            self.assertEqual(MODULE.public_location({**loc, "state": "PA"}, url), ("2 Locations", "PA"))
            self.assertEqual(MODULE.public_location({**loc, "remote": True}, url), ("2 Locations", None))
        self.assertEqual(MODULE.public_location(loc, site + "Unknown-Facility/Biomed-Tech_JR1"), ("2 Locations", None))
        self.assertEqual(MODULE.public_location(loc, "https://example.com/en-US/WVUH/job/Berkeley-Medical-Center-BMC/JR1"), ("2 Locations", None))

    def test_optional_salary_and_dates_may_be_missing(self):
        snapshot = MODULE.build_public_snapshot(copy.deepcopy(self.store))
        sample = snapshot["postings"][0]
        self.assertIn("salary", sample)
        self.assertIn("postedDate", sample)
        self.assertIn("firstObserved", sample)
        self.assertIn("lastObserved", sample)
        self.assertIsNotNone(sample["firstObserved"])

    def test_freshness_thresholds_are_deterministic(self):
        reference = MODULE._parse_timestamp("2026-11-24T12:00:00Z")
        self.assertEqual("recent", MODULE._freshness_status("2026-11-17T12:00:00Z", reference))
        self.assertEqual("retained", MODULE._freshness_status("2026-11-10T12:00:00Z", reference))
        self.assertEqual("aging", MODULE._freshness_status("2026-10-24T11:59:59Z", reference))

    def test_empty_active_data_uses_unavailable_fallback_without_zero_cards(self):
        store = copy.deepcopy(self.store)
        for posting in store["postings"]["records"]:
            posting["status"] = "closed"
            posting["closed_at"] = posting["last_seen"]
        snapshot = MODULE.build_public_snapshot(store)
        self.assertEqual("unavailable", snapshot["availability"])
        self.assertIsNone(snapshot["summary"])
        rendered = MODULE.render_static_summary(snapshot)
        self.assertIn("temporarily unavailable", rendered)
        self.assertNotIn(">0<", rendered)
        home_rendered = MODULE.render_homepage_summary(snapshot)
        self.assertIn("temporarily unavailable", home_rendered)
        self.assertNotIn(">0<", home_rendered)

    def test_homepage_summary_uses_public_snapshot_metrics(self):
        snapshot = MODULE.build_public_snapshot(copy.deepcopy(self.store))
        rendered = MODULE.render_homepage_summary(snapshot)
        summary = snapshot["summary"]
        self.assertIn(f'>{summary["recentlyObservedPostings"]:,}<', rendered)
        self.assertIn(f'>{summary["employersRepresented"]:,}<', rendered)
        self.assertIn(f'>{summary["statesRepresented"]:,}<', rendered)
        self.assertIn('id="home-hiring-pulse-status"', rendered)

    def test_invalid_canonical_url_is_rejected(self):
        store = copy.deepcopy(self.store)
        active = next(item for item in store["postings"]["records"] if item["status"] == "active")
        active["canonical_url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            MODULE.build_public_snapshot(store)

    def test_generated_files_are_current(self):
        self.assertTrue(MODULE.build(ROOT, check=True))


if __name__ == "__main__":
    unittest.main()
