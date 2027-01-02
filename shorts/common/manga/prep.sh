#!/bin/bash
# 下見と仕上げ。 使い方: bash prep.sh 動画フォルダ 作業フォルダ フォントのフォルダ [秒,秒,... ＝下見 | 出力.mp4]
H=$(cd "$(dirname "$0")"; pwd); export NODE_PATH=$(npm root -g)
python3 -c "import json,sys;W=sys.argv[1];T=json.load(open(W+'/timeline.json'));T['ph']=json.load(open(W+'/phrases.json'));json.dump(T,open(W+'/timeline.json','w'))" "$2"
case "$4" in *.mp4) node "$H/render.js" "$1" "$2" ja "$3" && python3 "$H/mix_beat.py" "$1" "$2" "$4";; *) node "$H/render.js" "$1" "$2" ja "$3" --still "$4" "$2/s_";; esac
