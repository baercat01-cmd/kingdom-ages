#!/usr/bin/env bash
# Standard test pictures for a newly trained face model (laptop GPU, free). The render queue runs this by itself
# for every KingsData\trained\<model>\ that has .complete and no look\model-tests\<model>\ yet (runner.ps1 step 1b).
#   tools/model_test.sh <model>      e.g. southern_farmer_v1
# Who: trained\<model>\test-who.txt if present ("trigger, short description"), else the trigger from config.yaml.
# ponytail: 4 shots, not the 16-shot sheet; Cody judges individual pictures, and 4 cover face, body, night, walking.
set -euo pipefail
cd "$(dirname "$0")/.."
m=$1; T=/c/Users/baerc/KingsData/trained/$m; OUT=/c/Users/baerc/KingsData/look/model-tests
who=$(cat "$T/test-who.txt" 2>/dev/null || grep -m1 trigger_word "$T/config.yaml" | awk '{print $2}')
mkdir -p "$OUT"; shots="$OUT/$m-shots.txt"
# A model may bring its own shots (written to the six-check rule, E01-55): trained\<model>\test-shots.txt, {who} filled in.
if [ -f "$T/test-shots.txt" ]; then sed "s|{who}|$who|g" "$T/test-shots.txt" > "$shots"; else
cat > "$shots" <<S
1024x1024 | $who, close-up of the face in a mud-brick village courtyard on an overcast day, calm, speaking to someone off camera
832x1216 | $who, full body standing in a mud-brick village courtyard in warm low morning sun, plain wool tunic with a leather belt, dusty
1024x1024 | $who, head and shoulders by the light of a small clay oil lamp at night, grieving, eyes wet, tired and sweaty
1344x768 | $who, walking on a dry stony path through scrub hills in low evening sun, worried, dusty and sweaty
S
fi
cp -n "$T/$m.safetensors" /c/Users/baerc/ComfyUI/ComfyUI_windows_portable/ComfyUI/models/loras/
/c/Users/baerc/AppData/Local/Programs/Python/Python312/python.exe tools/look.py "$shots" "model-tests/$m" --lora "$m.safetensors" --seed 7
echo "done: $OUT/$m"
