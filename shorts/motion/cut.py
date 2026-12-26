"""1回で読んだ声(all.wav)を文ごとに切り、文と文節の時刻を timeline.json に書く。
使い方: python3 cut.py 作業フォルダ 速さ "0.42-5.42,6.19-7.82,..."（7文の開始-終了秒）"""
import json, subprocess, sys, wave
import numpy as np
W, SP, SENT = sys.argv[1], float(sys.argv[2]), [tuple(map(float, p.split("-"))) for p in sys.argv[3].split(",")]
GAP, TAIL = .3, .85
w = wave.open(f"{W}/all.wav"); R = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)[::w.getnchannels()]
h = R // 100; e = np.sqrt(np.mean(x[:len(x) // h * h].reshape(-1, h) ** 2, 1)); on = e > e.max() * .02
t = .12; S, D, SEG = [], [], []
for i, (a, b) in enumerate(SENT):
    a0, b0 = max(0, a - .04), b + .1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/all.wav", "-af", f"atrim={a0}:{b0},asetpts=N/SR/TB,atempo={SP},afade=t=in:d=0.01", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
    segs = []; s = None; gap = 0
    for k in range(int(a * 100), min(len(on), int(b * 100) + 2)):
        if on[k]:
            if s is None: s = k
            last, gap = k, 0
        elif s is not None:
            gap += 1
            if gap > 12: segs.append((s, last)); s = None
    if s is not None: segs.append((s, last))
    S.append(round(t, 3)); D.append(round((b0 - a0) / SP, 3))
    SEG.append([[round(t + (p / 100 - a0) / SP, 2), round(t + (q / 100 - a0) / SP, 2)] for p, q in segs if q - p > 4])
    t += D[-1] + (GAP if i < 6 else TAIL)
END = round(t * 60) / 60
json.dump(dict(start=S, dur=D, end=END, seg=SEG), open(f"{W}/timeline.json", "w"))
print("END", round(END, 2)); [print(i, S[i], s) for i, s in enumerate(SEG)]
