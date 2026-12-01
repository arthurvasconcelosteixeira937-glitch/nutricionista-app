"""Gera os ícones do SHAPE 30: anel de 30 segmentos verdes + "30" sobre preto."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "docs" / "icons"
BG = (10, 12, 11, 255)
GREEN = (93, 224, 143, 255)
GREEN_DIM = (46, 138, 85, 255)
WHITE = (237, 243, 239, 255)
SS = 4

def find_font():
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-BoldOblique.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if Path(f).exists():
            return f
    return None

def icon(size, pad=0.0):
    s = size * SS
    img = Image.new("RGBA", (s, s), BG)
    d = ImageDraw.Draw(img)
    c = s / 2
    r = s * (0.36 - pad)
    w = s * (0.075 - pad * 0.12)
    span = 360 / 30
    for i in range(30):
        a0 = -90 + i * span + 1.6
        a1 = a0 + span - 3.2
        col = GREEN if i < 22 else GREEN_DIM
        d.arc([c - r, c - r, c + r, c + r], a0, a1, fill=col, width=int(w))
    fp = find_font()
    font = ImageFont.truetype(fp, int(s * (0.30 - pad * 0.4))) if fp else ImageFont.load_default()
    d.text((c, c + s * 0.01), "30", font=font, fill=WHITE, anchor="mm")
    return img.resize((size, size), Image.LANCZOS)

OUT.mkdir(parents=True, exist_ok=True)
icon(512).save(OUT / "icon-512.png")
icon(192).save(OUT / "icon-192.png")
icon(180).save(OUT / "apple-touch-icon.png")
icon(512, pad=0.07).save(OUT / "maskable-512.png")
print("ok", list(OUT.iterdir()))
