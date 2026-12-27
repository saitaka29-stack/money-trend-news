"""1回で読ませた声を断片ごとに切り分ける。 使い方: python3 cut.py 作業フォルダ 開始-終了,開始-終了,...   （silencedetect で見た秒）"""
import subprocess, sys
W = sys.argv[1]
for i, s in enumerate(sys.argv[2].split(",")):
    a, b = map(float, s.split("-"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/all.wav", "-af", f"atrim={max(0, a - .04)}:{b + .1},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,areverse,afade=t=in:d=0.05,areverse,atempo=1.12", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
