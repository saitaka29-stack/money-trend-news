"""各断片（lines.json を | で分けたもの）の開始時刻を決める。声がまだ無いときは文字数で仮の長さを置く。
使い方: python3 timeline.py 動画フォルダ 作業フォルダ     間は 動画フォルダ/gaps.json（断片の前にあける秒。最後は余韻）"""
import json, os, sys, wave
V, W = sys.argv[1:3]; F = [f for l in json.load(open(f"{V}/lines.json")) for f in l.split("|")]; G = json.load(open(f"{V}/gaps.json")); assert len(G) == len(F) + 1
t = 0; S = []; D = []
for i, f in enumerate(F):
    p = f"{W}/t{i}.wav"
    if os.path.exists(p): w = wave.open(p); d = w.getnframes() / w.getframerate()
    else: d = len(f) / 8.2 + .1; print("仮", i, f)
    t += G[i]; S.append(round(t, 3)); D.append(round(d, 3)); t += d
end = round((t + G[-1]) * 24) / 24
json.dump(dict(start=S, dur=D, end=end), open(f"{W}/timeline.json", "w")); print(S, D, end)
