#!/usr/bin/env python3
"""Build the small public HTM Hiring Pulse snapshot and static page summary."""

from __future__ import annotations

import argparse
import html
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import htm_hiring_pulse as pulse  # noqa: E402


PUBLIC_PATH = Path("data/htm-hiring-pulse-public.json")
PAGE_PATH = Path("biomed-jobs.html")
HOME_PAGE_PATH = Path("index.html")
SOURCE_CONFIG_PATH = Path("data/htm-hiring-pulse/collection-sources.json")
START_MARKER = "    <!-- hiring-pulse-static:start -->"
END_MARKER = "    <!-- hiring-pulse-static:end -->"
HOME_START_MARKER = "      <!-- hiring-pulse-home:start -->"
HOME_END_MARKER = "      <!-- hiring-pulse-home:end -->"
EMPLOYER_TYPE_LABELS = {
    "health-system": "Hospital / Health System",
    "hospital": "Hospital / Health System",
    "oem": "OEM / Manufacturer",
    "iso": "ISO / HTM Provider",
    "dialysis": "Dialysis",
    "government": "Government",
    "vendor": "Vendor",
    "education": "Education",
    "other": "Other",
}
RECENT_OBSERVATION_DAYS = 7
AGING_OBSERVATION_DAYS = 30


# Workday sometimes publishes only "2 Locations". Use the verified primary
# facility in the canonical job URL; do not guess from the employer name.
WVU_WORKDAY_PRIMARY_FACILITIES = {
    "ruby-memorial-hospital-wvuh": "Morgantown, WV",
    "berkeley-medical-center-bmc": "Martinsburg, WV",
}


def public_location(location: dict[str, Any], url: str) -> tuple[str, str | None]:
    label = location.get("text") or "Location not listed"
    state = location.get("state")
    if state or location.get("remote") or location.get("country") != "US":
        return label, state
    parsed = urlsplit(url)
    parts = parsed.path.casefold().strip("/").split("/")
    if parsed.hostname == "wvumedicine.wd1.myworkdayjobs.com":
        if parts[:1] == ["en-us"]:
            parts = parts[1:]
        if len(parts) == 4 and parts[:2] == ["wvuh", "job"]:
            primary = WVU_WORKDAY_PRIMARY_FACILITIES.get(parts[2])
            if primary:
                return f"{primary} · {label}", "WV"
    return label, state


def _valid_public_url(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.netloc) and not parsed.username and not parsed.password


def _last_updated(store: dict[str, dict[str, Any]]) -> str | None:
    values = [
        store[name].get("updatedAt")
        for name in ("employers", "postings", "observations")
        if store[name].get("updatedAt")
    ]
    return max(values) if values else None


def _parse_timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _freshness_status(last_seen: Any, reference: datetime | None) -> str:
    observed = _parse_timestamp(last_seen)
    if observed is None or reference is None:
        return "unknown"
    age_days = max(0.0, (reference - observed).total_seconds() / 86400)
    if age_days <= RECENT_OBSERVATION_DAYS:
        return "recent"
    if age_days > AGING_OBSERVATION_DAYS:
        return "aging"
    return "retained"


def build_source_health(config: dict[str, Any] | None) -> dict[str, Any] | None:
    if not config:
        return None
    sources = config.get("sources")
    if not isinstance(sources, list):
        raise ValueError("Hiring Pulse source configuration is missing sources")
    status_counts: Counter[str] = Counter()
    records: list[dict[str, Any]] = []
    for source in sources:
        if not source.get("enabled"):
            continue
        metadata = source.get("metadata") or {}
        employer = source.get("employer") or {}
        status = metadata.get("collectionStatus") or "not-started"
        status_counts[status] += 1
        records.append({
            "id": source.get("id"),
            "employer": employer.get("name") or source.get("id"),
            "status": status,
            "lastSuccessfulCheck": metadata.get("lastSuccessfulCheck"),
            "lastSuccessfulPostingCount": metadata.get("lastSuccessfulPostingCount"),
        })
    records.sort(key=lambda item: item["employer"].casefold())
    return {
        "trackedSources": len(records),
        "activeSources": status_counts["active"],
        "guardedSources": status_counts["partial"],
        "failedSources": status_counts["failed"],
        "notStartedSources": status_counts["not-started"],
        "sources": records,
    }


def build_public_snapshot(store: dict[str, dict[str, Any]], source_config: dict[str, Any] | None = None) -> dict[str, Any]:
    errors = pulse.validate_store(store)
    if errors:
        raise ValueError("Cannot build a public snapshot from invalid data:\n" + "\n".join(errors))

    employers = {item["id"]: item for item in store["employers"]["records"]}
    roles = {item["id"]: item for item in store["taxonomy"]["categories"]}
    active = [item for item in store["postings"]["records"] if item["status"] == "active"]
    last_updated = _last_updated(store)
    reference_time = _parse_timestamp(last_updated)
    public_postings: list[dict[str, Any]] = []
    ids: set[str] = set()
    urls: set[str] = set()

    for item in active:
        employer = employers.get(item["employer_id"])
        role = roles.get(item["role_category_id"])
        url = item.get("canonical_url")
        if employer is None or role is None:
            raise ValueError(f"Posting {item['id']} has an unresolved employer or role category")
        if not _valid_public_url(url):
            raise ValueError(f"Posting {item['id']} has an invalid public canonical URL")
        if item["id"] in ids or url in urls:
            raise ValueError(f"Duplicate active posting id or canonical URL: {item['id']}")
        ids.add(item["id"])
        urls.add(url)
        location = item.get("location") or {}
        display_location, state = public_location(location, url)
        public_postings.append({
            "id": item["id"],
            "title": item["title"],
            "employer": employer["name"],
            "employerId": employer["id"],
            "employerType": employer["employer_type"],
            "employerTypeLabel": EMPLOYER_TYPE_LABELS.get(employer["employer_type"], employer["employer_type"]),
            "location": display_location,
            "state": state,
            "remote": bool(location.get("remote")),
            "roleCategory": role["label"],
            "roleCategoryId": role["id"],
            "salary": item.get("salary_text"),
            "postedDate": item.get("posted_date"),
            "firstObserved": item.get("first_seen"),
            "lastObserved": item.get("last_seen"),
            "freshness": _freshness_status(item.get("last_seen"), reference_time),
            "url": url,
        })

    public_postings.sort(key=lambda item: (
        item["employer"].casefold(), item["title"].casefold(), item["location"].casefold(), item["url"]
    ))
    employer_counts = Counter(item["employer"] for item in public_postings)
    employer_type_counts = Counter((item["employerType"], item["employerTypeLabel"]) for item in public_postings)
    role_counts = Counter((item["roleCategoryId"], item["roleCategory"]) for item in public_postings)
    state_counts = Counter(item["state"] for item in public_postings if item["state"])
    freshness_counts = Counter(item["freshness"] for item in public_postings)

    return {
        "schemaVersion": 1,
        "lastUpdated": last_updated,
        "availability": "available" if public_postings else "unavailable",
        "methodology": {
            "label": "Observed sample",
            "description": "Openings observed on tracked employer career sources; not the entire HTM job market. Recently observed means seen within seven days of this snapshot. Aging records are retained until a complete source check can safely confirm closure.",
            "recentObservationDays": RECENT_OBSERVATION_DAYS,
            "agingObservationDays": AGING_OBSERVATION_DAYS,
        },
        "summary": {
            "activePostings": len(public_postings),
            "trackedPostings": len(public_postings),
            "recentlyObservedPostings": freshness_counts["recent"],
            "agingPostings": freshness_counts["aging"],
            "employersRepresented": len(employer_counts),
            "statesRepresented": len(state_counts),
            "roleCategoriesRepresented": len(role_counts),
        } if public_postings else None,
        "coverage": {
            "employers": sorted(employer_counts, key=str.casefold),
        },
        "sourceHealth": build_source_health(source_config),
        "breakdowns": {
            "roles": [
                {"id": key[0], "label": key[1], "activePostings": count}
                for key, count in sorted(role_counts.items(), key=lambda value: (-value[1], value[0][1].casefold()))
            ],
            "states": [
                {"state": state, "activePostings": count}
                for state, count in sorted(state_counts.items(), key=lambda value: (-value[1], value[0]))
            ],
            "employers": [
                {"employer": employer, "activePostings": count}
                for employer, count in sorted(employer_counts.items(), key=lambda value: (-value[1], value[0].casefold()))
            ],
            "employerTypes": [
                {"id": key[0], "label": key[1], "activePostings": count}
                for key, count in sorted(employer_type_counts.items(), key=lambda value: (-value[1], value[0][1].casefold()))
            ],
        },
        "postings": public_postings,
    }


def _list_items(items: list[dict[str, Any]], name_key: str, limit: int | None = None) -> str:
    selected = items if limit is None else items[:limit]
    return "\n".join(
        f"          <li><span>{html.escape(str(item[name_key]))}</span><strong>{item['activePostings']}</strong></li>"
        for item in selected
    )


def render_static_summary(snapshot: dict[str, Any]) -> str:
    if snapshot["availability"] != "available" or not snapshot.get("summary"):
        return "\n".join([
            START_MARKER,
            '    <div class="jobs-pulse-unavailable" role="status">',
            "      <h3>Hiring Pulse data is temporarily unavailable</h3>",
            "      <p>The job search tools, employer directory, and career resources below are still available.</p>",
            "    </div>",
            END_MARKER,
        ])

    summary = snapshot["summary"]
    employers = ", ".join(html.escape(name) for name in snapshot["coverage"]["employers"])
    last_updated = snapshot["lastUpdated"].replace("T", " ").replace("Z", " UTC") if snapshot.get("lastUpdated") else "Not available"
    role_items = _list_items(snapshot["breakdowns"]["roles"], "label")
    employer_items = _list_items(snapshot["breakdowns"]["employers"], "employer")
    health = snapshot.get("sourceHealth")
    health_markup: list[str] = []
    if health:
        source_rows = []
        status_labels = {"active": "Complete", "partial": "Guarded", "failed": "Failed", "not-started": "Pending", "disabled": "Disabled"}
        for source in health["sources"]:
            checked = source.get("lastSuccessfulCheck")
            checked_text = checked.split("T", 1)[0] if checked else "Not yet completed"
            status_text = status_labels.get(source["status"], source["status"].replace("-", " ").title())
            source_rows.append(
                '        <div><span>' + html.escape(source["employer"]) + '</span><span>'
                + html.escape(status_text + " · " + checked_text) + '</span></div>'
            )
        health_markup = [
            '      <details class="jobs-source-health">',
            f'        <summary>Source health: {health["trackedSources"]} monitored · {health["activeSources"]} complete · {health["guardedSources"]} guarded · {health["failedSources"]} failed</summary>',
            '        <div class="jobs-source-health-grid">',
            *source_rows,
            '        </div>',
            '        <p class="jobs-help">Guarded sources can add or refresh postings, but cannot close missing jobs until a stable complete snapshot is verified.</p>',
            '      </details>',
        ]
    return "\n".join([
        START_MARKER,
        '    <p class="jobs-pulse-status">Observed employer sample · Refreshed ' + html.escape(last_updated) + "</p>",
        "    <p>Explore current HTM-related openings collected from a defined set of employer career sites. Counts describe only this observed sample, not the entire HTM labor market.</p>",
        '    <div class="jobs-pulse-summary" aria-label="Hiring Pulse summary">',
        f'      <div><strong>{summary["recentlyObservedPostings"]}</strong><span>Observed within 7 days</span></div>',
        f'      <div><strong>{summary["trackedPostings"]}</strong><span>Total tracked postings</span></div>',
        f'      <div><strong>{summary["employersRepresented"]}</strong><span>Employers represented</span></div>',
        f'      <div><strong>{summary["statesRepresented"]}</strong><span>States represented</span></div>',
        "    </div>",
        f'    <p class="jobs-freshness-note">{summary["agingPostings"]} tracked postings have not been observed for more than 30 days and are hidden from the default results.</p>',
        '    <details class="jobs-pulse-methodology">',
        "      <summary>About this data and source coverage</summary>",
        '      <div class="jobs-pulse-methodology-body">',
        '        <div class="jobs-pulse-coverage">',
        "          <h3>Current coverage</h3>",
        f"          <p><strong>Tracked employers:</strong> {employers}.</p>",
        "          <p>Openings are collected from these employer career sources, normalized, and deduplicated. Coverage is expanding across employer types and regions. A posting remains active until a complete check of its source confirms it is absent. First-observed dates are not employer-posted dates.</p>",
        *health_markup,
        "        </div>",
        '        <div class="jobs-breakdown-grid">',
        '          <section aria-labelledby="pulse-role-breakdown"><h3 id="pulse-role-breakdown">Roles in this sample</h3><ul class="jobs-count-list">',
        role_items,
        "            </ul></section>",
        '          <section aria-labelledby="pulse-employer-breakdown"><h3 id="pulse-employer-breakdown">Employers in this sample</h3><ul class="jobs-count-list">',
        employer_items,
        "            </ul></section>",
        "        </div>",
        '        <p class="jobs-help">Counts reflect the current tracked sample. Coverage varies by employer, role, and geography, so these totals should not be read as market share or labor-market trends.</p>',
        "      </div>",
        "    </details>",
        END_MARKER,
    ])


def render_homepage_summary(snapshot: dict[str, Any]) -> str:
    summary = snapshot.get("summary")
    if snapshot["availability"] != "available" or not summary:
        active = employers = states = "—"
        status = "Hiring Pulse snapshot temporarily unavailable"
    else:
        active = f'{summary["recentlyObservedPostings"]:,}'
        employers = f'{summary["employersRepresented"]:,}'
        states = f'{summary["statesRepresented"]:,}'
        if snapshot.get("lastUpdated"):
            updated = datetime.strptime(snapshot["lastUpdated"].split("T", 1)[0], "%Y-%m-%d")
            status = f"Observed employer sample · Refreshed {updated.strftime('%B')} {updated.day}, {updated.year}"
        else:
            status = "Latest published Hiring Pulse snapshot"
    return "\n".join([
        HOME_START_MARKER,
        f'      <p class="home-hiring-pulse-status" id="home-hiring-pulse-status">{html.escape(status)}</p>',
        '      <div class="home-hiring-pulse-metrics" aria-label="HTM Hiring Pulse summary" aria-live="polite">',
        f'        <div><strong id="home-pulse-active">{active}</strong><span>Observed within 7 days</span></div>',
        f'        <div><strong id="home-pulse-employers">{employers}</strong><span>Employers represented</span></div>',
        f'        <div><strong id="home-pulse-states">{states}</strong><span>States represented</span></div>',
        "      </div>",
        HOME_END_MARKER,
    ])


def replace_marked_block(page: str, rendered: str, start_marker: str, end_marker: str) -> str:
    start = page.find(start_marker)
    end = page.find(end_marker)
    if start < 0 or end < 0 or end < start:
        raise ValueError("Hiring Pulse static markers are missing or out of order")
    end += len(end_marker)
    return page[:start] + rendered + page[end:]


def replace_static_block(page: str, rendered: str) -> str:
    return replace_marked_block(page, rendered, START_MARKER, END_MARKER)


def render_json(value: dict[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def build(root: Path, check: bool = False) -> bool:
    store = pulse.load_store(root)
    source_config = pulse.load_json(root / SOURCE_CONFIG_PATH)
    snapshot = build_public_snapshot(store, source_config)
    public_path = root / PUBLIC_PATH
    page_path = root / PAGE_PATH
    home_page_path = root / HOME_PAGE_PATH
    page = page_path.read_text(encoding="utf-8")
    home_page = home_page_path.read_text(encoding="utf-8")
    updated_page = replace_static_block(page, render_static_summary(snapshot))
    updated_home_page = replace_marked_block(
        home_page, render_homepage_summary(snapshot), HOME_START_MARKER, HOME_END_MARKER
    )
    expected = {
        public_path: render_json(snapshot),
        page_path: updated_page.encode("utf-8"),
        home_page_path: updated_home_page.encode("utf-8"),
    }
    changed = [path for path, content in expected.items() if not path.exists() or path.read_bytes() != content]
    if check:
        if changed:
            print("Out of date: " + ", ".join(str(path.relative_to(root)) for path in changed), file=sys.stderr)
            return False
        return True
    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_bytes() != content:
            path.write_bytes(content)
    print(f"Published {len(snapshot['postings'])} active Hiring Pulse postings.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="Fail when generated files are not current")
    args = parser.parse_args()
    try:
        return 0 if build(args.root.resolve(), args.check) else 1
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
