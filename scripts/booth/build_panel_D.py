"""Builds booth/panel-D.svg: left wall, middle panel. A consumer pyramid by where people live, 95 x 241 cm.
Each level names the place and the one thing that goes missing there. Widths are an illustration; the only fact relied on is
that most Indians live in villages (Census 2011). No income or class wording."""
import os
from common import *

DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"
CX = W / 2
TOP, LH, GAP = 720, 240, 14
TOP_HALF, BASE_HALF = 170, 415
# top to bottom: where, the problem, Hindi, fill, text colour
LEVELS = (("Towers", "The call can't reach up", "आवाज़ ऊपर नहीं पहुँचती", "#E97A5F", "#FFF"),
          ("Societies", "The gate stops the call", "गेट पर रुक जाती है आवाज़", CORAL, "#FFF"),
          ("Mohallas", "Did I just miss him?", "क्या वो निकल गया?", "#27604A", CREAM),
          ("Villages", "Which day is the tanker?", "टैंकर किस दिन आएगा?", GREEN, CREAM))

def pyramid():
    height = len(LEVELS) * (LH + GAP) - GAP
    half = lambda y: TOP_HALF + (BASE_HALF - TOP_HALF) * (y - TOP) / height
    s = ""
    for i, (where, problem, hi, fill, ink) in enumerate(LEVELS):
        y = TOP + i * (LH + GAP)
        pts = f"{CX - half(y):.0f},{y} {CX + half(y):.0f},{y} {CX + half(y + LH):.0f},{y + LH} {CX - half(y + LH):.0f},{y + LH}"
        s += f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" stroke-width="12" stroke-linejoin="round"/>'
        s += label(CX, y + 90, where, 76, ink) + label(CX, y + 151, problem, 32 if i == 0 else 44, ink, weight=500)
        s += f'<text x="{CX}" y="{y + 207}" text-anchor="middle" font-family="{DEVA}" font-weight="700" font-size="{32 if i == 0 else 40}" fill="{ink}">{hi}</text>'
    return s

head = label(CX, 450, "Wherever you live,", 92) + label(CX, 560, "someone is on the way.", 92, CORAL)
foot = (chip(CX, 1795, "One timetable for all of them", 46, SUN, INK)
        + label(CX, 1876, "Illustration, not to scale. Most Indians live in villages (Census 2011).", 26, GREY, weight=500))
art = f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + head + pyramid() + foot + trades_band()
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")
open(os.path.join(root, "panel-D.svg"), "w").write(wrap(art))
open(os.path.join(root, "panel-D-guides.svg"), "w").write(wrap(art, guides()))
print("ok")
