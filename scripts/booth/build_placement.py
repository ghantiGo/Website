"""Builds booth/print/: the eight print PDFs renamed by wall position, and placement-guide.pdf/png for the person sticking them.
New letters read round the stall as seen from the aisle: left wall A B C (front to back), back wall D E, right wall F G H."""
import os
import shutil
import subprocess
import tempfile

BOOTH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")
OUT = os.path.join(BOOTH, "print")
PANELS = dict(zip("ABCDEFGH", ("C", "D", "E", "A", "B", "F", "G", "H")))  # print letter -> source file letter
FONT = "'Roboto Condensed', sans-serif"
W, H = 1654, 2339  # A4 portrait at 200 dpi

# the stall seen from the aisle: front opening and back wall
FL, FR, FT, FB = 70, 1584, 330, 1530
BL, BR, BT, BB = 517, 1137, 520, 1295

def side(x_front, x_back, frac):
    x = x_front + (x_back - x_front) * frac
    return (x, FT + (BT - FT) * frac), (x, FB + (BB - FB) * frac)

def quad(a, b):
    """top-left, top-right, bottom-right, bottom-left from a left edge and a right edge."""
    return (a[0], b[0], b[1], a[1])

FRACS = (0, .42, .74, 1)
QUADS = {}
for i, letter in enumerate("ABC"):
    QUADS[letter] = quad(side(FL, BL, FRACS[i]), side(FL, BL, FRACS[i + 1]))
for i, letter in enumerate("DE"):
    x0, x1 = BL + i * (BR - BL) / 2, BL + (i + 1) * (BR - BL) / 2
    QUADS[letter] = quad(((x0, BT), (x0, BB)), ((x1, BT), (x1, BB)))
for i, letter in enumerate("FGH"):  # F is next to the back wall, H at the front
    QUADS[letter] = quad(side(FR, BR, FRACS[3 - i]), side(FR, BR, FRACS[2 - i]))

def text(x, y, s, size, fill="#1B1A17", weight=700, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-weight="{weight}" font-size="{size}" fill="{fill}">{s}</text>'

def svg(body, background=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{background}{body}</svg>'

def poly(pts, fill, stroke="none", sw=0):
    return f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def badge(cx, cy, letter, w, h, size):
    """A yellow tile with a black border and a black letter: the strongest contrast on top of busy artwork."""
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="14" fill="#FFE000" stroke="#000" stroke-width="9"/>'
            + text(round(cx), round(cy + size * .355), letter, size, "#000"))

def base():
    b = text(W / 2, 90, "GhantiGo stall: which panel goes where", 68)
    b += text(W / 2, 148, "Stand in the aisle, facing the stall. 8 panels, each 95 × 241 cm.", 38, "#5E584E", 500)
    b += f'<rect x="{FL}" y="190" width="{FR - FL}" height="{FT - 190}" fill="#1B1A17"/>'
    b += f'<rect x="450" y="222" width="754" height="76" fill="#C62828"/>' + text(W / 2, 274, "Name board (organiser's, already printed)", 36, "#FFF")
    b += poly([(FL, FB), (BL, BB), (BR, BB), (FR, FB)], "#8E8E8E")
    return b

def overlay():
    o = "".join(poly(q, "none", "#5E584E", 6) for q in QUADS.values())
    for letter, q in QUADS.items():
        cx, cy = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
        o += badge(cx, cy, letter, 104 if letter in "CF" else 140, 150, 140)
    o += text(285, 1600, "LEFT WALL: A B C", 40) + text(W / 2, 1360, "BACK WALL: D E", 40, "#FFF") + text(1370, 1600, "RIGHT WALL: F G H", 40)
    o += text(W / 2, 1600, "▲ visitors", 36, "#5E584E", 500)
    # flat row, left to right as they are read round the stall
    x, tw, th, y = 55, 180, 457, 1722
    for name, letters in (("LEFT WALL", "ABC"), ("BACK WALL", "DE"), ("RIGHT WALL", "FGH")):
        width = len(letters) * (tw + 6) - 6
        o += text(x + width / 2, y - 24, name, 36)
        for letter in letters:
            o += f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" fill="none" stroke="#5E584E" stroke-width="3"/>'
            o += badge(x + tw / 2, y + th + 74, letter, tw - 8, 122, 132)
            x += tw + 6
        x += 26
    return o

def run(*args):
    subprocess.run(args, check=True)

def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for letter, source in PANELS.items():
        shutil.copyfile(os.path.join(BOOTH, f"panel-{source}.pdf"), os.path.join(OUT, f"{letter}.pdf"))
        run("pdftoppm", "-png", "-singlefile", "-scale-to-x", "475", "-scale-to-y", "1205", os.path.join(OUT, f"{letter}.pdf"), os.path.join(tmp, letter))
    for name, content in (("base", svg(base(), f'<rect width="{W}" height="{H}" fill="#FFF"/>')), ("over", svg(overlay()))):
        with open(os.path.join(tmp, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(content)
        run("rsvg-convert", os.path.join(tmp, f"{name}.svg"), "-o", os.path.join(tmp, f"{name}.png"))
    cmd = ["magick", os.path.join(tmp, "base.png")]
    for letter, q in QUADS.items():
        src = ((0, 0), (475, 0), (475, 1205), (0, 1205))
        points = "  ".join(f"{sx},{sy} {dx:.0f},{dy:.0f}" for (sx, sy), (dx, dy) in zip(src, q))
        cmd += ["(", os.path.join(tmp, f"{letter}.png"), "-alpha", "set", "-virtual-pixel", "transparent", "+distort", "Perspective", points, ")"]
    x = 55
    for letters in ("ABC", "DE", "FGH"):
        for letter in letters:
            cmd += ["(", os.path.join(tmp, f"{letter}.png"), "-resize", "180x457!", "-repage", f"+{x}+1722", ")"]
            x += 186
        x += 26
    guide = os.path.join(OUT, "placement-guide")
    run(*cmd, "-background", "none", "-layers", "flatten", os.path.join(tmp, "over.png"), "-composite", f"{guide}.png")
    run("magick", f"{guide}.png", "-units", "PixelsPerInch", "-density", "200", f"{guide}.pdf")
    shutil.rmtree(tmp)
    print("ok")

main()
