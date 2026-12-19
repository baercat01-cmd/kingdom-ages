"""Face-match screening: score each image's face against a character's reference. CPU only.

Models (OpenCV Zoo, commercial-use licences, NOT InsightFace):
  YuNet face detector  - face_detection_yunet_2023mar.onnx   (MIT)
  SFace face recogniser - face_recognition_sface_2021dec.onnx (Apache-2.0)
kept in C:/Users/baerc/KingsData/models/ (outside the repo).

Usage: python tools/face_match.py reference.png img_dir_or_files... [--min 0.45] [--others a.png b.png] [--csv report.csv]
Prints one line per image: cosine similarity to the reference (higher = more alike), PASS/FAIL, or NOFACE.
--others: references of look-alikes (relatives, other leads). An image that scores at least as high against one
of them as against its own reference is CLOSER:<file> (Kish vs Saul scores 0.50, so a threshold alone can't tell them apart).
SFace's own same-person threshold is 0.363; we use a stricter default (0.45) until it is calibrated on a
character's approved images (see bible/style/character-pipeline.md, step 5).
"""
import argparse, csv
from pathlib import Path

import cv2
import numpy as np

MODELS = Path(r"C:/Users/baerc/KingsData/models")
DET = MODELS / "face_detection_yunet_2023mar.onnx"
REC = MODELS / "face_recognition_sface_2021dec.onnx"


def load(p):
    return cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)


class Matcher:
    def __init__(self):
        self.det = cv2.FaceDetectorYN.create(str(DET), "", (320, 320), 0.8)
        self.rec = cv2.FaceRecognizerSF.create(str(REC), "")

    def embed(self, img):
        """Embedding of the largest face, or None."""
        # YuNet misses faces that fill a large frame: detect on a copy with the long side at 640 px,
        # then on a padded copy (extreme close-ups), and map the box back to the full image.
        k = 640 / max(img.shape[:2])
        small = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        b = max(small.shape[:2]) // 2
        for im, off in ((small, 0), (cv2.copyMakeBorder(small, b, b, b, b, cv2.BORDER_CONSTANT, value=(128, 128, 128)), b)):
            self.det.setInputSize((im.shape[1], im.shape[0]))
            _, faces = self.det.detect(im)
            if faces is not None:
                break
        else:
            return None
        faces = faces.copy()
        faces[:, :14] = (faces[:, :14] - off) / k
        face = max(faces, key=lambda f: f[2] * f[3])
        return self.rec.feature(self.rec.alignCrop(img, face))

    def score(self, a, b):
        return float(self.rec.match(a, b, cv2.FaceRecognizerSF_FR_COSINE))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("reference"); ap.add_argument("targets", nargs="+")
    ap.add_argument("--min", type=float, default=0.45); ap.add_argument("--csv")
    ap.add_argument("--others", nargs="*", default=[])
    a = ap.parse_args()
    m = Matcher()
    ref = m.embed(load(a.reference))
    if ref is None:
        raise SystemExit("no face found in the reference")
    others = {Path(o).name: m.embed(load(o)) for o in a.others}
    files = []
    for t in map(Path, a.targets):
        files += sorted(p for p in t.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg")) if t.is_dir() else [t]
    rows = []
    for f in files:
        e = m.embed(load(f))
        s = None if e is None else m.score(ref, e)
        verdict = "NOFACE" if s is None else ("PASS" if s >= a.min else "FAIL")
        if verdict == "PASS":
            near = [n for n, o in others.items() if o is not None and m.score(o, e) >= s]
            verdict = f"CLOSER:{near[0]}" if near else verdict
        rows.append((f.name, "" if s is None else f"{s:.3f}", verdict))
        print(f"{f.name}\t{rows[-1][1]}\t{verdict}")
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            csv.writer(fh).writerows([("file", "similarity", "verdict"), *rows])
