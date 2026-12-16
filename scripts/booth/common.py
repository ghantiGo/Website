"""Shared palette and flat icon set for the booth panels (24-unit grid, solid shapes, cut-outs)."""
PAPER, INK, CORAL, DEEP = "#FBF5EA", "#1B1A17", "#E0563B", "#C4402A"
SUN, GREEN, CREAM, GREY, LINE = "#FFD84A", "#0E3B2E", "#F7E7C6", "#6B6558", "#E8DCC4"
SOFT, MUTED = "#F3EAD8", "#8F887A"
FIELD, ROAD = "#DCE6D0", "#EFE4CB"
LATIN = "'Roboto Condensed', 'Arial Narrow', sans-serif"
HORIZON, W, H = 1900, 950, 2410

PIN = '''<rect width="1024" height="1024" rx="230" fill="#E0563B"/>
<path fill="#FFF" d="M512 860 C468 800 238 640 238 430 C238 280 360 166 512 166 C664 166 786 280 786 430 C786 640 556 800 512 860 Z"/>
<g fill="#E0563B" transform="rotate(-14 512 440)"><path d="M512 284 C600 284 636 344 638 414 L640 462 C642 490 668 500 690 512 C712 524 704 548 680 548 L344 548 C320 548 312 524 334 512 C356 500 382 490 384 462 L386 414 C388 344 424 284 512 284 Z"/><circle cx="512" cy="636" r="44"/></g>'''

def _wheels(c, k, pts, r=2.3):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r * .4:.2f}" fill="{k}"/>' for x, y in pts)

def glyph(name, c, k):
    return {
    "cart": f'<path d="M2.5 9.5a9.5 7 0 0 1 19 0z" fill="{c}"/><rect x="11.2" y="9.5" width="1.6" height="4" fill="{c}"/><rect x="3.5" y="13" width="15" height="4.5" rx="1" fill="{c}"/><path d="M18.5 14.5l3.2-1.8" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>' + _wheels(c, k, [(7.5, 20), (14.5, 20)], 2.6),
    "van": f'<rect x="1.5" y="7.5" width="13.5" height="9" rx="1.5" fill="{c}"/><path d="M15 10h4l3.5 3.8v2.7H15z" fill="{c}"/><path d="M16.6 11.4h2.2l1.9 2.2h-4.100z" fill="{k}"/>' + _wheels(c, k, [(6, 18.2), (18, 18.2)]),
    "milkcan": f'<rect x="7" y="9" width="10" height="11.5" rx="2" fill="{c}"/><path d="M8.800 9l1.100-3.200h4.200L15.200 9z" fill="{c}"/><rect x="9" y="3.200" width="6" height="2.600" rx="1" fill="{c}"/><path d="M7 11.500c-2.600 0-2.600 5 0 5M17 11.500c2.600 0 2.600 5 0 5" fill="none" stroke="{c}" stroke-width="1.600" stroke-linecap="round"/><rect x="7" y="13.200" width="10" height="1.400" fill="{k}"/>',
    "drone": f'<ellipse cx="4.500" cy="5.500" rx="3.800" ry="1.100" fill="{c}"/><ellipse cx="19.500" cy="5.500" rx="3.800" ry="1.100" fill="{c}"/><path d="M4.500 6.500L9.500 10.500M19.500 6.500L14.500 10.500" stroke="{c}" stroke-width="1.400" stroke-linecap="round"/><rect x="8.500" y="9" width="7" height="4" rx="2" fill="{c}"/><circle cx="8.500" cy="17" r="1" fill="{c}"/><circle cx="12" cy="19.500" r="1" fill="{c}"/><circle cx="15.500" cy="17" r="1" fill="{c}"/><circle cx="12" cy="16" r="1" fill="{c}"/>',
    "cylinder": f'<rect x="6.500" y="7.500" width="11" height="14" rx="3.800" fill="{c}"/><rect x="10" y="4.200" width="4" height="3.600" fill="{c}"/><path d="M8.500 4.200h7" stroke="{c}" stroke-width="1.800" stroke-linecap="round"/><rect x="6.500" y="13.200" width="11" height="1.500" fill="{k}"/>',
    "meter": f'<rect x="3" y="3" width="18" height="18" rx="3.500" fill="{c}"/><path d="M6.200 14.500a5.800 5.800 0 0 1 11.600 0z" fill="{k}"/><path d="M12 14.500l3-4.500" stroke="{c}" stroke-width="1.600" stroke-linecap="round"/><rect x="7" y="17" width="2.400" height="2" rx=".5" fill="{k}"/><rect x="10.800" y="17" width="2.400" height="2" rx=".5" fill="{k}"/><rect x="14.600" y="17" width="2.400" height="2" rx=".5" fill="{k}"/>',
    "flask": f'<path d="M9 3h6v5.200l4.600 9.300a2 2 0 0 1-1.800 3H6.200a2 2 0 0 1-1.800-3L9 8.200z" fill="{c}"/><path d="M6.800 15.200h10.400l1.200 2.400H5.600z" fill="{k}"/><circle cx="11" cy="12" r=".9" fill="{k}"/><circle cx="13.200" cy="10" r=".7" fill="{k}"/>',
    "tractor": f'<rect x="2.500" y="9.500" width="10.500" height="6" rx="1.500" fill="{c}"/><rect x="11" y="5" width="7.500" height="9" rx="1.500" fill="{c}"/><rect x="4" y="4.500" width="1.600" height="5.500" fill="{c}"/><rect x="12.500" y="6.500" width="4.500" height="4.200" fill="{k}"/>' + _wheels(c, k, [(16.500, 16.800)], 5) + _wheels(c, k, [(5.500, 18.200)], 3),
    "tanker": f'<rect x="1.500" y="8" width="14.500" height="8.500" rx="4.200" fill="{c}"/><path d="M16 10h3.500l2.800 3.200v3.300H16z" fill="{c}"/><path d="M8.700 10.200c1.200 1.800 2 2.800 2 3.800a2 2 0 0 1-4 0c0-1 .8-2 2-3.800z" fill="{k}"/>' + _wheels(c, k, [(6, 18.500), (18.500, 18.500)]),
    "tent": f'<path d="M2 20.500L12 3.500l10 17z" fill="{c}"/><rect x="11.100" y="8.600" width="1.800" height="5.600" fill="{k}"/><rect x="9.200" y="10.500" width="5.600" height="1.800" fill="{k}"/>',
    "idcard": f'<rect x="2" y="5" width="20" height="14" rx="2.500" fill="{c}"/><circle cx="8" cy="10.500" r="2.100" fill="{k}"/><path d="M4.500 16.200a3.500 3 0 0 1 7 0z" fill="{k}"/><rect x="13.200" y="9.200" width="6" height="1.500" fill="{k}"/><rect x="13.200" y="12.800" width="4" height="1.500" fill="{k}"/>',
    "society": f'<path d="M2 9.500L12 4l10 5.500z" fill="{c}"/><rect x="4" y="11" width="3" height="8" fill="{c}"/><rect x="10.500" y="11" width="3" height="8" fill="{c}"/><rect x="17" y="11" width="3" height="8" fill="{c}"/><rect x="2" y="19.500" width="20" height="2.200" rx=".6" fill="{c}"/><rect x="11.400" y="0.8" width="1.200" height="3.500" fill="{c}"/><path d="M12.600 1l4.200 1.400-4.200 1.400z" fill="{c}"/>',
    "house": f'<path d="M2 12L12 3.500 22 12z" fill="{c}"/><rect x="4.500" y="11.500" width="15" height="9.500" fill="{c}"/><rect x="10" y="14.500" width="4" height="6.500" fill="{k}"/>',
    "person": f'<circle cx="12" cy="7" r="3.400" fill="{c}"/><path d="M5 21.500c0-4.600 3-7.600 7-7.600s7 3 7 7.600z" fill="{c}"/>',
    "clock": f'<circle cx="12" cy="12" r="10.500" fill="{c}"/><path d="M12 12V6.200M12 12l4.200 2.300" stroke="{k}" stroke-width="2.200" stroke-linecap="round" fill="none"/>',
    "pin": f'<path d="M12 22.500s7-6.300 7-12.200a7 7 0 0 0-14 0c0 5.900 7 12.200 7 12.200z" fill="{c}"/><circle cx="12" cy="10.300" r="2.700" fill="{k}"/>',
    }[name]

def icon(name, cx, cy, size, c, k=PAPER):
    s = size / 24
    return f'<g transform="translate({cx - 12 * s:.1f} {cy - 12 * s:.1f}) scale({s:.4f})">{glyph(name, c, k)}</g>'

def label(x, y, text, size=38, c=INK, anchor="middle", weight=700):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{LATIN}" font-weight="{weight}" font-size="{size}" fill="{c}">{text}</text>'

def guides():
    return (f'<rect x="60" y="60" width="{W - 120}" height="{H - 120}" fill="none" stroke="#00A3FF" stroke-width="3" stroke-dasharray="14 10"/>'
            f'<line x1="0" y1="760" x2="{W}" y2="760" stroke="#FF00AA" stroke-width="3" stroke-dasharray="14 10"/>'
            f'<text x="70" y="750" font-family="{LATIN}" font-size="28" fill="#FF00AA">eye level (~165 cm)</text>')

def wrap(art, extra=""):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="95cm" height="241cm" viewBox="0 0 {W} {H}">
{art}{extra}
</svg>'''

def band(title, size=140):
    return f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{GREEN}"/>' + label(W / 2, 2205, title, size, CREAM)


# ---------- story scenes: mascot-style figure, flags, chips ----------
MK = "#333333"
_ST = f'stroke="{MK}" stroke-linecap="round" stroke-linejoin="round"'

def mascot(x, base, s=1.0, shirt="#FFFFFF", cap=CORAL, phone=False, clipboard=False, look="right", flagpole=False):
    """The site's mascot, ported 1:1 from _includes/boards/mascot.html. (x, base) = between the feet; native height ~503 units."""
    ex, ey = {"right": (18, 10), "left": (-18, -10)}.get(look, (0, 0))
    g = f'<g transform="translate({x} {base - 403 * s}) scale({s})">'
    # left arm (+ clipboard)
    g += f'<path d="M-44 132Q-92 190 -82 252" fill="none" {_ST} stroke-width="36"/><path d="M-44 132Q-92 190 -82 252" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>'
    if clipboard:
        g += (f'<g transform="translate(-104 232) rotate(-8)"><rect x="-44" y="-10" width="88" height="112" rx="8" fill="#E9C48F" stroke="{MK}" stroke-width="10" stroke-linejoin="round"/>'
              f'<rect x="-30" y="6" width="60" height="82" fill="#FFFFFF"/><path d="M-18 26H18M-18 46H18M-18 66H6" fill="none" stroke="{MK}" stroke-width="8" stroke-linecap="round"/>'
              f'<rect x="-18" y="-18" width="36" height="16" rx="4" fill="{MK}"/></g>')
    g += f'<circle cx="-82" cy="258" r="15" fill="#FFFFFF" {_ST} stroke-width="12"/>'
    # right arm (+ phone or flag pole)
    g += f'<path d="M44 136Q104 176 116 128" fill="none" {_ST} stroke-width="36"/><path d="M44 136Q104 176 116 128" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round"/>'
    if flagpole:
        g += (f'<rect x="112" y="-190" width="14" height="330" rx="5" fill="{MK}"/><path d="M126 -190l150 56-150 56z" fill="{SUN}" stroke="{MK}" stroke-width="10" stroke-linejoin="round"/>')
    if phone:
        g += (f'<g transform="translate(122 92) rotate(8)"><rect x="-17" y="-30" width="34" height="60" rx="7" fill="#FFFFFF" stroke="{MK}" stroke-width="10"/>'
              f'<rect x="-8" y="-20" width="16" height="30" rx="2" fill="#FFDD19"/></g>')
    g += f'<circle cx="118" cy="124" r="15" fill="#FFFFFF" {_ST} stroke-width="12"/>'
    # body + shoes
    bp = "M-36 92C-64 120 -60 220 -58 398H58C60 220 64 120 36 92Z"
    g += (f'<path d="{bp}" fill="{shirt}"/><path d="M-50 124C-56 200 -53 300 -53 392H-32C-34 300 -40 200 -28 112Z" fill="#D3D3D3"/>'
          f'<path d="{bp}" fill="none" {_ST} stroke-width="12"/><path d="M0 300V396" fill="none" {_ST} stroke-width="12"/>'
          f'<path d="M-72 403C-72 380 -8 380 -6 403Z" fill="#D3D3D3" {_ST} stroke-width="12"/><path d="M6 403C8 380 72 380 72 403Z" fill="#D3D3D3" {_ST} stroke-width="12"/>')
    # head
    g += (f'<circle r="100" fill="#FFFFFF"/><path d="M-88 -32A94 94 0 0 0 56 75A120 120 0 0 1 -88 -32Z" fill="#D3D3D3"/><circle r="100" fill="none" {_ST} stroke-width="12"/>'
          f'<ellipse cx="{-16 + ex}" cy="{12 + ey}" rx="9" ry="10" fill="{MK}"/><ellipse cx="{44 + ex}" cy="{12 + ey}" rx="9" ry="10" fill="{MK}"/>'
          f'<path d="M-6 42L34 36C30 54 19 64 11 63C2 62 -4 52 -6 42Z" fill="#FFFFFF" stroke="{MK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<g transform="translate(4 -44) rotate(-14) scale(0.62) translate(-512 -548)"><path d="M512 284C600 284 636 344 638 414L640 462C642 490 668 500 690 512C712 524 704 548 680 548L344 548C320 548 312 524 334 512C356 500 382 490 384 462L386 414C388 344 424 284 512 284Z" fill="{cap}" stroke="{MK}" stroke-width="19.4" stroke-linejoin="round"/></g>')
    return g + '</g>'

def pots(x, base, n, s=1.0):
    return "".join(f'<ellipse cx="{x - i * 62 * s}" cy="{base - 26 * s}" rx="{28 * s}" ry="{26 * s}" fill="#B5713F"/><ellipse cx="{x - i * 62 * s}" cy="{base - 48 * s}" rx="{19 * s}" ry="{6 * s}" fill="#5B3A1E"/>' for i in range(n))

def figure(x, base, s=1.0, body="#FFFFFF", cap=CORAL, phone=False, flag=False, pots_n=0, clip=False, look="right"):
    """Story-card people: the site mascot at card scale (old s=1.0 was ~158 tall; mascot now ~0.31*s of native)."""
    return mascot(x, base, s * 0.31, body, cap, phone=phone, clipboard=clip, look=look, flagpole=flag)

def flag(x, base, h=150):
    return f'<rect x="{x}" y="{base - h}" width="6" height="{h}" fill="{INK}"/><path d="M{x + 6} {base - h}l52 19-52 19z" fill="{SUN}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'

def chip(cx, cy, text, size=56, fill=CORAL, color="#FFF"):
    w = len(text) * size * .5 + 56
    return (f'<rect x="{cx - w / 2}" y="{cy - size * .8}" width="{w}" height="{size * 1.5}" rx="{size * .75}" fill="{fill}"/>'
            f'<text x="{cx}" y="{cy + size * .3}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="{size}" fill="{color}">{text}</text>')

def qmark(cx, cy, size=170):
    return f'<text x="{cx}" y="{cy}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="{size}" fill="{CORAL}">?</text>'

def arrow(x, y, w=70, h=60, c=CORAL):
    return f'<path d="M{x} {y - h / 2} L{x + w * .55} {y - h / 2} L{x + w * .55} {y - h} L{x + w} {y} L{x + w * .55} {y + h} L{x + w * .55} {y + h / 2} L{x} {y + h / 2}z" fill="{c}"/>'

CARD_W, CARD_H = 830, 520
def card(i, y, body, ground=True):
    cid = f"card{i}_{y}"
    return (f'<g transform="translate(60 {y})"><clipPath id="{cid}"><rect width="{CARD_W}" height="{CARD_H}" rx="34"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect width="{CARD_W}" height="{CARD_H}" fill="{SOFT}"/>'
            + (f'<rect y="440" width="{CARD_W}" height="{CARD_H - 440}" fill="#E4D6B8"/>' if ground else '') + body + '</g></g>')

def band_title(title=None, size=140):
    s = f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{GREEN}"/>'
    return s + (label(W / 2, 2205, title, size, CREAM) if title else icon("pin", W / 2, 2110, 170, CORAL, "#FFF"))


TRADES = ("Kulfi · Sabzi · Jhalmuri · Kalai", "Knife sharpening · Mixer repair", "LPG cylinder · Meter reader", "Water tanker · Soil-testing van", "Vet · Health · Aadhaar camps")

def trades_band():
    s = f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{GREEN}"/>'
    s += f'<text x="{W / 2}" y="1995" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="42" letter-spacing="6" fill="{SUN}">EVERYONE WHO COMES BY</text>'
    return s + "".join(label(W / 2, 2068 + i * 66, t, 54, CREAM, weight=500) for i, t in enumerate(TRADES))
