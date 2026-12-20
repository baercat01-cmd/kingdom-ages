#!/bin/bash
# ponytail: one Codex chain per character (b1..b4 in order), characters in parallel. A batch is re-run once if it left files missing.
K=/c/Users/baerc/KingsData/codex/ep02-sets
chain(){ a=$1; cd $K/$a || return; for b in 1 2 3 4; do for try in 1 2; do
  echo "$(date +%T) start $a b$b try$try"
  codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . -i $a-ref-v1.png -i style.png < b$b.txt > b$b-$try.log 2>&1
  want=$(grep -oE '[0-9]{2}-[a-z0-9-]+\.png' b$b.txt | sort -u); miss=0; for f in $want; do [ -f $f ] || miss=1; done
  echo "$(date +%T) end $a b$b rc=$? files=$(ls [0-9]*.png 2>/dev/null | wc -l)"; [ $miss = 0 ] && break; done; done; }
for a in "$@"; do chain $a & done; wait; echo ALL DONE
