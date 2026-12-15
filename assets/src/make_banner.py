#!/usr/bin/env python3
"""Banner for the GitHub profile README: a small solar system.

Each planet is one featured repository, colored with that repo's own banner
accent (so the profile and the READMEs read as one set). Fonts: Unbounded +
Red Hat Mono. Run `python3 make_banner.py [outdir]` to regenerate.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgtext import Font, GlyphSheet

W, H = 1200, 360
FS = os.environ.get("FONTSOURCE_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules", "@fontsource"))
FONT_FILES = {
    "display": f"{FS}/unbounded/files/unbounded-latin-600-normal.woff2",
    "mono": f"{FS}/red-hat-mono/files/red-hat-mono-latin-400-normal.woff2",
    "mono_b": f"{FS}/red-hat-mono/files/red-hat-mono-latin-600-normal.woff2",
}
DARK = dict(bg0="#05060f", bg1="#0d0b22", title="#f2f0ff", sub="#a7a4c9", muted="#6e6b94",
            star="#ffffff", orbit="rgba(167,164,201,0.22)", sun="#ffd479")
LIGHT = dict(bg0="#eef0fb", bg1="#ffffff", title="#16123a", sub="#4a4670", muted="#7a77a0",
             star="#3a3680", orbit="rgba(58,54,128,0.22)", sun="#e8a317")

CX, CY = 858, 184
# (repo, accent, orbit rx, angle in degrees)
PLANETS = [
    ("Data_scientist_Workflows", "#c98bb0", 92, 205),
    ("RFP_agents", "#7b8cff", 132, 335),
    ("Thinking_tree_Portal-", "#6fe3d6", 172, 95),
    ("vulnearability_security_agents", "#ffb000", 212, 40),
    ("Servicenow_ticketing_tool", "#35c782", 252, 230),
    ("JPMorganFraudML", "#c23b4b", 292, 318),
    ("Agent_eval_harness_engine", "#6fa8dc", 330, 138),
]
TILT = 0.40
OUTWARD_LEFT = {"Data_scientist_Workflows", "Thinking_tree_Portal-"}
T = 10.0


def pos(rx, ang):
    a = math.radians(ang)
    return CX + rx * math.cos(a), CY + rx * TILT * math.sin(a)


def n(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def build(p, mode):
    gs = GlyphSheet()
    f = {k: Font(v, f"{mode}-{k}") for k, v in FONT_FILES.items()}
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-labelledby="t d">'
         f'<title id="t">Abhinav Kaushik</title><desc id="d">A small solar system where each planet is one featured project.</desc>']
    o.append(f'<defs><linearGradient id="{mode}-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg0"]}"/></linearGradient>'
             f'<radialGradient id="{mode}-sun"><stop offset="0" stop-color="{p["sun"]}" stop-opacity="0.9"/><stop offset="1" stop-color="{p["sun"]}" stop-opacity="0"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#{mode}-bg)"/>')
    rng = random.Random(7)
    kf, stars = [], []
    for i in range(90):
        x, y = rng.uniform(8, W - 8), rng.uniform(8, H - 8)
        if 40 < x < 470 and 70 < y < 290:
            continue
        r = rng.choice([0.7, 0.9, 1.2, 1.6])
        dur, delay = rng.uniform(3, 7), rng.uniform(0, 5)
        stars.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill="{p["star"]}" class="s" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s"/>')
    o.append("".join(stars))
    for _, _, rx, _ in PLANETS:
        o.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{rx}" ry="{n(rx*TILT)}" fill="none" stroke="{p["orbit"]}" stroke-width="1"/>')
    o.append(f'<circle cx="{CX}" cy="{CY}" r="46" fill="url(#{mode}-sun)"/><circle cx="{CX}" cy="{CY}" r="13" fill="{p["sun"]}"/>')
    for name, col, rx, ang in PLANETS:
        x, y = pos(rx, ang)
        o.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="11" fill="{col}" opacity="0.2"/><circle cx="{n(x)}" cy="{n(y)}" r="6.5" fill="{col}"/>')
        right = (x < CX) and name not in OUTWARD_LEFT
        tx = x + (14 if right else -14)
        t, _ = gs.text(f["mono_b"], name, 12, tx, y + 4, anchor="start" if right else "end", attrs=f'fill="{p["sub"]}"')
        o.append(t)
    t, _ = gs.text(f["display"], "Abhinav Kaushik", 30, 48, 150, attrs=f'fill="{p["title"]}"')
    o.append(t)
    t, _ = gs.text(f["mono"], "Agent pipelines, ML systems and evaluation tooling.", 13, 48, 182, attrs=f'fill="{p["sub"]}"')
    o.append(t)
    t, _ = gs.text(f["mono"], "Each planet is a project. Each color is that project's own.", 11.5, 48, 212, attrs=f'fill="{p["muted"]}"')
    o.append(t)
    o.insert(1, f"<defs>{gs.defs_xml()}</defs>")
    o.insert(2, "<style>.s{animation-name:tw;animation-iteration-count:infinite;animation-timing-function:ease-in-out}"
             "@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}"
             "@media (prefers-reduced-motion: reduce){.s{animation:none;opacity:.7}}</style>")
    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(out, exist_ok=True)
    for mode, p in (("dark", DARK), ("light", LIGHT)):
        s = build(p, mode)
        open(os.path.join(out, f"banner-{mode}.svg"), "w").write(s)
        print(f"wrote banner-{mode}.svg ({len(s)} bytes)")
