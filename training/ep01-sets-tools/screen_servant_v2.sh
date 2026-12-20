#!/bin/bash
# ponytail: screen_set.sh with the servant v2 paths (E01-53); the retired v1 portrait is left out of --others. Config is written by hand from saul-servant.yaml.
# ponytail: Ep 1 copy of the Ep 2 screen: finish (Look v2) -> face-match with --others (5 leads + every other Ep 1 ref) -> dataset or _excluded; then captions, contact sheet, config.
a=$1; trig=$2
R="C:/Users/baerc/KingsData/wt-render-queue"; K=/c/Users/baerc/KingsData/codex/ep01-sets/saul-servant-v2
DS=/c/Users/baerc/ai-toolkit/datasets/saul-servant-v2; EX=/c/Users/baerc/ai-toolkit/datasets/_excluded/saul-servant-v2
REF="$R/concept-art/ep01/servant-ref-v2.png"
mkdir -p $K/fin $DS $EX "$R/training/saul-servant-v2"
python "$R/tools/film_finish.py" $K/[0-2][0-9]-*.png --out $K/fin --look v2 >/dev/null
O=(); for f in "$R"/concept-art/ep01/{saul-ref-v6,kish-ref-v1,samuel-ref-v8,jonathan-ref-v7}.png; do O+=("$f"); done
for f in "$R"/concept-art/ep01/*-ref-v1.png; do case $(basename "$f") in david-*|jonathan-*|kish-*|saul-ref*|servant-*) continue;; esac; [[ $f == "$REF" ]] || O+=("$f"); done
python "$R/tools/face_match.py" "$REF" $K/fin/*.png --others "${O[@]}" --csv $K/screen.csv 2>&1 | grep -v WARN
tail -n +2 $K/screen.csv | while IFS=, read f s v; do v=${v%$'\r'}; n=${f%.png}
  keep=1; case $v in CLOSER*) keep=0;; FAIL) case $n in 04-*|07-*|08-*) ;; *) keep=0;; esac;; esac
  if [ $keep = 1 ]; then cp $K/fin/$f $DS/$f; awk -F"\t" -v n="$n" '$1==n{printf "%s",$2}' $K/captions.tsv > $DS/$n.txt
  else cp $K/fin/$f $EX/$f; echo "excluded $f $s $v"; fi; done
cp $K/screen.csv $K/captions.tsv $K/b?.txt "$R/training/saul-servant-v2/"
python - "$DS" "$R/training/saul-servant-v2/contact-sheet.jpg" <<'PY'
import sys,glob,os
from PIL import Image,ImageDraw
fs=sorted(glob.glob(sys.argv[1]+"/*.png")); W,H=300,400; c=5; r=(len(fs)+c-1)//c
s=Image.new("RGB",(W*c,H*r),(20,20,20)); d=ImageDraw.Draw(s)
for k,f in enumerate(fs):
    i=Image.open(f).convert("RGB"); i.thumbnail((W,H-20)); x,y=(k%c)*W,(k//c)*H; s.paste(i,(x+(W-i.width)//2,y)); d.text((x+4,y+H-18),os.path.basename(f)[:-4],fill=(230,230,230))
s.save(sys.argv[2],quality=85)
PY
