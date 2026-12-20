#!/bin/bash
# ponytail: laptop training for saul_servant_v2 (E01-53), then hand the model to KingsData\trained\ with test-who.txt and .complete
# so runner.ps1 step 1b makes its test pictures. ai-toolkit resumes from its last 250-step checkpoint if the job is restarted.
set -e
cd /c/Users/baerc/ai-toolkit
venv/Scripts/python.exe run.py config/saul-servant-v2.yaml
O=output/saul_servant_v2; T=/c/Users/baerc/KingsData/trained/saul_servant_v2
test -f $O/saul_servant_v2.safetensors
mkdir -p $T && cp $O/saul_servant_v2*.safetensors $T/
[ -f $O/config.yaml ] && cp $O/config.yaml $T/ || true
printf '%s\n' "sml_servant, a lean field hand about twenty-eight with short unruly black hair with a cowlick and a short full black beard" > $T/test-who.txt
touch $T/.complete
