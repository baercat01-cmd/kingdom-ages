"""Number the PNGs in a folder (sorted by shot then time), copy them to dst as NN.png, and make a contact sheet.
Usage: python tools/contact_sheet.py <src_dir> <dst_dir> <sheet.jpg>  (run with ComfyUI's python for PIL)"""
import glob, os, shutil, sys
from PIL import Image, ImageDraw, ImageFont
src, dst, out = sys.argv[1:4]
fs = sorted(glob.glob(src + "/*.png"), key=lambda f: (os.path.basename(f)[:2], os.path.getmtime(f)))
os.makedirs(dst, exist_ok=True)
for f in glob.glob(dst + "/*.png"): os.remove(f)
th = []
for n, f in enumerate(fs, 1):
    shutil.copy(f, f"{dst}/{n:02d}.png")
    i = Image.open(f).convert("RGB"); h = 300; i = i.resize((int(i.width * h / i.height), h))
    d = ImageDraw.Draw(i); d.rectangle([0, 0, 46, 30], fill="black")
    d.text((6, 4), f"{n:02d}", fill="yellow", font=ImageFont.load_default(size=22)); th.append(i)
rows = [th[k:k + 8] for k in range(0, len(th), 8)]
W = max(sum(x.width for x in r) + 5 * (len(r) - 1) for r in rows)
c = Image.new("RGB", (W, len(rows) * 305), "white"); y = 0
for r in rows:
    x = 0
    for i in r: c.paste(i, (x, y)); x += i.width + 5
    y += 305
c.save(out, quality=85); print(len(fs), c.size)
