"""ナレーションの長さから開始時刻を決める。 使い方: python3 timeline.py 作業フォルダ"""
import json, sys, wave
W = sys.argv[1]; GAPS = [.35, .3, .3, .35, .4, .35, .8]; t = .1; S = []; D = []
for i, g in enumerate(GAPS):
    w = wave.open(f"{W}/t{i}.wav"); d = w.getnframes() / w.getframerate()
    S.append(round(t, 3)); D.append(round(d, 3)); t += d + g
FPS = 12; n = round((t + .05) * FPS)
json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS), open(f"{W}/timeline.json", "w")); print(S, D, n / FPS, n)
