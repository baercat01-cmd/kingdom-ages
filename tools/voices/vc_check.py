"""Check voice-conversion takes by numbers, since no session can listen (E01-61).
Run with the tts-cb venv (faster-whisper, librosa, chatterbox's voice encoder):

  python vc_check.py "<expected words>" <source.wav> <target_ref.wav>[,<target_ref2.wav>...] <take.wav> ...

Per take: length, pitch (median and 10-90 % range), loudness spread, Whisper words and word error vs the text,
and voice likeness (cosine) to each target and to the source performer. A good take: same words (WER near 0),
pitch spread kept (the acting), closer to the target than to the source.
ponytail: CPU Whisper small.en (this venv's CUDA Whisper lacks cublas 12); fine for 15 s lines.
"""
import re, sys
import numpy as np, librosa
from faster_whisper import WhisperModel
from chatterbox.models.voice_encoder import VoiceEncoder
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file

text, src, targets, takes = sys.argv[1], sys.argv[2], sys.argv[3].split(","), sys.argv[4:]
ve = VoiceEncoder()
ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox", "ve.safetensors")))
emb = lambda p: ve.embeds_from_wavs([librosa.load(p, sr=16000)[0]], sample_rate=16000)[0]
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
words = lambda s: re.sub(r"[^a-z' ]", " ", s.lower()).split()


def wer(ref, hyp):  # word-level edit distance / len(ref)
    d = list(range(len(hyp) + 1))
    for i, r in enumerate(ref, 1):
        prev, d[0] = d[0], i
        for j, h in enumerate(hyp, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    return d[-1] / max(len(ref), 1)


E = {"src": emb(src), **{t.split("/")[-1].split("_")[0]: emb(t) for t in targets}}
for p in [src] + takes:
    y, sr = librosa.load(p, sr=16000)
    f0, v, _ = librosa.pyin(y, fmin=50, fmax=400, sr=sr)
    f = f0[v]
    db = 20 * np.log10(librosa.feature.rms(y=y)[0] + 1e-6)
    heard = " ".join(s.text for s in asr.transcribe(y, beam_size=5)[0])
    e = emb(p)
    sims = " ".join(f"{k} {float(np.dot(e, x)):.3f}" for k, x in E.items())
    print(f"{p.replace(chr(92), '/').split('/')[-1]}\n  {len(y)/sr:5.1f}s  F0 {np.median(f):5.1f} Hz ({np.percentile(f,10):.0f}-{np.percentile(f,90):.0f})"
          f"  loud p10-p90 {np.percentile(db,10):.0f}..{np.percentile(db,90):.0f} dB  WER {wer(words(text), words(heard)):.2f}\n"
          f"  likeness: {sims}\n  heard: {heard.strip()}")
