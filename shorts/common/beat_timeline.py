"""曲のビートに合わせた timeline.json を作る。冒頭の1小節は「音のフック」だけ、各文は8分音符の頭から始まる。
使い方: python3 beat_timeline.py 作業フォルダ"""
import json, math, sys, wave
W = sys.argv[1]; D = []
for i in range(7):
    w = wave.open(f"{W}/t{i}.wav"); D.append(w.getnframes() / w.getframerate())
best = None
for k in range(1760, 2160, 2):                     # 1小節の長さ（秒）を探す
    bar = k / 1000; e = bar / 8; t = bar; S = []
    for d in D:
        S.append(t); t = math.ceil((t + d + .2) / e - 1e-6) * e
    end = S[-1] + D[-1]; n = math.ceil((end + .85) / bar); END = n * bar
    if abs(END * 12 - round(END * 12)) > .04: continue
    cost = (END - end - .9) + sum(S[i + 1] - S[i] - D[i] - .2 for i in range(6)) * .6
    if best is None or cost < best[0]: best = (cost, bar, n, S, END)
_, bar, n, S, END = best
END = round(END * 12) / 12
json.dump(dict(start=[round(s, 3) for s in S], dur=[round(d, 3) for d in D], end=END, frames=round(END * 12), fps=12, bars=n), open(f"{W}/timeline.json", "w"))
print("1小節", bar, "小節", n, "BPM", round(240 / bar), "長さ", END, [round(s, 2) for s in S])
