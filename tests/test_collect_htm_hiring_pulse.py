import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import MagicMock, patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("collect_htm_hiring_pulse", ROOT / "tools" / "collect_htm_hiring_pulse.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def source(adapter):
    base = {
        "id": "example-careers",
        "enabled": True,
        "employer": {"name": "Example", "employerType": "oem", "careerUrl": "https://example.test/jobs", "websiteUrl": "https://example.test"},
        "adapter": adapter,
        "queries": ["biomedical"],
        "relevancePatterns": [r"\bbiomed(?:ical)?\b"],
        "roleOverrides": [],
        "adapterConfig": {
            "publicBaseUrl": "https://example.test",
            "publicSitePath": "/en-US/jobs",
            "robotsUrl": "https://example.test/robots.txt",
            "pageSize": 20,
            "maxResultsPerQuery": 100,
        },
    }
    if adapter == "workday":
        base["adapterConfig"]["apiUrl"] = "https://example.test/wday/jobs"
    elif adapter == "phenom":
        base["adapterConfig"].update({"searchUrl": "https://example.test/search", "jobIdentifierField": "jobId", "queryParameter": "keywords"})
    elif adapter == "icims":
        base["adapterConfig"].update({"apiUrl": "https://example.test/api/jobs", "queryParameter": "keywords", "pageParameter": "page"})
    else:
        base["adapterConfig"].update({
            "searchUrl": "https://example.test/search-jobs",
            "resultsUrl": "https://example.test/search-jobs/results",
            "organizationId": "12345",
        })
    return base


class CollectorTests(unittest.TestCase):
    def test_rate_limit_retry_honors_bounded_retry_after(self):
        error = HTTPError("https://example.test/jobs", 429, "Too Many Requests", {"Retry-After": "7"}, None)
        long_error = HTTPError("https://example.test/jobs", 429, "Too Many Requests", {"Retry-After": "120"}, None)
        try:
            self.assertEqual(7.0, MODULE.retry_delay(error, 0))
            self.assertEqual(30.0, MODULE.retry_delay(long_error, 0))
        finally:
            error.close()
            long_error.close()

    def test_browser_challenge_stops_robots_check_without_retry(self):
        src = source("workday")
        url = src["adapterConfig"]["robotsUrl"]
        for status in (200, 403, 429):
            with self.subTest(status=status):
                headers = {"cf-mitigated": "challenge"}
                response = MagicMock()
                response.__enter__.return_value = response
                response.status = status
                response.headers = headers
                outcomes = {} if status == 200 else {
                    "side_effect": HTTPError(url, status, "Blocked", headers, None)
                }
                with patch.object(MODULE, "urlopen", return_value=response, **outcomes) as fetch, patch.object(MODULE.time, "sleep") as sleep:
                    with self.assertRaisesRegex(MODULE.CollectionError, "Browser challenge.*not retried"):
                        MODULE.ensure_robots_allowed(src, timeout=1)
                fetch.assert_called_once()
                sleep.assert_not_called()
                response.read.assert_not_called()

    def test_ordinary_rate_limit_still_retries(self):
        url = "https://example.test/robots.txt"
        response = MagicMock()
        response.__enter__.return_value = response
        response.status = 200
        response.headers = {}
        response.read.return_value = b"User-agent: *"
        rate_limit = HTTPError(url, 429, "Too Many Requests", {"Retry-After": "2"}, None)
        with patch.object(MODULE, "urlopen", side_effect=[rate_limit, response]) as fetch, patch.object(MODULE.time, "sleep") as sleep:
            self.assertEqual(b"User-agent: *", MODULE.request_bytes(url, timeout=1))
        self.assertEqual(2, fetch.call_count)
        sleep.assert_called_once_with(2)

    def test_live_source_configuration_is_valid(self):
        config = json.loads((ROOT / MODULE.CONFIG_PATH).read_text(encoding="utf-8"))
        self.assertEqual([], MODULE.validate_config(config))
        self.assertEqual(45, len(config["sources"]))
        expected_expansion = {
            "bd-careers", "abbott-careers", "danaher-careers", "iqvia-medtech-careers",
            "allina-health-careers", "houston-methodist-careers", "uams-health-careers",
            "halifax-health-careers", "brown-health-careers", "cape-fear-valley-careers",
            "trinity-health-careers", "adventhealth-careers", "commonspirit-health-careers",
            "intermountain-health-careers", "advocate-health-careers",
            "johns-hopkins-medicine-careers", "mayo-clinic-careers",
            "kaiser-permanente-careers", "tenet-healthcare-careers",
            "united-health-services-careers", "memorial-healthcare-system-careers",
            "st-lukes-university-health-network-careers", "newyork-presbyterian-careers",
            "yale-new-haven-health-careers", "mount-sinai-health-system-careers",
            "university-of-maryland-medical-system-careers", "baylor-scott-white-health-careers",
            "duke-health-careers", "siemens-healthineers-careers",
            "stryker-careers", "baxter-careers",
            "sanford-health-careers", "ou-health-careers",
        }
        self.assertTrue(expected_expansion.issubset({item["id"] for item in config["sources"]}))

    def test_hospital_title_rules_accept_htm_roles_and_reject_false_positives(self):
        config = json.loads((ROOT / MODULE.CONFIG_PATH).read_text(encoding="utf-8"))
        cleveland = next(item for item in config["sources"] if item["id"] == "cleveland-clinic-careers")
        self.assertTrue(MODULE.relevant_title(cleveland, "CE Technician II"))
        self.assertTrue(MODULE.relevant_title(cleveland, "Clinical Engineering Technician II"))
        self.assertTrue(MODULE.relevant_title(cleveland, "Biomedical Equipment Technician"))
        self.assertFalse(MODULE.relevant_title(cleveland, "Research Biomedical Engineer"))
        self.assertFalse(MODULE.relevant_title(cleveland, "Facilities Engineering Technician"))
        self.assertFalse(MODULE.relevant_title(cleveland, "Patient Care Equipment Technician"))

    def test_phenom_ddo_parser_reads_embedded_jobs(self):
        payload = {"eagerLoadRefineSearch": {"status": 200, "hits": 1, "totalHits": 1, "data": {"jobs": [{"jobId": "R1"}]}}}
        html = "<script>window.x = 1; phApp.ddo = " + json.dumps(payload) + "; window.y = 2;</script>"
        jobs, hits, total = MODULE.phenom_page_data(html)
        self.assertEqual([{"jobId": "R1"}], jobs)
        self.assertEqual((1, 1), (hits, total))

    def test_phenom_keyword_search_omits_sort_parameter(self):
        configured = source("phenom")
        configured["adapterConfig"]["queryParameter"] = "keywords"
        urls = []
        payload = {"eagerLoadRefineSearch": {"status": 200, "hits": 1, "totalHits": 1, "data": {"jobs": [{
            "jobId": "R1", "title": "Biomedical Equipment Technician", "cityState": "Dallas, Texas", "country": "United States"
        }]}}}

        def fake_get(url, timeout):
            urls.append(url)
            return "<script>phApp.ddo = " + json.dumps(payload) + ";</script>"

        result = MODULE.collect_phenom(configured, "2026-11-25T12:00:00Z", 10, get=fake_get)
        self.assertTrue(result.complete)
        self.assertEqual(1, len(result.postings))
        self.assertIn("keywords=biomedical", urls[0])
        self.assertNotIn("s=1", urls[0])

    def test_phenom_overlapping_pages_disable_complete_snapshot(self):
        configured = source("phenom")
        configured["adapterConfig"]["pageSize"] = 2
        pages = [
            [
                {"jobId": "R1", "title": "Biomedical Equipment Technician", "cityState": "Dallas, Texas", "country": "United States"},
                {"jobId": "R2", "title": "Biomedical Equipment Technician II", "cityState": "Austin, Texas", "country": "United States"},
            ],
            [
                {"jobId": "R2", "title": "Biomedical Equipment Technician II", "cityState": "Austin, Texas", "country": "United States"},
                {"jobId": "R3", "title": "Biomedical Equipment Technician III", "cityState": "Houston, Texas", "country": "United States"},
            ],
        ]

        def fake_get(url, timeout):
            jobs = pages.pop(0)
            payload = {"eagerLoadRefineSearch": {"status": 200, "hits": 2, "totalHits": 4, "data": {"jobs": jobs}}}
            return "<script>phApp.ddo = " + json.dumps(payload) + ";</script>"

        result = MODULE.collect_phenom(configured, "2026-12-01T12:00:00Z", 10, get=fake_get)
        self.assertFalse(result.complete)
        self.assertEqual(4, result.scanned)
        self.assertEqual(3, len(result.postings))

    def test_talentbrew_parser_reads_cards_and_pagination(self):
        html = """
        <section id="search-results" data-total-job-results="1" data-total-pages="1"
          data-current-page="1" data-records-per-page="11">
          <a class="search-results-list__job-link" href="/job/austin/bmet/35300/987" data-job-id="987">
            Biomedical Equipment Technician II
          </a>
          <li class="search-results-list__item job-location">Austin, TX</li>
        </section>
        """
        jobs, meta = MODULE.talentbrew_page_data(html)
        self.assertEqual({"total": 1, "totalPages": 1, "currentPage": 1, "pageSize": 11}, meta)
        self.assertEqual("Biomedical Equipment Technician II", jobs[0]["title"])
        self.assertEqual("Austin, TX", jobs[0]["location"])

    def test_talentbrew_parser_reads_modern_radancy_cards(self):
        html = """
        <section id="search-results" data-total-job-results="1" data-total-pages="1"
          data-current-page="1" data-records-per-page="15">
          <li class="search-results-list-item">
            <a href="/job/rochester/htm-tech/33647/123" data-job-id="123">
              <span class="job-title">HTM Tech Specialist I</span>
              <span class="job-location">Rochester, Minnesota</span>
            </a>
          </li>
        </section>
        """
        jobs, meta = MODULE.talentbrew_page_data(html)
        self.assertEqual(1, meta["total"])
        self.assertEqual("HTM Tech Specialist I", jobs[0]["title"])
        self.assertEqual("Rochester, Minnesota", jobs[0]["location"])

        fragment_jobs, fragment_meta = MODULE.talentbrew_fragment_data(
            '<li class="search-results-list-item"><a href="/job/x" data-job-id="456">'
            '<span class="job-title">Biomedical Equipment Technician</span>'
            '<span class="job-location">Phoenix, Arizona</span></a></li>'
        )
        self.assertEqual({}, fragment_meta)
        self.assertEqual("456", fragment_jobs[0]["jobId"])

    def test_hopkins_parser_reads_static_result_cards(self):
        html = """
        <h2>Found <strong>1</strong> job at Johns Hopkins Medicine</h2>
        <div class="results-content" id="job-list-section">
          <div><a href="/job/104467/biomedical-equipment-technician-ii/"><h3>Biomedical Equipment Technician II</h3></a>
          <dl><span class="job-ref"><dt>Requisition #:</dt><dd>682424</dd></span>
          <span class="location"><dt>Location:</dt><dd>Johns Hopkins Health System, Baltimore, MD 21201</dd></span>
          <span class="employment_type"><dt>Employment Type:</dt><dd>Full Time</dd></span></dl></div>
        </div>
        """
        jobs, total = MODULE.hopkins_page_data(html)
        self.assertEqual(1, total)
        self.assertEqual("682424", jobs[0]["jobId"])
        self.assertEqual("Biomedical Equipment Technician II", jobs[0]["title"])

    def test_talentbrew_collection_paginates_filters_and_deduplicates(self):
        configured = source("talentbrew")
        first = """
        <section id="search-results" data-total-job-results="2" data-total-pages="2"
          data-current-page="1" data-records-per-page="1">
          <a class="search-results-list__job-link" href="/job/austin/bmet/35300/1" data-job-id="1">Biomedical Technician I</a>
          <li class="job-location">Austin, TX</li>
        </section>
        """
        second = """
        <section id="search-results" data-total-job-results="2" data-total-pages="2"
          data-current-page="2" data-records-per-page="1">
          <a class="search-results-list__job-link" href="/job/austin/nurse/35300/2" data-job-id="2">Registered Nurse</a>
          <li class="job-location">Austin, TX</li>
        </section>
        """

        result = MODULE.collect_talentbrew(
            configured, "2026-11-13T12:00:00Z", 10,
            get=lambda url, timeout: first,
            get_object=lambda url, timeout: {"results": second},
        )
        self.assertTrue(result.complete)
        self.assertEqual(2, result.scanned)
        self.assertEqual(1, len(result.postings))
        self.assertEqual("https://example.test/job/austin/bmet/35300/1", result.postings[0]["url"])

    def test_new_source_closure_guard_overrides_complete_snapshot_confirmation(self):
        configured = source("workday")
        result = MODULE.CollectionResult("example-careers", [], 0, True, {})
        self.assertTrue(MODULE.missing_jobs_may_close(configured, result, True))
        configured["adapterConfig"]["guardClosures"] = True
        self.assertFalse(MODULE.missing_jobs_may_close(configured, result, True))

    def test_workday_collection_paginates_filters_and_deduplicates(self):
        configured = source("workday")
        responses = [
            {"total": 2, "jobPostings": [
                {"title": "Biomedical Equipment Technician II", "externalPath": "/job/Pittsburgh-PA/BMET_R100", "locationsText": "Pittsburgh, PA", "postedOn": "Posted 2 Days Ago"},
                {"title": "Software Developer", "externalPath": "/job/Pittsburgh-PA/Developer_R200", "locationsText": "Pittsburgh, PA", "postedOn": "Posted Today"},
            ]}
        ]

        def fake_post(url, payload, timeout):
            return responses.pop(0)

        result = MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)
        self.assertTrue(result.complete)
        self.assertEqual(2, result.scanned)
        self.assertEqual(1, len(result.postings))
        self.assertEqual("2026-10-18", result.postings[0]["postedDate"])
        self.assertEqual("PA", result.postings[0]["location"]["state"])

    def test_workday_foreign_remote_is_rejected_without_rejecting_us_place_names(self):
        configured = source("workday")
        foreign = MODULE.workday_record(configured, {
            "title": "Biomedical Field Service Technician",
            "externalPath": "/job/United-Kingdom---Remote/Technician_R101",
            "locationsText": "GBR - Remote",
        }, "2026-10-20T12:00:00Z")
        maine = MODULE.workday_record(configured, {
            "title": "Biomedical Field Service Technician",
            "externalPath": "/job/Norway-Maine-United-States/Technician_R102",
            "locationsText": "Norway, ME",
        }, "2026-10-20T12:00:00Z")
        self.assertIsNone(foreign)
        self.assertIsNotNone(maine)
        self.assertEqual("ME", maine["location"]["state"])

    def test_phenom_record_uses_exact_posted_date_and_us_location(self):
        configured = source("phenom")
        record = MODULE.phenom_record(configured, {
            "jobId": "R300",
            "title": "Biomedical Technician",
            "cityState": "Boston, Massachusetts",
            "country": "United States of America",
            "postedDate": "2026-10-19T00:00:00.000+0000",
            "descriptionTeaser_first200": "Maintains medical equipment.",
        }, "2026-10-20T12:00:00Z")
        self.assertIsNotNone(record)
        self.assertEqual("MA", record["location"]["state"])
        self.assertEqual("2026-10-19", record["postedDate"])
        self.assertEqual("https://example.test/en-US/jobs/job/R300/biomedical-technician", record["url"])

    def test_zero_relevant_results_are_rejected(self):
        configured = source("workday")

        def fake_post(url, payload, timeout):
            return {"total": 1, "jobPostings": [{
                "title": "Software Developer", "externalPath": "/job/Austin-TX/Developer_R400", "locationsText": "Austin, TX"
            }]}

        with self.assertRaisesRegex(MODULE.CollectionError, "zero relevant US jobs"):
            MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)

    def test_explicit_empty_snapshot_is_allowed_for_new_narrow_sources(self):
        configured = source("workday")
        configured["adapterConfig"]["allowEmptySnapshot"] = True

        def fake_post(url, payload, timeout):
            return {"total": 0, "jobPostings": []}

        result = MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)
        self.assertTrue(result.complete)
        self.assertEqual([], result.postings)

    def test_icims_collection_normalizes_and_filters_postings(self):
        configured = source("icims")
        configured["queries"] = ["biomed tech"]

        def fake_get(url, timeout):
            self.assertIn("keywords=biomed+tech", url)
            self.assertIn("page=1", url)
            return {
                "totalCount": 2,
                "jobs": [
                    {"data": {
                        "req_id": "R700",
                        "title": "Biomedical Equipment Technician II",
                        "city": "New Haven",
                        "state": "Connecticut",
                        "country_code": "US",
                        "posted_date": "2026-11-16T00:00:00Z",
                        "tags4": ["Full time"],
                        "meta_data": {"canonical_url": "https://example.test/jobs/R700"},
                    }},
                    {"data": {
                        "req_id": "R701",
                        "title": "Research Scientist",
                        "city": "New Haven",
                        "state": "Connecticut",
                        "country_code": "US",
                    }},
                ],
            }

        result = MODULE.collect_icims(configured, "2026-11-17T19:00:00Z", 10, get_object=fake_get)
        self.assertTrue(result.complete)
        self.assertEqual(2, result.scanned)
        self.assertEqual(1, len(result.postings))
        self.assertEqual("CT", result.postings[0]["location"]["state"])
        self.assertEqual("2026-11-16", result.postings[0]["postedDate"])
        self.assertEqual("https://example.test/jobs/R700", result.postings[0]["url"])

    def test_live_total_change_keeps_partial_results_but_disables_closure(self):
        configured = source("workday")
        configured["adapterConfig"]["pageSize"] = 1
        responses = [
            {"total": 2, "jobPostings": [{"title": "Biomedical Technician I", "externalPath": "/job/Austin-TX/Tech_R1", "locationsText": "Austin, TX"}]},
            {"total": 1, "jobPostings": []},
        ]

        def fake_post(url, payload, timeout):
            return responses.pop(0)

        result = MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)
        self.assertFalse(result.complete)
        self.assertEqual(1, len(result.postings))

    def test_duplicate_jobs_across_pages_disable_complete_snapshot(self):
        configured = source("workday")
        configured["adapterConfig"]["pageSize"] = 1
        job = {"title": "Biomedical Technician I", "externalPath": "/job/Austin-TX/Tech_R1", "locationsText": "Austin, TX"}
        responses = [
            {"total": 2, "jobPostings": [job]},
            {"total": 2, "jobPostings": [job]},
        ]

        def fake_post(url, payload, timeout):
            return responses.pop(0)

        result = MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)
        self.assertFalse(result.complete)
        self.assertEqual(1, len(result.postings))

    def test_partially_overlapping_workday_pages_disable_complete_snapshot(self):
        configured = source("workday")
        configured["adapterConfig"]["pageSize"] = 2
        def job(identifier):
            return {
                "title": "Biomedical Technician I",
                "externalPath": f"/job/Austin-TX/Tech_{identifier}",
                "locationsText": "Austin, TX",
            }
        responses = [
            {"total": 4, "jobPostings": [job("R1"), job("R2")]},
            {"total": 4, "jobPostings": [job("R2"), job("R3")]},
        ]

        def fake_post(url, payload, timeout):
            return responses.pop(0)

        result = MODULE.collect_workday(configured, "2026-12-01T12:00:00Z", 10, post=fake_post)
        self.assertFalse(result.complete)
        self.assertEqual(3, len(result.postings))

    def test_multi_location_duplicate_on_one_page_deduplicates_without_faking_pagination_failure(self):
        configured = source("workday")
        job = {"title": "Biomedical Technician I", "externalPath": "/job/Austin-TX/Tech_R1", "locationsText": "Austin, TX"}

        def fake_post(url, payload, timeout):
            return {"total": 2, "jobPostings": [job, {**job, "locationsText": "Dallas, TX"}]}

        result = MODULE.collect_workday(configured, "2026-10-20T12:00:00Z", 10, post=fake_post)
        self.assertTrue(result.complete)
        self.assertEqual(2, result.scanned)
        self.assertEqual(1, len(result.postings))

    def test_dry_run_does_not_write_authoritative_data(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            destination = root / MODULE.pulse.DATA_DIR
            destination.mkdir(parents=True)
            for filename in MODULE.pulse.FILES.values():
                (destination / filename).write_bytes((ROOT / MODULE.pulse.DATA_DIR / filename).read_bytes())
            (root / MODULE.CONFIG_PATH).write_bytes((ROOT / MODULE.CONFIG_PATH).read_bytes())
            before = {name: (destination / name).read_bytes() for name in MODULE.pulse.FILES.values()}
            store = MODULE.pulse.load_store(root)
            posting = {
                "employer": {"name": "Example", "employerType": "oem"},
                "title": "Biomedical Equipment Technician",
                "location": {"text": "Austin, TX", "city": "Austin", "state": "TX", "country": "US", "remote": False},
                "url": "https://example.test/job/R500/biomedical-equipment-technician",
                "sourcePostingId": "R500",
            }
            MODULE.pulse.upsert_records(store, [posting], "example-careers", "2026-10-20T12:00:00Z", False)
            MODULE.pulse.save_store(root, store, {"employers", "postings", "observations"}, dry_run=True)
            after = {name: (destination / name).read_bytes() for name in MODULE.pulse.FILES.values()}
            self.assertEqual(before, after)

    def test_reclassify_updates_existing_configured_posting(self):
        configured = source("phenom")
        configured["relevancePatterns"] = ["service manager"]
        store = {
            "taxonomy": {"categories": [
                {"id": "leadership", "label": "Leadership", "description": "", "titlePatterns": ["service manager"]},
                {"id": "other-htm", "label": "Other", "description": "", "titlePatterns": []},
            ]},
            "postings": {"records": [{"source": "example-careers", "title": "Technical Service Manager", "role_category_id": "other-htm", "updated_at": "2026-10-01T00:00:00Z"}]},
        }
        changed = MODULE.reclassify_configured_postings(store, {"sources": [configured]}, "2026-10-21T12:00:00Z")
        self.assertEqual(1, changed)
        self.assertEqual("leadership", store["postings"]["records"][0]["role_category_id"])

    def test_reclassify_closes_existing_non_us_workday_posting(self):
        configured = source("workday")
        store = {
            "taxonomy": {"categories": [{"id": "other-htm", "label": "Other", "description": "", "titlePatterns": []}]},
            "postings": {"records": [{
                "source": "example-careers", "title": "Biomedical Field Service Technician",
                "role_category_id": "other-htm", "status": "active", "closed_at": None,
                "canonical_url": "https://example.test/en-US/jobs/job/Canada---Remote/Technician_R1",
                "location": {"text": "Canada - Remote"}, "updated_at": "2026-10-01T00:00:00Z",
            }]},
        }
        changed = MODULE.reclassify_configured_postings(store, {"sources": [configured]}, "2026-10-21T12:00:00Z")
        self.assertEqual(1, changed)
        self.assertEqual("closed", store["postings"]["records"][0]["status"])
        self.assertEqual("2026-10-21T12:00:00Z", store["postings"]["records"][0]["closed_at"])


if __name__ == "__main__":
    unittest.main()
