#!/bin/bash
# 下見：3Dコマを並べた一覧画像を作る。使い方: sheet.sh 作業フォルダ 出力.jpg [横の枚数]
n=${3:-8}; c=$(ls $1/f/*.png | wc -l)
ffmpeg -y -loglevel error -pattern_type glob -i "$1/f/*.png" -vf "scale=216:-1,tile=${n}x$(((c+n-1)/n)):padding=4" -frames:v 1 $2
