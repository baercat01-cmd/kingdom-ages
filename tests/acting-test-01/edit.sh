#!/bin/bash
# Acting test 01 edit (on the pod, /workspace/kings). Trims each S2V clip to its speech + handle, adds Samuel's
# off-screen line to shot 5, lays room tone + sparse CC0 bulbul calls under everything, 1280x720 H.264 / AAC.
# ponytail: hard cuts only, no grade; a finished edit would add J/L cuts and a film grade (show-look §9.6).
set -e
cd /workspace/kings
O=/workspace/runpod-slim/ComfyUI/output/kings
mkdir -p cut
# shot, start, duration (s): newest render of each shot; lengths from audio/shots.json plus a short tail
cut1(){ ffmpeg -v error -y -ss $2 -t $3 -i "$(ls -t $O/$1_*.mp4 | head -1)" -vf "scale=1280:720,fps=24,format=yuv420p" \
        -af "aresample=48000,aformat=channel_layouts=stereo" -c:v libx264 -crf 16 -preset slow -c:a pcm_s16le cut/$1.mov; }
cut1 sh1_wide            0.6 3.4
cut1 sh2_ots_ephraim     0.2 9.4
cut1 sh3_samuel_listens  0.3 4.0
cut1 sh4_samuel_my_sons  0.4 3.6
cut1 sh5_southern        0.0 9.5
cut1 sh6_samuel_stay     0.2 3.4
# shot 5: Samuel's off-screen "Where are they?" at 2.65 s (audio/shots.json: offscreen.at; keep in step with build_audio.py)
ffmpeg -v error -y -i cut/sh5_southern.mov -i voices/lines/s3_where_t1.wav -filter_complex \
  "[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.85,adelay=2650|2650[o];[0:a][o]amix=inputs=2:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a pcm_s16le cut/sh5_southern_os.mov
mv cut/sh5_southern_os.mov cut/sh5_southern.mov
printf "file '%s'\n" sh1_wide.mov sh2_ots_ephraim.mov sh3_samuel_listens.mov sh4_samuel_my_sons.mov \
  sh5_southern.mov sh6_samuel_stay.mov > cut/list.txt
ffmpeg -v error -y -f concat -safe 0 -i cut/list.txt -c copy cut/dialogue.mov
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 cut/dialogue.mov)
# ambience: low brown-noise air, plus the bulbul call at three points, quiet
ffmpeg -v error -y -i cut/dialogue.mov -f lavfi -i "anoisesrc=c=brown:a=0.02:d=$D:r=48000" -i sfx/bulbul_cc0.ogg -filter_complex \
 "[1:a]lowpass=f=900,aformat=channel_layouts=stereo,volume=0.6[air];
  [2:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=1200,volume=0.10,asplit=3[b1][b2][b3];
  [b1]atrim=0:3,adelay=1200|1200[c1];[b2]atrim=3:6,asetpts=PTS-STARTPTS,adelay=14000|14000[c2];[b3]atrim=6:9,asetpts=PTS-STARTPTS,adelay=27000|27000[c3];
  [0:a]volume=1.0[dlg];[dlg][air][c1][c2][c3]amix=inputs=5:normalize=0:duration=first,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart \
 acting-test-01.mp4
ffprobe -v error -show_entries format=duration:stream=width,height -of compact acting-test-01.mp4
