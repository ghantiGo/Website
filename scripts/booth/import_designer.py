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

ROWS = ((840, "Meter", "मीटर"), (940, "Water", "पानी"), (1040, "Soil test", "मिट्टी जाँच"), (1140, "LPG", "गैस"),
        (1240, "Drone", "ड्रोन"), (1340, "Camp", "शिविर"), (1440, "Milk", "दूध"))

def caption_h(root):
    for child in list(root):  # the flags in the timetable step right to make room for the row names
        if child.get("class") in ("st13", "st14"):
            child.set("transform", f"translate({78 * UNIT:.1f} 0)")
    body = ""
    for cy, en, hi in ROWS:
        x = 450 if en == "Camp" else 362  # the camp row has two icons
        body += label(x, cy - 2, en, 32, INK, "start") + hindi(x, cy + 34, hi, 28, GREEN, "start")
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
