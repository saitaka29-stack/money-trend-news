"""文の開始を拍(120BPM)の8分音符にそろえ、コマの切り替わりとBGMを合わせる。 使い方: python3 beat.py 作業フォルダ [最初の文の前] [謎のあとの間] [最後の余白]"""
import json, math, sys, wave
W = sys.argv[1]; HEAD, GAP, TAIL = (float(x) for x in (sys.argv[2:5] + ["0.5", "0.5", "1.0"][len(sys.argv) - 2:]))
S, D, t = [], [], HEAD
for i in range(7):
    w = wave.open(f"{W}/t{i}.wav"); d = w.getnframes() / w.getframerate(); S.append(t); D.append(round(d, 3))
    t = math.ceil((t + d + (GAP if i == 0 else .16)) * 4) / 4
end = math.ceil((S[6] + D[6] + TAIL) * 2) / 2
json.dump(dict(start=S, dur=D, end=end, frames=round(end * 12), fps=12), open(f"{W}/timeline.json", "w")); print(W[-3:], S, end)
