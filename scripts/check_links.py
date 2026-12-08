#!/usr/bin/env python3
"""Check every external link in the list and report dead or moved ones.

Usage:
  python3 scripts/check_links.py [README.md ...] [--strict]

A link is DEAD when it answers 404/410, fails DNS or TLS, or times out twice.
A link has MOVED when it permanently redirects to a different site or path, so
the entry should point at the new address. Bot walls (401/403/429/999) and 5xx
answers are reported as UNSURE and never fail the run, because big sites often
block robots that a person in a browser would get through.

Exit code is 1 when anything is DEAD (or, with --strict, MOVED), else 0.
No dependencies beyond the Python standard library.
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
CODE_RE = re.compile(r"`[^`]*`")  # example links inside `code` are not real links
SKIP_HOSTS = {"awesome.re", "licensebuttons.net"}  # badges
UNSURE_CODES = {401, 403, 405, 429, 999}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; awesome-list-link-checker/1.0)",
    "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
}
TIMEOUT = 20


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):  # surface 3xx so we can inspect Location
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def extract_links(markdown: str) -> list[str]:
    """Unique external links in order of first appearance, minus badge images."""
    seen: dict[str, None] = {}
    for url in LINK_RE.findall(CODE_RE.sub("", markdown)):
        if urlsplit(url).hostname not in SKIP_HOSTS:
            seen.setdefault(url, None)
    return list(seen)


def _norm(url: str) -> tuple[str, str]:
    """Host without www and path without trailing slash: the parts that matter for 'moved'."""
    p = urlsplit(url)
    host = (p.hostname or "").removeprefix("www.")
    return host, p.path.rstrip("/") or "/"


def is_real_move(src: str, dest: str) -> bool:
    """True when a redirect changes the site or path, not just http->https, www or a trailing slash."""
    return _norm(src) != _norm(dest)


def classify(status: int | None, error: str | None = None) -> str:
    if error:
        return "DEAD"
    if status in (404, 410):
        return "DEAD"
    if status in UNSURE_CODES or (status is not None and status >= 500):
        return "UNSURE"
    return "OK"


def _fetch(url: str) -> tuple[int, str | None]:
    req = urllib.request.Request(url, headers=HEADERS, method="GET")
    try:
        with _opener.open(req, timeout=TIMEOUT) as resp:
            return resp.status, None
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location")


def check(url: str, max_hops: int = 5) -> tuple[str, str, str]:
    """Follow redirects by hand. Returns (verdict, url, detail).

    A link only counts as MOVED when every hop was permanent (301/308): a
    temporary redirect to a login or locale page says nothing about the link.
    """
    for attempt in range(2):
        try:
            current, all_permanent = url, True
            for _ in range(max_hops):
                status, location = _fetch(current)
                if status in (301, 302, 303, 307, 308) and location:
                    all_permanent = all_permanent and status in (301, 308)
                    current = urllib.request.urljoin(current, location)
                    continue
                verdict = classify(status)
                if verdict == "OK" and all_permanent and is_real_move(url, current):
                    return "MOVED", url, current
                return verdict, url, f"HTTP {status}" + (f" via {current}" if current != url else "")
            return "UNSURE", url, "too many redirects"
        except Exception as e:  # DNS, TLS, timeout, connection reset
            if attempt == 1:
                msg = str(e)
                if "Tunnel connection failed" in msg:  # a local proxy refused us, not the site
                    return "UNSURE", url, "blocked by a local proxy"
                return classify(None, msg), url, type(e).__name__ + ": " + msg[:80]
    return "UNSURE", url, "unreachable"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="*", default=["README.md"])
    ap.add_argument("--strict", action="store_true", help="also fail on moved links")
    args = ap.parse_args(argv)
    links: list[str] = []
    for f in args.files:
        with open(f, encoding="utf-8") as fh:
            links += [u for u in extract_links(fh.read()) if u not in links]
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, links))
    counts = {"OK": 0, "MOVED": 0, "UNSURE": 0, "DEAD": 0}
    for verdict, url, detail in results:
        counts[verdict] += 1
        if verdict != "OK":
            print(f"{verdict:<7}{url}  ->  {detail}")
    print(f"\nChecked {len(links)} links: " + ", ".join(f"{v} {k.lower()}" for k, v in counts.items()))
    failed = counts["DEAD"] or (args.strict and counts["MOVED"])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
