"""Label a set's orthographic plan render with where each scene happens.  python tools/label_plan.py <plan.jpg> <labels.json> <out.jpg>
labels.json: {"title": str, "ortho_m": width of the ortho view in metres, "labels": [[east_m, north_m, text, dx_px, dy_px], ...]}"""
import json, sys
from PIL import Image, ImageDraw, ImageFont

src, spec, dst = sys.argv[1:4]
S = json.load(open(spec, encoding="utf8"))
im = Image.open(src).convert("RGB"); d = ImageDraw.Draw(im)
W, H = im.size; k = W / S["ortho_m"]
f, fs = ImageFont.truetype("arialbd.ttf", 22), ImageFont.truetype("arial.ttf", 18)
halo = dict(stroke_width=3, stroke_fill=(235, 230, 220), fill=(20, 20, 20))
for x, n, t, ox, oy in S["labels"]:
    a = (W / 2 + x * k, H / 2 - n * k); b = (a[0] + ox, a[1] + oy)
    d.line([a, b], fill=(30, 30, 30), width=2); d.ellipse([a[0] - 5, a[1] - 5, a[0] + 5, a[1] + 5], fill=(200, 40, 30))
    d.multiline_text((b[0] + 4, b[1] - 10), t, font=fs, **halo)
d.text((20, 15), S["title"], font=f, **halo)
bar = 50 * k; d.line([(W - 40 - bar, H - 30), (W - 40, H - 30)], fill=(20, 20, 20), width=5)
d.text((W - 40 - bar, H - 60), "50 m", font=fs, **halo)
im.save(dst, quality=88); print(dst)
