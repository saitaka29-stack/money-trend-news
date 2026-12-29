"""声を文ごとに切り分け、文中の間を詰める。句ごとの時刻も書き出す（字幕を声に合わせるため）。
使い方: python3 cut.py 作業フォルダ 速さ '[[[開始,終了],...], ...7文]'"""
import json, subprocess, sys, wave
import numpy as np
W, K, C = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]); R = 24000
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/all.wav", "-af", f"atempo={K}", "-ar", str(R), "-ac", "1", f"{W}/fast.wav"], check=True)
w = wave.open(f"{W}/fast.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); K = float(K); P = []
for i, ph in enumerate(C):
    out, t, ps = [], 0, []
    for j, (a, b) in enumerate(ph):
        p, q = j and ph[j - 1][1] == a, j < len(ph) - 1 and ph[j + 1][0] == b     # 前後の句とつながっている（間がない）
        y = x[max(0, int((a - (0 if p else .05)) / K * R)):int((b + (0 if q else .07)) / K * R)].copy(); n = int(.012 * R)
        if not p: y[:n] *= np.linspace(0, 1, n)
        if not q: y[-n:] *= np.linspace(1, 0, n)
        gap = 0 if q else .09
        ps.append([round(t, 3), round(t + len(y) / R, 3)]); out += [y, np.zeros(int(gap * R))]; t += len(y) / R + gap
    y = np.concatenate(out[:-1]); P.append(ps)
    with wave.open(f"{W}/t{i}.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes(y.astype(np.int16).tobytes())
json.dump(P, open(f"{W}/phrases.json", "w"))
