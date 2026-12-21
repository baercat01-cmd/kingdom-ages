# Runs Seed-VC's inference.py with torchaudio.save swapped for soundfile.
# ponytail: torchaudio 2.11 needs torchcodec to save; soundfile avoids installing it.
import sys, runpy, soundfile as sf, torchaudio
torchaudio.save = lambda path, wav, sr, **k: sf.write(path, wav.squeeze(0).numpy().T if wav.dim() > 1 else wav.numpy(), sr)
sys.argv = ["x"] + sys.argv[1:]
import os; sys.path.insert(0, os.getcwd()); runpy.run_path(os.environ.get("SEEDVC_SCRIPT", "inference.py"), run_name="__main__")
