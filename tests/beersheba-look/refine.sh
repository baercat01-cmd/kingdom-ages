# E01-66 sample: refine the three v14 set renders, held to the render (low denoise), two strengths, same seed.
set -e
cd "$(dirname "$0")/../.."
R=blender/previews/look_v14
for d in 0.35 0.5; do
  python tools/look.py tests/beersheba-look/aerial.txt beersheba-v14-refine-$d --raw --init $R/beersheba_v14_P12-aerial-b.jpg --denoise $d --seed 14
  python tools/look.py tests/beersheba-look/establishing.txt beersheba-v14-refine-$d --raw --init $R/beersheba_v14_O15-establishing.jpg --denoise $d --seed 14
  python tools/look.py tests/beersheba-look/hearing.txt beersheba-v14-refine-$d --raw --init $R/beersheba_v14_01-019.jpg --denoise $d --seed 14
done
echo ALL DONE
