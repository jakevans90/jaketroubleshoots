"""Keep withdrawn guide URLs out of active publication outputs."""
from __future__ import annotations

import json
import re
from pathlib import Path

WITHDRAWN_PATH = "data/withdrawn-guides.json"


def withdrawn_urls(root: Path) -> frozenset[str]:
    path = root / WITHDRAWN_PATH
    if not path.is_file():
        return frozenset()  # Small test fixtures predate the withdrawal register.
    urls = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(urls, list)
            or any(not isinstance(url, str) or not re.fullmatch(r"guides/[a-z0-9-]+\.html", url)
                   for url in urls)
            or len(urls) != len(set(urls))):
        raise ValueError(f"Invalid or duplicate withdrawn guide URL in {WITHDRAWN_PATH}")
    return frozenset(urls)


def require_active_guide(url: str, withdrawn: frozenset[str]) -> None:
    if url in withdrawn:
        raise ValueError(f"Withdrawn guide cannot be published in an active catalog: {url}")
