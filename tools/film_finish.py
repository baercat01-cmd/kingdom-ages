"""Finish for character stills.

Look v2 (default, Cody 2026-12-19): sharp, no grain, no softening. Highlights on skin and hair pulled down
(soft knee above 72 % luminance), a faint haze (8 % of a 25 px blur, so fine detail stays) and blacks lifted to 2.5 %.
Look v1 (kept so v1 images stay matchable): lift blacks, soften (35 % blend with a 1.1 px blur), faint warm halation,
luminance grain (sigma 0.035).
Usage: python tools/film_finish.py in.png [more.png ...] [--out DIR] [--look v1|v2]   (default: <name>_film.png next to each)
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

LIFT = 0.04          # blacks lifted to 4% grey
SOFT_BLUR, SOFT_MIX = 1.1, 0.35
HALO_BLUR, HALO_MIX, HALO_THRESH = 12, 0.08, 0.75
GRAIN = 0.035


def finish_v1(img: Image.Image, seed: int = 0) -> Image.Image:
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


KNEE, KNEE_SLOPE = 0.72, 0.55          # v2 de-shine: luminance above 72 % rises at 55 % speed
HAZE_BLUR, HAZE_MIX, LIFT_V2 = 25, 0.08, 0.025


def finish_v2(img: Image.Image, seed: int = 0) -> Image.Image:
    a = np.asarray(img, np.float32) / 255
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    new = np.where(lum > KNEE, KNEE + (lum - KNEE) * KNEE_SLOPE, lum)
    a = a * (new / np.maximum(lum, 1e-4))[..., None]          # same colour, less shine
    veil = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(HAZE_BLUR))
    a = a * (1 - HAZE_MIX) + np.asarray(veil, np.float32) / 255 * HAZE_MIX
    a = LIFT_V2 + a * (1 - LIFT_V2)
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


finish = finish_v2   # the current look; tools/look.py imports this


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out")
    ap.add_argument("--look", choices=["v1", "v2"], default="v2")
    a = ap.parse_args()
    fn = finish_v1 if a.look == "v1" else finish_v2
    for f in map(Path, a.files):
        dst = Path(a.out) / f.name if a.out else f.with_name(f.stem + "_film.png")
        dst.parent.mkdir(parents=True, exist_ok=True)
        fn(Image.open(f).convert("RGB"), seed=hash(f.name) & 0xFFFF).save(dst)
        print(dst)
