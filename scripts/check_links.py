#!/usr/bin/env python3
"""Check local README assets and, optionally, external links."""
from __future__ import annotations

import argparse
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def extract(text: str) -> tuple[list[str], list[str]]:
    local = sorted(set(re.findall(r'(?:src|srcset)="((?:assets/)[^"]+)"', text)))
    external = sorted(set(re.findall(r'href="(https?://[^"]+)"', text) + re.findall(r'\]\((https?://[^)]+)\)', text)))
    return local, external


def check_external(url: str) -> tuple[bool, str]:
    last_error = "unknown"
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            req = urllib.request.Request(url, method=method, headers={"User-Agent": "RahmannCH-profile-health-check"})
            try:
                with urllib.request.urlopen(req, timeout=15) as response:
                    return response.status < 400, str(response.status)
            except urllib.error.HTTPError as exc:
                # LinkedIn uses 999 for anti-bot responses; the profile exists
                # but automated clients are intentionally challenged.
                if exc.code == 999:
                    return True, "999 anti-bot challenge"
                if exc.code == 429:
                    # Rate limiting proves the host is reachable; social
                    # sites throttle CI runners intermittently (Instagram).
                    return True, "429 rate limited (warning)"
                if method == "GET" or exc.code not in (403, 405):
                    return exc.code < 400, str(exc.code)
            except Exception as exc:  # network detail is useful in CI logs
                last_error = f"{type(exc).__name__}: {exc}"
    return False, last_error


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--readme", default=str(ROOT / "README.md"))
    args = parser.parse_args()
    text = Path(args.readme).read_text(encoding="utf-8")
    local, external = extract(text)
    failures = []
    for rel in local:
        path = ROOT / rel
        ok = path.is_file() and path.stat().st_size > 0
        detail = ""
        if ok and path.suffix == ".svg":
            try:
                svg = path.read_text(encoding="utf-8")
                ET.fromstring(svg)
                if "<script" in svg.lower() or re.search(r'(?:href|src)="https?://', svg):
                    ok, detail = False, "unsafe/external SVG reference"
            except Exception as exc:
                ok, detail = False, f"invalid SVG: {exc}"
        if ok and path.suffix in {".png", ".webp", ".jpg"} and path.stat().st_size > 180_000:
            ok, detail = False, "preview exceeds 180 KB budget"
        print(f"{'OK ' if ok else 'FAIL'} local {rel} {path.stat().st_size if path.exists() else 0} bytes {detail}")
        if not ok:
            failures.append(rel)
    imgs = re.findall(r"<img\b[^>]*>", text)
    missing_alt = [tag for tag in imgs if not re.search(r'alt="[^"]+"', tag)]
    if missing_alt:
        print(f"FAIL {len(missing_alt)} img tags without alt text")
        failures.append("missing-alt")
    for term in ("Corion", "Kabinet", "TODO", "Lorem ipsum"):
        if term.lower() in text.lower():
            print(f"FAIL forbidden term in README: {term}")
            failures.append(term)
    if args.external:
        for url in external:
            ok, detail = check_external(url)
            print(f"{'OK ' if ok else 'FAIL'} external {detail} {url}")
            if not ok:
                failures.append(url)
    print(f"Checked {len(local)} local assets and {len(external) if args.external else 0} external links; failures={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
