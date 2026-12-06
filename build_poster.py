"""Build script for the news-image-20261206 1024x1024 front-page editorial poster."""

from __future__ import annotations

import base64
import html
import json
import math
import re
import subprocess
from pathlib import Path
from typing import Any

from PIL import Image, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent
ASSETS_DIR = REPO_ROOT / "assets"
BUILD_TMP = REPO_ROOT / "build_tmp"
CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

STATUS_COLORS = {
    "OFFICIAL": "#1B5E96",
    "CONFIRMED": "#1F7A3E",
    "REPORTED": "#C57B14",
    "CLAIM": "#7A328A",
}


def img_data_uri(filename: str) -> str:
    """Encode an image in assets/ as a base64 data URI for deterministic offline rendering."""
    path = ASSETS_DIR / filename
    raw = path.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"


def svg_washington() -> str:
    """Crisp editorial vector diagram for Story #4 (Schumer 2028 retirement)."""
    return """<svg viewBox="0 0 220 84" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sky4" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1E3F72"/>
      <stop offset="100%" stop-color="#4A7BB8"/>
    </linearGradient>
  </defs>
  <rect width="220" height="84" fill="url(#sky4)"/>
  <rect y="58" width="220" height="26" fill="#172A4A"/>
  <g fill="#E9EEF5" transform="translate(14,8)">
    <rect x="6" y="34" width="72" height="14" rx="1"/>
    <rect x="20" y="25" width="44" height="10"/>
    <path d="M24,25 C24,9 60,9 60,25 Z"/>
    <rect x="38" y="3" width="8" height="7"/>
    <line x1="42" y1="0" x2="42" y2="4" stroke="#E9EEF5" stroke-width="2"/>
    <g fill="#2C4F82">
      <rect x="12" y="36" width="4" height="9"/><rect x="20" y="36" width="4" height="9"/>
      <rect x="28" y="36" width="4" height="9"/><rect x="36" y="36" width="4" height="9"/>
      <rect x="44" y="36" width="4" height="9"/><rect x="52" y="36" width="4" height="9"/>
      <rect x="60" y="36" width="4" height="9"/><rect x="68" y="36" width="4" height="9"/>
    </g>
  </g>
  <g transform="translate(106,13)">
    <rect x="0" y="2" width="98" height="40" rx="4" fill="#11223E" stroke="#7FA8DC" stroke-width="1.2"/>
    <text x="49" y="21" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="16.5" fill="#F2BE38">2028</text>
    <line x1="16" y1="15.5" x2="82" y2="15.5" stroke="#D9383A" stroke-width="2.4" stroke-linecap="round"/>
    <text x="49" y="35" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="9.5" fill="#DCE8F8" letter-spacing="0.4">NO RE-ELECTION</text>
  </g>
</svg>"""


def svg_ljubljana() -> str:
    """Crisp editorial vector diagram for Story #5 (Slovenia referendum)."""
    return """<svg viewBox="0 0 220 84" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
  <rect width="220" height="84" fill="#EBF1F6"/>
  <rect x="0" y="0" width="220" height="4" fill="#FFFFFF"/>
  <rect x="0" y="4" width="220" height="4" fill="#005DA4"/>
  <rect x="0" y="8" width="220" height="4" fill="#ED1C24"/>
  <g transform="translate(18,22)">
    <rect x="0" y="13" width="52" height="23" rx="2" fill="#FFFFFF" stroke="#152542" stroke-width="1.5"/>
    <rect x="9" y="16" width="34" height="3.5" rx="1" fill="#152542"/>
    <polygon points="16,0 38,3 34,18 12,15" fill="#FFF8DC" stroke="#152542" stroke-width="1.2"/>
    <path d="M20,7.5 L24,10.5 L31,4.5" fill="none" stroke="#1F7A3E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <g transform="translate(104,20)">
    <text x="0" y="10" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="10" fill="#152542">TURNOUT BAR</text>
    <rect x="0" y="14" width="102" height="16" rx="2.5" fill="#D5DFE8" stroke="#8CA0B5" stroke-width="1"/>
    <rect x="0" y="14" width="26" height="16" rx="2.5" fill="#1B5E96"/>
    <line x1="26" y1="12" x2="26" y2="32" stroke="#C01E24" stroke-width="2"/>
    <text x="32" y="25.5" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="10.8" fill="#152542">20% MIN</text>
  </g>
</svg>"""


def svg_baikal() -> str:
    """Crisp editorial vector diagram for Story #8 (Lake Baikal M6.0 quake)."""
    return """<svg viewBox="0 0 220 84" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sky8" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D7E8F5"/>
      <stop offset="100%" stop-color="#F5F8FB"/>
    </linearGradient>
  </defs>
  <rect width="220" height="84" fill="url(#sky8)"/>
  <polygon points="0,42 26,20 56,37 92,16 126,40 166,24 220,42 220,84 0,84" fill="#89A7C2"/>
  <path d="M0,42 Q70,36 130,42 T220,40 L220,84 L0,84 Z" fill="#1D5B8E"/>
  <polyline points="6,52 42,52 52,49 60,55 68,44 76,58 84,22 92,59 100,32 108,56 116,47 126,53 138,52 214,52"
            fill="none" stroke="#F2BE38" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="84" cy="22" r="3.6" fill="#C01E24" stroke="#FFFFFF" stroke-width="1.2"/>
  <rect x="134" y="8" width="76" height="21" rx="3" fill="#152542"/>
  <text x="172" y="22.5" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="13" fill="#F2BE38">M 6.0</text>
  <rect x="134" y="32" width="76" height="15" rx="2.5" fill="#1F7A3E"/>
  <text x="172" y="42.5" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="8.8" fill="#FFFFFF">0 CASUALTIES</text>
</svg>"""


def svg_mercosur() -> str:
    """Crisp editorial vector diagram for Story #9 (South Korea & Mercosur FTA)."""
    return """<svg viewBox="0 0 220 84" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
  <rect width="220" height="84" fill="#0F3542"/>
  <g stroke="#1E586B" stroke-width="0.8" fill="none">
    <ellipse cx="110" cy="36" rx="95" ry="25"/>
    <line x1="15" y1="36" x2="205" y2="36"/>
  </g>
  <g transform="translate(14,22)">
    <rect width="74" height="28" rx="4" fill="#184E5E" stroke="#53B89A" stroke-width="1.2"/>
    <text x="37" y="13" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="10" fill="#7CE0BE">MERCOSUR</text>
    <text x="37" y="23.5" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="8.6" fill="#FFFFFF">270M PEOPLE</text>
  </g>
  <g transform="translate(132,22)">
    <rect width="74" height="28" rx="4" fill="#184E5E" stroke="#F2BE38" stroke-width="1.2"/>
    <text x="37" y="13" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="10" fill="#F2BE38">S. KOREA</text>
    <text x="37" y="23.5" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="8.6" fill="#FFFFFF">FTA TALKS</text>
  </g>
  <path d="M88,36 Q110,20 132,36" fill="none" stroke="#F2BE38" stroke-width="2.1" stroke-dasharray="4,2"/>
  <polygon points="132,36 125,32 127,39" fill="#F2BE38"/>
</svg>"""


def build_world_map_svg(pins: list[dict[str, Any]]) -> str:
    """Project Natural Earth 110m land polygons and place 13 non-overlapping numbered pins."""
    w, h = 218.0, 178.0
    lon_min, lon_max = -128.0, 168.0
    lat_min, lat_max = -56.0, 74.0

    def proj(lon: float, lat: float) -> tuple[float, float]:
        x = (lon - lon_min) / (lon_max - lon_min) * w
        y = (lat_max - lat) / (lat_max - lat_min) * h
        return x, y

    geo = json.loads((ASSETS_DIR / "ne_110m_land.geojson").read_text(encoding="utf-8"))
    paths: list[str] = []

    def ring_to_d(ring: list[list[float]]) -> str:
        pts = [proj(pt[0], pt[1]) for pt in ring]
        if len(pts) < 3:
            return ""
        segs = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
        for px, py in pts[1:]:
            segs.append(f"L{px:.1f},{py:.1f}")
        segs.append("Z")
        return "".join(segs)

    for feat in geo.get("features", []):
        geom = feat.get("geometry", {})
        gtype = geom.get("type")
        coords = geom.get("coordinates", [])
        if gtype == "Polygon":
            d = "".join(ring_to_d(r) for r in coords)
            if d:
                paths.append(d)
        elif gtype == "MultiPolygon":
            for poly in coords:
                d = "".join(ring_to_d(r) for r in poly)
                if d:
                    paths.append(d)

    placed = []
    for p in pins:
        ax, ay = proj(p["lon"], p["lat"])
        placed.append(
            {
                "id": p["id"],
                "color": STATUS_COLORS[p["status"]],
                "ax": ax,
                "ay": ay,
                "x": ax,
                "y": ay,
            }
        )

    min_dist = 14.5
    margin = 8.5
    for _ in range(180):
        moved = False
        for i in range(len(placed)):
            for j in range(i + 1, len(placed)):
                dx = placed[j]["x"] - placed[i]["x"]
                dy = placed[j]["y"] - placed[i]["y"]
                dist = math.hypot(dx, dy)
                if dist < min_dist:
                    moved = True
                    if dist < 1e-4:
                        dx, dy, dist = 0.7, -0.7, 1.0
                    push = (min_dist - dist) * 0.55
                    ux, uy = dx / dist, dy / dist
                    placed[i]["x"] -= ux * push
                    placed[i]["y"] -= uy * push
                    placed[j]["x"] += ux * push
                    placed[j]["y"] += uy * push
        for item in placed:
            item["x"] = max(margin, min(w - margin, item["x"]))
            item["y"] = max(margin, min(h - margin, item["y"]))
        if not moved:
            break

    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            d = math.hypot(placed[j]["x"] - placed[i]["x"], placed[j]["y"] - placed[i]["y"])
            assert d >= 13.0, f"Map pins {placed[i]['id']} and {placed[j]['id']} too close: {d:.2f}px"

    land_path = " ".join(paths)
    pin_els: list[str] = []
    for item in placed:
        dx = item["x"] - item["ax"]
        dy = item["y"] - item["ay"]
        if math.hypot(dx, dy) > 4.0:
            pin_els.append(
                f'<line x1="{item["ax"]:.1f}" y1="{item["ay"]:.1f}" x2="{item["x"]:.1f}" y2="{item["y"]:.1f}" stroke="#152542" stroke-width="0.9" opacity="0.75"/>'
            )
            pin_els.append(f'<circle cx="{item["ax"]:.1f}" cy="{item["ay"]:.1f}" r="1.6" fill="#152542"/>')
        pin_els.append(
            f'<g transform="translate({item["x"]:.1f},{item["y"]:.1f})">'
            f'<circle r="6.6" fill="{item["color"]}" stroke="#FFFFFF" stroke-width="1.3"/>'
            f'<text y="2.8" text-anchor="middle" font-family="Calibri,Arial,sans-serif" font-weight="700" font-size="8.4" fill="#FFFFFF">{item["id"]}</text>'
            f"</g>"
        )

    return f"""<svg viewBox="0 0 {w:.0f} {h:.0f}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">
  <rect width="{w:.0f}" height="{h:.0f}" fill="#DCEAF5"/>
  <g stroke="#C7DAEA" stroke-width="0.5" opacity="0.7">
    <line x1="0" y1="{proj(0,0)[1]:.1f}" x2="{w:.0f}" y2="{proj(0,0)[1]:.1f}" stroke-dasharray="2,2"/>
  </g>
  <path d="{land_path}" fill="#B8D5A8" stroke="#7EA46D" stroke-width="0.55" fill-rule="evenodd"/>
  {"".join(pin_els)}
</svg>"""


def main() -> None:
    """Assemble HTML, run strict DOM audit, render 2x supersampled PNG, sharpen & optimize entry.png."""
    BUILD_TMP.mkdir(parents=True, exist_ok=True)

    numbers = [
        {"num": "6", "pin": 1, "label": "Killed in Gaza City strike"},
        {"num": "117/127", "pin": 2, "label": "Russian drones downed"},
        {"num": "47 / 61", "pin": 3, "label": "Eisenkot bloc vs majority"},
        {"num": "20%", "pin": 5, "label": "Slovenia turnout bar"},
        {"num": "M 6.0", "pin": 8, "label": "Lake Baikal quake, Russia"},
        {"num": "Lap 57", "pin": 13, "label": "Verstappen F1 pass"},
    ]

    heroes = [
        {
            "id": 1,
            "loc": "GAZA CITY",
            "badge": "PRE-DAWN STRIKE",
            "status": "CONFIRMED",
            "callout": "6 KILLED · 8 WOUNDED",
            "kicker": "MIDDLE EAST · WAR",
            "kcolor": "#B81D24",
            "headline": "Israeli strike kills Hamas military chief in Gaza",
            "summary": "Pre-dawn blast hits apartment block; Israel & Hamas confirm Nafiz Sobaih died with 3 aides.",
            "why": "5th Hamas military chief killed since 2023.",
            "source": "Sun 6 Dec · AP · Times of Israel · Hamas",
            "art": img_data_uri("art_01_gaza.png"),
            "lon": 34.47,
            "lat": 31.50,
        },
        {
            "id": 2,
            "loc": "KYIV · TVER",
            "badge": "ARMED FORCES DAY",
            "status": "OFFICIAL",
            "callout": "117 OF 127 DOWNED",
            "kicker": "EUROPE · WAR",
            "kcolor": "#1B5E96",
            "headline": "Russia sends 127 drones; Kyiv hits fuel plant",
            "summary": "Ukraine downs 117 drones on Armed Forces Day; Kyiv drones hit a missile-fuel plant in Tver.",
            "why": "Winter grid strikes intensify on both sides.",
            "source": "Sun 6 Dec · Ukraine Air Force · Tver Gov. · Ukrinform",
            "art": img_data_uri("art_02_ukraine.png"),
            "lon": 30.52,
            "lat": 50.45,
        },
        {
            "id": 3,
            "loc": "JERUSALEM",
            "badge": "47 / 61 SEATS",
            "status": "CONFIRMED",
            "callout": "MIDNIGHT DEADLINE",
            "kicker": "ISRAEL · POLITICS",
            "kcolor": "#B81D24",
            "headline": "Eisenkot hits coalition deadline to oust Netanyahu",
            "summary": "Opposition's 28-day mandate ends at midnight; 47-seat bloc seeks ultra-Orthodox or minority aid.",
            "why": "Knesset vote in 7 days could end his rule.",
            "source": "Sun 6 Dec · AP · Guardian · Times of Israel",
            "art": img_data_uri("art_03_jerusalem.png"),
            "lon": 35.21,
            "lat": 31.77,
        },
    ]

    row2 = [
        {
            "id": 4,
            "loc": "WASHINGTON",
            "status": "OFFICIAL",
            "callout": "RETIRING 2028",
            "kicker": "UNITED STATES · POLITICS",
            "kcolor": "#1B5E96",
            "headline": "Schumer will not seek re-election in 2028",
            "deck": "Dem leader to \"pass the torch.\"",
            "source": "Sun · Washington Post · CBS · NPR",
            "svg": svg_washington(),
            "lon": -77.04,
            "lat": 38.91,
        },
        {
            "id": 5,
            "loc": "LJUBLJANA",
            "status": "OFFICIAL",
            "callout": "20% TURNOUT BAR",
            "kicker": "SLOVENIA · REFERENDUM",
            "kcolor": "#1B5E96",
            "headline": "Slovenians vote on PM Janša's reform laws",
            "deck": "Unions forced tax & health vote.",
            "source": "Sun · DVK · STA · AP",
            "svg": svg_ljubljana(),
            "lon": 14.51,
            "lat": 46.05,
        },
        {
            "id": 6,
            "loc": "NYALA, SUDAN",
            "status": "CLAIM",
            "callout": "IL-76 DESTROYED",
            "kicker": "AFRICA · WAR",
            "kcolor": "#1F7A3E",
            "headline": "Sudan army says drone hit RSF plane",
            "deck": "Dawn strike hits Il-76 at Nyala.",
            "source": "Sun · Sudan Tribune · SAF",
            "art": img_data_uri("art_06_sudan.png"),
            "lon": 24.88,
            "lat": 12.05,
        },
        {
            "id": 7,
            "loc": "EASTERN DRC",
            "status": "OFFICIAL",
            "callout": "2 DRIVERS KILLED",
            "kicker": "AFRICA · HEALTH",
            "kcolor": "#C57B14",
            "headline": "WHO: Attack kills 2 Ebola supply drivers",
            "deck": "Ituri & N. Kivu violence stalls care.",
            "source": "Sun · WHO · UN News",
            "art": img_data_uri("art_07_drc.png"),
            "lon": 29.50,
            "lat": 1.00,
        },
        {
            "id": 8,
            "loc": "LAKE BAIKAL",
            "status": "OFFICIAL",
            "callout": "MAGNITUDE 6.0",
            "kicker": "RUSSIA · EARTHQUAKE",
            "kcolor": "#1B5E96",
            "headline": "M 6.0 earthquake strikes Lake Baikal",
            "deck": "06:43 UTC tremor; no casualties.",
            "source": "Sun · EMERCOM · Anadolu",
            "svg": svg_baikal(),
            "lon": 106.50,
            "lat": 52.50,
        },
    ]

    row3 = [
        {
            "id": 9,
            "loc": "MONTEVIDEO · SEOUL",
            "status": "OFFICIAL",
            "callout": "$3.6T BLOC",
            "kicker": "SOUTH AMERICA · TRADE",
            "kcolor": "#1B5E96",
            "headline": "Korea & Mercosur resume FTA talks",
            "deck": "Talks restart after 5-yr freeze.",
            "source": "Sun · Korea Trade Min. · WAM",
            "svg": svg_mercosur(),
            "lon": -56.16,
            "lat": -34.90,
        },
        {
            "id": 10,
            "loc": "MEXICO CITY",
            "status": "REPORTED",
            "callout": "INE MARCHES",
            "kicker": "MEXICO · PROTESTS",
            "kcolor": "#C57B14",
            "headline": "\"Marea Mexicana\" rallies for voting body",
            "deck": "City marches back INE autonomy.",
            "source": "Sun · El País · Claro Sports",
            "art": img_data_uri("art_10_mexico.png"),
            "lon": -99.13,
            "lat": 19.43,
        },
        {
            "id": 11,
            "loc": "MALANG, INDONESIA",
            "status": "CONFIRMED",
            "callout": "2+ KILLED",
            "kicker": "ASIA · DISASTER",
            "kcolor": "#B81D24",
            "headline": "Pre-dawn market collapse kills 2+",
            "deck": "Singosari market falls, E. Java.",
            "source": "Sun · AP · Straits Times",
            "art": img_data_uri("art_11_malang.png"),
            "lon": 112.63,
            "lat": -7.98,
        },
        {
            "id": 12,
            "loc": "SYDNEY",
            "status": "CONFIRMED",
            "callout": "1 YEAR ON",
            "kicker": "AUSTRALIA · MEMORIAL",
            "kcolor": "#1F7A3E",
            "headline": "Thousands mourn at Bondi Beach vigil",
            "deck": "Marks 1 year since attack.",
            "source": "Sun · NSW Gov · Independent",
            "art": img_data_uri("art_12_sydney.png"),
            "lon": 151.21,
            "lat": -33.87,
        },
        {
            "id": 13,
            "loc": "ABU DHABI",
            "status": "OFFICIAL",
            "callout": "LAP 57 PASS",
            "kicker": "SPORTS · FORMULA 1",
            "kcolor": "#1F7A3E",
            "headline": "Verstappen wins F1 finale on lap 57",
            "deck": "Beats Piastri; Antonelli 3rd.",
            "source": "Sun · Formula 1 · Crash.net",
            "art": img_data_uri("art_13_abudhabi.png"),
            "lon": 54.60,
            "lat": 24.47,
        },
    ]

    briefs_left = [
        (14, "OFFICIAL", "IMF", "Staff deal unlocks $1.6B for Ukraine", "IMF"),
        (15, "CONFIRMED", "Doha", "UN chief meets Iran FM on Hormuz", "AP"),
        (16, "OFFICIAL", "Tehran", "Iran warns planes of Oman jamming", "Gulf News"),
        (17, "OFFICIAL", "Nicosia", "N. Cyprus holds joint snap & local vote", "AA"),
        (18, "OFFICIAL", "Vatican", "Pope Leo urges Gaza & Ukraine aid", "Vatican"),
        (19, "CONFIRMED", "Rome", "Meloni hosts Le Pen, 1st talks in 10 yrs", "AJ"),
        (20, "OFFICIAL", "Riyadh", "Coalition downs drones; hits Sanaa", "Arab News"),
        (21, "CONFIRMED", "Beirut", "Hezbollah unrest continues; 80+ hurt", "AJ"),
        (22, "OFFICIAL", "Fujian", "China detains 5 after Sat tunnel kills 26", "NPR"),
        (23, "REPORTED", "Plateau", "Nigeria Barkin Ladi raids toll hits 80", "AJ"),
        (24, "OFFICIAL", "Durban", "South Africa warns of 4–6 m waves", "SAWS"),
        (25, "OFFICIAL", "DR Congo", "US, EU & UK condemn FRN push", "France MFA"),
    ]

    briefs_right = [
        (26, "OFFICIAL", "Madurai", "Modi visits Thiruparankundram temple", "Hindu"),
        (27, "OFFICIAL", "Helsinki", "Finland marks 109th Independence Day", "Yle"),
        (28, "OFFICIAL", "Madrid", "Spain marks 48th Constitution Day", "El Const."),
        (29, "OFFICIAL", "Narva", "France pledges 50% Russian visa cut", "AJ"),
        (30, "OFFICIAL", "Quito", "Ecuador floods: 38 dead, 165,000 hit", "SNGR"),
        (31, "OFFICIAL", "Lima", "Pan-Am Pelota opens with 13 nations", "Alma"),
        (32, "OFFICIAL", "Rio", "Mogi Basquete wins Liga Sudamericana", "FIBA"),
        (33, "OFFICIAL", "Cape Town", "SA men & Australia women win SVNS", "SVNS"),
        (34, "OFFICIAL", "London", "200th North London derby leads EPL", "NBC"),
        (35, "OFFICIAL", "Belfast", "UEFA holds Euro 2028 draw, 54 teams", "UEFA"),
        (36, "OFFICIAL", "Geneva", "Game 10 live; Sindarov led 5½–3½ after 9", "FIDE"),
        (37, "REPORTED", "Climate", "Study: rocket emissions 4× in 2020–25", "Eos"),
    ]

    all_pins = [{"id": c["id"], "status": c["status"], "lon": c["lon"], "lat": c["lat"]} for c in heroes + row2 + row3]
    map_svg = build_world_map_svg(all_pins)

    def esc(s: str) -> str:
        return html.escape(s, quote=True)

    def pill(status: str, small: bool = False) -> str:
        cls = "status-pill small" if small else "status-pill"
        return f'<span class="{cls}" style="background:{STATUS_COLORS[status]};">{esc(status)}</span>'

    numbers_html = "".join(
        f"""<div class="num-cell">
          <div class="num-top">
            <span class="num-val">{esc(n["num"])}</span>
            <span class="num-pin">{n["pin"]}</span>
          </div>
          <div class="num-lbl">{esc(n["label"])}</div>
        </div>"""
        for n in numbers
    )

    heroes_html = "".join(
        f"""<article class="hero-card">
          <div class="hero-art">
            <img src="{c["art"]}" alt="{esc(c["loc"])}"/>
            <div class="loc-pill"><span class="pin-dot">{c["id"]}</span><span>{esc(c["loc"])}</span></div>
            <div class="top-badge">{esc(c["badge"])}</div>
            <div class="cap-band">
              {pill(c["status"])}
              <span class="cap-callout">{esc(c["callout"])}</span>
            </div>
          </div>
          <div class="hero-body">
            <div class="kicker" style="color:{c["kcolor"]};">{esc(c["kicker"])}</div>
            <h2 class="hero-hl">{esc(c["headline"])}</h2>
            <p class="hero-sum">{esc(c["summary"])}</p>
            <div class="why-row"><span class="why-tag">WHY IT MATTERS</span> {esc(c["why"])}</div>
            <div class="src-row">{esc(c["source"])}</div>
          </div>
        </article>"""
        for c in heroes
    )

    def render_small_cards(cards: list[dict[str, Any]]) -> str:
        out = []
        for c in cards:
            media = f'<img src="{c["art"]}" alt="{esc(c["loc"])}"/>' if "art" in c else c["svg"]
            out.append(
                f"""<article class="sm-card">
                  <div class="sm-art">
                    {media}
                    <div class="loc-pill sm"><span class="pin-dot sm">{c["id"]}</span><span>{esc(c["loc"])}</span></div>
                    <div class="cap-band sm">
                      {pill(c["status"], small=True)}
                      <span class="cap-callout sm">{esc(c["callout"])}</span>
                    </div>
                  </div>
                  <div class="sm-body">
                    <div class="kicker sm" style="color:{c["kcolor"]};">{esc(c["kicker"])}</div>
                    <h3 class="sm-hl">{esc(c["headline"])}</h3>
                    <p class="sm-deck">{esc(c["deck"])}</p>
                    <div class="src-row sm">{esc(c["source"])}</div>
                  </div>
                </article>"""
            )
        return "".join(out)

    def render_brief_col(items: list[tuple[int, str, str, str, str]]) -> str:
        return "".join(
            f"""<div class="brief-item">
              <span class="sq" style="background:{STATUS_COLORS[st]};"></span>
              <span class="b-num">{idx}</span>
              <span class="b-loc">{esc(loc)}</span>
              <span class="b-txt">{esc(txt)} <span class="b-src">({esc(src)})</span></span>
            </div>"""
            for idx, st, loc, txt, src in items
        )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1024px;
    height: 1024px;
    overflow: hidden;
    background: #FAF8F2;
    color: #11151C;
    font-family: "Calibri", "Segoe UI", Arial, sans-serif;
    font-weight: 400;
    font-variant-numeric: tabular-nums lining-nums;
    -webkit-font-smoothing: antialiased;
  }}
  .page {{
    width: 1024px;
    height: 1024px;
    padding: 0;
    display: flex;
    flex-direction: column;
  }}
  .content {{
    flex: 1;
    padding: 3px 6px 2px 6px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 3px;
    min-height: 0;
  }}

  /* Full-bleed Masthead */
  .masthead {{
    width: 1024px;
    background: #152542;
    color: #FFFFFF;
    padding: 4px 12px 3.5px 12px;
    display: flex;
    flex-direction: column;
    gap: 2px;
    flex-shrink: 0;
  }}
  .mast-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 1px solid rgba(255,255,255,0.22);
    padding-bottom: 2px;
  }}
  .mast-kicker {{
    font-size: 11.2px;
    font-weight: 700;
    letter-spacing: 0.7px;
    color: #F2BE38;
    margin-bottom: 1px;
  }}
  .mast-date {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 52px;
    font-weight: 700;
    line-height: 0.94;
    letter-spacing: -0.7px;
    color: #FFFFFF;
  }}
  .mast-right {{
    text-align: right;
    line-height: 1.12;
  }}
  .mast-count {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 31px;
    font-weight: 700;
    color: #FFFFFF;
  }}
  .mast-meta {{
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.4px;
    color: #F2BE38;
  }}
  .mast-ticker {{
    font-size: 13px;
    font-weight: 700;
    color: #FFFFFF;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .mast-ticker .sep {{ color: #F2BE38; margin: 0 5px; }}

  /* Numbers Strip */
  .numbers-strip {{
    display: flex;
    border: 1px solid #CFC8BA;
    background: #FFFFFF;
    height: 45px;
    flex-shrink: 0;
  }}
  .num-lead {{
    width: 86px;
    background: #C01E24;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 11.5px;
    line-height: 1.1;
    letter-spacing: 0.3px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 8px;
    flex-shrink: 0;
  }}
  .num-cell {{
    flex: 1;
    border-left: 1px solid #DFD9CC;
    padding: 2px 7px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    min-width: 0;
  }}
  .num-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .num-val {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 25px;
    font-weight: 700;
    line-height: 1.02;
    letter-spacing: -0.4px;
    color: #152542;
  }}
  .num-pin {{
    width: 17px;
    height: 17px;
    border-radius: 50%;
    background: #152542;
    color: #FFFFFF;
    font-size: 10.5px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}
  .num-lbl {{
    font-size: 12.2px;
    color: #11151C;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  /* Shared Card Chrome */
  .loc-pill {{
    position: absolute;
    top: 5px;
    left: 5px;
    background: rgba(16, 30, 56, 0.92);
    color: #FFFFFF;
    border-radius: 3px;
    padding: 1.5px 6px 1.5px 3px;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.25px;
  }}
  .loc-pill.sm {{
    top: 4px;
    left: 4px;
    padding: 1px 5px 1px 2.5px;
    font-size: 10.2px;
    gap: 3px;
  }}
  .pin-dot {{
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: #FFFFFF;
    color: #152542;
    font-size: 11px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }}
  .pin-dot.sm {{
    width: 13.5px;
    height: 13.5px;
    font-size: 9.5px;
  }}
  .top-badge {{
    position: absolute;
    top: 5px;
    right: 5px;
    background: #B81D24;
    color: #FFFFFF;
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.3px;
    padding: 2px 5.5px;
    border-radius: 2px;
  }}
  .cap-band {{
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 24px;
    background: rgba(15, 28, 52, 0.94);
    padding: 0 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .cap-band.sm {{
    height: 20px;
    padding: 0 5px;
  }}
  .status-pill {{
    color: #FFFFFF;
    border: 1px solid rgba(255,255,255,0.85);
    border-radius: 2px;
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.35px;
    padding: 1px 4.5px;
    line-height: 1.08;
  }}
  .status-pill.small {{
    font-size: 9.5px;
    padding: 0.5px 3.5px;
  }}
  .cap-callout {{
    color: #F2BE38;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 0.2px;
  }}
  .cap-callout.sm {{
    font-size: 11.8px;
  }}

  /* Hero Row */
  .hero-row {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
    height: 256px;
    flex-shrink: 0;
  }}
  .hero-card {{
    background: #FFFFFF;
    border: 1px solid #CFC8BA;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .hero-art {{
    position: relative;
    height: 126px;
    flex-shrink: 0;
    overflow: hidden;
    background: #152542;
  }}
  .hero-art img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }}
  .hero-body {{
    padding: 3px 8px 3px 8px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
    min-height: 0;
  }}
  .kicker {{
    font-size: 11.8px;
    font-weight: 700;
    letter-spacing: 0.45px;
  }}
  .kicker.sm {{
    font-size: 10.6px;
    letter-spacing: 0.35px;
  }}
  .hero-hl {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 21.5px;
    font-weight: 700;
    line-height: 1.06;
    color: #11151C;
    margin: 0;
  }}
  .hero-sum {{
    font-size: 13.2px;
    line-height: 1.14;
    color: #11151C;
  }}
  .why-row {{
    font-size: 12px;
    line-height: 1.12;
    color: #11151C;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .why-tag {{
    color: #C01E24;
    font-weight: 700;
    letter-spacing: 0.2px;
    margin-right: 3px;
  }}
  .src-row {{
    font-size: 11.2px;
    color: #475060;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  /* Small Card Rows */
  .sm-row {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 6px;
    height: 156px;
    flex-shrink: 0;
  }}
  .sm-card {{
    background: #FFFFFF;
    border: 1px solid #CFC8BA;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .sm-art {{
    position: relative;
    height: 76px;
    flex-shrink: 0;
    overflow: hidden;
    background: #152542;
  }}
  .sm-art img, .sm-art svg {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }}
  .sm-body {{
    padding: 2.5px 6px 2.5px 6px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    flex: 1;
    min-height: 0;
  }}
  .sm-hl {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 15.2px;
    font-weight: 700;
    line-height: 1.05;
    color: #11151C;
  }}
  .sm-deck {{
    font-size: 12px;
    line-height: 1.12;
    color: #11151C;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .src-row.sm {{
    font-size: 11px;
    color: #475060;
  }}

  /* Bottom Split: Map + 24 Briefs (12 per column) */
  .bottom-split {{
    display: grid;
    grid-template-columns: 224px 1fr;
    gap: 6px;
    height: 214px;
    flex-shrink: 0;
  }}
  .panel {{
    background: #FFFFFF;
    border: 1px solid #CFC8BA;
    padding: 3px 6px;
    display: flex;
    flex-direction: column;
    min-width: 0;
  }}
  .panel-hdr {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 2px;
    flex-shrink: 0;
  }}
  .panel-title {{
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.35px;
    color: #C01E24;
  }}
  .panel-sub {{
    font-size: 12.4px;
    color: #475060;
  }}
  .map-wrap {{
    flex: 1;
    border: 1px solid #C8D6E2;
    overflow: hidden;
    background: #DCEAF5;
  }}
  .briefs-grid {{
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    align-content: space-between;
    min-height: 0;
  }}
  .brief-col {{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
    min-width: 0;
  }}
  .brief-item {{
    display: flex;
    align-items: center;
    gap: 3.5px;
    font-size: 15px;
    line-height: 1.0;
    white-space: nowrap;
    overflow: hidden;
  }}
  .sq {{
    width: 8px;
    height: 8px;
    flex-shrink: 0;
    border-radius: 1px;
  }}
  .b-num {{
    font-weight: 700;
    color: #152542;
    width: 18px;
    flex-shrink: 0;
  }}
  .b-loc {{
    font-weight: 700;
    color: #11151C;
    flex-shrink: 0;
  }}
  .b-txt {{
    color: #11151C;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .b-src {{
    color: #475060;
    font-size: 13px;
  }}

  /* Footer: DATE CHECK + HOW SURE */
  .date-check {{
    border: 1.5px solid #C01E24;
    background: #FDF5F5;
    padding: 3px 8px;
    font-size: 13.2px;
    line-height: 1.18;
    color: #11151C;
    flex-shrink: 0;
  }}
  .date-check > div {{
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .dc-badge {{
    display: inline-block;
    background: #C01E24;
    color: #FFFFFF;
    font-size: 11.8px;
    font-weight: 700;
    letter-spacing: 0.35px;
    padding: 0.5px 5px;
    border-radius: 2px;
    margin-right: 5px;
  }}
  .dc-red {{ color: #B81D24; font-weight: 700; }}
  .legend-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 13.4px;
    color: #11151C;
    padding: 0 2px;
    height: 22px;
    flex-shrink: 0;
  }}
  .legend-left {{
    display: flex;
    align-items: center;
    gap: 11px;
  }}
  .leg-title {{
    font-weight: 700;
    color: #152542;
    letter-spacing: 0.35px;
  }}
  .leg-item {{
    display: inline-flex;
    align-items: center;
    gap: 4.5px;
  }}
  .legend-bar .status-pill {{
    font-size: 11.4px;
    padding: 1.5px 5.5px;
  }}
  .legend-right {{
    font-size: 12.4px;
    color: #475060;
  }}
  #audit-json {{ display: none; }}
</style>
</head>
<body>
<div class="page">
  <header class="masthead">
    <div class="mast-top">
      <div>
        <div class="mast-kicker">THE WORLD IN ONE DAY · EVERY STORY DATED AND SOURCED</div>
        <h1 class="mast-date">Sunday 6 December 2026</h1>
      </div>
      <div class="mast-right">
        <div class="mast-count">37 stories</div>
        <div class="mast-meta">6 CONTINENTS · 13 PICTURED</div>
        <div class="mast-meta">ALL DATED 6 DEC · TIMES UTC</div>
      </div>
    </div>
    <div class="mast-ticker">
      Hamas military chief killed<span class="sep">·</span>127 Russian drones hit Ukraine<span class="sep">·</span>Israel coalition deadline<span class="sep">·</span>Schumer won't run in 2028<span class="sep">·</span>Verstappen wins F1 finale
    </div>
  </header>

  <div class="content">
    <section class="numbers-strip">
      <div class="num-lead">SUNDAY IN<br/>NUMBERS</div>
      {numbers_html}
    </section>

    <section class="hero-row">
      {heroes_html}
    </section>

    <section class="sm-row">
      {render_small_cards(row2)}
    </section>

    <section class="sm-row">
      {render_small_cards(row3)}
    </section>

    <section class="bottom-split">
      <div class="panel">
        <div class="panel-hdr">
          <span class="panel-title">WHERE IT HAPPENED</span>
          <span class="panel-sub">pins 1–13</span>
        </div>
        <div class="map-wrap">{map_svg}</div>
      </div>
      <div class="panel">
        <div class="panel-hdr">
          <span class="panel-title">ALSO ON SUNDAY 6 DECEMBER</span>
          <span class="panel-sub">24 more stories · source in brackets · square = how sure</span>
        </div>
        <div class="briefs-grid">
          <div class="brief-col">{render_brief_col(briefs_left)}</div>
          <div class="brief-col">{render_brief_col(briefs_right)}</div>
        </div>
      </div>
    </section>

    <footer class="date-check">
      <div><span class="dc-badge">DATE CHECK</span><strong>All 37 stories happened or were first reported on Sunday 6 December 2026 (UTC); each names its source.</strong></div>
      <div><strong>Left out (other days):</strong> Nidal Hasan (<span class="dc-red">Sat 5</span>) · Reko Diq (<span class="dc-red">Fri 4–Sat 5</span>) · Lula surgery (<span class="dc-red">Sat 5</span>) · MI6 speech (<span class="dc-red">Sat 5</span>) · SpaceX NROL-132 (<span class="dc-red">Sat 5</span>) · Bitcoin &lt;$53k (<span class="dc-red">Thu–Sat</span>)</div>
      <div><strong>Carried over:</strong> Fujian tunnel fire (late Sat; toll &amp; 5 held Sun) &amp; Nigeria Plateau toll (Thu–Sat raids; toll hit 80 Sun) for Sunday's new reports.</div>
    </footer>

    <div class="legend-bar">
      <div class="legend-left">
        <span class="leg-title">HOW SURE</span>
        <span class="leg-item">{pill("OFFICIAL")} an authority's own word</span>
        <span class="leg-item">{pill("CONFIRMED")} two or more outlets</span>
        <span class="leg-item">{pill("REPORTED")} one outlet</span>
        <span class="leg-item">{pill("CLAIM")} one side, unverified</span>
      </div>
      <div class="legend-right">Pictures are drawings, not photos.</div>
    </div>
  </div>
</div>
<pre id="audit-json"></pre>
<script>
  (() => {{
    const page = document.querySelector('.page');
    const briefs = Array.from(document.querySelectorAll('.brief-item')).map((el, i) => {{
      const txt = el.querySelector('.b-txt');
      return {{
        idx: i + 14,
        h: Math.round(el.getBoundingClientRect().height * 10) / 10,
        clipped: txt.scrollWidth > txt.clientWidth || el.scrollWidth > el.clientWidth
      }};
    }});
    const whys = Array.from(document.querySelectorAll('.why-row')).map((el, i) => ({{
      idx: i + 1,
      clipped: el.scrollWidth > el.clientWidth + 1
    }}));
    const srcs = Array.from(document.querySelectorAll('.src-row')).map((el, i) => ({{
      idx: i + 1,
      clipped: el.scrollWidth > el.clientWidth + 1
    }}));
    const decks = Array.from(document.querySelectorAll('.sm-deck')).map((el, i) => ({{
      idx: i + 4,
      clipped: el.scrollWidth > el.clientWidth + 1
    }}));
    const smHls = Array.from(document.querySelectorAll('.sm-hl')).map((el, i) => ({{
      idx: i + 4,
      h: Math.round(el.getBoundingClientRect().height * 10) / 10
    }}));
    const heroSums = Array.from(document.querySelectorAll('.hero-sum')).map((el, i) => ({{
      idx: i + 1,
      h: Math.round(el.getBoundingClientRect().height * 10) / 10
    }}));
    const dcRows = Array.from(document.querySelectorAll('.date-check > div')).map((el, i) => ({{
      idx: i + 1,
      h: Math.round(el.getBoundingClientRect().height * 10) / 10,
      clipped: el.scrollWidth > el.clientWidth + 1
    }}));
    const nums = Array.from(document.querySelectorAll('.num-lbl')).map((el, i) => ({{
      idx: i + 1,
      clipped: el.scrollWidth > el.clientWidth + 1
    }}));
    const ticker = document.querySelector('.mast-ticker');
    const cardsOverflow = Array.from(document.querySelectorAll('.hero-card, .sm-card')).map((el, i) => ({{
      idx: i + 1,
      overflowY: el.scrollHeight > el.clientHeight + 1
    }}));
    const audit = {{
      pageH: page.scrollHeight,
      pageW: page.scrollWidth,
      tickerClipped: ticker.scrollWidth > ticker.clientWidth + 1,
      numsClipped: nums.filter(n => n.clipped),
      decksClipped: decks.filter(d => d.clipped),
      smHlsTooTall: smHls.filter(x => x.h > 36),
      heroSumsTooTall: heroSums.filter(x => x.h > 36),
      dcClippedOrTall: dcRows.filter(x => x.clipped || x.h > 21),
      briefsClipped: briefs.filter(b => b.clipped),
      briefsWrapped: briefs.filter(b => b.h > 21),
      whysClipped: whys.filter(w => w.clipped),
      srcsClipped: srcs.filter(s => s.clipped),
      cardsOverflow: cardsOverflow.filter(c => c.overflowY)
    }};
    document.getElementById('audit-json').textContent = JSON.stringify(audit);
  }})();
</script>
</body>
</html>"""

    html_path = BUILD_TMP / "poster.html"
    raw_2048 = BUILD_TMP / "raw_2048.png"
    html_path.write_text(doc, encoding="utf-8")

    dump_cmd = [
        str(CHROME_EXE),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--force-device-scale-factor=1",
        "--window-size=1024,1024",
        "--dump-dom",
        html_path.resolve().as_uri(),
    ]
    dump_res = subprocess.run(dump_cmd, capture_output=True, text=True, check=True, encoding="utf-8")
    m = re.search(r'<pre id="audit-json">(.*?)</pre>', dump_res.stdout, re.S)
    assert m, "Failed to read audit-json from Chrome DOM dump"
    audit = json.loads(html.unescape(m.group(1)))
    print("DOM AUDIT:", json.dumps(audit))
    assert audit["pageH"] <= 1024 and audit["pageW"] <= 1024, f"Page overflow: {audit['pageW']}x{audit['pageH']}"
    assert not audit["tickerClipped"], "Masthead ticker clipped"
    assert not audit["numsClipped"], f"Clipped num-lbls: {audit['numsClipped']}"
    assert not audit["decksClipped"], f"Clipped sm-decks: {audit['decksClipped']}"
    assert not audit["smHlsTooTall"], f"Small headlines > 2 lines: {audit['smHlsTooTall']}"
    assert not audit["heroSumsTooTall"], f"Hero summaries > 2 lines: {audit['heroSumsTooTall']}"
    assert not audit["dcClippedOrTall"], f"DATE CHECK clipped or wrapped: {audit['dcClippedOrTall']}"
    assert not audit["briefsClipped"], f"Clipped briefs: {audit['briefsClipped']}"
    assert not audit["briefsWrapped"], f"Wrapped briefs: {audit['briefsWrapped']}"
    assert not audit["whysClipped"], f"Clipped why-rows: {audit['whysClipped']}"
    assert not audit["srcsClipped"], f"Clipped src-rows: {audit['srcsClipped']}"
    assert not audit["cardsOverflow"], f"Card overflow: {audit['cardsOverflow']}"

    shot_cmd = [
        str(CHROME_EXE),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=1024,1024",
        f"--screenshot={raw_2048}",
        html_path.resolve().as_uri(),
    ]
    subprocess.run(shot_cmd, check=True)

    im_2x = Image.open(raw_2048).convert("RGB")
    assert im_2x.size == (2048, 2048), f"Unexpected 2x size: {im_2x.size}"

    im = im_2x.resize((1024, 1024), Image.Resampling.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=0.55, percent=48, threshold=3))

    out_png = REPO_ROOT / "entry.png"
    im.save(out_png, format="PNG", optimize=True)
    size_png = out_png.stat().st_size
    print(f"Lossless PNG size: {size_png:,} bytes")

    if size_png > 1_048_576:
        out_jpg_buf = BUILD_TMP / "entry_q95.jpg"
        im.save(out_jpg_buf, format="JPEG", quality=95, optimize=True, subsampling=0)
        size_jpg = out_jpg_buf.stat().st_size
        print(f"JPEG q=95 size: {size_jpg:,} bytes")
        if size_jpg <= 1_048_576:
            out_png.write_bytes(out_jpg_buf.read_bytes())
        else:
            im.save(out_png, format="JPEG", quality=92, optimize=True)

    final_size = out_png.stat().st_size
    assert final_size <= 1_048_576, f"entry.png too large: {final_size}"
    print(f"Final entry.png size: {final_size:,} bytes ({final_size / 1024:.1f} KiB)")

    thumb = im.resize((300, 300), Image.Resampling.LANCZOS)
    thumb.save(BUILD_TMP / "preview_300.png", format="PNG")
    print("Wrote build_tmp/preview_300.png")


if __name__ == "__main__":
    main()
