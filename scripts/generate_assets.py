#!/usr/bin/env python3
"""Generate local SVG badges/cards for the profile README. No external image services."""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BADGES = ROOT / "assets" / "badges"
BADGES.mkdir(parents=True, exist_ok=True)

def esc(s): return html.escape(s, quote=True)

def badge(name, label, value, color="#00FFFF", dark_text=True, height=28):
    lw = 14 + len(label) * 7.2
    vw = 16 + len(value) * 7.2
    w = int(lw + vw)
    tc = "#0D1117" if dark_text else "#FFFFFF"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}" role="img" aria-label="{esc(label)}: {esc(value)}">
<rect width="{w}" height="{height}" rx="4" fill="#161B22"/>
<rect x="{lw:.0f}" width="{vw:.0f}" height="{height}" rx="4" fill="{color}"/>
<rect x="{lw:.0f}" width="6" height="{height}" fill="{color}"/>
<text x="{lw/2:.0f}" y="{height/2+4:.0f}" text-anchor="middle" font-family="Verdana,Geneva,sans-serif" font-size="11" fill="#E6EDF3">{esc(label)}</text>
<text x="{lw+vw/2:.0f}" y="{height/2+4:.0f}" text-anchor="middle" font-family="Verdana,Geneva,sans-serif" font-size="11" font-weight="bold" fill="{tc}">{esc(value)}</text>
</svg>'''
    (BADGES / f"{name}.svg").write_text(svg)

def pill(name, text, color="#00FFFF", height=36):
    w = int(52 + len(text) * 10.5)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}" role="img" aria-label="{esc(text)}">
<rect width="{w}" height="{height}" rx="6" fill="#1A1A1A" stroke="{color}" stroke-opacity="0.45"/>
<circle cx="17" cy="{height//2}" r="4" fill="{color}"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="30" y="{height/2+5:.0f}" text-anchor="start" font-family="Verdana,Geneva,sans-serif" font-size="13" font-weight="bold" letter-spacing="1.5" fill="{color}">{esc(text)}</text>
</svg>'''
    (BADGES / f"{name}.svg").write_text(svg)

badge("status", "status", "shipping PortoRawman + Zadify")
badge("focus", "focus", "web · explainable AI · interactive learning", "#1F6FEB", False)
badge("campus", "campus", "Computer Science @ ULM", "#FFD700")
badge("live-demo", "▶", "Live Demo")
badge("source", "◆", "Source Code", "#30363D", False)
badge("repository", "◆", "Repository", "#30363D", False)
badge("play-demo", "▶", "Play Demo")
badge("open-porto", "▶", "Open PortoRawman", "#00FFFF", True, 36)
for n, t in [("connect-porto","PORTO-RAWMAN"),("connect-linkedin","LINKEDIN"),("connect-instagram","INSTAGRAM"),
             ("connect-tiktok","TIKTOK"),("connect-discord","DISCORD"),("connect-email","EMAIL")]:
    pill(n, t)

tech = [
    ("typescript","TypeScript","#3178C6"),("javascript","JavaScript","#F7DF1E"),("react","React","#61DAFB"),
    ("nextjs","Next.js","#E6EDF3"),("vite","Vite","#646CFF"),("tailwind","Tailwind CSS","#38B2AC"),
    ("python","Python","#3776AB"),("java","Java","#ED8B00"),("pyodide","Pyodide","#E6EDF3"),
    ("canvas","HTML5 Canvas","#E34F26"),("webaudio","Web Audio","#00FFFF"),("pwa","PWA","#A371F7"),
    ("git","Git","#F05033"),("actions","GitHub Actions","#2088FF"),("vercel","Vercel","#E6EDF3"),
]
for name, label, color in tech:
    badge(f"tech-{name}", "●", label, "#161B22", False, 26)
    # recolor dot text via simple replace of label fill stays; dot color baked below
    p = BADGES / f"tech-{name}.svg"
    p.write_text(p.read_text().replace('fill="#FFFFFF">●', f'fill="{color}">●'))

# Typing status line (SMIL, works inside GitHub <img> SVG)
lines = ["shipping PortoRawman + Zadify", "building explainable AI tools", "learning in public from Banjarbaru"]
texts = ""
for i, line in enumerate(lines):
    begin = i * 3.2
    texts += f'''<text x="34" y="30" font-family="'Fira Code',Consolas,monospace" font-size="16" fill="#00FFFF" opacity="0">$ {esc(line)}<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.08;0.85;1" dur="3.2s" begin="{begin}s" repeatCount="indefinite"/></text>\n'''
typing = f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="46" viewBox="0 0 560 46" role="img" aria-label="Status: {esc(lines[0])}">
<rect width="560" height="46" rx="8" fill="#0D1117" stroke="#30363D"/>
<circle cx="18" cy="23" r="5" fill="#27C93F"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle>
{texts}</svg>'''
(ROOT / "assets" / "typing-status.svg").write_text(typing)

# Stats are generated only by update_stats.py from live public API data.

# Tech matrix: animated orbit rings + nodes (original)
nodes = ["TypeScript","Next.js","React","Python","Java","Pyodide","Canvas","Web Audio","PWA","Vercel"]
import math
node_svg = ""
for i, n in enumerate(nodes):
    a = 2 * math.pi * i / len(nodes)
    x, y = 420 + 300 * math.cos(a), 150 + 105 * math.sin(a)
    node_svg += f'''<g><circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#00FFFF"><animate attributeName="r" values="4;6;4" dur="{2+i*0.3:.1f}s" repeatCount="indefinite"/></circle>
<text x="{x:.0f}" y="{y-12:.0f}" text-anchor="middle" font-family="Verdana,sans-serif" font-size="12" fill="#E6EDF3">{n}</text></g>\n'''
matrix = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="300" viewBox="0 0 840 300" role="img" aria-label="Tech matrix: {", ".join(nodes)}">
<rect width="840" height="300" rx="10" fill="#0D1117" stroke="#30363D"/>
<ellipse cx="420" cy="150" rx="300" ry="105" fill="none" stroke="#00FFFF" stroke-opacity="0.25" stroke-dasharray="6 6"><animate attributeName="stroke-dashoffset" values="0;-120" dur="14s" repeatCount="indefinite"/></ellipse>
<ellipse cx="420" cy="150" rx="190" ry="64" fill="none" stroke="#FFD700" stroke-opacity="0.2" stroke-dasharray="4 8"><animate attributeName="stroke-dashoffset" values="0;96" dur="10s" repeatCount="indefinite"/></ellipse>
<circle cx="420" cy="150" r="34" fill="#161B22" stroke="#00FFFF"/>
<text x="420" y="146" text-anchor="middle" font-family="Verdana,sans-serif" font-size="13" font-weight="bold" fill="#00FFFF">RahmannCH</text>
<text x="420" y="164" text-anchor="middle" font-family="Verdana,sans-serif" font-size="10" fill="#8B949E">build · ship · explain</text>
{node_svg}</svg>'''
(ROOT / "assets" / "tech-matrix.svg").write_text(matrix)

# Now playing card (animated equalizer, honest label, links to Zadify in README)
bars = ""
for i in range(12):
    h = [26, 40, 18, 34, 44, 22, 38, 28, 42, 20, 32, 24][i]
    bars += f'''<rect x="{196+i*20}" y="{128-h}" width="11" height="{h}" rx="3" fill="{"#00FFFF" if i%2==0 else "#0082FC"}"><animate attributeName="height" values="{h};{max(8,h//2)};{h}" dur="{0.9+i*0.11:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{128-h};{128-max(8,h//2)};{128-h}" dur="{0.9+i*0.11:.2f}s" repeatCount="indefinite"/></rect>\n'''
now = f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="160" viewBox="0 0 560 160" role="img" aria-label="Now playing in Zadify: murottal audio">
<rect width="560" height="160" rx="14" fill="#0D1117" stroke="#30363D"/>
<g transform="translate(88,80)"><circle r="52" fill="#010409" stroke="#30363D" stroke-width="2"/>
<circle r="44" fill="none" stroke="#00FFFF" stroke-opacity="0.35" stroke-dasharray="10 6"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="7s" repeatCount="indefinite"/></circle>
<circle r="13" fill="#0D1117" stroke="#00FFFF"/></g>
<text x="172" y="42" font-family="Verdana,sans-serif" font-size="11" font-weight="bold" letter-spacing="2" fill="#00FFFF">NOW PLAYING · ZADIFY</text>
<text x="172" y="68" font-family="Verdana,sans-serif" font-size="17" font-weight="bold" fill="#FFFFFF">Murottal, Web Audio engine</text>
<text x="172" y="90" font-family="Verdana,sans-serif" font-size="12" fill="#8B949E">Tap to open the Zadify audio workspace</text>
{bars}</svg>'''
(ROOT / "assets" / "now-playing.svg").write_text(now)
# Reduced-motion static variants and mobile hero, generated deterministically.
import re as _re
for _name in ("typing-status", "tech-matrix", "now-playing"):
    _svg = (ROOT / "assets" / f"{_name}.svg").read_text()
    _svg = _re.sub(r"<animate(?:Transform)?\b[^>]*/>", "", _svg)
    if _name == "typing-status":
        _svg = _svg.replace('opacity="0">', 'opacity="1">', 1)
    (ROOT / "assets" / f"{_name}-static.svg").write_text(_svg)
_hero = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360" role="img" aria-label="profile.ts: Muhammad Nur Rahman, Computer Science at Universitas Lambung Mangkurat. Focus web products, explainable AI, interactive learning. Flagship PortoRawman.">
<rect width="640" height="360" rx="16" fill="#0D1117" stroke="#30363D"/>
<rect width="640" height="48" rx="16" fill="#161B22"/><circle cx="28" cy="24" r="8" fill="#FF5F57"/><circle cx="56" cy="24" r="8" fill="#FEBC2E"/><circle cx="84" cy="24" r="8" fill="#28C840"/>
<text x="116" y="31" font-family="Verdana,sans-serif" font-size="18" fill="#E6EDF3">profile.ts</text>
<g font-family="'Fira Code',Consolas,monospace" font-size="24">
<text x="36" y="104" fill="#FF7B72">const <tspan fill="#E6EDF3">me = {</tspan></text>
<text x="64" y="148" fill="#79C0FF">name: <tspan fill="#A5D6FF">"Muhammad Nur Rahman"</tspan><tspan fill="#E6EDF3">,</tspan></text>
<text x="64" y="192" fill="#79C0FF">focus: <tspan fill="#A5D6FF">"Web · Explainable AI"</tspan><tspan fill="#E6EDF3">,</tspan></text>
<text x="64" y="236" fill="#79C0FF">flagship: <tspan fill="#00FFFF" font-weight="bold">"PortoRawman"</tspan><tspan fill="#E6EDF3">,</tspan></text>
<text x="64" y="280" fill="#79C0FF">status: <tspan fill="#A5D6FF">"Shipping Zadify"</tspan></text>
<text x="36" y="324" fill="#E6EDF3">}<tspan fill="#00FFFF">▌</tspan><animate attributeName="opacity" values="1;0.25;1" dur="1.4s" repeatCount="indefinite"/></text>
</g></svg>"""
(ROOT / "assets" / "hero-profile-mobile.svg").write_text(_hero)
(ROOT / "assets" / "hero-profile-mobile-static.svg").write_text(_re.sub(r"<animate\b[^>]*/>", "", _hero))
print("generated", len(list(BADGES.glob('*.svg'))), "badges + typing/matrix/now-playing/static/mobile hero")
