"""Builds booth/panel-F.svg (Urban), panel-G.svg (Rural), panel-H.svg (the announcing side), 95 x 241 cm.
Story logic: people learn of a visit earlier, a few invite, the visit is planned for a time. 1 unit = 1 mm."""
import os
from common import *

VIOLET, LEAF, SKY = "#8E7CC3", "#7BB661", "#6BB6E8"

def base_art(*parts, title=None, title_size=140):
    return f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + "".join(parts) + band_title(title, title_size)

# ---------------- F: Urban ----------------
def panel_F():
    c1 = (icon("cart", 170, 330, 250, CORAL) + figure(335, 440, 1.6, '#FFFFFF', '#0E3B2E', phone=True)
          + f'<path d="M392 330 Q450 255 528 235" fill="none" stroke="{CORAL}" stroke-width="12" stroke-dasharray="22 16" stroke-linecap="round"/>'
          + f'<rect x="540" y="90" width="240" height="280" rx="30" fill="#FFF" stroke="{LINE}" stroke-width="4"/>'
          + f'<path d="M540 160V120a30 30 0 0 1 30-30h180a30 30 0 0 1 30 30v40z" fill="{CORAL}"/>'
          + label(660, 300, "Sat", 120) + chip(660, 410, "5 pm", 50))
    win = "".join(f'<rect x="{x}" y="{y}" width="80" height="100" rx="12" fill="{SUN if (x, y) == (75, 190) else "#FFFDF8"}"/>' for x in (75, 195) for y in (60, 190, 320))
    c2 = (f'<rect x="40" y="30" width="250" height="420" fill="#E9DDC5"/>' + win + icon("person", 115, 245, 66, GREEN)
          + f'<path d="M170 215 C300 40 500 70 565 255" fill="none" stroke="{CORAL}" stroke-width="12" stroke-dasharray="22 16" stroke-linecap="round"/>'
          + f'<path d="M538 245 L568 285 L592 240z" fill="{CORAL}"/>'
          + icon("cart", 660, 335, 240, CORAL) + flag(420, 440, 120) + flag(480, 440, 120) + flag(540, 440, 120))
    fig = lambda x, b: figure(x, 440, 1.15, b, CORAL, flag=True)
    c3 = (f'<rect x="40" y="190" width="40" height="250" fill="#B9AA8A"/><rect x="250" y="190" width="40" height="250" fill="#B9AA8A"/>'
          f'<rect x="28" y="156" width="274" height="44" rx="12" fill="#8A7E6A"/>' + icon("cart", 410, 335, 230, CORAL)
          + fig(560, '#7A5BA6') + fig(635, "#E0563B") + fig(710, '#3D7EA6') + chip(400, 110, "5 pm", 60))
    return base_art(card(1, 170, c1), card(2, 730, c2), card(3, 1290, c3), title="Urban")

# ---------------- G: Rural ----------------
def rays(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SUN}"/>' + "".join(
        f'<path d="M{cx} {cy - r - 14}V{cy - r - 34}" stroke="{SUN}" stroke-width="9" stroke-linecap="round" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))

def cracks():
    return f'<path d="M30 470l60-14 40 26M200 462l50 20 60-16M330 478l40-20" fill="none" stroke="#C9B88F" stroke-width="5" stroke-linecap="round"/>'

def panel_G():
    sep = arrow(375, 255, 70, 50)
    drops = "".join(f'<path d="M{x} {y}c10 16 16 24 16 32a16 16 0 0 1-32 0c0-8 6-16 16-32z" fill="{SKY}"/>' for x, y in ((620, 90), (740, 90), (680, 60)))
    c1 = (rays(100, 105, 44) + cracks() + figure(260, 440, 1.5, '#7A5BA6', CORAL, pots_n=0) + pots(240, 440, 2) + qmark(335, 200) + sep
          + icon("tanker", 675, 335, 240, GREEN, SOFT) + drops + chip(660, 170, "Tue 8 am", 50)
          + figure(480, 440, 1.25, '#3D7EA6', CORAL, flag=True, pots_n=0) + pots(450, 440, 1))
    c2 = (icon("cylinder", 125, 380, 130, MUTED, SOFT) + figure(265, 440, 1.5, '#7A5BA6', CORAL) + qmark(335, 200) + sep
          + icon("van", 665, 335, 260, GREEN, SOFT) + icon("cylinder", 585, 400, 110, CORAL, SOFT) + icon("cylinder", 535, 410, 90, CORAL, SOFT)
          + chip(670, 120, "Sat", 56) + figure(450, 440, 1.25, '#3D7EA6', CORAL, flag=True))
    c3 = (icon("house", 170, 320, 270, GREEN, SOFT) + icon("meter", 170, 350, 76, CORAL, GREEN) + qmark(335, 200) + sep
          + figure(600, 440, 1.5, '#FFFFFF', '#0E3B2E', clip=True) + icon("meter", 740, 345, 130, MUTED, SOFT)
          + chip(650, 120, "12th", 56) + figure(450, 440, 1.2, '#7A5BA6', CORAL, flag=True))
    return base_art(card(1, 170, c1), card(2, 730, c2), card(3, 1290, c3), title="Rural")

# ---------------- H: the announcing side ----------------
def panel_H():
    top, rh = 790, 100
    rows = [("Mon", ["meter"], "10 am", 0), ("Tue", ["tanker"], "8 am", 2), ("Wed", ["flask"], "11 am", 1), ("Thu", ["cylinder"], "2 pm", 3),
            ("Fri", ["drone"], "7 am", 0), ("Sat", ["tent", "idcard"], "10 am", 2), ("Sun", ["milkcan"], "6 am", 0)]
    cal = f'<rect x="60" y="{top}" width="830" height="{rh * 7}" rx="30" fill="#FFF" stroke="{LINE}" stroke-width="4"/>'
    for i, (day, names, t, nflags) in enumerate(rows):
        cy = top + rh * i + rh / 2
        if i:
            cal += f'<path d="M90 {top + rh * i}H860" stroke="{LINE}" stroke-width="3"/>'
        cal += label(100, cy + 16, day, 46, GREY, "start")
        for j, n in enumerate(names):
            cal += icon(n, 300 + j * 100, cy, 84, GREEN, "#FFF")
        cal += "".join(flag(480 + k * 44, cy + 36, 66) for k in range(nflags))
        cal += chip(790, cy + 2, t, 38)
    cal += label(860, top + rh * 7 + 44, "Example", 30, "#8A7E6A", "end", 400)
    ups = f'<path d="M475 1630V1570" stroke="{CORAL}" stroke-width="14" stroke-dasharray="20 14"/><path d="M445 1580 L475 1535 L505 1580z" fill="{CORAL}"/>'
    figs = figure(255, 1850, 1.25, '#7A5BA6', CORAL, flag=True) + figure(475, 1850, 1.25, "#E0563B", CORAL, phone=True) + figure(695, 1850, 1.25, '#3D7EA6', CORAL, flag=True)
    top_art = (f'<circle cx="475" cy="420" r="250" fill="{SUN}"/>' + icon("society", 475, 440, 300, GREEN, SUN) + icon("pin", 475, 150, 120, CORAL, "#FFF")
               + f'<path d="M475 640V720" stroke="{CORAL}" stroke-width="14" stroke-dasharray="20 14"/><path d="M445 715 L475 765 L505 715z" fill="{CORAL}"/>')
    return base_art(top_art, cal, ups, figs, title=None)

root = os.path.join(os.path.dirname(__file__), "..", "..", "booth")
for name, fn in (("F", panel_F), ("G", panel_G), ("H", panel_H)):
    art = fn()
    open(os.path.join(root, f"panel-{name}.svg"), "w").write(wrap(art))
    open(os.path.join(root, f"panel-{name}-guides.svg"), "w").write(wrap(art, guides()))
print("ok")
