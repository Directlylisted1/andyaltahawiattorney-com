# New Almanac logo: square ink tile, "AA" in paper, 2px magenta rule at base.
# Supersampled PIL render (4x, LANCZOS) -> PNGs + .ico; plus an SVG.
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "site" / "img"
IMG.mkdir(parents=True, exist_ok=True)

INK = (14, 20, 29)       # ~oklch(16% 0.02 245)
PAPER = (232, 236, 241)  # ~oklch(93.5% 0.008 245) sheet, for contrast at tiny sizes
MAGENTA = (163, 22, 92)  # ~oklch(45% 0.18 350)


def tile(size):
    s = size * 4
    im = Image.new("RGB", (s, s), INK)
    d = ImageDraw.Draw(im)
    # magenta base rule, ~1/16 of the tile
    rule = max(s // 16, 4)
    d.rectangle([0, s - rule, s, s], fill=MAGENTA)
    # "AA" in a heavy grotesk; Arial Bold stands in for Hanken Grotesk 600
    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(s * 0.52))
    bbox = d.textbbox((0, 0), "AA", font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (s - w) / 2 - bbox[0]
    y = (s - rule - h) / 2 - bbox[1]
    d.text((x, y), "AA", font=font, fill=PAPER)
    return im.resize((size, size), Image.LANCZOS)


for n in (32, 48, 180, 192, 512):
    name = "apple-touch-icon.png" if n == 180 else f"favicon-{n}.png"
    tile(n).save(IMG / name)

tile(256).save(IMG / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

(IMG / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" fill="#0e141d"/>'
    '<rect y="60" width="64" height="4" fill="#a3165c"/>'
    '<text x="32" y="44" text-anchor="middle" '
    'font-family="Hanken Grotesk, Arial, sans-serif" font-weight="700" '
    'font-size="34" fill="#e8ecf1">AA</text></svg>',
    encoding="utf-8")
print("logo set written to", IMG)
