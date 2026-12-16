"""Builds booth/print/: the eight print PDFs renamed by wall position, and placement-guide.pdf/png for the person sticking them:
a top view of the stall and the eight panels in order, nothing else.
New letters read round the stall as seen from the aisle: left wall A B C (front to back), back wall D E, right wall F G H."""
import os
import shutil
import subprocess
import tempfile

BOOTH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "booth")
OUT = os.path.join(BOOTH, "print")
PANELS = dict(zip("ABCDEFGH", ("C", "D", "E", "A", "B", "F", "G", "H")))  # print letter -> source file letter
FONT = "'Roboto Condensed', sans-serif"
W, H = 2339, 1654  # A4 landscape at 200 dpi
P = 160            # one panel in the top view
TW, TH, TY = 250, 634, 850  # thumbnail size (95 x 241) and its top

def text(x, y, s, size, fill="#1B1A17", weight=700, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-weight="{weight}" font-size="{size}" fill="{fill}">{s}</text>'

def svg(body, background=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{background}{body}</svg>'

def badge(cx, cy, letter, w, h, size):
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="14" fill="#FFE000" stroke="#000" stroke-width="7"/>'
            + text(round(cx), round(cy + size * .355), letter, size, "#000"))

def thumbs():
    """Left edge of each thumbnail, with a wider gap between walls."""
    x = (W - (8 * TW + 5 * 8 + 2 * 60)) / 2
    for name, letters in (("LEFT WALL", "ABC"), ("BACK WALL", "DE"), ("RIGHT WALL", "FGH")):
        start = x
        for letter in letters:
            yield name, letter, round(x), start + (len(letters) * (TW + 8) - 8) / 2
            x += TW + 8
        x += 52

def sheet():
    b = text(W / 2, 100, "Which panel goes where", 72)
    # top view: the stall as a U, open towards the person reading
    x0, x1, y0 = W / 2 - P, W / 2 + P, 270
    y1 = y0 + 3 * P
    b += f'<path d="M{x0} {y1}V{y0}H{x1}V{y1}" fill="none" stroke="#1B1A17" stroke-width="16" stroke-linejoin="round"/>'
    for i, letter in enumerate("CBA"):
        b += badge(x0 - 76, y0 + P * (i + .5), letter, 110, 116, 96)
    for i, letter in enumerate("DE"):
        b += badge(x0 + P * (i + .5), y0 - 72, letter, 116, 108, 96)
    for i, letter in enumerate("FGH"):
        b += badge(x1 + 76, y0 + P * (i + .5), letter, 110, 116, 96)
    b += text(W / 2, y1 - 4, "▲ YOU STAND HERE", 33, "#5E584E")
    for name, letter, x, mid in thumbs():
        if letter in "ADF":
            b += text(round(mid), TY - 28, name, 46)
        b += f'<rect x="{x - 2}" y="{TY - 2}" width="{TW + 4}" height="{TH + 4}" fill="none" stroke="#5E584E" stroke-width="4"/>'
        b += badge(x + TW / 2, TY + TH + 82, letter, TW - 4, 136, 136)
    return b

def run(*args):
    subprocess.run(args, check=True)

def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for letter, source in PANELS.items():
        shutil.copyfile(os.path.join(BOOTH, f"panel-{source}.pdf"), os.path.join(OUT, f"{letter}.pdf"))
        run("pdftoppm", "-png", "-singlefile", "-scale-to-x", "475", "-scale-to-y", "1205", os.path.join(OUT, f"{letter}.pdf"), os.path.join(tmp, letter))
    with open(os.path.join(tmp, "sheet.svg"), "w", encoding="utf-8") as f:
        f.write(svg(sheet(), f'<rect width="{W}" height="{H}" fill="#FFF"/>'))
    run("rsvg-convert", os.path.join(tmp, "sheet.svg"), "-o", os.path.join(tmp, "sheet.png"))
    cmd = ["magick", os.path.join(tmp, "sheet.png")]
    for _, letter, x, _ in thumbs():
        cmd += ["(", os.path.join(tmp, f"{letter}.png"), "-resize", f"{TW}x{TH}!", ")", "-geometry", f"+{x}+{TY}", "-composite"]
    guide = os.path.join(OUT, "placement-guide")
    run(*cmd, f"{guide}.png")
    run("magick", f"{guide}.png", "-units", "PixelsPerInch", "-density", "200", f"{guide}.pdf")
    shutil.rmtree(tmp)
    print("ok")

main()
