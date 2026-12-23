import math
from pathlib import Path

OUT_DIR = Path(r"C:\Users\learn\.gemini\antigravity\scratch\Nikhil0311-cod")
ASSETS = OUT_DIR / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
(OUT_DIR / ".github" / "workflows").mkdir(parents=True, exist_ok=True)

FONT_STACK = "-apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO_STACK = "'JetBrains Mono', 'SFMono-Regular', ui-monospace, Menlo, Consolas, monospace"


def write_svg(name: str, content: str):
    (ASSETS / name).write_text(content.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Simplified real-world coastline polygons (lat, lon in degrees) for
# orthographic dotted globe centered on India (~20°N, 78°E)
# ---------------------------------------------------------------------------
INDIA_POLY = [
    (35.5, 74.5), (35.0, 77.5), (32.5, 79.0), (30.2, 81.0), (28.0, 81.5),
    (27.0, 88.2), (28.2, 92.0), (28.0, 96.2), (26.2, 95.5), (24.0, 93.2),
    (22.5, 92.5), (22.0, 88.8), (20.2, 86.5), (17.7, 83.4), (15.0, 80.1),
    (13.0, 80.3), (10.3, 79.8), (8.1, 77.5), (9.9, 76.2), (12.9, 74.8),
    (15.5, 73.8), (19.0, 72.8), (21.5, 72.5), (20.8, 70.5), (22.4, 68.9),
    (23.7, 68.2), (24.8, 70.8), (26.9, 70.0), (29.5, 73.5), (32.2, 74.4),
]

SRI_LANKA = [(9.7, 80.0), (8.2, 81.8), (6.0, 80.6), (6.9, 79.8)]

EURASIA = [
    # West coast / Arabia / Iran / India-north / SE Asia / China / Russia
    (36, 26), (42, 28), (47, 30), (55, 36), (64, 42), (68, 55), (70, 72),
    (71, 95), (68, 118), (62, 134), (53, 140), (45, 135), (38, 128), (34, 126),
    (38, 122), (31, 121), (24, 118), (21, 110), (16, 108), (11, 109), (9, 105),
    (13, 100), (8, 99), (2, 103), (7, 98), (16, 97), (21, 93), (22, 89),
    (27, 88), (29, 82), (31, 78), (34, 74), (28, 70), (25, 67), (25, 61),
    (26, 56), (29, 49), (27, 50), (22, 59), (16, 52), (12, 44), (16, 42),
    (22, 39), (29, 34), (33, 35), (36, 36), (36, 28),
]

AFRICA = [
    (31, 32), (24, 35), (16, 40), (11, 44), (11, 51), (2, 45), (-6, 39),
    (-15, 40), (-25, 35), (-34, 25), (-34, 18), (-20, 13), (-5, 12),
    (5, 8), (14, 10), (24, 15), (31, 20), (31, 32),
]

MADAGASCAR = [(-12, 49), (-16, 50), (-25, 47), (-25, 44), (-16, 45)]

AUSTRALIA = [
    (-12, 131), (-13, 136), (-18, 122), (-23, 114), (-34, 115),
    (-35, 135), (-38, 146), (-28, 153), (-18, 146), (-12, 142),
]

INDONESIA = [
    (5, 95), (2, 101), (-5, 105), (-8, 116), (-8, 112), (-6, 105), (-2, 100),
]

JAPAN = [(31, 131), (35, 136), (40, 141), (44, 145), (41, 140), (34, 131)]


def point_in_poly(lat, lon, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        y1, x1 = poly[i]
        y2, x2 = poly[(i + 1) % n]
        if ((y1 > lat) != (y2 > lat)) and (
            lon < (x2 - x1) * (lat - y1) / (y2 - y1 + 1e-12) + x1
        ):
            inside = not inside
    return inside


def ortho_project(lat_deg, lon_deg, lat0, lon0, cx, cy, r):
    lat = math.radians(lat_deg)
    lon = math.radians(lon_deg)
    la0 = math.radians(lat0)
    lo0 = math.radians(lon0)
    cos_c = math.sin(la0) * math.sin(lat) + math.cos(la0) * math.cos(lat) * math.cos(lon - lo0)
    x = r * math.cos(lat) * math.sin(lon - lo0)
    y = r * (math.cos(la0) * math.sin(lat) - math.sin(la0) * math.cos(lat) * math.cos(lon - lo0))
    return cx + x, cy - y, cos_c


# ---------------------------------------------------------------------------
# 1. hero-row.svg (1000 x 300) — Editorial Identity + Real Dotted India Globe
# ---------------------------------------------------------------------------
def build_hero_row():
    cx, cy, r = 842, 146, 98
    lat0, lon0 = 19.5, 78.5  # Centered squarely on India!

    land_polys = [EURASIA, AFRICA, MADAGASCAR, AUSTRALIA, INDONESIA, JAPAN, SRI_LANKA]
    dots = []

    # Tight spherical-ish grid sampled by lat/lon
    for lat in range(-58, 76, 4):
        cos_lat = max(0.25, math.cos(math.radians(lat)))
        step_lon = max(3, int(round(4.0 / cos_lat)))
        for lon in range(0, 165, step_lon):
            in_india = point_in_poly(lat, lon, INDIA_POLY)
            in_other = any(point_in_poly(lat, lon, p) for p in land_polys)
            if in_india or in_other:
                px, py, cos_c = ortho_project(lat, lon, lat0, lon0, cx, cy, r)
                if cos_c > 0.04:
                    if in_india:
                        op = 0.72 + 0.28 * cos_c
                        dots.append(
                            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.75" fill="#ffffff" fill-opacity="{op:.2f}"/>'
                        )
                    else:
                        op = 0.16 + 0.34 * cos_c
                        dots.append(
                            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.15" fill="#cfcfd4" fill-opacity="{op:.2f}"/>'
                        )

    # Crisp India outline overlay inside the globe
    india_pts = []
    for lat, lon in INDIA_POLY:
        px, py, cos_c = ortho_project(lat, lon, lat0, lon0, cx, cy, r)
        if cos_c > 0:
            india_pts.append(f"{px:.1f},{py:.1f}")
    india_outline = " ".join(india_pts)

    # Subtle latitude/longitude graticule lines for real globe feel
    grat = []
    for g_lat in (-20, 0, 20, 40):
        pts = []
        for g_lon in range(-10, 170, 4):
            px, py, cos_c = ortho_project(g_lat, g_lon, lat0, lon0, cx, cy, r)
            if cos_c > 0.02:
                pts.append(f"{px:.1f},{py:.1f}")
        if len(pts) > 2:
            grat.append(
                f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-opacity="0.06" stroke-width="0.8"/>'
            )
    for g_lon in (38, 58, 78, 98, 118):
        pts = []
        for g_lat in range(-70, 82, 4):
            px, py, cos_c = ortho_project(g_lat, g_lon, lat0, lon0, cx, cy, r)
            if cos_c > 0.02:
                pts.append(f"{px:.1f},{py:.1f}")
        if len(pts) > 2:
            grat.append(
                f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-opacity="0.06" stroke-width="0.8"/>'
            )

    # Pin at South-Central India (Tamil Nadu / Bengaluru corridor, matches IST & Tamil projects)
    pin_x, pin_y, _ = ortho_project(13.0, 80.2, lat0, lon0, cx, cy, r)
    dots_svg = "\n    ".join(dots)
    grat_svg = "\n    ".join(grat)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="1000" height="300">
  <defs>
    <radialGradient id="globeGlow" cx="50%" cy="50%" r="50%">
      <stop offset="72%" stop-color="#050505" stop-opacity="0"/>
      <stop offset="86%" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="globeRim" cx="44%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#141416"/>
      <stop offset="70%" stop-color="#09090b"/>
      <stop offset="100%" stop-color="#222226"/>
    </radialGradient>
    <radialGradient id="pinHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ff5a1f" stop-opacity="0.75"/>
      <stop offset="45%" stop-color="#ff5a1f" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ff5a1f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#111111"/>
      <stop offset="100%" stop-color="#0a0a0a"/>
    </linearGradient>
    <clipPath id="globeClip">
      <circle cx="{cx}" cy="{cy}" r="{r - 1}"/>
    </clipPath>
  </defs>

  <rect width="1000" height="300" fill="#000000"/>

  <!-- Left Card: Editorial Identity -->
  <rect x="1" y="1" width="676" height="298" rx="18" fill="url(#cardBg)" stroke="#262626" stroke-width="1"/>
  <circle cx="38" cy="38" r="14" fill="#22e5ff"/>
  <circle cx="38" cy="38" r="14" fill="#22e5ff" opacity="0.35">
    <animate attributeName="r" values="14;20;14" dur="3.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.35;0;0.35" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <text x="66" y="36" font-family="{FONT_STACK}" font-size="16" font-weight="600" fill="#f3f3f3">Nikhil</text>
  <text x="66" y="54" font-family="{FONT_STACK}" font-size="12" fill="#8e8e93">Student · Systems &amp; AI Builder</text>
  <line x1="24" y1="74" x2="653" y2="74" stroke="#222222" stroke-width="1"/>

  <text x="26" y="152" font-family="{FONT_STACK}" font-size="38" font-weight="400" letter-spacing="-0.6" fill="#ececec">
    I am a <tspan fill="#7d7d82" font-weight="500">builder.</tspan>
  </text>
  <rect x="275" y="121" width="2.5" height="36" rx="1" fill="#8e8e93">
    <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.15s" repeatCount="indefinite"/>
  </rect>

  <text x="26" y="192" font-family="{FONT_STACK}" font-size="14.5" fill="#b4b4b8">
    Thoughtfully human-designed with AI assistance. I build Android apps,
  </text>
  <text x="26" y="214" font-family="{FONT_STACK}" font-size="14.5" fill="#b4b4b8">
    edge-AI vision systems, full-stack platforms, and Linux / bootloader mods —
  </text>
  <text x="26" y="236" font-family="{FONT_STACK}" font-size="14.5" fill="#b4b4b8">
    shipping clean releases that actually live on real devices.
  </text>

  <text x="26" y="276" font-family="{MONO_STACK}" font-size="10.5" fill="#5e5e63">github.com/Nikhil0311-cod</text>
  <text x="651" y="276" text-anchor="end" font-family="{MONO_STACK}" font-size="10.5" fill="#5e5e63">IST · UTC+05:30</text>

  <!-- Right Card: Worldspan Globe (Centered on India) -->
  <rect x="687" y="1" width="312" height="298" rx="18" fill="url(#cardBg)" stroke="#262626" stroke-width="1"/>
  <text x="708" y="30" font-family="{FONT_STACK}" font-size="12" fill="#6f6f75">Worldspan</text>

  <!-- Soft radial atmospheric halo (no clipping rectangle!) -->
  <circle cx="{cx}" cy="{cy}" r="{r + 22}" fill="url(#globeGlow)"/>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#globeRim)" stroke="#e5e5e5" stroke-opacity="0.55" stroke-width="1.2"/>

  <g clip-path="url(#globeClip)">
    {grat_svg}
    {dots_svg}
    <!-- Crisp highlighted India landmass outline -->
    <polygon points="{india_outline}" fill="#ff5a1f" fill-opacity="0.16" stroke="#ffffff" stroke-opacity="0.88" stroke-width="1.1" stroke-linejoin="round"/>
    <!-- India live beacon (pure radial gradient, zero box clipping) -->
    <circle cx="{pin_x:.1f}" cy="{pin_y:.1f}" r="16" fill="url(#pinHalo)"/>
    <circle cx="{pin_x:.1f}" cy="{pin_y:.1f}" r="3.4" fill="#ff5a1f" stroke="#ffffff" stroke-width="1.2"/>
    <circle cx="{pin_x:.1f}" cy="{pin_y:.1f}" r="3.4" fill="none" stroke="#ff5a1f" stroke-width="1.2" opacity="0.85">
      <animate attributeName="r" values="3.4;16;3.4" dur="2.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.85;0;0.85" dur="2.6s" repeatCount="indefinite"/>
    </circle>
  </g>

  <text x="{cx}" y="277" text-anchor="middle" font-family="{FONT_STACK}" font-size="12.5" fill="#9a9aa0">India · 13°N 80°E</text>
</svg>"""
    write_svg("hero-row.svg", svg)


# ---------------------------------------------------------------------------
# 2. wordmark.svg (1000 x 264) — Sleek Geometric Vector Wordmark + Cool Tagline
# ---------------------------------------------------------------------------
def build_wordmark():
    pills = [
        ("Android &amp; AOSP", 118),
        ("Edge AI / Vision", 122),
        ("Full-Stack Web", 116),
        ("Linux &amp; Bootloaders", 148),
        ("Bash &amp; Tooling", 114),
        ("Human × AI Craft", 124),
    ]
    x = 18
    pill_nodes = []
    for label, w in pills:
        pill_nodes.append(
            f'<rect x="{x}" y="220" width="{w}" height="32" rx="16" fill="#0d0d0d" stroke="#2c2c2e" stroke-width="1"/>'
            f'<text x="{x + w/2:.1f}" y="240" text-anchor="middle" font-family="{FONT_STACK}" font-size="12" fill="#9a9aa0">{label}</text>'
        )
        x += w + 10
    pills_svg = "\n  ".join(pill_nodes)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 264" width="1000" height="264">
  <defs>
    <linearGradient id="wmGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f5f5f7"/>
      <stop offset="65%" stop-color="#d4d4d8"/>
      <stop offset="100%" stop-color="#9a9aa0"/>
    </linearGradient>
    <linearGradient id="wmBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#111113"/>
      <stop offset="100%" stop-color="#08080a"/>
    </linearGradient>
    <pattern id="microGrid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#ffffff" stroke-opacity="0.03" stroke-width="1"/>
    </pattern>
  </defs>

  <rect width="1000" height="264" fill="#000000"/>
  <rect x="1" y="1" width="998" height="202" rx="18" fill="url(#wmBg)"/>
  <rect x="1" y="1" width="998" height="202" rx="18" fill="url(#microGrid)" stroke="#262626" stroke-width="1"/>

  <text x="24" y="28" font-family="{MONO_STACK}" font-size="10.5" letter-spacing="1.2" fill="#6f6f75">SIGNATURE // 03.11</text>

  <!-- Right-side minimal shipping badge -->
  <path d="M 852 128 C 836 142 836 174 852 188" fill="none" stroke="#2c2c2e" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M 946 128 C 962 142 962 174 946 188" fill="none" stroke="#2c2c2e" stroke-width="2.6" stroke-linecap="round"/>
  <text x="899" y="155" text-anchor="middle" font-family="{MONO_STACK}" font-size="9.5" letter-spacing="1" fill="#7a7a80">BUILD</text>
  <text x="899" y="172" text-anchor="middle" font-family="{MONO_STACK}" font-size="12" font-weight="600" fill="#ff5a1f">2026</text>

  <!-- Clean futuristic geometric vector wordmark: NIKHIL -->
  <text x="26" y="138" font-family="'Segoe UI', 'Helvetica Neue', Arial, sans-serif" font-weight="800"
        font-size="122" letter-spacing="18" fill="url(#wmGrad)">NIKHIL</text>
  <!-- Crisp orange terminal accent bar after the wordmark (zero overlap!) -->
  <rect x="576" y="116" width="38" height="16" rx="3" fill="#ff5a1f">
    <animate attributeName="opacity" values="1;1;0.25;0.25;1" keyTimes="0;0.48;0.52;0.92;1" dur="1.8s" repeatCount="indefinite"/>
  </rect>

  <!-- Modern, punchy tagline -->
  <text x="28" y="179" font-family="{FONT_STACK}" font-size="15.5" font-weight="500" fill="#e5e5e7">
    Human intuition. <tspan fill="#ff5a1f">AI velocity.</tspan> <tspan fill="#7a7a80" font-weight="400">— from bootloaders to edge vision.</tspan>
  </text>

  <!-- Discipline Pill Row -->
  {pills_svg}
</svg>"""
    write_svg("wordmark.svg", svg)


# ---------------------------------------------------------------------------
# 3. Individual clickable release cards (326 x 196 each)
# ---------------------------------------------------------------------------
def build_release_card(filename, tag, title, line1, line2, accent1, accent2, icon_svg):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 326 196" width="326" height="196">
  <defs>
    <radialGradient id="glow" cx="50%" cy="100%" r="92%">
      <stop offset="0%" stop-color="{accent1}" stop-opacity="0.46"/>
      <stop offset="48%" stop-color="{accent2}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#0b0b0b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#111111"/>
      <stop offset="100%" stop-color="#080808"/>
    </linearGradient>
    <linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2c2c2e"/>
      <stop offset="70%" stop-color="#262626"/>
      <stop offset="100%" stop-color="{accent1}" stop-opacity="0.55"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="324" height="194" rx="18" fill="url(#bg)"/>
  <rect x="1" y="1" width="324" height="194" rx="18" fill="url(#glow)" stroke="url(#borderGlow)" stroke-width="1"/>

  <text x="20" y="29" font-family="{FONT_STACK}" font-size="11.5" fill="#8e8e93">{tag}</text>
  <path d="M 294 20 L 306 20 L 306 32 M 306 20 L 293 33" fill="none" stroke="#a1a1aa" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>

  <g transform="translate(163, 86)">
    {icon_svg}
  </g>
  <text x="163" y="128" text-anchor="middle" font-family="{FONT_STACK}" font-size="22" font-weight="600" letter-spacing="-0.3" fill="#f5f5f7">{title}</text>

  <text x="20" y="160" font-family="{FONT_STACK}" font-size="11.5" fill="#d4d4d8">{line1}</text>
  <text x="20" y="177" font-family="{MONO_STACK}" font-size="10.5" fill="#9a9aa0">{line2}</text>
</svg>"""
    write_svg(filename, svg)


def build_all_release_cards():
    build_release_card(
        "card-thodar.svg",
        "Official Release",
        "Thodar",
        "Thodar Releases",
        "github.com/Nikhil0311-cod/Thodar-releases",
        "#10b981",
        "#06b6d4",
        '<circle cx="0" cy="0" r="18" fill="#10b981" fill-opacity="0.18" stroke="#34d399" stroke-width="1.5"/>'
        '<path d="M -8 2 L -2 -6 L 4 6 L 8 -2" fill="none" stroke="#6ee7b7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    )
    build_release_card(
        "card-pathivu.svg",
        "Official Release",
        "Pathivu",
        "Pathivu",
        "github.com/Nikhil0311-cod/Pathivu",
        "#6366f1",
        "#8b5cf6",
        '<circle cx="0" cy="0" r="18" fill="#6366f1" fill-opacity="0.18" stroke="#818cf8" stroke-width="1.5"/>'
        '<rect x="-7" y="-7" width="14" height="14" rx="3" fill="none" stroke="#c4b5fd" stroke-width="1.8"/>'
        '<line x1="-3.5" y1="-2" x2="3.5" y2="-2" stroke="#c4b5fd" stroke-width="1.6" stroke-linecap="round"/>'
        '<line x1="-3.5" y1="2.5" x2="2" y2="2.5" stroke="#c4b5fd" stroke-width="1.6" stroke-linecap="round"/>',
    )
    build_release_card(
        "card-neram.svg",
        "Signed Android APKs",
        "Neram",
        "Flux-style Depth &amp; Liquid Glass Clock",
        "github.com/Nikhil0311-cod/Neram-Releases",
        "#ff5a1f",
        "#f59e0b",
        '<circle cx="0" cy="0" r="18" fill="#ff5a1f" fill-opacity="0.18" stroke="#fb923c" stroke-width="1.5"/>'
        '<line x1="0" y1="0" x2="0" y2="-8" stroke="#fed7aa" stroke-width="2" stroke-linecap="round"/>'
        '<line x1="0" y1="0" x2="6" y2="3" stroke="#ff5a1f" stroke-width="2" stroke-linecap="round"/>'
        '<circle cx="0" cy="0" r="1.8" fill="#ffffff"/>',
    )


# ---------------------------------------------------------------------------
# 4. vision-robust.svg (1000 x 264) — Marked COMING SOON
# ---------------------------------------------------------------------------
def build_vision_robust():
    stages = [
        ("RTSP Dual-Cam", "Entry + Exit ROI"),
        ("SCRFD + ByteTrack", "NMS + 3s Dwell"),
        ("ArcFace 512-D", "MiniFASNet PAD"),
        ("HMAC Node Sync", "Offline SQLite"),
        ("SSE Live Portal", "RBAC + OD Flow"),
    ]
    sx = 28
    stage_nodes = []
    for i, (t, sub) in enumerate(stages):
        w = 172
        stage_nodes.append(
            f'<rect x="{sx}" y="128" width="{w}" height="52" rx="10" fill="#141416" stroke="#2c2c2e" stroke-width="1"/>'
            f'<text x="{sx + w/2:.1f}" y="150" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="600" fill="#f3f3f3">{t}</text>'
            f'<text x="{sx + w/2:.1f}" y="167" text-anchor="middle" font-family="{MONO_STACK}" font-size="9.5" fill="#8e8e93">{sub}</text>'
        )
        if i < len(stages) - 1:
            ax = sx + w + 5
            stage_nodes.append(
                f'<path d="M {ax} 154 L {ax + 12} 154 M {ax + 8} 150 L {ax + 12} 154 L {ax + 8} 158" '
                f'fill="none" stroke="#ff5a1f" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
            )
        sx += w + 22
    stages_svg = "\n  ".join(stage_nodes)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 264" width="1000" height="264">
  <defs>
    <linearGradient id="vrBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#121214"/>
      <stop offset="100%" stop-color="#09090a"/>
    </linearGradient>
    <radialGradient id="vrGlow" cx="12%" cy="18%" r="55%">
      <stop offset="0%" stop-color="#ff5a1f" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="1000" height="264" fill="#000000"/>
  <rect x="1" y="1" width="998" height="262" rx="18" fill="url(#vrBg)"/>
  <rect x="1" y="1" width="998" height="262" rx="18" fill="url(#vrGlow)" stroke="#262626" stroke-width="1"/>

  <text x="28" y="30" font-family="{MONO_STACK}" font-size="10.5" fill="#ff5a1f">UPCOMING FLAGSHIP · AI + FULL-STACK + EDGE</text>

  <!-- Pulsing COMING SOON pill -->
  <rect x="838" y="15" width="134" height="24" rx="12" fill="#2a140c" stroke="#ff5a1f" stroke-opacity="0.7" stroke-width="1"/>
  <circle cx="855" cy="27" r="3.5" fill="#ff5a1f">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="866" y="31" font-family="{MONO_STACK}" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="#ff9f76">COMING SOON</text>

  <text x="28" y="68" font-family="{FONT_STACK}" font-size="28" font-weight="600" letter-spacing="-0.4" fill="#f5f5f7">VISION ROBUST</text>
  <text x="28" y="92" font-family="{FONT_STACK}" font-size="13.5" fill="#a1a1aa">
    AI-Based Multi-Classroom Attendance &amp; Security System — dual-camera anti-spoofing, 3D parallax liveness, and distributed node sync.
  </text>

  {stages_svg}

  <line x1="28" y1="200" x2="972" y2="200" stroke="#222224" stroke-width="1"/>

  <text x="28" y="222" font-family="{FONT_STACK}" font-size="11.5" font-weight="600" fill="#e5e5e5">Student Portal</text>
  <text x="28" y="240" font-family="{FONT_STACK}" font-size="10.5" fill="#8e8e93">Google OAuth · SSE live stream · 75% tracker · OD evidence</text>

  <text x="360" y="222" font-family="{FONT_STACK}" font-size="11.5" font-weight="600" fill="#e5e5e5">Admin &amp; RBAC</text>
  <text x="360" y="240" font-family="{FONT_STACK}" font-size="10.5" fill="#8e8e93">Two-tier OD · CSV timetables · Alerts · Isolated Test Run DB</text>

  <text x="692" y="222" font-family="{FONT_STACK}" font-size="11.5" font-weight="600" fill="#e5e5e5">Guards &amp; Resilience</text>
  <text x="692" y="240" font-family="{FONT_STACK}" font-size="10.5" fill="#8e8e93">UNVERIFIED_EXIT &amp; 60s stay · 3-day FIFO · OTA rollback</text>
</svg>"""
    write_svg("vision-robust.svg", svg)


# ---------------------------------------------------------------------------
# 5. card-contact.svg (326 x 340) — With real email learnnikhil123@gmail.com
# ---------------------------------------------------------------------------
def build_contact_card():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 326 340" width="326" height="340">
  <defs>
    <linearGradient id="cBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#141414"/>
      <stop offset="100%" stop-color="#0a0a0a"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="324" height="338" rx="18" fill="url(#cBg)" stroke="#262626" stroke-width="1"/>
  <text x="22" y="30" font-family="{FONT_STACK}" font-size="12" fill="#8e8e93">Contact</text>

  <path d="M 228 24 L 296 24 L 296 92 M 296 24 L 222 98" fill="none" stroke="#66666b" stroke-width="11" stroke-linecap="square" stroke-linejoin="miter"/>

  <line x1="20" y1="126" x2="306" y2="126" stroke="#2c2c2e" stroke-width="1"/>
  <text x="22" y="148" font-family="{FONT_STACK}" font-size="11.5" fill="#8e8e93">GitHub:</text>
  <text x="304" y="154" text-anchor="end" font-family="{FONT_STACK}" font-size="15.5" font-weight="500" fill="#f3f3f3">@Nikhil0311-cod</text>

  <line x1="20" y1="176" x2="306" y2="176" stroke="#2c2c2e" stroke-width="1"/>
  <text x="22" y="198" font-family="{FONT_STACK}" font-size="11.5" fill="#8e8e93">E-mail:</text>
  <text x="304" y="216" text-anchor="end" font-family="{MONO_STACK}" font-size="12.5" font-weight="500" fill="#ff9f76">learnnikhil123@gmail.com</text>

  <line x1="20" y1="258" x2="306" y2="258" stroke="#2c2c2e" stroke-width="1"/>
  <text x="22" y="278" font-family="{FONT_STACK}" font-size="11.5" fill="#8e8e93">Focus:</text>
  <text x="304" y="284" text-anchor="end" font-family="{FONT_STACK}" font-size="15" font-weight="500" fill="#f3f3f3">Open to Build</text>

  <g transform="translate(115, 304)" fill="none" stroke="#9a9aa0" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="0" cy="10" r="9"/>
    <path d="M -3 14 v -2 c -2 .4 -2.5 -.9 -2.5 -.9 M 3 14 v -2.5 c 0 -.8 -.3 -1.2 -.6 -1.5 c 2 -.2 4 -1 4 -4.2 c 0 -1 -.3 -1.7 -.9 -2.3"/>
    <g transform="translate(48, 0)">
      <circle cx="0" cy="10" r="9"/>
      <ellipse cx="0" cy="10" rx="4" ry="9"/>
      <line x1="-9" y1="10" x2="9" y2="10"/>
    </g>
    <g transform="translate(96, 0)">
      <rect x="-10" y="1" width="20" height="18" rx="4"/>
      <path d="M -5 7 L -1 10 L -5 13 M 1 13 L 5 13"/>
    </g>
  </g>
</svg>"""
    write_svg("card-contact.svg", svg)


# ---------------------------------------------------------------------------
# 6. card-telemetry.svg (664 x 340)
# ---------------------------------------------------------------------------
def build_telemetry_card():
    def wave_path(x_start, x_end, y_mid, amp, cycles):
        steps = 220
        pts = []
        for i in range(steps + 1):
            t = i / steps
            x = x_start + t * (x_end - x_start)
            s = math.sin(t * cycles * 2 * math.pi)
            y = y_mid - amp * (s / (0.35 + 0.65 * abs(s)))
            pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
        return " ".join(pts)

    full_wave = wave_path(24, 628, 102, 24, 10)
    active_wave = wave_path(286, 628, 102, 24, 5.65)

    rcx, rcy, rr = 326, 236, 86
    labels = [
        ("AI / Vision", 0.90),
        ("Full-Stack", 0.86),
        ("Android / OS", 0.92),
        ("Linux / Sys", 0.88),
        ("UI Craft", 0.82),
    ]
    colors = ["#ec4899", "#a3e635", "#22c55e", "#38bdf8", "#f59e0b"]

    def pt(idx, frac):
        ang = -math.pi / 2 + idx * (2 * math.pi / len(labels))
        return rcx + math.cos(ang) * rr * frac, rcy + math.sin(ang) * rr * frac

    rings = []
    for f in (0.33, 0.66, 1.0):
        pts = " ".join(f"{pt(i, f)[0]:.1f},{pt(i, f)[1]:.1f}" for i in range(len(labels)))
        rings.append(
            f'<polygon points="{pts}" fill="none" stroke="#303034" stroke-width="1" stroke-dasharray="3 3"/>'
        )
    spokes = []
    for i in range(len(labels)):
        px, py = pt(i, 1.0)
        spokes.append(
            f'<line x1="{rcx}" y1="{rcy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{colors[i]}" stroke-opacity="0.45" stroke-width="1.2"/>'
        )
    poly_pts = " ".join(f"{pt(i, v)[0]:.1f},{pt(i, v)[1]:.1f}" for i, (_, v) in enumerate(labels))
    verts = []
    label_nodes = []
    for i, (name, val) in enumerate(labels):
        vx, vy = pt(i, val)
        verts.append(
            f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="3.6" fill="#0a0a0a" stroke="{colors[i]}" stroke-width="1.8"/>'
        )
        lx, ly = pt(i, 1.24)
        pw = max(72, len(name) * 6.8 + 18)
        label_nodes.append(
            f'<rect x="{lx - pw/2:.1f}" y="{ly - 11:.1f}" width="{pw:.1f}" height="20" rx="10" fill="#18181b" stroke="#303036" stroke-width="0.9"/>'
            f'<text x="{lx:.1f}" y="{ly + 2.5:.1f}" text-anchor="middle" font-family="{FONT_STACK}" font-size="10" fill="#d4d4d8">{name}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 664 340" width="664" height="340">
  <defs>
    <linearGradient id="tBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#131315"/>
      <stop offset="100%" stop-color="#09090a"/>
    </linearGradient>
    <linearGradient id="radarFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ec4899" stop-opacity="0.24"/>
      <stop offset="50%" stop-color="#22c55e" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.22"/>
    </linearGradient>
    <linearGradient id="radarStroke" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ec4899"/>
      <stop offset="50%" stop-color="#a3e635"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <radialGradient id="rHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ec4899" stop-opacity="0.18"/>
      <stop offset="55%" stop-color="#38bdf8" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="1" y="1" width="662" height="338" rx="18" fill="url(#tBg)" stroke="#262626" stroke-width="1"/>
  <text x="24" y="29" font-family="{FONT_STACK}" font-size="12" fill="#8e8e93">Telemetry</text>
  <line x1="20" y1="42" x2="644" y2="42" stroke="#222224" stroke-width="1"/>

  <text x="24" y="64" font-family="{FONT_STACK}" font-size="11.5" fill="#8e8e93">Craft Mileage</text>
  <text x="640" y="64" text-anchor="end" font-family="{MONO_STACK}" font-size="11" fill="#a1a1aa">3 Releases · 1 Upcoming AI</text>

  <path d="{full_wave}" fill="none" stroke="#303033" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="{active_wave}" fill="none" stroke="#ff4d00" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>

  <rect x="14" y="136" width="636" height="190" rx="14" fill="#101012" fill-opacity="0.88" stroke="#222224" stroke-width="1"/>
  <circle cx="{rcx}" cy="{rcy}" r="110" fill="url(#rHalo)"/>
  {''.join(rings)}
  {''.join(spokes)}
  <polygon points="{poly_pts}" fill="url(#radarFill)" stroke="url(#radarStroke)" stroke-width="1.8" stroke-linejoin="round"/>
  {''.join(verts)}
  {''.join(label_nodes)}
</svg>"""
    write_svg("card-telemetry.svg", svg)


# ---------------------------------------------------------------------------
# 7. stack-bento.svg (1000 x 192)
# ---------------------------------------------------------------------------
def build_stack_bento():
    cols = [
        ("AI &amp; EDGE", ["PyTorch", "NumPy", "OpenVINO", "SCRFD · ArcFace", "Antigravity"]),
        ("WEB &amp; CLOUD", ["Cloudflare", "Full-Stack Web", "SSE · Web Push", "Google OAuth", "SQLite"]),
        ("ANDROID &amp; UI", ["Kotlin", "Jetpack Compose", "Android OS Mods", "MVVM · Retrofit", "Depth Wallpapers"]),
        ("LINUX &amp; SYS", ["Linux Expertise", "OS Customization", "Bootloaders", "Bash Scripting", "HMAC Node Sync"]),
    ]
    cw = 241
    nodes = []
    for idx, (head, items) in enumerate(cols):
        x = idx * (cw + 12)
        nodes.append(
            f'<rect x="{x + 1}" y="1" width="{cw - 2}" height="190" rx="16" fill="#0f0f11" stroke="#262626" stroke-width="1"/>'
        )
        nodes.append(
            f'<text x="{x + 20}" y="30" font-family="{MONO_STACK}" font-size="10.5" font-weight="600" letter-spacing="1" fill="#ff5a1f">{head}</text>'
        )
        nodes.append(
            f'<line x1="{x + 20}" y1="42" x2="{x + cw - 20}" y2="42" stroke="#222224" stroke-width="1"/>'
        )
        y = 66
        for item in items:
            nodes.append(
                f'<circle cx="{x + 25}" cy="{y - 4}" r="2.2" fill="#52525b"/>'
                f'<text x="{x + 36}" y="{y}" font-family="{FONT_STACK}" font-size="13" fill="#d4d4d8">{item}</text>'
            )
            y += 26

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 192" width="1000" height="192">
  <rect width="1000" height="192" fill="#000000"/>
  {''.join(nodes)}
</svg>"""
    write_svg("stack-bento.svg", svg)


# ---------------------------------------------------------------------------
# 8. footer-dock.svg (1000 x 62)
# ---------------------------------------------------------------------------
def build_footer_dock():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 62" width="1000" height="62">
  <defs>
    <linearGradient id="pillOn" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#3f3f46"/>
      <stop offset="100%" stop-color="#27272a"/>
    </linearGradient>
  </defs>
  <rect width="1000" height="62" fill="#000000"/>
  <g transform="translate(362, 10)">
    <rect x="0" y="0" width="212" height="40" rx="20" fill="#111113" stroke="#2a2a2e" stroke-width="1"/>
    <rect x="4" y="4" width="104" height="32" rx="16" fill="url(#pillOn)" stroke="#52525b" stroke-width="0.6"/>
    <text x="56" y="24" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" font-weight="500" fill="#f5f5f7">Dashboard</text>
    <text x="158" y="24" text-anchor="middle" font-family="{FONT_STACK}" font-size="11.5" fill="#7a7a80">Projects</text>
  </g>
  <g transform="translate(584, 10)">
    <rect x="0" y="0" width="76" height="40" rx="20" fill="#111113" stroke="#2a2a2e" stroke-width="1"/>
    <rect x="16" y="13" width="6" height="6" rx="1.2" fill="none" stroke="#a1a1aa" stroke-width="1.3"/>
    <rect x="24" y="13" width="6" height="6" rx="1.2" fill="none" stroke="#a1a1aa" stroke-width="1.3"/>
    <rect x="16" y="21" width="6" height="6" rx="1.2" fill="none" stroke="#a1a1aa" stroke-width="1.3"/>
    <rect x="24" y="21" width="6" height="6" rx="1.2" fill="none" stroke="#a1a1aa" stroke-width="1.3"/>
    <circle cx="52" cy="20" r="6" fill="none" stroke="#a1a1aa" stroke-width="1.3"/>
    <circle cx="52" cy="20" r="2" fill="#a1a1aa"/>
  </g>
</svg>"""
    write_svg("footer-dock.svg", svg)


if __name__ == "__main__":
    build_hero_row()
    build_wordmark()
    build_all_release_cards()
    build_vision_robust()
    build_contact_card()
    build_telemetry_card()
    build_stack_bento()
    build_footer_dock()
    print("Regenerated all SVG assets cleanly.")
