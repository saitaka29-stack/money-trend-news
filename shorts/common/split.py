"""all.wav を7文に切り分ける。 使い方: python3 split.py 作業フォルダ 速さ "開始-終了,開始-終了,..."（終了を空にすると最後まで）"""
import subprocess, sys
W, SP, C = sys.argv[1:4]
for i, c in enumerate(C.split(",")):
    a, b = c.split("-"); a = max(0, float(a) - .05); to = ["-to", str(float(b) + .08)] if b else []
    af = f"silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,afade=t=in:d=0.03,areverse,atempo={SP}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), *to, "-i", f"{W}/all.wav", "-af", af, "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
