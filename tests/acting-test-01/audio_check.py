"""Objective checks for voice takes (we can't listen on the pod): duration, median pitch, pitch spread,
words/sec, and a Whisper transcript to catch dropped or invented words.
  python audio_check.py file.wav [...]
"""
import sys, numpy as np, librosa
from faster_whisper import WhisperModel
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=16000)
    f0, vflag, _ = librosa.pyin(y, fmin=60, fmax=300, sr=sr)
    f0 = f0[vflag] if vflag.any() else np.array([np.nan])
    text = " ".join(s.text.strip() for s in wm.transcribe(y, language="en")[0])
    dur = len(y) / sr
    print(f"{f.split('/')[-1]:28s} {dur:5.2f}s  F0 med {np.nanmedian(f0):5.0f}Hz  spread {np.nanstd(f0):4.0f}  "
          f"{len(text.split())/dur:3.1f} w/s  | {text}")
