"""声ができる前に場面を下見するための仮の声と句の時刻を作る。 使い方: python3 fake.py 作業フォルダ
句は台本の読点・句点で区切る。本物の声も同じ区切りで cut.py に渡すと、場面と字幕がそのまま合う"""
import json, re, sys, wave
W = sys.argv[1]; P = []
for i, s in enumerate(json.load(open(f"{W}/lines.json"))):
    t, ps = 0, []
    for p in split(s) if (split := lambda s: [q for q in re.split(r"[、。]|(?<!\d)[,.?](?:\s|$)|(?<=\d)[.](?:\s|$)", s) if q.strip()]) else []:
        d = len(p) * (.125 if re.search("[ぁ-ん]", s) else .06) + .15; ps.append([round(t, 3), round(t + d, 3)]); t += d + .16
    P.append(ps)
    with wave.open(f"{W}/t{i}.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(24000); o.writeframes(bytes(2 * int((t - .16) * 24000)))
json.dump(P, open(f"{W}/phrases.json", "w")); print([len(p) for p in P])
