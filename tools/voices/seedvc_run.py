# Runs Seed-VC's inference.py with torchaudio.save swapped for soundfile.
# ponytail: torchaudio 2.11 needs torchcodec to save; soundfile avoids installing it.
import sys, runpy, soundfile as sf, torchaudio
torchaudio.save = lambda path, wav, sr, **k: sf.write(path, wav.squeeze(0).numpy().T if wav.dim() > 1 else wav.numpy(), sr)
sys.argv = ["inference.py"] + sys.argv[1:]
runpy.run_path("inference.py", run_name="__main__")
