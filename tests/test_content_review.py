"""Focused tests for review states, evidence, publication, and withdrawals."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from check_reviewed_changes import (MAINTENANCE_ATTESTATION, RESTORATION_APPROVAL,
                                    check_changes, controlled, maintenance_record, review_record)
from content_review import APPROVAL, ReviewError, load_approved_review
from withdrawal_notice import (AUTHORIZATION, LEGACY_SHA256,
                               WithdrawalError, record_path as withdrawal_record_path,
                               render_notice, validate_notice)


class ContentReviewTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "data").mkdir()
        (self.root / "guides").mkdir()
        (self.root / "preventive-maintenance").mkdir()
        (self.root / "data/guides.json").write_text('["data/guides-example.json"]', encoding="utf-8")
        self.guide_url = "guides/example-alpha-alarm.html"
        self.pm_url = "preventive-maintenance/example-alpha-pm.html"
        self.meta = {"manufacturer": "Example", "model": "Alpha", "assetType": "Monitor"}
        (self.root / "data/guides-example.json").write_text(
            json.dumps([dict(self.meta, url=self.guide_url)]), encoding="utf-8")
        (self.root / "data/preventive-maintenance.json").write_text(
            json.dumps([dict(self.meta, url=self.pm_url)]), encoding="utf-8")
        (self.root / "data/withdrawn-guides.json").write_text("[]", encoding="utf-8")
        (self.root / self.guide_url).write_text("<h1>Fictional guide fixture</h1>", encoding="utf-8")
        (self.root / self.pm_url).write_text("<h1>Fictional PM fixture</h1>", encoding="utf-8")

    def record(self, relative, *, state="approved", risk="high", source_type="manufacturer"):
        path = self.root / relative
        return {
            "schemaVersion": 1, "contentPath": relative,
            "contentType": "pm-procedure" if relative.startswith("preventive-maintenance/") else "troubleshooting-guide",
            "state": state, "riskLevel": risk,
            "publishedSha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "scope": dict(self.meta, hardware="test fixture", software="not specified", configuration="test fixture"),
            "technicalReviewer": {"name": "Fictional Fixture Reviewer", "qualification": "Test fixture only",
                                  "reviewedAt": "2026-07-27", "approval": APPROVAL},
            "evidence": [{"title": "Fictional fixture document", "publisher": "Example",
                          "revision": "fixture", "pages": "fixture", "url": "https://example.invalid/fixture",
                          "appliesTo": "Alpha", "supports": "Fictional fixture claims",
                          "sourceType": source_type}],
            "unresolvedClaims": [], "ccrBasis": "illustrative",
        }

    def write_record(self, relative, record):
        destination = review_record(self.root, relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(record), encoding="utf-8")

    def test_valid_new_or_revised_guide_and_pm(self):
        self.write_record(self.guide_url, self.record(self.guide_url, risk="moderate"))
        self.write_record(self.pm_url, self.record(self.pm_url))
        self.assertEqual(check_changes(self.root, [self.guide_url, self.pm_url]), [])

    def test_traceable_offline_manufacturer_document_is_accepted(self):
        record = self.record(self.pm_url)
        record["evidence"][0].pop("url")
        record["evidence"][0]["offlineLocator"] = "Facility controlled library / Example Alpha manual / fixture copy"
        self.write_record(self.pm_url, record)
        self.assertEqual(check_changes(self.root, [self.pm_url]), [])

    def test_missing_evidence_and_unapproved_high_risk_block(self):
        record = self.record(self.guide_url)
        record["evidence"] = []
        self.write_record(self.guide_url, record)
        self.assertIn("evidence", check_changes(self.root, [self.guide_url])[0])
        record = self.record(self.guide_url, source_type="institutional")
        self.write_record(self.guide_url, record)
        self.assertIn("manufacturer evidence", check_changes(self.root, [self.guide_url])[0])

    def test_pending_and_withdrawn_drafts_cannot_be_published(self):
        draft = self.root / "draft.md"
        draft.write_text("fictional draft", encoding="utf-8")
        for state in ("draft", "pending_technical_review", "withdrawn"):
            record = self.record(self.guide_url, state=state)
            record["draftSha256"] = hashlib.sha256(draft.read_bytes()).hexdigest()
            draft.with_suffix(".review.json").write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaisesRegex(ReviewError, "cannot enter the active guide catalog"):
                load_approved_review(draft, draft.read_bytes(), self.meta)

    def test_missing_review_or_changed_content_blocks(self):
        self.assertIn("missing human review", check_changes(self.root, [self.guide_url])[0])
        self.assertIn("missing human review", check_changes(self.root, [self.pm_url])[0])
        self.assertIn("missing human review", check_changes(self.root, ["data/guides-example.json"])[0])
        self.assertTrue(controlled("data/withdrawn-guides.json"))
        self.write_record(self.guide_url, self.record(self.guide_url))
        (self.root / self.guide_url).write_text("<h1>Changed fixture</h1>", encoding="utf-8")
        self.assertIn("publishedSha256", check_changes(self.root, [self.guide_url])[0])

    def prepare_withdrawal(self):
        register = self.root / "data/withdrawn-guides.json"
        shard = self.root / "data/guides-example.json"
        page = self.root / self.guide_url
        before = {"data/withdrawn-guides.json": register.read_bytes(),
                  "data/guides-example.json": shard.read_bytes(),
                  self.guide_url: page.read_bytes()}
        record = {"schemaVersion": 1, "action": "withdraw", "contentPath": self.guide_url,
                  "authorization": AUTHORIZATION, "authorizedBy": "Fictional Owner",
                  "authorizedAt": "2026-12-23", "reasonCode": "technical-accuracy",
                  "equipmentName": "Example Alpha", "hubSlug": "example-alpha",
                  "manufacturerDocumentationUrl": "https://example.invalid/alpha"}
        destination = withdrawal_record_path(self.root, self.guide_url)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(record), encoding="utf-8")
        register.write_text(json.dumps([self.guide_url]), encoding="utf-8")
        shard.write_text("[]", encoding="utf-8")
        notice = render_notice(self.guide_url, record)
        page.write_bytes(notice)
        paths = ["data/withdrawn-guides.json", "data/guides-example.json", self.guide_url]
        return before, paths, notice

    def test_legitimate_withdrawal_and_catalog_removal_pass(self):
        before, paths, _ = self.prepare_withdrawal()
        self.assertEqual(check_changes(self.root, paths, base_files=before), [])

    def test_notice_with_former_instructions_fails_even_with_correct_wording(self):
        before, paths, notice = self.prepare_withdrawal()
        (self.root / self.guide_url).write_bytes(
            notice.replace(b"</main>", b"<p>Expected outcome: Restart the device and resume service.</p></main>"))
        self.assertTrue(any("notice differs" in error for error in check_changes(self.root, paths, base_files=before)))
        (self.root / self.guide_url).write_bytes(notice.replace(
            b"</main>", b'<template hidden><p>CCR Cause: bypass the alarm.</p></template></main>'))
        self.assertTrue(any("notice differs" in error for error in check_changes(self.root, paths, base_files=before)))

    def test_new_withdrawal_requires_authorization_and_only_status_catalog_delta(self):
        before, paths, _ = self.prepare_withdrawal()
        withdrawal_record_path(self.root, self.guide_url).unlink()
        self.assertTrue(any("missing withdrawal authorization" in error for error in
                            check_changes(self.root, paths, base_files=before)))
        # A catalog rewrite cannot be smuggled into a safety withdrawal.
        (self.root / "data/guides-example.json").write_text(
            json.dumps([dict(self.meta, url="guides/unrelated.html")]), encoding="utf-8")
        self.assertTrue(any("missing human review" in error for error in
                            check_changes(self.root, paths, base_files=before)))

    def test_unauthorized_register_removal_and_restoration_fail(self):
        _, _, notice = self.prepare_withdrawal()
        register = self.root / "data/withdrawn-guides.json"
        prior = register.read_bytes()
        register.write_text("[]", encoding="utf-8")
        errors = check_changes(self.root, ["data/withdrawn-guides.json"],
                               base_files={"data/withdrawn-guides.json": prior})
        self.assertTrue(any("restoration must replace" in error for error in errors))
        page = self.root / self.guide_url
        page.write_text("<main><h2>Step-by-Step Troubleshooting</h2><p>Example only.</p></main>", encoding="utf-8")
        (self.root / "data/guides-example.json").write_text(
            json.dumps([dict(self.meta, url=self.guide_url)]), encoding="utf-8")
        errors = check_changes(self.root, ["data/withdrawn-guides.json", self.guide_url],
                               base_files={"data/withdrawn-guides.json": prior, self.guide_url: notice})
        self.assertTrue(any("missing human review" in error for error in errors))

    def test_restoration_requires_new_high_risk_model_specific_approval(self):
        _, _, notice = self.prepare_withdrawal()
        register = self.root / "data/withdrawn-guides.json"
        prior = register.read_bytes()
        register.write_text("[]", encoding="utf-8")
        (self.root / "data/guides-example.json").write_text(
            json.dumps([dict(self.meta, url=self.guide_url)]), encoding="utf-8")
        page = self.root / self.guide_url
        page.write_text("<main><h2>Step-by-Step Troubleshooting</h2><p>Fictional fixture only.</p></main>", encoding="utf-8")
        record = self.record(self.guide_url)
        record.update(restoresWithdrawnUrl=self.guide_url, restorationApproval=RESTORATION_APPROVAL,
                      withdrawnNoticeSha256=hashlib.sha256(notice).hexdigest())
        self.write_record(self.guide_url, record)
        self.assertEqual(check_changes(self.root, ["data/withdrawn-guides.json", self.guide_url],
                         base_files={"data/withdrawn-guides.json": prior, self.guide_url: notice}), [])

    def test_nontechnical_maintenance_requires_identical_protected_content(self):
        page = self.root / self.guide_url
        original = (b'<link rel="stylesheet" href="../style.css?v=1">'
                    b'<a class="skip-link" href="#main">Skip</a>'
                    b'<header><nav><a href="../guides.html">Guides</a></nav></header>'
                    b'<main id="main"><h2>Safety</h2><p>Preserve the fixture instruction.</p></main>'
                    b'<footer><p>Contact</p></footer>')
        updated = original.replace(b'v=1', b'v=2').replace(b'>Guides<', b'>All Guides<')
        page.write_bytes(updated)
        record = {"schemaVersion": 1, "kind": "nontechnical-maintenance", "contentPath": self.guide_url,
                  "scope": "site-chrome", "baseSha256": hashlib.sha256(original).hexdigest(),
                  "publishedSha256": hashlib.sha256(updated).hexdigest(),
                  "maintainer": {"name": "Fictional Maintainer", "reviewedAt": "2026-12-23",
                                 "attestation": MAINTENANCE_ATTESTATION}}
        destination = maintenance_record(self.root, self.guide_url)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(record), encoding="utf-8")
        self.assertEqual(check_changes(self.root, [self.guide_url], base_files={self.guide_url: original}), [])
        disguised = updated.replace(b"Preserve the fixture instruction.", b"Change the fixture instruction.")
        page.write_bytes(disguised)
        record["publishedSha256"] = hashlib.sha256(disguised).hexdigest()
        destination.write_text(json.dumps(record), encoding="utf-8")
        self.assertTrue(any("protected content" in error for error in
                            check_changes(self.root, [self.guide_url], base_files={self.guide_url: original})))
        disguised_chrome = updated.replace(b"</nav>", b"<span>Restart therapy without testing.</span></nav>")
        page.write_bytes(disguised_chrome)
        record["publishedSha256"] = hashlib.sha256(disguised_chrome).hexdigest()
        destination.write_text(json.dumps(record), encoding="utf-8")
        self.assertTrue(any("protected content" in error for error in
                            check_changes(self.root, [self.guide_url], base_files={self.guide_url: original})))

    def test_unrelated_hiring_pulse_change_is_outside_technical_gate(self):
        self.assertFalse(controlled("data/htm-hiring-pulse/postings.json"))
        self.assertEqual(check_changes(self.root, []), [])

    def test_preserved_withdrawal_notices_survive_checkout_line_endings(self):
        for url in LEGACY_SHA256:
            with self.subTest(url=url):
                content = (ROOT / url).read_bytes().replace(b"\r\n", b"\n")
                validate_notice(ROOT, url, content)
                validate_notice(ROOT, url, content.replace(b"\n", b"\r\n"))
                with self.assertRaises(WithdrawalError):
                    validate_notice(ROOT, url, content + b"<p>Disputed instruction</p>")


if __name__ == "__main__":
    unittest.main()
