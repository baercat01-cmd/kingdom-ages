# Zero-shot clone: a reference voice reads lines (one per line of the text file), joined with pauses.
# Usage: python clone_read.py <ref.wav> <lines.txt> <out.wav> [exaggeration=0.3] [cfg=0.3]
# tts-cb venv; GPU if free (run through the render queue), else CPU.
import sys, torch, numpy as np, soundfile as sf
from chatterbox.tts import ChatterboxTTS
ref, lines, out = sys.argv[1:4]
ex = float(sys.argv[4]) if len(sys.argv) > 4 else 0.3
cfg = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
m = ChatterboxTTS.from_pretrained(device="cuda" if torch.cuda.is_available() else "cpu")
torch.manual_seed(1)
gap = np.zeros(int(m.sr * 0.9), dtype=np.float32)
parts = []
for t in open(lines, encoding="utf-8").read().split("\n"):
    if t.strip():
        parts += [m.generate(t.strip(), audio_prompt_path=ref, exaggeration=ex, cfg_weight=cfg, temperature=0.7).squeeze(0).cpu().numpy(), gap]
sf.write(out, np.concatenate(parts), m.sr)
print(out)
