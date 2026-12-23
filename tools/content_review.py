"""Validate a human-authored review record for a new guide submission.

This checks recorded evidence and approval fields, not the truth of a clinical
claim or whether the named reviewer is qualified. Those are human decisions.
"""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


STATES = frozenset({"draft", "pending_technical_review", "approved", "withdrawn"})
RISKS = frozenset({"moderate", "high"})
APPROVAL = "I reviewed this exact content and approve publication for the stated equipment scope."


class ReviewError(ValueError):
    pass


def review_path(draft: Path) -> Path:
    return draft.with_suffix(".review.json")


def load_approved_review(draft: Path, draft_bytes: bytes, meta: dict, *,
                         record_path: Path | None = None,
                         content_type: str = "troubleshooting-guide",
                         hash_field: str = "draftSha256") -> tuple[dict, bytes]:
    path = record_path or review_path(draft)
    expected_hash = hashlib.sha256(draft_bytes).hexdigest()
    if not path.is_file():
        raise ReviewError(f"missing review record {path.name}; content SHA-256: {expected_hash}")
    raw = path.read_bytes()
    try:
        review = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ReviewError(f"invalid review JSON: {path.name}") from exc
    if not isinstance(review, dict) or review.get("schemaVersion") != 1:
        raise ReviewError("review schemaVersion must be 1")
    state = review.get("state")
    if state not in STATES:
        raise ReviewError("review state must be draft, pending_technical_review, approved, or withdrawn")
    if state != "approved":
        raise ReviewError(f"review state {state} cannot enter the active guide catalog")
    if review.get("contentType") != content_type:
        raise ReviewError(f"review contentType must be {content_type}")
    if review.get("riskLevel") not in RISKS or (content_type == "pm-procedure" and review["riskLevel"] != "high"):
        raise ReviewError("riskLevel must be moderate or high for guides and high for PM procedures")
    if review.get(hash_field) != expected_hash:
        raise ReviewError(f"review {hash_field} does not match current content; expected {expected_hash}")
    scope = review.get("scope")
    if not isinstance(scope, dict) or any(scope.get(key) != meta.get(key) for key in ("manufacturer", "model", "assetType")):
        raise ReviewError("review scope must exactly match the guide manufacturer, model, and assetType")
    for field in ("hardware", "software", "configuration"):
        if not isinstance(scope.get(field), str) or not scope[field].strip():
            raise ReviewError(f"review scope.{field} must state applicability or 'not specified'")
    reviewer = review.get("technicalReviewer")
    if not isinstance(reviewer, dict) or any(not isinstance(reviewer.get(key), str) or not reviewer[key].strip()
                                             for key in ("name", "qualification", "reviewedAt")):
        raise ReviewError("technicalReviewer needs name, qualification, and reviewedAt")
    try:
        date.fromisoformat(reviewer["reviewedAt"])
    except ValueError as exc:
        raise ReviewError("technicalReviewer.reviewedAt must be a real YYYY-MM-DD date") from exc
    if reviewer.get("approval") != APPROVAL:
        raise ReviewError("technicalReviewer must explicitly approve this exact draft and equipment scope")
    evidence = review.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        raise ReviewError("at least one traceable evidence source is required")
    for index, source in enumerate(evidence, 1):
        if not isinstance(source, dict) or any(not isinstance(source.get(key), str) or not source[key].strip()
                                               for key in ("title", "publisher", "revision", "pages", "appliesTo", "supports")):
            raise ReviewError(f"evidence {index} needs title, publisher, revision, pages, appliesTo, and supports")
        url = source.get("url")
        locator = source.get("offlineLocator")
        if url and not isinstance(url, str):
            raise ReviewError(f"evidence {index} has an invalid source URL")
        if url:
            parsed = urlparse(url)
            if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                raise ReviewError(f"evidence {index} has an invalid source URL")
        elif not isinstance(locator, str) or not locator.strip():
            raise ReviewError(f"evidence {index} needs a source URL or traceable offlineLocator")
        if source.get("sourceType") not in {"manufacturer", "institutional"}:
            raise ReviewError(f"evidence {index} sourceType must be manufacturer or institutional")
    if review["riskLevel"] == "high" and not any(item["sourceType"] == "manufacturer" for item in evidence):
        raise ReviewError("high-risk guide needs applicable manufacturer evidence and qualified human review")
    if review.get("unresolvedClaims") != []:
        raise ReviewError("approved review must have no unresolved technical claims")
    if content_type == "troubleshooting-guide":
        if review.get("ccrBasis") not in {"illustrative", "documented"}:
            raise ReviewError("ccrBasis must be illustrative or documented")
        if review["ccrBasis"] == "documented" and (not isinstance(review.get("ccrSource"), str) or not review["ccrSource"].strip()):
            raise ReviewError("documented CCR example needs a traceable ccrSource")
    return review, raw
