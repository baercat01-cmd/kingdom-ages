#!/bin/bash
# ponytail: waves of five Codex runs, each in its own folder so runs can't collide. Args: ids to run.
cd /c/Users/baerc/KingsData/codex/ep01-faces
one(){ n=$1; mkdir -p runs/$n; cp style-v2.png runs/$n/; (cd runs/$n && codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . -i style-v2.png < ../../prompt-$n.txt > run.log 2>&1); echo "$(date +%T) $n rc=$? $(ls runs/$n/$n.png 2>/dev/null)"; }
ids=("$@"); for ((i=0;i<${#ids[@]};i+=5)); do for n in "${ids[@]:i:5}"; do one $n & done; wait; done
echo ALL DONE
