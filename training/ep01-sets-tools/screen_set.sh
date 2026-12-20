#!/bin/bash
# ponytail: Ep 1 copy of the Ep 2 screen: finish (Look v2) -> face-match with --others (5 leads + every other Ep 1 ref) -> dataset or _excluded; then captions, contact sheet, config.
a=$1; trig=$2
R="C:/Users/baerc/OneDrive/Documents/Kings of Israel/.claude/worktrees/elated-gauss-cf788b"; K=/c/Users/baerc/KingsData/codex/ep01-sets/$a
DS=/c/Users/baerc/ai-toolkit/datasets/$a; EX=/c/Users/baerc/ai-toolkit/datasets/_excluded/$a
REF="$R/concept-art/ep01/$a-ref-v1.png"
mkdir -p $K/fin $DS $EX "$R/training/$a"
python "$R/tools/film_finish.py" $K/[0-2][0-9]-*.png --out $K/fin --look v2 >/dev/null
O=(); for f in "$R"/concept-art/ep01/{saul-ref-v6,kish-ref-v1,servant-ref-v1,samuel-ref-v8,jonathan-ref-v7}.png; do O+=("$f"); done
for f in "$R"/concept-art/ep01/*-ref-v1.png; do case $(basename "$f") in david-*|jonathan-*|kish-*|saul-ref*|servant-*) continue;; esac; [[ $f == "$REF" ]] || O+=("$f"); done
python "$R/tools/face_match.py" "$REF" $K/fin/*.png --others "${O[@]}" --csv $K/screen.csv 2>&1 | grep -v WARN
tail -n +2 $K/screen.csv | while IFS=, read f s v; do v=${v%$'\r'}; n=${f%.png}
  keep=1; case $v in CLOSER*) keep=0;; FAIL) case $n in 04-*|07-*|08-*) ;; *) keep=0;; esac;; esac
  if [ $keep = 1 ]; then cp $K/fin/$f $DS/$f; awk -F"\t" -v n="$n" '$1==n{printf "%s",$2}' $K/captions.tsv > $DS/$n.txt
  else cp $K/fin/$f $EX/$f; echo "excluded $f $s $v"; fi; done
cp $K/screen.csv $K/captions.tsv $K/b?.txt "$R/training/$a/"
python - "$DS" "$R/training/$a/contact-sheet.jpg" <<'PY'
import sys,glob,os
from PIL import Image,ImageDraw
fs=sorted(glob.glob(sys.argv[1]+"/*.png")); W,H=300,400; c=5; r=(len(fs)+c-1)//c
s=Image.new("RGB",(W*c,H*r),(20,20,20)); d=ImageDraw.Draw(s)
for k,f in enumerate(fs):
    i=Image.open(f).convert("RGB"); i.thumbnail((W,H-20)); x,y=(k%c)*W,(k//c)*H; s.paste(i,(x+(W-i.width)//2,y)); d.text((x+4,y+H-18),os.path.basename(f)[:-4],fill=(230,230,230))
s.save(sys.argv[2],quality=85)
PY
C=/c/Users/baerc/ai-toolkit/config; nm=$(echo $a | tr - _)_v1
sed -e "s/saul_chosen_v2/$nm/g" -e "s/sml_saul/$trig/g" -e "s#datasets/saul-chosen-v2#datasets/$a#" $C/saul-chosen-v2.yaml | python -c "
import sys,re; t=sys.stdin.read().replace(chr(13),str()); t=re.sub(r'(        prompts:\n)(?:          - .*\n)+', r'\1          - \"$trig, head and shoulders in soft overcast daylight outside a mud-plastered house, photorealistic film still\"\n          - \"$trig, close-up of the face by the light of a small clay oil lamp at night, photorealistic\"\n', t); sys.stdout.write(t)" > $C/$a.yaml
echo "$a: $(ls $DS/*.png | wc -l) in dataset, $(ls $EX/*.png 2>/dev/null | wc -l) excluded, config $C/$a.yaml"
