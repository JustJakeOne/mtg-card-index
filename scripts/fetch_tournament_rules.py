#!/usr/bin/env python3
"""Fetch the English Magic Tournament Rules PDF from Wizards Play Network."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from common import upsert_build_info, urlopen

RULES_PAGE = "https://wpn.wizards.com/en/rules-documents"
MAX_PDF_BYTES = 10 * 1024 * 1024


class TournamentRulesLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.urls: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        attributes = dict(attrs)
        href = attributes.get("href") or ""
        url = urlsplit(href)
        filename = url.path.rsplit("/", 1)[-1].lower()
        title = (attributes.get("event-title") or "").replace("®", "").lower()
        if (
            url.scheme == "https"
            and url.netloc == "media.wizards.com"
            and filename.endswith(".pdf")
            and (
                title.endswith("magic: the gathering tournament rules")
                or (filename.startswith("mtg_mtr_") and filename.endswith("_en.pdf"))
            )
        ):
            self.urls.add(href)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("MagicTournamentRules.pdf"))
    dest = parser.parse_args().out

    links = TournamentRulesLinks()
    with urlopen(RULES_PAGE, timeout=60) as response:
        links.feed(response.read().decode("utf-8"))
    links.close()
    if len(links.urls) != 1:
        sys.exit(f"Expected one English Tournament Rules PDF link, found {len(links.urls)}")
    url = links.urls.pop()
    print(f"[tournament rules] GET {url}", file=sys.stderr)
    with urlopen(url, timeout=120) as response:
        pdf = response.read(MAX_PDF_BYTES + 1)
    if len(pdf) > MAX_PDF_BYTES or not pdf.startswith(b"%PDF-") or not pdf.rstrip().endswith(b"%%EOF"):
        sys.exit("Tournament Rules download is not a complete PDF within the size limit")

    partial = dest.with_name(dest.name + ".partial")
    try:
        partial.write_bytes(pdf)
        partial.replace(dest)
    finally:
        partial.unlink(missing_ok=True)
    upsert_build_info(
        Path("BUILD_INFO.txt"),
        tournament_rules_built_at=datetime.now(timezone.utc).isoformat(),
    )
    print(f"[done] {len(pdf)} bytes -> {dest}", file=sys.stderr)


if __name__ == "__main__":
    main()
