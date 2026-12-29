"""文ごとの声 t0〜t6.wav から、句（、。, ? で区切る）の時刻を phrases.json に書く。tts_local.py のあとに使う。
使い方: python3 phrases.py 作業フォルダ"""
import json, re, sys, wave
import numpy as np
W = sys.argv[1]; P = []
for i, s in enumerate(json.load(open(f"{W}/lines.json"))):
    n = len([x for x in re.split(r"[、。,?？]", s) if x.strip()]); w = wave.open(f"{W}/t{i}.wav"); R = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    h = R // 100; v = np.array([np.sqrt(np.mean(x[k:k + h] ** 2)) for k in range(0, len(x) - h, h)]); q = v < .012; g = []; a = None
    for k, z in enumerate(q):
        if z and a is None: a = k
        if not z and a is not None: g.append((k - a, a, k)); a = None
    g = sorted(sorted([z for z in g if z[1] > 10 and z[2] < len(v) - 35], reverse=True)[:n - 1], key=lambda z: z[1]); d = len(x) / R
    e = [0] + [z[2] / 100 for z in g]; f = [z[1] / 100 for z in g] + [d]
    P.append([[round(a, 3), round(b, 3)] for a, b in zip(e, f)]); print(i, n, len(e) == n, [z[0] for z in g], P[-1])
json.dump(P, open(f"{W}/phrases.json", "w"))
