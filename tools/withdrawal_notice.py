"""Validate preserved withdrawal notices and render future notices deterministically.

The nine previously reviewed notices are pinned byte-for-byte. Future notices
contain only fixed safety wording plus validated equipment and link fields.
Neither path is a substitute for the owner's safety disposition review.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

SITE = "https://jaketroubleshoots.com/"
AUTHORIZATION = "I authorize this exact guide URL to be temporarily withdrawn for technical review."
LEGACY_SHA256 = {
    "guides/beckman-coulter-gem-premier-4000-5000-series-automatic-calibration-failures.html": "120662bff5a11b5f99112352390230392a6d14f519b661f367e732d068dae55c",
    "guides/beckman-coulter-gem-premier-4000-5000-series-internal-pump-fluidics-blockages.html": "3cdcf64fc6a3ae65c7e1ec88a5a42de8259dda8d24e2570e870a5b7487cb85da",
    "guides/beckman-coulter-gem-premier-4000-5000-series-lis-network-communication-failures.html": "6464c2eea8e3a69f193a51aa13d65ddec1582e1428d1bb26b7458115dac20037",
    "guides/beckman-coulter-gem-premier-4000-5000-series-sample-aspiration-failure.html": "5669203278cb364655413884ab5300b6bfbc3ae7cfdf1b5b67b1d5ffb7d77e20",
    "guides/beckman-coulter-gem-premier-4000-5000-series-sensor-cartridge-recognition-errors.html": "bdd9d2baf21b5e8cca47613b4c459f17e330797163b815fb7d1648fda2b1fa1d",
    "guides/drager-perseus-bellows-not-cycling.html": "44901f5bbf0d335a7fa9ba6642eb29d6f5199a651758559e976668a65853053a",
    "guides/physio-control-lifepak-12-battery.html": "0616c0f3d3d7e17f40c9e1566b320ea2caf764c735bb16c16d0bcdf6b8e396ad",
    "guides/physio-control-lifepak-12-not-charging-to-energy-level.html": "953dea2e7166e848289e8264d13fff073b9b0d457cdb0dea5da9a5e06cf41e2a",
    "guides/physio-control-lifepak-15-touchscreen.html": "666c91627239137a20711b21f93b27c56b401ae57f317fc37786eebcf767979e",
}


class WithdrawalError(ValueError):
    pass


def record_path(root: Path, url: str) -> Path:
    return root / "reports" / "withdrawals" / (url + ".json")


def load_record(root: Path, url: str) -> dict:
    if not re.fullmatch(r"guides/[a-z0-9-]+\.html", url):
        raise WithdrawalError("withdrawal URL must be an existing guide HTML path")
    path = record_path(root, url)
    if not path.is_file():
        raise WithdrawalError(f"missing withdrawal authorization: {path.relative_to(root)}")
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise WithdrawalError(f"invalid withdrawal authorization: {path.relative_to(root)}") from exc
    if not isinstance(record, dict) or record.get("schemaVersion") != 1 or record.get("action") != "withdraw":
        raise WithdrawalError("withdrawal record must use schemaVersion 1 and action withdraw")
    if record.get("contentPath") != url:
        raise WithdrawalError("withdrawal contentPath must match the registered URL")
    if record.get("authorization") != AUTHORIZATION:
        raise WithdrawalError("withdrawal requires the explicit owner authorization statement")
    if not isinstance(record.get("authorizedBy"), str) or not record["authorizedBy"].strip():
        raise WithdrawalError("withdrawal authorizedBy is required")
    try:
        date.fromisoformat(record["authorizedAt"])
    except (KeyError, TypeError, ValueError) as exc:
        raise WithdrawalError("withdrawal authorizedAt must be an ISO date") from exc
    if record.get("reasonCode") not in {"equipment-identity", "unsupported-procedure", "patient-safety", "technical-accuracy"}:
        raise WithdrawalError("withdrawal reasonCode is invalid")
    name = record.get("equipmentName")
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 .+()/-]{0,79}", name):
        raise WithdrawalError("equipmentName must be a short, plain equipment identifier")
    slug = record.get("hubSlug")
    if not isinstance(slug, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise WithdrawalError("hubSlug is invalid")
    source = record.get("manufacturerDocumentationUrl")
    if not isinstance(source, str) or not source.startswith("https://") or not urlparse(source).netloc:
        raise WithdrawalError("an HTTPS manufacturer documentation URL is required")
    return record


def render_notice(url: str, record: dict) -> bytes:
    """Render only fixed withdrawal wording; never interpolate a free-form reason."""
    name = html.escape(record["equipmentName"])
    canonical = html.escape(SITE + url, quote=True)
    source = html.escape(record["manufacturerDocumentationUrl"], quote=True)
    hub = html.escape(record["hubSlug"], quote=True)
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{name} Technical Review Notice | Jake Troubleshoots</title>
  <meta name="description" content="The {name} troubleshooting guide at this URL is temporarily withdrawn pending technical accuracy review.">
  <meta name="robots" content="noindex,follow">
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="../style.css?v=20260920-2">
</head>
<body>
<a class="skip-link" href="#page-heading">Skip to content</a>
<header>
  <a href="../index.html" class="site-logo"><img src="../images/logo.png" alt="Jake Troubleshoots Logo" class="site-icon"><span class="logo-text">Jake Troubleshoots</span></a>
  <nav class="site-primary-nav" aria-label="Primary navigation">
    <a href="../guides.html">Guides</a><a href="../preventive-maintenance.html">PMs</a><a href="../biomed-basics.html">Basics</a><a href="../search.html">Search</a>
    <details class="site-nav-more"><summary>More</summary><div class="site-nav-menu"><a href="../biomed-education-certifications.html">Education &amp; Certifications</a><a href="../biomed-jobs.html">Biomed Jobs</a><a href="../vendors.html">Vendors</a><a href="../index.html#biomed-quiz">Biomed Quiz</a><a href="../contact.html">About &amp; Contact</a></div></details>
  </nav>
</header>
<section class="hero"><h1 id="page-heading" tabindex="-1">{name} guide temporarily withdrawn</h1><p>Technical accuracy review in progress</p></section>
<main style="max-width: 900px; margin: 40px auto; padding: 0 20px;">
  <section class="content-box" aria-labelledby="review-notice">
    <h2 id="review-notice">Technical review notice</h2>
    <p>This troubleshooting guide has been temporarily withdrawn pending technical accuracy review.</p>
    <p>Do not use previous instructions at this URL. Refer to the applicable <a href="{source}">manufacturer documentation</a> and qualified service personnel for the exact equipment and configuration.</p>
    <p>You can continue browsing the <a href="../hub-model.html?slug={hub}">{name} equipment hub</a> or <a href="../guides.html">troubleshooting guides</a>.</p>
  </section>
</main>
<footer><p>Contact: <a href="mailto:contact@jaketroubleshoots.com" style="color:#8fff00;">contact@jaketroubleshoots.com</a></p><p><a href="../privacy-policy.html">Privacy Policy</a> &nbsp;|&nbsp; <a href="../terms-of-use.html">Terms of Use</a></p><p>Guides intended for trained personnel only.</p><p>© 2026 Jake Troubleshoots</p></footer>
</body>
</html>
'''
    return page.encode("utf-8")


def validate_notice(root: Path, url: str, content: bytes) -> None:
    # Git may check out text as CRLF on Windows and LF on CI. Pin the
    # repository's LF bytes while allowing only that line-ending conversion.
    if hashlib.sha256(content.replace(b"\r\n", b"\n")).hexdigest() == LEGACY_SHA256.get(url):
        return
    record = load_record(root, url)
    if content != render_notice(url, record):
        raise WithdrawalError(f"{url}: notice differs from the approved deterministic template")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="existing guides/<slug>.html URL to withdraw")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--write", action="store_true", help="replace the public page only after owner review")
    args = parser.parse_args()
    try:
        record = load_record(args.root, args.url)
        rendered = render_notice(args.url, record)
        destination = args.root / args.url
        if not destination.is_file():
            raise WithdrawalError("original guide URL does not exist")
        if args.write:
            destination.write_bytes(rendered)
        print(f"{'Wrote' if args.write else 'Planned'} {args.url}; SHA-256 {hashlib.sha256(rendered).hexdigest()}")
        return 0
    except (OSError, WithdrawalError) as exc:
        print(f"Withdrawal notice blocked: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
