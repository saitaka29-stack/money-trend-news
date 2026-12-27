"""ナレーションの長さから各文の開始時刻を決める。 使い方: python3 timeline.py 作業フォルダ [最後の余白秒] [言語]
言語を付けると t0_en.wav… を読んで timeline_en.json を作る（3Dは日本語版と共用し、文ごとに速さを合わせる）"""
import json, sys, wave
W = sys.argv[1]; TAIL = float(sys.argv[2]) if len(sys.argv) > 2 else .75
L = f"_{sys.argv[3]}" if len(sys.argv) > 3 else ""
t = .1; S = []; D = []
for i in range(7):
    w = wave.open(f"{W}/t{i}{L}.wav"); d = w.getnframes() / w.getframerate()
    S.append(round(t, 3)); D.append(round(d, 3)); t += d + (.33 if i < 6 else TAIL)
FPS = 12; n = round(t * FPS)
json.dump(dict(start=S, dur=D, end=n / FPS, frames=n, fps=FPS), open(f"{W}/timeline{L}.json", "w")); print(S, D, n / FPS, n)
