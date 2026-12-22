#!/usr/bin/env python3
"""Moderated guestbook insertion.

The workflow only calls this after a maintainer applies the `approved` label.
Input is escaped, links/mentions are rejected, and only five entries remain.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- GUESTBOOK_START -->"
END = "<!-- GUESTBOOK_END -->"
BLOCKED = {"spam", "casino", "crypto giveaway", "free followers"}


def clean_message(message: str) -> str:
    message = " ".join(message.strip().split())
    if not 2 <= len(message) <= 180:
        raise ValueError("Message must be 2 to 180 characters")
    lowered = message.lower()
    if re.search(r"(https?://|www\.|\b[a-z0-9-]+\.(?:com|net|org|io|dev|app|gg|xyz)\b)", lowered):
        raise ValueError("Links are not allowed in guestbook messages")
    if re.search(r"@[A-Za-z0-9-]+", message):
        raise ValueError("Mentions are not allowed in guestbook messages")
    if any(term in lowered for term in BLOCKED):
        raise ValueError("Message matched the guestbook blocklist")
    message = message.replace("<", "&lt;").replace(">", "&gt;")
    for ch in "\\|`*_~[]()":
        message = message.replace(ch, "\\" + ch)
    return message


def clean_user(user: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", user):
        raise ValueError("Invalid GitHub username")
    return user


def insert(readme: str, user: str, message: str, limit: int = 5) -> str:
    user = clean_user(user)
    message = clean_message(message)
    match = re.search(re.escape(START) + r"(.*?)" + re.escape(END), readme, re.S)
    if not match:
        raise ValueError("Guestbook markers not found")
    rows = []
    for line in match.group(1).splitlines():
        if line.startswith("| **") and "Visitor" not in line:
            rows.append(line)
    new_row = f"| **[@{user}](https://github.com/{user})** | {message} |"
    rows = [new_row] + [r for r in rows if f"[@{user}]" not in r]
    body = "\n".join(["| Visitor | Message |", "|---|---|"] + rows[:limit])
    return readme[:match.start()] + f"{START}\n{body}\n{END}" + readme[match.end():]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", required=True)
    parser.add_argument("--message", required=True)
    parser.add_argument("--readme", default=str(ROOT / "README.md"))
    args = parser.parse_args()
    path = Path(args.readme)
    path.write_text(insert(path.read_text(encoding="utf-8"), args.user, args.message), encoding="utf-8")
    print("Guestbook updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
