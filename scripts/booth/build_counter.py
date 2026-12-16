"""Builds booth/panel-counter.svg: the counter front, 95 x 65 cm, 1 unit = 1 mm.
All text and art stay at least 7 cm inside every edge; only flat colour runs to the edges, so a trim or fit
error cannot cut anything off. The drawing is the illustrator's, the same one as on the back wall."""
import base64
import os

from common import CORAL, GREEN, INK, PAPER

DEVA = "'Kalam', 'Noto Sans Devanagari', sans-serif"

W, H, BAND = 950, 650, 600
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")

with open(os.path.join(ROOT, "art", "panel-A-illustration.png"), "rb") as f:
    data = base64.b64encode(f.read()).decode()
aw = 500
ah = aw * 870 / 1668

art = f'''<rect width="{W}" height="{H}" fill="{PAPER}"/>
<g text-anchor="middle" font-family="{DEVA}" font-weight="700">
<text x="{W / 2}" y="180" font-size="112" fill="{INK}">आपके गाँव में</text>
<text x="{W / 2}" y="295" font-size="84" fill="{CORAL}">कौन कब आने वाला है?</text></g>
<image href="data:image/png;base64,{data}" x="{(W - aw) / 2:.0f}" y="{580 - ah:.0f}" width="{aw}" height="{ah:.0f}"/>
<rect y="{BAND}" width="{W}" height="{H - BAND}" fill="{GREEN}"/>'''

with open(os.path.join(ROOT, "panel-counter.svg"), "w", encoding="utf-8") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="95cm" height="65cm" viewBox="0 0 {W} {H}">\n{art}\n</svg>')
print("ok")
