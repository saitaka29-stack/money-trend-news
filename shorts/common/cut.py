"""tts_all.py の音声を7文に切り分ける。 使い方: python3 cut.py 作業フォルダ 開始-終了 ×7（秒）
文の中の息つぎの位置（文の長さに対する割合）も表示するので、字幕の切り替えに使う"""
import re, subprocess, sys, wave
W = sys.argv[1]
for i, a in enumerate(sys.argv[2:]):
    s, e = map(float, a.split("-")); o = f"{W}/t{i}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(max(0, s - .04)), "-to", str(e + .12), "-i", f"{W}/all.wav", "-af", "atempo=1.12", "-ar", "24000", "-ac", "1", o], check=True)
    d = wave.open(o).getnframes() / 24000
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", o, "-af", "silencedetect=n=-38dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
    print(i, round(d, 2), [round(float(x) / d, 2) for x in re.findall(r"silence_end: ([\d.]+)", r)])
