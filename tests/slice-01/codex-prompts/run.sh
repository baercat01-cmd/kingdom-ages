#!/bin/bash
# ponytail: one Codex run per prompt, each in its own folder (pattern from codex/ep02-faces/run.sh).
cd /c/Users/baerc/KingsData/slice/partA/codex
one(){ n=$1; shift; mkdir -p runs/$n; cp "$@" runs/$n/; args=(); for f in "$@"; do args+=(-i "$f"); done
  (cd runs/$n && codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . "${args[@]}" < ../../prompt-$n.txt > run.log 2>&1)
  echo "$(date +%T) $n rc=$? $(ls runs/$n/*.png 2>/dev/null | grep -v -e style -e samuel)"; }
one 001 style-v2.png samuel-v8.png frame-001.jpg &
one 001-photo samuel-v8.png frame-001.jpg &
one 164 style-v2.png samuel-v8.png frame-164.jpg &
one 163 style-v2.png samuel-v8.png frame-163.jpg &
wait; echo ALL DONE
