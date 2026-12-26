#!/bin/bash
# 字幕つきの下見。使い方: peek.sh 動画フォルダ 作業フォルダ "10,46,78" [幅]  → 作業フォルダ/peek.jpg
H=$(dirname "$0"); rm -f $2/still_*.jpg; IFS=, read -ra F <<< "$3"
for f in "${F[@]}"; do rm -f $(printf "$2/f/%04d.png" $f); done
FRAMES=$3 python $1/scene.py $2 0 1 1 ${4:-324} 2>&1 | grep -A12 -E "Traceback|Error"
python $H/overlay.py $1 $2 x --still $(python -c "print(','.join(str(int(f)/12+.01) for f in '$3'.split(',')))")
ffmpeg -y -loglevel error -pattern_type glob -i "$2/still_*.jpg" -vf "scale=290:-1,tile=6x$(((${#F[@]}+5)/6)):padding=4" -frames:v 1 $2/peek.jpg
