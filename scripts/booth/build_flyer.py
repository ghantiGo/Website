"""Builds booth/flyer/flyer-front.svg and flyer-back.svg: an A5 flyer (148 x 210 mm) with 3 mm bleed. 1 unit = 1 mm.
Text stays 5 mm inside the trim line. Needs segno (pip install segno) for the QR code."""
import base64
import os
import subprocess
import tempfile

import segno

from common import CORAL, CREAM, GREEN, INK, LATIN, MUTED, PAPER, PIN, SUN, icon, label

W, H = 154, 216
CX = W / 2
URL = "https://www.ghantigo.com/apps/"
DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")

def hindi(y, text, size, c):
    return f'<text x="{CX}" y="{y}" text-anchor="middle" font-family="{DEVA}" font-weight="700" font-size="{size}" fill="{c}">{text}</text>'

def bg(band_top):
    return f'<rect width="{W}" height="{H}" fill="{PAPER}"/><rect y="{band_top}" width="{W}" height="{H - band_top}" fill="{GREEN}"/>'

def qr(x, y, size):
    m = segno.make(URL, error="q").matrix
    u = size / (len(m) + 8)  # 4-module quiet zone
    d = "".join(f"M{x + (c + 4) * u:.3f} {y + (r + 4) * u:.3f}h{u:.3f}v{u:.3f}h{-u:.3f}z"
                for r, row in enumerate(m) for c, on in enumerate(row) if on)
    return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2" fill="#FFF"/><path d="{d}" fill="{INK}"/>'

def front():
    # clear the background of her JPEG from the corner inwards (outlines protect the whites), or it prints as a faint box
    png = subprocess.run(["magick", os.path.join(ROOT, "art", "panel-A-illustration.png"), "-shave", "6x6", "-alpha", "set", "-fuzz", "4%",
                          "-fill", "none", "-draw", "color 0,0 floodfill",
                          "-channel", "A", "-level", "50%,100%", "+channel", "png:-"], check=True, capture_output=True).stdout
    data = base64.b64encode(png).decode()
    aw = 92
    ah = aw * 870 / 1668
    # one picture, read bottom-left to top-right: the lane (seller and neighbour) in front of the same lane on a phone
    return (bg(172)
            + f'<g transform="translate(43 11) scale({15 / 1024})">{PIN}</g>'
            + label(62, 23, 'GhantiGo<tspan font-size="5" dy="-7" font-weight="400">™</tspan>', 15, GREEN, "start")
            + label(CX, 52, "Mohalle ka", 26, INK) + label(CX, 76, "timetable.", 26, CORAL)
            + hindi(89, "मोहल्ले का टाइमटेबल", 10.5, GREEN)
            + f'<circle cx="106" cy="129" r="37" fill="{SUN}"/>'
            + f'<g transform="rotate(6 117 130)">{phone(95, 94, 44, 73)}</g>'
            + f'<image href="data:image/png;base64,{data}" x="6" y="{170 - ah:.1f}" width="{aw}" height="{ah:.1f}"/>'
            + label(CX, 189, "Know who's coming to your lane,", 8.2, CREAM)
            + label(CX, 200, "before they've come and gone.", 8.2, SUN))

def phone(x, y, w, h):
    """An app screen with soft bars instead of words: it reads as a timetable on a mobile without anything to read."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{INK}"/>'
         f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{h - 4}" rx="4.5" fill="#FFFDF8"/>'
         f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="12" rx="4.5" fill="{CORAL}"/>'
         f'<rect x="{x + 2}" y="{y + 8}" width="{w - 4}" height="5" fill="{CORAL}"/>'
         f'<rect x="{x + 6}" y="{y + 7}" width="19" height="3.4" rx="1.7" fill="#FFF"/>')
    for i, dot in enumerate(("#7BB661", "#FFC94A", CORAL, "#8E7CC3")):
        top = y + 16.5 + i * (h - 20) / 4
        s += f'<circle cx="{x + 9}" cy="{top + 5}" r="3.6" fill="{dot}"/>'
        for dy, frac, colour, thick in ((1, .56, "#57534B", 2.8), (5.4, .68, "#C9C2B4", 2), (9, .44, "#F0A595", 2)):
            s += f'<rect x="{x + 15}" y="{top + dy}" width="{(w - 19) * frac:.1f}" height="{thick}" rx="{thick / 2}" fill="{colour}"/>'
        s += f'<rect x="{x + 6}" y="{top + 12.8}" width="{w - 12}" height=".35" fill="#EADFC9"/>'
    return s

def crop(panel, x, y, w, h, at_x, at_y, width):
    """A piece of a wall panel (its own millimetres) placed on the flyer, so the flyer shows the same artwork as the stall."""
    with tempfile.TemporaryDirectory() as tmp:
        full, part = os.path.join(tmp, "full.png"), os.path.join(tmp, "part.png")
        subprocess.run(["rsvg-convert", "-u", "-w", "1900", os.path.join(ROOT, f"panel-{panel}.svg"), "-o", full], check=True)
        subprocess.run(["magick", full, "-crop", f"{w * 2}x{h * 2}+{x * 2}+{y * 2}", "+repage", part], check=True)
        with open(part, "rb") as f:
            data = base64.b64encode(f.read()).decode()
    return f'<image href="data:image/png;base64,{data}" x="{at_x}" y="{at_y}" width="{width}" height="{width * h / w:.2f}"/>'

# the whole job in words: what is coming, on which day, at what time
WEEK = (("Mon", "meter", "Electricity meter reading", "10 am"), ("Tue", "tanker", "Drinking water tanker", "8 am"),
        ("Wed", "flask", "Soil testing van", "11 am"), ("Thu", "cylinder", "LPG cylinder van", "2 pm"),
        ("Fri", "drone", "Pesticide drone spray", "7 am"), ("Sat", "tent", "Health &amp; Aadhaar camp", "10 am"),
        ("Sun", "paw", "Vet doctor visit", "9 am"),
        ("", "diya", "Bhajan kirtan", "6 pm"))

def diya(cx, cy):
    return (f'<path d="M{cx} {cy - 4.6}c2.2 2.4 2.2 4.6 0 4.6s-2.2-2.2 0-4.6z" fill="{CORAL}"/>'
            f'<path d="M{cx - 4.6} {cy + .9}h9.2c-.4 2.4-2.2 3.6-4.6 3.6s-4.2-1.2-4.6-3.6z" fill="{GREEN}"/>')

def paw(cx, cy):
    toes = "".join(f'<ellipse cx="{cx + x}" cy="{cy + y}" rx="1" ry="1.35" fill="{GREEN}"/>' for x, y in ((-3.1, -.6), (-1.25, -2.7), (1.25, -2.7), (3.1, -.6)))
    return toes + f'<path d="M{cx} {cy - .5}c1.7 0 3.1 2.2 3.1 3.3s-1.1 1.4-3.1.7c-2 .7-3.1.4-3.1-.7s1.4-3.3 3.1-3.3z" fill="{GREEN}"/>'

def week(x, y, w):
    head, row = 11, 9.5
    height = head + row * len(WEEK)
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="3" fill="#FFF"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{head}" rx="3" fill="{GREEN}"/>'
         f'<rect x="{x}" y="{y + head - 3}" width="{w}" height="3" fill="{GREEN}"/>')
    s += (label(x + 5, y + 7.7, "Timetable", 6.4, "#FFF", "start")
          + f'<text x="{x + w - 5}" y="{y + 8}" text-anchor="end" font-family="{DEVA}" font-weight="700" font-size="5.2" fill="{SUN}">टाइमटेबल</text>')
    for i, (day, name, what, time) in enumerate(WEEK):
        top = y + head + i * row
        mid = top + row / 2
        if day and i:
            s += f'<rect x="{x + 4}" y="{top}" width="{w - 8}" height=".3" fill="#EADFC9"/>'
        s += (label(x + 5, mid + 2 + (row / 2 if i + 1 < len(WEEK) and not WEEK[i + 1][0] else 0), day, 5.4, MUTED, "start") + (diya(x + 23, mid) if name == "diya" else paw(x + 23, mid) if name == "paw" else icon(name, x + 23, mid, 7.8, GREEN, "#FFF"))
              + label(x + 33, mid + 2.2, what, 6.3, INK, "start")
              + f'<rect x="{x + w - 25}" y="{mid - 4}" width="21" height="8" rx="4" fill="{CORAL}"/>'
              + label(x + w - 14.5, mid + 1.8, time, 5, "#FFF"))
    return s

def back():
    s = bg(163) + label(CX, 16, f'Wherever you live, <tspan fill="{CORAL}">someone is on the way.</tspan>', 8.4, INK)
    for panel, x, name, hi in (("F", 9, "Urban", "शहर"), ("G", 79, "Rural", "गाँव")):
        top = 1290 if panel == "F" else 70
        s += crop(panel, 60, top, 830, 521, x, 22, 66)
        s += (label(x + 32, 69.8, name, 6.4, GREEN, "end")
              + f'<text x="{x + 35}" y="69.8" font-family="{DEVA}" font-weight="700" font-size="6" fill="{GREEN}">{hi}</text>')
    s += week(9, 73.5, 136)
    s += qr(10, 169, 38)
    s += (label(54, 178, "www.ghantigo.com/apps", 7, "#FFF", "start")
          + label(54, 189, "Sandesh Soni, Founder", 5, CREAM, "start")
          + label(54, 197.5, "927 one two three 72 73", 6, SUN, "start")
          + label(54, 205.5, "hello@sandeshsoni.com", 4.6, CREAM, "start", 500))
    return s

os.makedirs(os.path.join(ROOT, "flyer"), exist_ok=True)
for name, body in (("front", front()), ("back", back())):
    with open(os.path.join(ROOT, "flyer", f"flyer-{name}.svg"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n{body}\n</svg>')
print("ok")
