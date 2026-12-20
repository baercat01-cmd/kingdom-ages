#!/bin/bash
cd /c/Users/baerc/KingsData/codex/ep01-faces
one(){ n=$1; b=${n%-[a-h]}; mkdir -p runs/$n; cp style-v2.png runs/$n/; imgs="-i style-v2.png"; case $n in joel*|abiah*) cp "$R/concept-art/ep01/samuel-ref-v8.png" runs/$n/; imgs="$imgs -i samuel-ref-v8.png";; esac; (cd runs/$n && codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . $imgs < ../../prompt-$n.txt > run.log 2>&1); echo "$(date +%T) $n rc=$? $(ls runs/$n/$b.png 2>/dev/null)"; }
ids=("$@"); for ((i=0;i<${#ids[@]};i+=8)); do for n in "${ids[@]:i:8}"; do one $n & done; wait; done
echo ALL DONE
