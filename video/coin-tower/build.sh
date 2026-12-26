#!/bin/bash
# 映像と音を同時に作って1本のMP4にする
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm ci; rm -f frames/f_*; mkdir -p out
python3 audio.py & a=$!; node render.js; wait $a
ffmpeg -v error -y -framerate 60 -i frames/f_%05d.jpg -i audio.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart -shortest out/coin-tower.mp4
