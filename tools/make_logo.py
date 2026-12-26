# The AA mark: two A-pillars sharing one crossbar, the line that runs
# through both jurisdictions. Ink tile, paper strokes, magenta crossbar.
# SVG is the source geometry; PIL renders the PNG/ICO set supersampled.
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "site" / "img"
IMG.mkdir(parents=True, exist_ok=True)

INK = (14, 20, 29)       # ~oklch(16% 0.02 245)
PAPER = (232, 236, 241)  # ~oklch(93.5% 0.008 245)
MAGENTA = (163, 22, 92)  # ~oklch(45% 0.18 350)

# geometry in a 64x64 box
A1 = [(6, 51), (19, 13), (32, 51)]
A2 = [(32, 51), (45, 13), (58, 51)]
BAR = [(8, 39), (56, 39)]
STROKE = 5.2
BAR_STROKE = 4.4

SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#0e141d"/>
<g fill="none" stroke-linecap="square" stroke-linejoin="miter">
<path d="M6 51 L19 13 L32 51" stroke="#e8ecf1" stroke-width="{STROKE}"/>
<path d="M32 51 L45 13 L58 51" stroke="#e8ecf1" stroke-width="{STROKE}"/>
<path d="M8 39 L56 39" stroke="#a3165c" stroke-width="{BAR_STROKE}"/>
</g>
</svg>'''
(IMG / "favicon.svg").write_text(SVG, encoding="utf-8")


def tile(size):
    ss = 8  # supersample
    s = size * ss
    k = s / 64.0
    im = Image.new("RGB", (s, s), INK)
    d = ImageDraw.Draw(im)
    scale = lambda pts: [(x * k, y * k) for x, y in pts]
    d.line(scale(A1), fill=PAPER, width=round(STROKE * k), joint="curve")
    d.line(scale(A2), fill=PAPER, width=round(STROKE * k), joint="curve")
    d.line(scale(BAR), fill=MAGENTA, width=round(BAR_STROKE * k))
    return im.resize((size, size), Image.LANCZOS)


for n in (32, 48, 180, 192, 512):
    name = "apple-touch-icon.png" if n == 180 else f"favicon-{n}.png"
    tile(n).save(IMG / name)

tile(256).save(IMG / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("logo set written to", IMG)
