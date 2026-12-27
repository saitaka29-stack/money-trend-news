#!/bin/bash
# 使い方: build.sh 動画フォルダ 作業フォルダ 出力.mp4   （音と絵を同時に作って合わせる）
set -e; M=$(cd "$(dirname "$0")" && pwd); V=$(cd "$1" && pwd); W=$2; export NODE_PATH=$(npm root -g)
python3 $M/timeline.py $V $W | tail -1
python3 $M/sound.py $V $W & P=$!; node $M/render.js $V $W --video; wait $P
ffmpeg -y -loglevel error -i $W/video.mp4 -i $W/mix.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest $3
