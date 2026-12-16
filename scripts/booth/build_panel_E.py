"""Builds booth/panel-E.svg: left wall, rear panel. Three real photos of feriwale at work (assets/images/feriwale/), 95 x 241 cm."""
import base64, io, os, subprocess
from common import *

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PHOTOS = os.path.join(ROOT, "assets", "images", "feriwale")

def data_uri(name, scale=2, crop=None, lift=False):
    """Lanczos-upscale 2x (organiser's RIP gets a smoother image than a 600 px one) and embed as JPEG."""
    pre = (["-crop", crop, "+repage"] if crop else []) + (["-brightness-contrast", "10x12"] if lift else [])
    png = subprocess.run(["magick", os.path.join(PHOTOS, name), *pre, "-resize", f"{scale * 100}%", "-filter", "Lanczos",
                          "-unsharp", "0x1+0.6+0.02", "-quality", "90", "jpeg:-"], check=True, capture_output=True).stdout
    return "data:image/jpeg;base64," + base64.b64encode(png).decode()

def photo(i, name, x, y, w, h, tag, **kw):
    cid = f"ph{i}"
    chip_w = len(tag) * 19 + 56
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34"/></clipPath>'
            f'<image href="{data_uri(name, **kw)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="none" stroke="#FFF" stroke-width="10"/>'
            f'<rect x="{x + 24}" y="{y + h - 84}" width="{chip_w}" height="60" rx="30" fill="{CORAL}"/>'
            f'<text x="{x + 24 + chip_w / 2}" y="{y + h - 41}" text-anchor="middle" font-family="{LATIN}" font-weight="700" font-size="38" fill="#FFF">{tag}</text>')

def founder_band():
    """The number is deliberately spelt partly in words, so a photo of the panel cannot be machine-read into a phone number."""
    return (f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="{GREEN}"/>'
            + label(W / 2, 2070, "Sandesh Soni, Founder", 86, CREAM) + label(W / 2, 2200, "927 one two three 72 73", 80, SUN)
            + label(W / 2, 2305, "hello@sandeshsoni.com", 58, CREAM, weight=500))

def panel_E():
    head = (label(60, 390, "They already come", 100, INK, "start") + label(60, 505, "to your lane.", 100, CORAL, "start")
            + f'<text x="60" y="595" font-family="{LATIN}" font-weight="500" font-size="52" fill="{GREY}">Now the lane can know when.</text>')
    ph = (photo(1, "jhalmuri-seller.webp", 270, 715, 620, 465, "Jhalmuri")
          + photo(2, "knife-sharpner.webp", 60, 1215, 390, 520, "Knife sharpening")
          + photo(3, "iron-utensils.webp", 490, 1215, 400, 400, "Iron utensils", crop="360x360+190+50", lift=True))
    return (f'<rect width="{W}" height="{H}" fill="{PAPER}"/>' + head + ph
            + icon("pin", 150, 950, 150, CORAL, "#FFF") + founder_band())

art = panel_E()
root = os.path.join(ROOT, "booth")
open(os.path.join(root, "panel-E.svg"), "w").write(wrap(art))
open(os.path.join(root, "panel-E-guides.svg"), "w").write(wrap(art, guides()))
print("ok")
