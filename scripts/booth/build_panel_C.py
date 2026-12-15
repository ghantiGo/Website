"""Builds booth/panel-C.svg: left wall, front panel (strategic positioning), 95 x 241 cm.
Hero column (street vendor) sits on the centre axis; the green horizon (y=1900) matches panels A and B.
1 unit = 1 mm. Text and icons stay 60 mm clear of the panel edges (aluminium uprights).
GUIDES=1 also writes panel-C-guides.svg."""
import os

W, H = 950, 2410
PAPER, INK, CORAL, DEEP = "#FBF5EA", "#1B1A17", "#E0563B", "#C4402A"
SUN, GREEN, CREAM, GREY, LINE = "#FFD84A", "#0E3B2E", "#F7E7C6", "#6B6558", "#E8DCC4"
LATIN = "'Roboto Condensed', 'Arial Narrow', sans-serif"
DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"

PIN = '''<rect width="1024" height="1024" rx="230" fill="#E0563B"/>
<path fill="#FFF" d="M512 860 C468 800 238 640 238 430 C238 280 360 166 512 166 C664 166 786 280 786 430 C786 640 556 800 512 860 Z"/>
<g fill="#E0563B" transform="rotate(-14 512 440)"><path d="M512 284 C600 284 636 344 638 414 L640 462 C642 490 668 500 690 512 C712 524 704 548 680 548 L344 548 C320 548 312 524 334 512 C356 500 382 490 384 462 L386 414 C388 344 424 284 512 284 Z"/><circle cx="512" cy="636" r="44"/></g>'''

# Flat icons on a 24-unit grid. c = fill colour, k = cut-out colour (the cell background).
def icon(name, cx, cy, size, c, k="#FFF"):
    s = size / 24
    g = {
     "sack": f'<path d="M9 2.5h6l-1.3 3.2C17 7.3 19 10.4 19 14c0 4.2-3.1 7.5-7 7.5S5 18.2 5 14c0-3.6 2-6.7 5.3-8.3z" fill="{c}"/><path d="M9.2 6.3h5.6" stroke="{k}" stroke-width="1.6" stroke-linecap="round"/>',
     "store": f'<path d="M4 3.5h16l2 6H2z" fill="{c}"/><rect x="4" y="11.5" width="16" height="9" rx="1" fill="{c}"/><rect x="10" y="14.5" width="4" height="6" fill="{k}"/>',
     "cart": f'<path d="M2.5 9.5a9.5 7 0 0 1 19 0z" fill="{c}"/><rect x="11.2" y="9.5" width="1.6" height="4" fill="{c}"/><rect x="3.5" y="13" width="15" height="4.5" rx="1" fill="{c}"/><path d="M18.5 14.5l3.2-1.800" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/><circle cx="7.5" cy="20" r="2.6" fill="{c}"/><circle cx="14.5" cy="20" r="2.6" fill="{c}"/><circle cx="7.5" cy="20" r="1" fill="{k}"/><circle cx="14.5" cy="20" r="1" fill="{k}"/>',
     "moped": f'<rect x="2" y="7.5" width="8" height="6.5" rx="1" fill="{c}"/><path d="M9 17.500h6.500l2-7.500h3M17.500 10l-1.500-3.500h-2.500" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="5" cy="17.500" r="3" fill="{c}"/><circle cx="19" cy="17.500" r="3" fill="{c}"/><circle cx="5" cy="17.500" r="1.100" fill="{k}"/><circle cx="19" cy="17.500" r="1.100" fill="{k}"/>',
     "browser": f'<rect x="2.5" y="4" width="19" height="16" rx="3" fill="{c}"/><rect x="5" y="9" width="14" height="8.500" rx="1" fill="{k}"/><circle cx="5.800" cy="6.500" r=".9" fill="{k}"/><circle cx="8.500" cy="6.500" r=".9" fill="{k}"/>',
     "magnifier": f'<circle cx="10" cy="10" r="6" fill="none" stroke="{c}" stroke-width="2.8"/><path d="M14.500 14.500l6 6" stroke="{c}" stroke-width="3.200" stroke-linecap="round"/>',
     "feet": f'<ellipse cx="7.500" cy="15" rx="3" ry="4.500" transform="rotate(-12 7.500 15)" fill="{c}"/><ellipse cx="16.500" cy="9" rx="3" ry="4.500" transform="rotate(12 16.500 9)" fill="{c}"/>',
     "chat": f'<path d="M4 5h16a1.500 1.500 0 0 1 1.500 1.500v9A1.500 1.500 0 0 1 20 17h-8l-5 4v-4H4a1.500 1.500 0 0 1-1.500-1.500v-9A1.500 1.500 0 0 1 4 5z" fill="{c}"/><circle cx="8" cy="11" r="1.200" fill="{k}"/><circle cx="12" cy="11" r="1.200" fill="{k}"/><circle cx="16" cy="11" r="1.200" fill="{k}"/>',
     "dice": f'<rect x="3" y="3" width="18" height="18" rx="4" fill="{c}"/><circle cx="8" cy="8" r="1.900" fill="{k}"/><circle cx="12" cy="12" r="1.900" fill="{k}"/><circle cx="16" cy="16" r="1.900" fill="{k}"/>',
    }[name]
    return f'<g transform="translate({cx - 12 * s:.1f} {cy - 12 * s:.1f}) scale({s:.4f})">{g}</g>'

COLX = [60, 340, 620]; CW = 270          # Wholesale | Street vendor (centre axis) | Shops
ROWY = [760, 1075, 1390]                   # row blocks: header strip (75) + cell (210)
HDR, CH = 75, 210
HORIZON = 1900
SOFT, SOFTLINE, MUTED = "#F3EAD8", "#E8DCC4", "#8F887A"
CX = COLX[1] + CW / 2                      # panel centre axis (475)

def cell(col, row, ic, label, hot=False):
    x, y = COLX[col], ROWY[row] + HDR
    cx = x + CW / 2
    fill, stroke = ("#FFF", f'stroke="{LINE}" stroke-width="4"') if hot else (SOFT, "")
    out = f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="26" fill="{fill}" {stroke}/>'
    out += icon(ic, cx, y + 90, 104, INK if hot else MUTED, fill)
    out += f'<text x="{cx}" y="{y + 186}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="38" fill="{INK if hot else GREY}">{label}</text>'
    return out

def rowlabel(row, *lines):
    y = ROWY[row] + 30
    return "".join(f'<text x="{COLX[0]}" y="{y + i * 36}" font-family="{LATIN}" font-weight="700" font-size="32" letter-spacing="4" fill="#8A7E6A">{t}</text>' for i, t in enumerate(lines))

def foot(col, ic, label, size, c, lc, ly):
    cx = COLX[col] + CW / 2
    return icon(ic, cx, 2060, size, c, GREEN) + f'<text x="{cx}" y="{ly}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="{44 if c == CREAM else 52}" fill="{lc}">{label}</text>'

gx, gy = COLX[1], ROWY[0] + HDR            # GhantiGo hero cell, spans two rows
gh = ROWY[1] + HDR + CH - gy
gcy = gy + gh / 2
luck_top = ROWY[2] + HDR
luck_bot = luck_top + CH

art = f'''
<rect width="{W}" height="{H}" fill="{PAPER}"/>
<!-- headline: ONE sentence, one size, one weight. Only colour marks "feriwale". -->
<g font-family="{LATIN}" font-weight="700" font-size="122" letter-spacing="-1" fill="{INK}">
  <text x="58" y="245">Quick commerce</text>
  <text x="58" y="375">ki race mein</text>
  <text x="58" y="505">ab <tspan fill="{CORAL}">feriwale</tspan></text>
  <text x="58" y="635">bhi daudenge.</text></g>
<text x="62" y="705" font-family="{LATIN}" font-size="48" fill="#3A3730">Street vendors, now on the map.</text>

<!-- grid -->
{rowlabel(0, "DIGITAL", "TRACKING")}{rowlabel(1, "DIGITAL", "DISCOVERY")}{rowlabel(2, "DISCOVERY")}
{cell(2, 0, "moped", "Quick commerce")}
{cell(0, 1, "browser", "Marketplaces")}{cell(2, 1, "magnifier", "Listings")}
{cell(0, 2, "feet", "Visit")}{cell(2, 2, "chat", "Call · Chat")}{cell(1, 2, "dice", "Luck", hot=True)}

<!-- hero: one tall cell centred on the line between Digital Tracking and Digital Discovery -->
<rect x="{gx}" y="{gy}" width="{CW}" height="{gh}" rx="26" fill="#FFF1EC" stroke="{CORAL}" stroke-width="8"/>
<g transform="translate({CX - 70} {gcy - 125}) scale(.1367)">{PIN}</g>
<text x="{CX}" y="{gcy + 125}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="54" fill="{GREEN}">GhantiGo<tspan font-size="26" dy="-24" font-weight="400">™</tspan></text>

<!-- the spine: street vendor -> luck -> GhantiGo, up the centre axis -->
<line x1="{CX}" y1="{HORIZON - 6}" x2="{CX}" y2="{luck_bot + 14}" stroke="{CORAL}" stroke-width="14" stroke-dasharray="30 20"/>
<rect x="{CX - 8}" y="{gy + gh + 44}" width="16" height="{luck_top - 10 - (gy + gh + 44)}" fill="{CORAL}"/>
<path d="M{CX - 36} {gy + gh + 50} L{CX} {gy + gh + 8} L{CX + 36} {gy + gh + 50}z" fill="{CORAL}"/>

<!-- horizon, shared with panels A and B: the sellers are the ground -->
<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{GREEN}"/>
{foot(0, "sack", "Wholesale", 140, CREAM, CREAM, 2290)}{foot(2, "store", "Shops", 140, CREAM, CREAM, 2290)}
{foot(1, "cart", "Street vendor", 270, SUN, SUN, 2300)}
'''

def svg(extra=""):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="95cm" height="241cm" viewBox="0 0 {W} {H}">
{art}{extra}
</svg>'''

g = (f'<rect x="60" y="60" width="{W - 120}" height="{H - 120}" fill="none" stroke="#00A3FF" stroke-width="3" stroke-dasharray="14 10"/>'
     f'<line x1="0" y1="760" x2="{W}" y2="760" stroke="#FF00AA" stroke-width="3" stroke-dasharray="14 10"/>'
     f'<text x="70" y="750" font-family="{LATIN}" font-size="28" fill="#FF00AA">eye level (~165 cm)</text>')
root = os.path.join(os.path.dirname(__file__), "..", "..", "booth")
open(os.path.join(root, "panel-C.svg"), "w").write(svg())
open(os.path.join(root, "panel-C-guides.svg"), "w").write(svg(g))
print("ok")
