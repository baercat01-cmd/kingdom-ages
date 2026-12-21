#!/usr/bin/env bash
# Convert one performance to several target voices with Seed-VC v1 (timbre only; the performer's timing and
# intonation stay). Cody approved running Seed-VC on the laptop, 2026-12-20 (E01-68 follow-up).
# Seed-VC: github.com/Plachtaa/seed-vc (GPL-3.0) cloned at KingsData/voices/seed-vc; venv vc-seed reuses tts-cb's torch.
# Run through the render queue (GPU).  Usage: seedvc_convert.sh <source.wav> <out_dir> <target.wav> [<target.wav> ...]
V=/c/Users/baerc/KingsData/voices
export PATH="$V/tts-cb/Lib/site-packages/imageio_ffmpeg/binaries:$PATH"
src=$1; out=$2; shift 2
cd $V/seed-vc
for t in "$@"; do
  n=$(basename "$t" .wav)
  ../vc-seed/Scripts/python.exe "$(dirname "$0")/seedvc_run.py" --source "$src" --target "$t" --output "$out/$n" \
      --diffusion-steps 40 --inference-cfg-rate 0.7 || echo "FAILED $n"
done
ls -R "$out"
