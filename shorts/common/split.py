"""tts_all.py の音声を7文に切り分け、文の中の長すぎる間を詰める（t0.wav〜t6.wav）。
使い方: python3 split.py 作業フォルダ 速さ 間の上限秒 開始-終了 ×7   （切れ目は ffmpeg の silencedetect で探す）"""
import subprocess, sys, wave
import numpy as np
W, SPEED, GAP = sys.argv[1], sys.argv[2], float(sys.argv[3])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/all.wav", "-ac", "1", "-ar", "24000", f"{W}/a24.wav"], check=True)
w = wave.open(f"{W}/a24.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float); R = 24000; H = 240
for i, r in enumerate(sys.argv[4:]):
    a, b = map(float, r.split("-")); y = x[int(a * R):int(b * R)]; n = len(y) // H; y = y[:n * H]
    loud = np.abs(y.reshape(n, H)).max(1) > 32768 * 10 ** (-38 / 20); k = np.flatnonzero(loud)
    lo, hi = max(0, k[0] - 3), min(n, k[-1] + 10); out = []; q = lo; cap = int(GAP * 100)
    while q < hi:
        e = q
        while e < hi and loud[e] == loud[q]: e += 1
        seg = y[q * H:e * H]
        if not loud[q] and e - q > cap and q > lo and e < hi:      # 間の真ん中を抜き、つなぎ目をなめらかに
            h = cap // 2 * H; p, s = seg[:h].copy(), seg[-h:].copy(); f = np.linspace(0, 1, H); p[-H:] *= f[::-1]; s[:H] *= f; seg = np.concatenate([p, s])
        out.append(seg); q = e
    z = np.concatenate(out); f = np.linspace(0, 1, H); z[:H] *= f; z[-H:] *= f[::-1]
    with wave.open(f"{W}/c{i}.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes(z.astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/c{i}.wav", "-af", f"atempo={SPEED}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
