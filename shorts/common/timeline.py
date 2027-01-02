"""ナレーションの長さから各文の開始時刻を決める。 使い方: python3 timeline.py 作業フォルダ [最後の余白秒] [最初の余白秒] [文番号=その後の間 ...]
例: timeline.py W .75 .9 3=.6  （冒頭に音を聞かせ、4文目のあとに0.6秒の無音）"""
import json, sys, wave
W = sys.argv[1]; TAIL = float(sys.argv[2]) if len(sys.argv) > 2 else .75
LEAD = float(sys.argv[3]) if len(sys.argv) > 3 else .1; GAP = {int(a.split("=")[0]): float(a.split("=")[1]) for a in sys.argv[4:]}
t = LEAD; S = []; D = []
for i in range(7):
    w = wave.open(f"{W}/t{i}.wav"); d = w.getnframes() / w.getframerate()
    S.append(round(t, 3)); D.append(round(d, 3)); t += d + (GAP.get(i, .33) if i < 6 else TAIL)
FPS = 12; n = round(t * FPS)
json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS), open(f"{W}/timeline.json", "w")); print(S, D, n / FPS, n)
