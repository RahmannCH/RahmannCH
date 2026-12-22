#!/usr/bin/env python3
"""Regenerate GitHub stats SVGs from public API data. No fake numbers.

Language percentages are the share of non-fork owned repositories whose
primary detected language is that language, not lines of code.
"""
import html
import json
import os
import re
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "RahmannCH")
if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", USER):
    raise SystemExit("Invalid PROFILE_USER")


def get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "RahmannCH-profile-stats"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code not in (403, 429, 500, 502, 503) or attempt == 2:
                raise
            retry = exc.headers.get("Retry-After")
            time.sleep(min(int(retry), 60) if retry and retry.isdigit() else 2 ** attempt)
    raise RuntimeError("unreachable")


def main():
    user = get(f"https://api.github.com/users/{USER}")
    repos, page = [], 1
    while True:
        batch = get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner")
        repos += [r for r in batch if not r["fork"]]
        if len(batch) < 100:
            break
        page += 1
    stars = sum(r["stargazers_count"] for r in repos)
    langs = Counter(r["language"] for r in repos if r["language"])
    total = sum(langs.values()) or 1
    colors = {"TypeScript": "#3178C6", "JavaScript": "#F7DF1E", "HTML": "#E34F26", "CSS": "#A371F7",
              "Java": "#ED8B00", "Python": "#3776AB", "Lua": "#79C0FF", "Luau": "#79C0FF",
              "C#": "#239120", "PHP": "#777BB4"}
    rows = [(name, round(count / total * 100), colors.get(name, "#8B949E")) for name, count in langs.most_common(5)]
    other = 100 - sum(pct for _, pct, _ in rows)
    if other > 0:
        rows.append(("Other", other, "#8B949E"))
    items = [("Public repos", user["public_repos"]), ("Followers", user["followers"]),
             ("Following", user["following"]), ("Stars earned", stars)]
    since = datetime.fromisoformat(user["created_at"].replace("Z", "+00:00")).strftime("%b %Y")
    updated = datetime.now(timezone.utc).strftime("%d %b %Y")
    esc_user = html.escape(USER, quote=True)
    cells = "".join(
        f'<text x="{30 + i * 195}" y="78" font-family="Verdana,sans-serif" font-size="30" font-weight="bold" fill="#00FFFF">{value}</text>'
        f'<text x="{30 + i * 195}" y="102" font-family="Verdana,sans-serif" font-size="12" fill="#8B949E">{label}</text>\n'
        for i, (label, value) in enumerate(items))
    bar, x = "", 30
    for name, pct, color in rows:
        width = pct * 7.6
        bar += f'<rect x="{x:.0f}" y="140" width="{width:.0f}" height="10" fill="{color}"><title>{html.escape(name)} {pct}%</title></rect>\n'
        bar += f'<circle cx="{x + 5:.0f}" cy="172" r="4" fill="{color}"/><text x="{x + 13:.0f}" y="176" font-family="Verdana,sans-serif" font-size="11" fill="#E6EDF3">{html.escape(name)} {pct}%</text>\n'
        x += width
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="225" viewBox="0 0 840 225" role="img" aria-label="GitHub stats for {esc_user}: {user["public_repos"]} public repositories, {user["followers"]} followers, {stars} stars">
<rect width="840" height="225" rx="10" fill="#0D1117" stroke="#30363D"/>
<text x="30" y="38" font-family="Verdana,sans-serif" font-size="15" font-weight="bold" fill="#E6EDF3">{esc_user} on GitHub</text>
<text x="810" y="38" text-anchor="end" font-family="Verdana,sans-serif" font-size="11" fill="#8B949E">member since {since} · updated {updated}</text>
{cells}{bar}<text x="30" y="202" font-family="Verdana,sans-serif" font-size="10" fill="#8B949E">Language share = primary language across non-fork repositories, not lines of code.</text></svg>'''
    mobile_cells = ""
    for i, (label, value) in enumerate(items):
        cx = 36 + (i % 2) * 300
        cy = 122 + (i // 2) * 92
        mobile_cells += f'<text x="{cx}" y="{cy}" font-family="Verdana,sans-serif" font-size="42" font-weight="bold" fill="#00FFFF">{value}</text><text x="{cx}" y="{cy + 28}" font-family="Verdana,sans-serif" font-size="17" fill="#8B949E">{label}</text>\n'
    lang_text = " · ".join(f"{html.escape(name)} {pct}%" for name, pct, _ in rows[:4])
    mobile = f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360" role="img" aria-label="GitHub stats for {esc_user}: {user["public_repos"]} public repositories, {user["followers"]} followers, {stars} stars">
<rect width="640" height="360" rx="14" fill="#0D1117" stroke="#30363D"/>
<text x="36" y="48" font-family="Verdana,sans-serif" font-size="24" font-weight="bold" fill="#E6EDF3">{esc_user} on GitHub</text>
<text x="36" y="76" font-family="Verdana,sans-serif" font-size="15" fill="#8B949E">member since {since} · updated {updated}</text>
{mobile_cells}<text x="36" y="316" font-family="Verdana,sans-serif" font-size="17" fill="#E6EDF3">{lang_text}</text>
<text x="36" y="342" font-family="Verdana,sans-serif" font-size="13" fill="#8B949E">Primary-language share across non-fork repos.</text></svg>'''
    assets = Path(__file__).resolve().parent.parent / "assets"
    for name, content in [("github-stats.svg", svg), ("github-stats-mobile.svg", mobile)]:
        tmp = assets / (name + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(assets / name)
    print(f"stats: repos={user['public_repos']} followers={user['followers']} stars={stars} langs={rows}")


if __name__ == "__main__":
    main()
