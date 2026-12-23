"""Require hash-bound human review records for changed public technical files.

Only files changed against --base are checked. Legacy published content is not
retroactively labeled approved. The reviewer and evidence must be verified by
a qualified human; this script checks record consistency, not medical truth.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from datetime import date
from html import unescape
from pathlib import Path

from content_review import ReviewError, load_approved_review
from guide_status import withdrawn_urls
from withdrawal_notice import SITE, WithdrawalError, load_record as load_withdrawal_record, validate_notice

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = {
    "data/guides.json", "data/preventive-maintenance.json",
    "data/hub-asset.json", "data/hub-manufacturer.json", "data/hub-model.json",
}
WITHDRAWN_REGISTER = "data/withdrawn-guides.json"
MAINTENANCE_ATTESTATION = "I reviewed this exact diff and confirm that no technical content or safety guidance changed."
RESTORATION_APPROVAL = "I reviewed the withdrawn notice and approve this corrected guide for restoration after qualified model-specific technical review."


def controlled(path: str) -> bool:
    return (
        (path.startswith("guides/") or path.startswith("preventive-maintenance/")) and path.endswith(".html")
        or path in CATALOGS
        or path == WITHDRAWN_REGISTER
        or path.startswith("data/guides-") and path.endswith(".json")
    )


def git_file(root: Path, base: str, relative: str) -> bytes | None:
    git = ["git", "-c", f"safe.directory={root.resolve().as_posix()}"]
    result = subprocess.run([*git, "show", f"{base}:{relative}"], cwd=root, capture_output=True)
    return result.stdout if result.returncode == 0 else None


def maintenance_record(root: Path, relative: str) -> Path:
    return root / "reports" / "content-reviews" / (relative + ".maintenance.json")


def _protected_html(data: bytes) -> bytes:
    """Remove only known chrome regions; all remaining HTML must be byte-identical."""
    text = data.decode("utf-8")
    for pattern, marker in (
        (r'<a class="skip-link"[^>]*>.*?</a>', '<!--MAINTENANCE-SKIP-LINK-->'),
        (r'<header\b[^>]*>.*?</header>', '<!--MAINTENANCE-HEADER-->'),
        (r'<footer\b[^>]*>.*?</footer>', '<!--MAINTENANCE-FOOTER-->'),
    ):
        text, count = re.subn(pattern, marker, text, count=1, flags=re.S | re.I)
        if count != 1:
            raise ReviewError("maintenance requires one standard skip link, header, and footer")
    # A version-only CSS cache change is safe; the stylesheet path remains fixed.
    text = re.sub(r'(<link rel="stylesheet" href="\.\./style\.css)(?:\?v=[A-Za-z0-9.-]+)?(")',
                  r'\1\2', text)
    return text.encode("utf-8")


SAFE_NAV_TEXT = frozenset({"Jake Troubleshoots", "Home", "Guides", "All Guides", "PMs",
                            "Basics", "Search", "More", "Resources", "Education & Certifications",
                            "Biomed Jobs", "Jobs", "Vendors", "Biomed Quiz", "About & Contact",
                            "Contact", "Privacy Policy", "Terms of Use"})


def _chrome_regions(data: bytes) -> list[str]:
    text = data.decode("utf-8")
    result = []
    for pattern in (r'<a class="skip-link"[^>]*>.*?</a>', r'<header\b[^>]*>.*?</header>',
                    r'<footer\b[^>]*>.*?</footer>'):
        match = re.search(pattern, text, flags=re.S | re.I)
        if not match:
            raise ReviewError("maintenance needs a standard skip link, header, and footer")
        result.append(match.group())
    return result


def _text_nodes(region: str) -> list[str]:
    return [unescape(" ".join(part.split())) for part in re.split(r"<[^>]+>", region)
            if part.strip()]


def _chrome_is_safe(before: bytes, after: bytes) -> bool:
    old_regions = _chrome_regions(before)
    new_regions = _chrome_regions(after)
    chrome = "\n".join(new_regions)
    for pattern in (r'<script\b', r'<style\b', r'<template\b', r'<iframe\b',
                    r'<object\b', r'\bon[a-z]+\s*=', r'\bhidden\b',
                    r'\b(?:aria-hidden|inert)\s*='):
        if re.search(pattern, chrome, flags=re.I):
            return False
    if _text_nodes(new_regions[0]) != _text_nodes(old_regions[0]):
        return False
    if _text_nodes(new_regions[2]) != _text_nodes(old_regions[2]):
        return False
    if any(text not in SAFE_NAV_TEXT and text not in _text_nodes(old_regions[1])
           for text in _text_nodes(new_regions[1])):
        return False
    old_labels = set(re.findall(r'\b(?:alt|aria-label|title)="([^"]*)"', "\n".join(old_regions)))
    new_labels = set(re.findall(r'\b(?:alt|aria-label|title)="([^"]*)"', chrome))
    if any(label not in old_labels and label not in SAFE_NAV_TEXT for label in new_labels):
        return False
    return True


def validate_maintenance(root: Path, relative: str, before: bytes | None, after: bytes) -> None:
    path = maintenance_record(root, relative)
    if before is None or not path.is_file():
        raise ReviewError("nontechnical maintenance needs a base file and maintenance attestation")
    record = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(record, dict) or record.get("schemaVersion") != 1
            or record.get("kind") != "nontechnical-maintenance"
            or record.get("contentPath") != relative or record.get("scope") != "site-chrome"):
        raise ReviewError("maintenance record must identify this exact site-chrome change")
    if record.get("baseSha256") != hashlib.sha256(before).hexdigest() or record.get("publishedSha256") != hashlib.sha256(after).hexdigest():
        raise ReviewError("maintenance before/after hashes must match the exact files")
    reviewer = record.get("maintainer")
    if not isinstance(reviewer, dict) or not isinstance(reviewer.get("name"), str) or not reviewer["name"].strip():
        raise ReviewError("maintenance requires a named human maintainer")
    try:
        date.fromisoformat(reviewer["reviewedAt"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ReviewError("maintenance review date must be valid") from exc
    if reviewer.get("attestation") != MAINTENANCE_ATTESTATION:
        raise ReviewError("maintenance attestation is missing")
    if not _chrome_is_safe(before, after) or _protected_html(before) != _protected_html(after):
        raise ReviewError("maintenance changed protected content or introduced unsafe markup; technical review required")


def changed_paths(root: Path, base: str) -> list[str]:
    git = ["git", "-c", f"safe.directory={root.resolve().as_posix()}"]
    result = subprocess.run([*git, "diff", "--name-only", base, "--"], cwd=root,
                            text=True, capture_output=True, check=True)
    untracked = subprocess.run([*git, "ls-files", "--others", "--exclude-standard", "--"],
                               cwd=root, text=True, capture_output=True, check=True)
    return sorted({path for path in (result.stdout + untracked.stdout).splitlines() if controlled(path)})


def review_record(root: Path, relative: str) -> Path:
    return root / "reports" / "content-reviews" / (relative + ".review.json")


def catalog_scope(root: Path, relative: str) -> dict | None:
    if relative.startswith("guides/"):
        manifest = json.loads((root / "data/guides.json").read_text(encoding="utf-8"))
        for shard in manifest:
            for record in json.loads((root / shard).read_text(encoding="utf-8")):
                if record.get("url") == relative:
                    return record
    elif relative.startswith("preventive-maintenance/"):
        for record in json.loads((root / "data/preventive-maintenance.json").read_text(encoding="utf-8")):
            if record.get("url") == relative:
                return record
    return None


def _active_guide_urls(root: Path) -> set[str]:
    manifest = json.loads((root / "data/guides.json").read_text(encoding="utf-8"))
    return {record["url"] for shard in manifest
            for record in json.loads((root / shard).read_text(encoding="utf-8"))}


def _catalog_status_delta_only(before: bytes | None, after: bytes,
                               additions: set[str], restorations: set[str]) -> bool:
    """Permit only removal of newly withdrawn or addition of reviewed restored records."""
    if before is None or not (additions or restorations):
        return False
    try:
        old = json.loads(before)
        new = json.loads(after)
        if (not isinstance(old, list) or not isinstance(new, list)
                or not all(isinstance(item, dict) and isinstance(item.get("url"), str)
                           for item in old + new)):
            return False
        old_by_url = {item["url"]: item for item in old}
        new_by_url = {item["url"]: item for item in new}
        if len(old_by_url) != len(old) or len(new_by_url) != len(new):
            return False
        removed = old_by_url.keys() - new_by_url.keys()
        added = new_by_url.keys() - old_by_url.keys()
        return (bool(removed or added) and removed <= additions and added <= restorations
                and all(old_by_url[url] == new_by_url[url] for url in old_by_url.keys() & new_by_url.keys()))
    except (UnicodeDecodeError, ValueError):
        return False


def validate_exclusions(root: Path, withdrawn: frozenset[str]) -> list[str]:
    """Check the source listings and derived public inventory, not just a notice."""
    errors = []
    active = _active_guide_urls(root)
    if withdrawn & active:
        errors.append("withdrawn URLs remain in active guide catalog: " + ", ".join(sorted(withdrawn & active)))
    for relative in ("data/guide-discovery.json", "data/guide-search-terms.json"):
        path = root / relative
        if path.is_file():
            payload = json.loads(path.read_text(encoding="utf-8"))
            urls = {record["url"] for record in payload} if isinstance(payload, list) else set(payload)
            if withdrawn & urls:
                errors.append(f"withdrawn URLs remain in {relative}")
    for relative in ("sitemap.xml",):
        path = root / relative
        if path.is_file() and any(SITE + url in path.read_text(encoding="utf-8") for url in withdrawn):
            errors.append(f"withdrawn URL remains in {relative}")
    directory = root / "directory"
    if directory.is_dir():
        for page in directory.glob("*.html"):
            content = page.read_text(encoding="utf-8")
            if any(url in content for url in withdrawn):
                errors.append(f"withdrawn URL remains in {page.relative_to(root)}")
    for relative in ("data/hub-asset.json", "data/hub-manufacturer.json", "data/hub-model.json"):
        path = root / relative
        if path.is_file() and any(url in path.read_text(encoding="utf-8") for url in withdrawn):
            errors.append(f"withdrawn URL remains in {relative} related listing")
    return errors


def check_changes(root: Path, paths: list[str], *, base_files: dict[str, bytes | None] | None = None) -> list[str]:
    errors: list[str] = []
    base_files = base_files or {}
    changed = set(paths)
    withdrawn = withdrawn_urls(root)
    previously_withdrawn = withdrawn
    additions: set[str] = set()
    restorations: set[str] = set()
    if WITHDRAWN_REGISTER in changed:
        previous_bytes = base_files.get(WITHDRAWN_REGISTER)
        if previous_bytes is None:
            errors.append("withdrawal register change requires the prior committed register")
        else:
            previous = json.loads(previous_bytes)
            if not isinstance(previous, list) or any(not isinstance(url, str) for url in previous):
                errors.append("prior withdrawal register is invalid")
            else:
                previously_withdrawn = frozenset(previous)
                additions = set(withdrawn - previously_withdrawn)
                restorations = set(previously_withdrawn - withdrawn)
                if not additions and not restorations:
                    errors.append("withdrawal register changed without a withdrawal or restoration")
                current_list = json.loads((root / WITHDRAWN_REGISTER).read_text(encoding="utf-8"))
                if current_list != sorted(withdrawn):
                    errors.append("withdrawal register must remain sorted")
                for url in sorted(additions):
                    if url not in changed:
                        errors.append(f"{url}: new withdrawal must change the public page to a notice")
                    try:
                        load_withdrawal_record(root, url)
                    except WithdrawalError as exc:
                        errors.append(f"{url}: {exc}")
                for url in sorted(restorations):
                    if url not in changed:
                        errors.append(f"{url}: restoration must replace the withdrawal notice")
                    if url not in _active_guide_urls(root):
                        errors.append(f"{url}: restoration must re-enter the active guide catalog")
    errors.extend(validate_exclusions(root, withdrawn))
    for url in sorted(withdrawn):
        path = root / url
        if not path.is_file():
            errors.append(f"{url}: withdrawn URL must remain accessible")
            continue
        try:
            validate_notice(root, url, path.read_bytes())
        except WithdrawalError as exc:
            errors.append(str(exc))
    for relative in paths:
        if relative == WITHDRAWN_REGISTER:
            continue
        path = root / relative
        if not path.is_file():
            errors.append(f"{relative}: deletion of a public technical file needs separate disposition")
            continue
        if relative in withdrawn:
            continue
        if (relative.startswith("data/guides-") and relative.endswith(".json")
                and _catalog_status_delta_only(base_files.get(relative), path.read_bytes(), additions, restorations)):
            continue
        is_guide = relative.startswith("guides/")
        is_pm = relative.startswith("preventive-maintenance/")
        kind = "troubleshooting-guide" if is_guide else "pm-procedure" if is_pm else "catalog-change"
        record_path = review_record(root, relative)
        if not record_path.is_file():
            maintenance_path = maintenance_record(root, relative)
            if (is_guide or is_pm) and maintenance_path.is_file() and relative not in restorations:
                try:
                    validate_maintenance(root, relative, base_files.get(relative), path.read_bytes())
                except (OSError, ValueError, ReviewError) as exc:
                    errors.append(f"{relative}: {exc}")
                continue
            errors.append(f"{relative}: missing human review record {record_path.relative_to(root)}")
            continue
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if not isinstance(record, dict) or record.get("contentPath") != relative:
                raise ReviewError("contentPath must match the changed file")
            scope = catalog_scope(root, relative) if (is_guide or is_pm) else record.get("scope")
            if scope is None:
                raise ReviewError("active catalog record is missing for changed public page")
            if relative in restorations:
                page = path.read_text(encoding="utf-8")
                if (record.get("restoresWithdrawnUrl") != relative
                        or record.get("riskLevel") != "high"
                        or record.get("restorationApproval") != RESTORATION_APPROVAL
                        or base_files.get(relative) is None
                        or record.get("withdrawnNoticeSha256") != hashlib.sha256(base_files[relative]).hexdigest()
                        or "Step-by-Step Troubleshooting" not in page
                        or "temporarily withdrawn" in page
                        or 'content="noindex,follow"' in page):
                    raise ReviewError("restoration requires an exact-URL qualified review and an active guide, not a notice")
            load_approved_review(path, path.read_bytes(), scope,
                                 record_path=record_path, content_type=kind,
                                 hash_field="publishedSha256")
        except (OSError, ValueError, ReviewError) as exc:
            errors.append(f"{relative}: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="comparison commit or ref (usually the PR base SHA)")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        paths = changed_paths(args.root, args.base)
        base_files = {relative: git_file(args.root, args.base, relative) for relative in paths}
        errors = check_changes(args.root, paths, base_files=base_files)
    except (subprocess.CalledProcessError, OSError, ValueError) as exc:
        print(f"Content review check failed: {exc}")
        return 2
    print(f"Content review check: {len(paths)} changed technical files; {len(errors)} blockers")
    for error in errors:
        print(f"  - {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
