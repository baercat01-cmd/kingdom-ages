"""Look v1 film finish: makes a clean render read like 35mm film.

Lift blacks, soften (35% blend with a 1.1 px blur), faint warm halation, luminance grain (sigma 0.035).
Usage: python tools/film_finish.py in.png [more.png ...] [--out DIR]   (default: writes <name>_film.png next to each)
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

LIFT = 0.04          # blacks lifted to 4% grey
SOFT_BLUR, SOFT_MIX = 1.1, 0.35
HALO_BLUR, HALO_MIX, HALO_THRESH = 12, 0.08, 0.75
GRAIN = 0.035


def finish(img: Image.Image, seed: int = 0) -> Image.Image:
    soft = img.filter(ImageFilter.GaussianBlur(SOFT_BLUR))
    a = np.asarray(img, np.float32) / 255 * (1 - SOFT_MIX) + np.asarray(soft, np.float32) / 255 * SOFT_MIX
    a = LIFT + a * (1 - LIFT)
    # halation: bright areas bleed a warm glow
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    hi = np.clip((lum - HALO_THRESH) / (1 - HALO_THRESH), 0, 1)
    glow = Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(HALO_BLUR))
    g = np.asarray(glow, np.float32)[..., None] / 255
    a = a + HALO_MIX * g * np.array([1.0, 0.55, 0.3], np.float32)
    # luminance grain (same noise on all channels)
    a = a + np.random.default_rng(seed).normal(0, GRAIN, a.shape[:2])[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out")
    a = ap.parse_args()
    for f in map(Path, a.files):
        dst = Path(a.out) / f.name if a.out else f.with_name(f.stem + "_film.png")
        dst.parent.mkdir(parents=True, exist_ok=True)
        finish(Image.open(f).convert("RGB"), seed=hash(f.name) & 0xFFFF).save(dst)
        print(dst)
