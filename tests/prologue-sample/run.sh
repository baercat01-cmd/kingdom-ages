# Free motion sample for Cody (2026-12-20): three prologue stills -> ~5 s clips on the laptop (RTX 5060, 8 GB).
# Wan 2.2 I2V A14B fp8, full 20 steps (no 4-step LoRA: it damps motion), 832x480, 81 frames @16 fps; then Look v2 per frame.
set -e
cd "$(dirname "$0")/../.."
export COMFY_API=http://127.0.0.1:8188 COMFY_DIR=C:/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI I2V_W=832 I2V_H=480 I2V_LEN=81
PY=/c/Users/baerc/ComfyUI/ComfyUI_windows_portable/python_embeded/python.exe
R=/c/Users/baerc/KingsData/prologue/codex/runs; OUT=/c/Users/baerc/KingsData/prologue/motion; mkdir -p $OUT
clip(){ n=$1; img=$2; p=$3
  [ -f $OUT/$n-look2.mp4 ] && return
  python tests/slice-01/i2v.py wan $n "$img" 7 "$p"
  f=$(ls -t $COMFY_DIR/output/kings/$n*.mp4 | head -1)
  $PY tests/prologue-sample/finish_video.py "$f" $OUT/$n-look2.mp4; echo "$n done"; }
# P01-book dropped from the sample (E01-58: the opening now starts on a modern worn Bible on a stand; the old-table still is superseded).
# CHECK P03 (E01-55): set: open steppe, no build needed (prologue snapshot, place sheet only); Bible: Gen 12:4-6, Abram leaves with Sarai, Lot, souls and substance; historians: pastoral household on the move; archaeology: donkeys as pack animals (no camels in the motion); context: dawn, dust; real life: animals jostle, people walk unevenly, no one faces camera. The still passed its gate (batch 1).
clip P03-abraham-wan $R/P03-abraham-walk/P03-abraham-walk.png "An old man with a white beard and a staff walks slowly away across the open steppe at dawn, leading his family and flocks; sheep and goats jostle and trot forward, donkeys plod with their loads, people walk, dust rises in the low light. The camera tracks slowly forward behind them. Natural, unhurried movement."
# CHECK P05 (E01-55): set: the Jabbok ford at night, no build (place sheet only); Bible: Gen 32:22-25, Jacob alone, a man wrestles him until dawn, the face never shown; historians/archaeology: no artifacts in frame beyond cloth; context: night, moon, shallow ford, gravel; real life: straining, slipping feet, no choreography. The still passed its gate (batch 2).
clip P05-jabbok-wan $R/P05-jabbok/P05-jabbok.png "At night by a shallow river, two men wrestle locked together, straining and shifting their grip, feet sliding on the wet gravel, pushing and twisting, neither letting go. The river ripples and glints in the moonlight. Handheld camera, slight drift. The second man stays turned away, his face never seen."
echo ALL DONE
