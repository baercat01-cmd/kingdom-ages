# Free motion sample for Cody (2026-12-20): three prologue stills -> ~5 s clips on the laptop (RTX 5060, 8 GB).
# Wan 2.2 I2V A14B fp8, full 20 steps (no 4-step LoRA: it damps motion), 832x480, 81 frames @16 fps; then Look v2 per frame.
set -e
cd "$(dirname "$0")/../.."
export COMFY_API=http://127.0.0.1:8188 COMFY_DIR=/c/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI I2V_W=832 I2V_H=480 I2V_LEN=81
PY=/c/Users/baerc/ComfyUI/ComfyUI_windows_portable/python_embeded/python.exe
R=/c/Users/baerc/KingsData/prologue/codex/runs; OUT=/c/Users/baerc/KingsData/prologue/motion; mkdir -p $OUT
clip(){ n=$1; img=$2; p=$3
  [ -f $OUT/$n-look2.mp4 ] && return
  python tests/slice-01/i2v.py wan $n "$img" 7 "$p"
  f=$(ls -t $COMFY_DIR/output/kings/$n*.mp4 | head -1)
  $PY tests/prologue-sample/finish_video.py "$f" $OUT/$n-look2.mp4; echo "$n done"; }
clip P01-book-wan $R/P01-book/P01-book.png "A real old Bible on a wooden table at night. A gentle breath of wind from the open window lifts the thin pages; they flutter, turn over one by one and settle flat. The small oil-lamp flame flickers and leans in the draught. Dust drifts in the lamplight. Static camera, then a very slow push in toward the open page."
clip P03-abraham-wan $R/P03-abraham-walk/P03-abraham-walk.png "An old man with a white beard and a staff walks slowly away across the open steppe at dawn, leading his family and flocks; sheep and goats jostle and trot forward, donkeys plod with their loads, people walk, dust rises in the low light. The camera tracks slowly forward behind them. Natural, unhurried movement."
clip P05-jabbok-wan $R/P05-jabbok/P05-jabbok.png "At night by a shallow river, two men wrestle locked together, straining and shifting their grip, feet sliding on the wet gravel, pushing and twisting, neither letting go. The river ripples and glints in the moonlight. Handheld camera, slight drift. The second man stays turned away, his face never seen."
echo ALL DONE
