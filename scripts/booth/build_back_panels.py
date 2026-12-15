"""Builds booth/panel-A.svg and panel-B.svg: the two back-wall panels, 95 x 241 cm each.
1 unit = 1 mm. Art is drawn once on a 1900 x 2410 canvas and cut at x=950, so the
background flows across the join. Text stays 60 mm clear of every panel edge.
GUIDES=1 adds safe-zone guides (separate *-guides.svg files)."""
import os

PW, H = 950, 2410
PAPER, INK, CORAL, DEEP = "#FBF5EA", "#1B1A17", "#E0563B", "#C4402A"
SUN, GREEN, CREAM = "#FFD84A", "#0E3B2E", "#F7E7C6"
LATIN = "'Roboto Condensed', 'Arial Narrow', sans-serif"
DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"

PIN = '''<rect width="1024" height="1024" rx="230" fill="#E0563B"/>
<path fill="#FFF" d="M512 860 C468 800 238 640 238 430 C238 280 360 166 512 166 C664 166 786 280 786 430 C786 640 556 800 512 860 Z"/>
<g fill="#E0563B" transform="rotate(-14 512 440)"><path d="M512 284 C600 284 636 344 638 414 L640 462 C642 490 668 500 690 512 C712 524 704 548 680 548 L344 548 C320 548 312 524 334 512 C356 500 382 490 384 462 L386 414 C388 344 424 284 512 284 Z"/><circle cx="512" cy="636" r="44"/></g>'''

# Flat, minimal icons on a 24-unit grid: solid coral shapes with paper-coloured cut-outs.
CUT = PAPER
ICONS = {
    "pin": f'<path d="M12 22.5s7-6.3 7-12.2a7 7 0 0 0-14 0c0 5.9 7 12.2 7 12.2z" fill="{CORAL}"/><circle cx="12" cy="10.3" r="2.7" fill="{CUT}"/>',
    "camera": f'<path d="M3 9a2.5 2.5 0 0 1 2.5-2.5H8L9.4 4h5.2L16 6.5h2.5A2.5 2.5 0 0 1 21 9v9a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 18z" fill="{CORAL}"/><circle cx="12" cy="13.2" r="3.9" fill="{CUT}"/>',
    "mic": f'<rect x="8.8" y="2.5" width="6.4" height="12.5" rx="3.2" fill="{CORAL}"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3.5" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round"/>',
    "shield": f'<path d="M12 2.5l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6z" fill="{CORAL}"/><path d="M8.3 12l2.6 2.6 4.8-5" fill="none" stroke="{CUT}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
}

def icon_cell(x, cy, name, l1, l2):
    s = 5.5  # 24 units -> 132 mm
    return f'''<g><g transform="translate({x} {cy - 12 * s}) scale({s})">{ICONS[name]}</g>
<text x="{x + 160}" y="{cy + 2}" font-family="{LATIN}" font-weight="700" font-size="48" fill="{INK}">{l1}</text>
<text x="{x + 160}" y="{cy + 52}" font-family="{LATIN}" font-size="38" fill="#5E584E">{l2}</text></g>'''

def row(y, color, name, places, seen):
    return f'''<g transform="translate(0 {y})"><circle cx="26" cy="26" r="15" fill="{color}"/>
<text x="52" y="22" font-family="{LATIN}" font-weight="700" font-size="15" fill="{INK}">{name}</text>
<text x="52" y="38" font-family="{LATIN}" font-size="10.5" fill="#5E584E">{places}</text>
<text x="52" y="53" font-family="{LATIN}" font-weight="700" font-size="10.5" fill="{DEEP}">{seen}</text>
<line x1="12" y1="66" x2="178" y2="66" stroke="#EADFC9"/></g>'''

rows = "".join(row(i * 70, c, *t) for i, (c, t) in enumerate([
    ("#7BB661", ("Sabzi tempo", "Park lane · 7:30 am", "Seen: Main gate · 2 min")),
    ("#FFC94A", ("Knife sharpener", "Main gate · 11:00 am", "Seen: Bus stop · 9 min")),
    (CORAL, ("Kulfiwala", "Gate 2 · 4:30 pm", "Seen: Ganesh Mandir · 6 min")),
    ("#8E7CC3", ("Eye check-up camp", "Community hall · Sat 10:00 am", "Announced before the day")),
]))

PHONE = f'''<rect x="6" y="10" width="200" height="400" rx="30" fill="#000" opacity=".18"/>
<rect width="200" height="400" rx="30" fill="{INK}"/><rect x="8" y="8" width="184" height="384" rx="23" fill="#FFFDF8"/>
<rect x="8" y="8" width="184" height="52" rx="23" fill="{CORAL}"/><rect x="8" y="40" width="184" height="20" fill="{CORAL}"/>
<text x="22" y="40" font-family="{LATIN}" font-weight="700" font-size="20" fill="#FFF">Timetable</text>
<text x="178" y="40" text-anchor="end" font-family="{LATIN}" font-size="11" fill="#FFE3CF">Your area</text>
<g transform="translate(8 66)">{rows}</g>
<text x="100" y="381" text-anchor="middle" font-family="{LATIN}" font-size="10" fill="#8A8374">Example</text>'''

trades = ("Kulfi · Sabzi · Jhalmuri · Kalai", "Knife sharpening · Mixer repair", "LPG cylinder · Meter reader", "Water tanker · Soil-testing van", "Vet · Health · Aadhaar camps")
CX = PW + PW / 2  # centre of panel B

art = f'''
<rect width="{2 * PW}" height="{H}" fill="{PAPER}"/>
<circle cx="-40" cy="1500" r="380" fill="{CREAM}"/>
<circle cx="{CX - 45}" cy="650" r="420" fill="{SUN}"/>

<!-- Panel A: content hugs the join so A + B read as one centred cluster; headline centre = phone centre (y 650) -->
<g transform="translate(380 200) scale(.125)">{PIN}</g>
<text x="525" y="305" font-family="{LATIN}" font-weight="700" font-size="92" fill="{GREEN}">GhantiGo<tspan font-size="42" dy="-40" font-weight="400">™</tspan></text>
<g font-family="{LATIN}" font-weight="700" font-size="190" letter-spacing="-2">
  <text x="{PW - 60}" y="610" text-anchor="end" fill="{INK}">Mohalle ka</text>
  <text x="{PW - 60}" y="825" text-anchor="end" fill="{CORAL}">timetable.</text></g>
<text x="{PW - 60}" y="950" text-anchor="end" font-family="{DEVA}" font-weight="700" font-size="88" fill="{GREEN}">मोहल्ले का टाइमटेबल</text>
<g font-family="{LATIN}" font-size="62" fill="#3A3730">
  <text x="{PW - 60}" y="1090" text-anchor="end">Know who's coming to your lane,</text>
  <text x="{PW - 60}" y="1165" text-anchor="end">before they've come and gone.</text></g>

<!-- Panel B: phone + sun are the headline; features in a 2 x 2 grid -->
<g transform="translate({CX - 45} 650) rotate(5) scale(2.2) translate(-100 -200)">{PHONE}</g>
{icon_cell(PW + 80, 1235, "pin", "Last seen", "when · where")}
{icon_cell(PW + 500, 1235, "camera", "See it.", "photos")}
{icon_cell(PW + 80, 1405, "mic", "Hear it.", "voice note")}
{icon_cell(PW + 500, 1405, "shield", "Verified", "sellers")}

<!-- Band (lower wall, may sit behind the counter) -->
<rect y="1900" width="{2 * PW}" height="{H - 1900}" fill="{GREEN}"/>
<text x="68" y="1995" font-family="{LATIN}" font-size="40" letter-spacing="6" fill="{SUN}">EVERYONE WHO COMES BY</text>
<g font-family="{LATIN}" font-size="50" fill="{CREAM}">
  <text x="68" y="2050">{trades[0]}</text><text x="68" y="2112">{trades[1]}</text><text x="68" y="2174">{trades[2]}</text><text x="68" y="2236">{trades[3]}</text><text x="68" y="2298">{trades[4]}</text></g>
<rect x="{CX - 150}" y="1945" width="300" height="300" rx="20" fill="#FFF"/>
<text x="{CX}" y="2320" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="64" fill="#FFF">www.ghantigo.com/apps</text>
'''

def guides(x0):
    g = [f'<rect x="{x0 + 60}" y="60" width="{PW - 120}" height="{H - 120}" fill="none" stroke="#00A3FF" stroke-width="3" stroke-dasharray="14 10"/>',
         f'<line x1="{x0}" y1="1510" x2="{x0 + PW}" y2="1510" stroke="#FF00AA" stroke-width="3" stroke-dasharray="14 10"/>',
         f'<text x="{x0 + 70}" y="1500" font-family="{LATIN}" font-size="28" fill="#FF00AA">~90 cm from floor: counter may hide below</text>',
         f'<text x="{x0 + 70}" y="50" font-family="{LATIN}" font-size="28" fill="#00A3FF">6 cm safe margin (uprights)</text>']
    return "".join(g)

def svg(x0, extra=""):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="95cm" height="241cm" viewBox="{x0} 0 {PW} {H}">
{art}{extra}
</svg>'''

root = os.path.join(os.path.dirname(__file__), "..", "..", "booth")
for name, x0 in (("A", 0), ("B", PW)):
    open(os.path.join(root, f"panel-{name}.svg"), "w").write(svg(x0))
    open(os.path.join(root, f"panel-{name}-guides.svg"), "w").write(svg(x0, guides(x0)))
print("ok")
