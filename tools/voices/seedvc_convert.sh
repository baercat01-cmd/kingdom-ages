# Seed-VC on one source to several targets. Usage: seedvc_convert.sh <source.wav> <outdir> [v2] <target.wav>...
# v2 = inference_v2.py with --convert-style true (converts accent/pace, not only timbre).
V=/c/Users/baerc/KingsData/voices
H=$(cd "$(dirname "$0")" && pwd)
export PATH="$V/tts-cb/Lib/site-packages/imageio_ffmpeg/binaries:$PATH"
src=$1; out=$2; shift 2
script=inference.py; extra="--diffusion-steps 40 --inference-cfg-rate 0.7"
if [ "$1" = v2 ]; then script=inference_v2.py; extra="--diffusion-steps 40 --convert-style true"; shift; fi
cd $V/seed-vc
for t in "$@"; do
  n=$(basename "$t" .wav)
  SEEDVC_SCRIPT=$script ../vc-seed/Scripts/python.exe "$H/seedvc_run.py" --source "$src" --target "$t" --output "$out/$n" $extra || echo "FAILED $n"
done
find "$out" -name "*.wav"
