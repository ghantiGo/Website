"""Print copies of the illustrator's panels: booth/panel-guides/panel-X-guides.svg -> booth/panel-X.svg.
Changes to her art: the layout guides are removed; her Roboto (not installed) maps to the booth's Roboto Condensed;
F loses the bells on the thela cups; G's third card shows a house with its meter instead of the fruit bowl (the story
is meter-reading day); H's timetable icons that lost their cut-outs are replaced with the booth's own.
Short English + Hindi captions are added so each picture says what it is; F and G cards move up to make room.
The edits find elements by their position among her top-level layers: re-check them if she sends a new version."""
import copy
import os
import re
import sys
import xml.etree.ElementTree as ET

from common import CORAL, CREAM, GREEN, INK, LATIN, MUTED, PAPER, SOFT, SUN, W, flag, icon, label

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
UNIT = 2692.9 / 950  # her viewBox is in points, the booth builders work in millimetres

def art(body):
    return ET.fromstring(f'<g xmlns="{NS}" transform="scale({UNIT:.5f})">{body}</g>')

def fix_f(root, kids):
    """st28 is her #E0563A, used only by the bell (a path and a dot) on each of the three thelas."""
    bells = 0
    for parent in list(root.iter()):
        for child in list(parent):
            if child.get("class") == "st28":
                parent.remove(child)
                bells += 1
    assert bells == 6, f"expected 3 bells (6 shapes), found {bells}: check her new file"

def fix_g(root, kids):
    at = list(root).index(kids[24])
    root.remove(kids[24])
    root.insert(at, art(icon("house", 700, 1630, 240, GREEN, SOFT) + icon("meter", 700, 1665, 84, CORAL, GREEN) + flag(490, 1730, 190)))

def fix_h(root, kids):
    for i, name, cy in ((9, "meter", 840), (14, "tanker", 940), (30, "cylinder", 1140), (41, "drone", 1240), (56, "milkcan", 1440)):
        at = list(root).index(kids[i])
        root.remove(kids[i])
        root.insert(at, art(icon(name, 300, cy, 84, GREEN, "#FFF")))

DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"

def hindi(x, y, text, size, c=GREEN, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{DEVA}" font-weight="700" font-size="{size}" fill="{c}">{text}</text>'

CAPTIONS = {
    "F": ("शहर", [("Seller sets the day", "विक्रेता दिन तय करता है"), ("Neighbours invite", "पड़ोसी बुलाते हैं"),
                  ("They meet on time", "तय समय पर मिलते हैं")]),
    "G": ("गाँव", [("Water tanker day", "पानी का टैंकर कब आएगा"), ("LPG cylinder day", "गैस सिलेंडर कब आएगा"),
                   ("Meter reading day", "मीटर रीडिंग कब होगी")]),
}
CARDS = ((170, 691, -100), (730, 1251, -50), (1290, 1811, 0))  # top, bottom, how far it moves up (mm)

def caption_cards(root, town, texts):
    """Her art is drawn once per card through a clip, so each card can move without touching its contents."""
    style = root.find(f"{{{NS}}}style")
    layers = [k for k in root if k is not style]
    for k in layers:
        root.remove(k)
    root.append(art(f'<rect width="{W}" height="2410" fill="{PAPER}"/>'))
    for i, (top, bottom, dy) in enumerate(CARDS + ((1895, 2410, 0),)):
        clip = ET.SubElement(root, f"{{{NS}}}clipPath", id=f"card{i}")
        ET.SubElement(clip, f"{{{NS}}}rect", x="0", y=f"{top * UNIT:.1f}", width=f"{W * UNIT:.1f}", height=f"{(bottom - top) * UNIT:.1f}")
        moved = ET.SubElement(root, f"{{{NS}}}g", transform=f"translate(0 {dy * UNIT:.1f})")
        clipped = ET.SubElement(moved, f"{{{NS}}}g", {"clip-path": f"url(#card{i})"})
        clipped.extend(copy.deepcopy(layers))
    body = "".join(label(W / 2, bottom + dy + 40, en, 42, INK) + hindi(W / 2, bottom + dy + 76, hi, 34)
                   for (top, bottom, dy), (en, hi) in zip(CARDS, texts))
    root.append(art(body + hindi(W / 2, 2320, town, 80, CREAM)))

# day, icon, full name in both languages, time: the table has to be understood without anyone explaining it
ROWS = (("Mon", "meter", "Electricity meter reading", "बिजली मीटर रीडिंग", "10 am"),
        ("Tue", "tanker", "Drinking water tanker", "पीने के पानी का टैंकर", "8 am"),
        ("Wed", "flask", "Soil testing van", "मिट्टी जाँच वैन", "11 am"),
        ("Thu", "cylinder", "LPG cylinder van", "गैस सिलेंडर गाड़ी", "2 pm"),
        ("Fri", "drone", "Pesticide drone spray", "कीटनाशक ड्रोन छिड़काव", "7 am"),
        ("Sat", "tent", "Health &amp; Aadhaar camp", "स्वास्थ्य और आधार शिविर", "10 am"),
        ("Sun", "paw", "Vet doctor visit", "पशु डॉक्टर का दौरा", "9 am"),
        ("", "diya", "Bhajan kirtan", "भजन कीर्तन", "6 pm"))

def paw(cx, cy):
    toes = "".join(f'<ellipse cx="{cx + x}" cy="{cy + y}" rx="8" ry="11" fill="{GREEN}"/>' for x, y in ((-25, -5), (-10, -22), (10, -22), (25, -5)))
    return toes + f'<path d="M{cx} {cy - 4}c14 0 25 18 25 27s-9 11-25 6c-16 5-25 3-25-6s11-27 25-27z" fill="{GREEN}"/>'

def diya(cx, cy):
    return (f'<path d="M{cx} {cy - 34}c16 18 16 34 0 34s-16-16 0-34z" fill="{CORAL}"/>'
            f'<path d="M{cx - 34} {cy + 7}h68c-3 18-16 26-34 26s-31-8-34-26z" fill="{GREEN}"/>')

def timetable():
    """Drawn over her week box, same place and size; her small flags and one-word rows are replaced."""
    x, y, w, height, head = 58, 788, 834, 705, 70
    row = (height - head) / len(ROWS)
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="24" fill="#FFF" stroke="#EADFC9" stroke-width="5"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{head}" rx="24" fill="{GREEN}"/>'
         f'<rect x="{x}" y="{y + head - 24}" width="{w}" height="24" fill="{GREEN}"/>'
         + label(x + 28, y + 50, "Timetable", 46, CREAM, "start") + hindi(x + w - 28, y + 52, "टाइमटेबल", 42, SUN, "end"))
    days = -1
    for i, (day, name, en, hi, time) in enumerate(ROWS):
        top = y + head + i * row
        mid = top + row / 2
        days += bool(day)
        together = i + 1 < len(ROWS) and not ROWS[i + 1][0]
        if days % 2:  # every other day is shaded, so each English + Hindi pair reads as one row
            s += f'<rect x="{x + 10}" y="{top:.0f}" width="{w - 20}" height="{row:.0f}" rx="14" fill="#F3E9D2"/>'
        s += (label(x + 24, mid + 14 + (row / 2 if together else 0), day, 40, MUTED, "start") + (paw(x + 154, mid) if name == "paw" else diya(x + 154, mid) if name == "diya" else icon(name, x + 154, mid, 62, GREEN, "#FFF"))
              + label(x + 210, mid - 5, en, 34, INK, "start") + hindi(x + 210, mid + 28, hi, 29, GREEN, "start")
              + f'<rect x="{x + w - 150}" y="{mid - 27:.0f}" width="128" height="54" rx="27" fill="{CORAL}"/>'
              + label(x + w - 86, mid + 12, time, 33, "#FFF"))
    return s

def caption_h(root):
    body = timetable()
    for y, en, hi in ((730, "They post the day", "वे दिन बताते हैं"), (1595, "The village joins", "गाँव जुड़ता है")):
        body += label(425, y, en, 42, INK, "end") + hindi(525, y, hi, 40, GREEN, "start")
    root.append(art(body))

FIXES = {"F": fix_f, "G": fix_g, "H": fix_h}

BOOTH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")

for p in sys.argv[1:]:
    with open(os.path.join(BOOTH, "panel-guides", f"panel-{p}-guides.svg"), encoding="utf-8") as f:
        s = f.read()
    guides = set(re.findall(r"\.(st\d+)\{[^}]*#(?:00A3FF|FF00AA)", s, re.I))
    cls = r'class="(?:[^"]*\s)?(?:' + "|".join(guides) + r')(?:\s[^"]*)?"'
    s, texts = re.subn(rf"<text\b[^>]*{cls}[^>]*>.*?</text>", "", s, flags=re.S)
    s, shapes = re.subn(rf"<(?:rect|line|path|polyline|polygon)\b[^>]*{cls}[^>]*/>", "", s, flags=re.S)
    s = s.replace("font-family:'Roboto-Bold';", "font-family:'Roboto Condensed';font-weight:700;")
    s = s.replace("font-family:'Roboto-Regular';", "font-family:'Roboto Condensed';font-weight:400;")
    s = re.sub(r"(<svg\b[^>]*?)>", lambda m: m[1] if 'width="95cm"' in m[1] else m[1] + ' width="95cm" height="241cm">', s, count=1) if not re.search(r"<svg\b[^>]*\swidth=", s) else s
    root = ET.fromstring(s.encode("utf-8"))
    FIXES[p](root, list(root))
    if p in CAPTIONS:
        caption_cards(root, *CAPTIONS[p])
    else:
        caption_h(root)
    ET.ElementTree(root).write(os.path.join(BOOTH, f"panel-{p}.svg"), encoding="utf-8", xml_declaration=True)
    print(p, "guides removed:", texts, "labels,", shapes, "shapes")
