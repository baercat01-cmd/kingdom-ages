#!/usr/bin/env bash
# Standard face-model test sheet (character-pipeline.md step 8). GPU: run it through the render queue.
#   tools/test_sheet.sh <training dir> <lora .safetensors> <reference image> "<trigger, short description>"
# Copies the model into ComfyUI, renders the 16 standard shots (tools/look.py, strength 0.7), face-matches them
# against the reference and writes <training dir>/test-sheet.jpg and test-screen.csv.
set -euo pipefail
cd "$(dirname "$0")/.."
dir=$1; lora=$2; ref=$3; who=$4
name=$(basename "$dir")-test
cp -n "$lora" /c/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI/models/loras/
sed "s|{WHO}|$who|" training/test-sheet-shots.txt > "/c/Users/baerc/KingsData/look/$name-shots.txt"
py=/c/Users/baerc/AppData/Local/Programs/Python/Python312/python.exe
"$py" tools/look.py "/c/Users/baerc/KingsData/look/$name-shots.txt" "$name" --lora "$(basename "$lora")"
out=/c/Users/baerc/KingsData/look/$name
small=/c/Users/baerc/KingsData/look/$name-480; mkdir -p "$small"
"$py" -c "import sys,glob,os;from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'): im=Image.open(f); im.thumbnail((480,480)); im.save(os.path.join(sys.argv[2],os.path.basename(f)))" "$out" "$small"
"$py" tools/face_match.py "$ref" "$small"/*.png --csv "$dir/test-screen.csv" || true
"$py" tools/contact_sheet.py "$out" "$out-numbered" "$dir/test-sheet.jpg"
echo "done: $dir/test-sheet.jpg"
