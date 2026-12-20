cd /c/Users/baerc/KingsData/slice/partA/codex
n=$1; shift; mkdir -p runs/$n; cp "$@" runs/$n/; args=(); for f in "$@"; do args+=(-i "$f"); done
(cd runs/$n && codex exec -m gpt-6.3-astra -s workspace-write --skip-git-repo-check -C . "${args[@]}" < ../../prompt-$n.txt > run.log 2>&1)
echo "$(date +%T) $n rc=$? $(ls runs/$n/$n*.png runs/$n/*v2*.png 2>/dev/null)"
