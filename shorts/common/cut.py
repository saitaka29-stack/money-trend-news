"""all.wav を文ごとに切り分ける。文中の長い無音は0.28秒まで縮める。
使い方: python3 cut.py 作業フォルダ 速さ 開始,終了 開始,終了 ...（7組）"""
import subprocess, sys
W, K = sys.argv[1], sys.argv[2]
for i, p in enumerate(sys.argv[3:]):
    a, b = map(float, p.split(","))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(max(0, a - .05)), "-to", str(b + .1), "-i", f"{W}/all.wav", "-af",
        f"silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-40dB,atempo={K}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
