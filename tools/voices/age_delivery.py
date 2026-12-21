# Makes a read sound older before voice conversion: longer pauses between phrases,
# slower overall (pitch kept), slightly lower pitch.
# Usage: python age_delivery.py in.wav out.wav [stretch=0.85] [pause_x=1.8] [semitones=-1]
# Runs in the tts-cb venv (faster-whisper, librosa). CPU only.
import sys, numpy as np, librosa, soundfile as sf
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
rate = float(sys.argv[3]) if len(sys.argv) > 3 else 0.85
pause_x = float(sys.argv[4]) if len(sys.argv) > 4 else 1.8
semi = float(sys.argv[5]) if len(sys.argv) > 5 else -1.0

y, sr = librosa.load(src, sr=24000)
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(
    librosa.resample(y, orig_sr=sr, target_sr=16000), word_timestamps=True)
words = [w for s in segs for w in s.words]

# Lengthen gaps between words; a gap of 0.12 s or more is a phrase break.
parts, pos = [], 0
for a, b in zip(words, words[1:]):
    gap = b.start - a.end
    if gap >= 0.12:
        cut = int(a.end * sr)
        parts += [y[pos:cut], np.zeros(int(gap * (pause_x - 1) * sr), dtype=y.dtype)]
        pos = cut
parts.append(y[pos:])
y = np.concatenate(parts)

y = librosa.effects.time_stretch(y, rate=rate)
if semi:
    y = librosa.effects.pitch_shift(y, sr=sr, n_steps=semi)
sf.write(out, y / max(1e-6, np.abs(y).max()) * 0.9, sr)
print(f"{out}: {len(y)/sr:.1f}s, {len(words)} words")
