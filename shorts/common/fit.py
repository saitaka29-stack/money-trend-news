"""全文を1回で読んだ音声を文ごとに切り、文中の間（ま）を詰めて、決めてある長さに合わせる（描画を先に済ませたとき用）。
使い方: python3 fit.py 作業フォルダ 2文目の開始秒 ... 7文目の開始秒   → t0.wav〜t6.wav と、文中の切れ目の位置(割合)"""
import json, subprocess, sys, wave
import numpy as np
W = sys.argv[1]; T = json.load(open(f"{W}/timeline.json"))
w = wave.open(f"{W}/all.wav"); R = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels())[:, 0]
cuts = [0] + [float(a) for a in sys.argv[2:]] + [len(x) / R]
for i, d in enumerate(T["dur"]):
    s = x[int(max(0, cuts[i] - .06) * R):int((cuts[i + 1] - .1) * R)]; h = R // 100
    e = np.array([np.sqrt(np.mean((s[k:k + h] / 32768) ** 2)) for k in range(0, len(s) - h, h)]); on = np.where(e > .012)[0]
    a, b = max(0, on[0] - 3), min(len(e), on[-1] + 8); q = e < .012; runs = []; k = a
    while k < b:
        j = k
        while j < b and q[j] == q[k]: j += 1
        runs.append((k, j, bool(q[k]) and j - k >= 12)); k = j                     # 0.12秒以上の無音だけを「間」とみなす
    talk = sum(j - k for k, j, p in runs if not p) / 100; gaps = [(j - k) / 100 for k, j, p in runs if p]
    best = min(np.arange(.08, .61, .01), key=lambda c: abs((talk + sum(min(g, c) for g in gaps)) / d - 1.08))   # 速さ1.08倍に近づく「間」の上限
    out, pos, t = [], [], 0
    for k, j, p in runs:
        n = min(j - k, round(best * 100)) if p else j - k
        if p: pos.append((t + n / 100)); out += [s[k * h:(k + n // 2) * h], s[(j - (n - n // 2)) * h:j * h]]
        else: out.append(s[k * h:j * h])
        t += n / 100
    y = np.concatenate(out); sp = len(y) / R / d; sp = max(.94, sp)
    with wave.open(f"{W}/n.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes(y.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/n.wav", "-af", f"atempo={sp:.4f}", "-ar", "24000", f"{W}/t{i}.wav"], check=True)
    print(i, "速さ%.2f 間%.2f" % (sp, best), "切れ目", [round(p / sp / d, 2) for p in pos])
