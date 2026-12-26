"""ナレーションの長さから各文の開始時刻を決める。 使い方: python3 timeline.py 作業フォルダ [最後の余白秒] [文の間] [1秒のコマ数]
しっとり系は 0.9 0.42 24"""
import json, sys, wave
W = sys.argv[1]; TAIL = float(sys.argv[2]) if len(sys.argv) > 2 else .75
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else .33; FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 12
t = .1; S = []; D = []
for i in range(7):
    w = wave.open(f"{W}/t{i}.wav"); d = w.getnframes() / w.getframerate()
    S.append(round(t, 3)); D.append(round(d, 3)); t += d + (GAP if i < 6 else TAIL)
n = round(t * FPS)
json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS), open(f"{W}/timeline.json", "w")); print(S, D, n / FPS, n)
