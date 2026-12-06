import sys
from pathlib import Path
from PIL import Image, ImageDraw
keys = sys.argv[2:]
out = sys.argv[1]
ims = []
for k in keys:
    p = Path("build/shots") / f"{k}.png"
    if p.exists():
        im = Image.open(p).resize((672, 384))
        ImageDraw.Draw(im).text((8, 8), k, fill=(255, 255, 0))
        ims.append(im)
cols = 2
rows = (len(ims) + 1) // 2
c = Image.new("RGB", (672 * cols, 384 * rows))
for i, im in enumerate(ims):
    c.paste(im, ((i % cols) * 672, (i // cols) * 384))
c.save(out, quality=85)
