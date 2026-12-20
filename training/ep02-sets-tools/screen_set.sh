#!/bin/bash
# ponytail: finish (Look v2) -> face-match with --others -> dataset or _excluded. Profiles/backs (04,07,08) and NOFACE are kept for the eye check, not auto-rejected.
a=$1; trig=$2
R="C:/Users/baerc/OneDrive/Documents/Kings of Israel/.claude/worktrees/elated-antonelli-8abbce"; K=/c/Users/baerc/KingsData/codex/ep02-sets/$a
DS=/c/Users/baerc/ai-toolkit/datasets/$a; EX=/c/Users/baerc/ai-toolkit/datasets/_excluded/$a
V=v1; [ $a = nahash ] && V=v2; REF="$R/concept-art/ep02/$a-ref-$V.png"
mkdir -p $K/fin $DS $EX
python "$R/tools/film_finish.py" $K/[0-2][0-9]-*.png --out $K/fin --look v2 >/dev/null
O=(); for f in "$R"/concept-art/ep01/{saul-ref-v6,kish-ref-v1,servant-ref-v1,samuel-ref-v8,jonathan-ref-v7}.png "$R"/concept-art/ep02/*-ref-v[12].png; do [[ $f == "$REF" || $f == *"/nahash-ref-v1.png" ]] || O+=("$f"); done
python "$R/tools/face_match.py" "$REF" $K/fin/*.png --others "${O[@]}" --csv $K/screen.csv
tail -n +2 $K/screen.csv | while IFS=, read f s v; do n=${f%.png}
  keep=1; case $v in CLOSER*) keep=0;; FAIL) case $n in 04-*|07-*|08-*) ;; *) keep=0;; esac;; esac
  if [ $keep = 1 ]; then cp $K/fin/$f $DS/$f; grep -P "^$n\t" $K/captions.tsv | cut -f2 | tr -d '\n' > $DS/$n.txt
  else cp $K/fin/$f $EX/$f; echo "excluded $f $s $v"; fi; done
echo "$a: $(ls $DS/*.png | wc -l) in dataset, $(ls $EX/*.png 2>/dev/null | wc -l) excluded"
