#!/bin/bash
# bash build.sh <フォルダ>  → <フォルダ>/out/<フォルダ>.mp4
set -e; cd "$(dirname "$0")"; d=$1; [ -d coin-tower/node_modules ] || (cd coin-tower && npm ci); rm -f $d/frames/f_*; mkdir -p $d/out
python3 $d/audio.py & a=$!; node render.js $d; wait $a
ffmpeg -v error -y -framerate 60 -i $d/frames/f_%05d.jpg -i $d/audio.wav -c:v libx264 -preset faster -crf 18 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart $d/out/$d.mp4
