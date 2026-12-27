"""全文を1回で読んだ音声を、長い無音6か所で7文に切り分ける（t0.wav〜t6.wav、少し速める）。 使い方: python3 split.py 作業フォルダ [速さ]"""
import re, subprocess, sys, wave
W = sys.argv[1]; SP = sys.argv[2] if len(sys.argv) > 2 else "1.12"; A = f"{W}/all.wav"
w = wave.open(A); L = w.getnframes() / w.getframerate()
o = subprocess.run(["ffmpeg", "-i", A, "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
s = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", o)]; e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
g = [(a, b) for a, b in zip(s, e + [L]) if a > .3 and b < L - .3]
g = sorted(sorted(g, key=lambda x: x[0] - x[1])[:6])
a0 = next((b for a, b in zip(s, e) if a <= .05), 0); a1 = s[-1] if len(s) and (len(e) < len(s) or e[-1] > L - .1) else L
P = [a0] + [b for _, b in g]; Q = [a for a, _ in g] + [a1]
for i, (a, b) in enumerate(zip(P, Q)):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(max(0, a - .04)), "-to", str(min(L, b + .1)), "-i", A, "-af", f"atempo={SP}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
    print(i, round(a, 2), round(b, 2))
