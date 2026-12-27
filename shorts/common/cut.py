"""all.wav を文ごとに切り分ける（t0〜t6.wav）。 使い方: python3 cut.py 作業フォルダ [atempo] [無音の長さ秒] [無音とみなす音量dB。雑音が多い声は -34]"""
import re, subprocess, sys
W = sys.argv[1]; AT = sys.argv[2] if len(sys.argv) > 2 else "1.12"; G = sys.argv[3] if len(sys.argv) > 3 else "0.8"
NZ = sys.argv[4] if len(sys.argv) > 4 else "-38"
e = subprocess.run(["ffmpeg", "-i", f"{W}/all.wav", "-af", f"silencedetect=noise={NZ}dB:d={G}", "-f", "null", "-"], capture_output=True, text=True).stderr
q = list(zip([float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", e)], [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]))
h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e).groups(); end = int(h) * 3600 + int(m) * 60 + float(s)
c = [0] + [(a + b) / 2 for a, b in q if a > .3 and b < end - .1] + [end]; print(len(c) - 1, "文", [round(x, 2) for x in c])
if len(c) != 8: sys.exit("7文に分かれませんでした。無音の長さを変えてください")
cut = f"silenceremove=start_periods=1:start_threshold={int(NZ) - 4}dB:start_silence="
for i in range(7): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(c[i]), "-to", str(c[i + 1]), "-i", f"{W}/all.wav", "-af", f"{cut}0.03,areverse,{cut}0.12,areverse,atempo={AT}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
