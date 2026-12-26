"""tts_all.py の音声を文ごとに切り分け、長すぎる間を縮める（t0.wav〜t6.wav）。
使い方: python3 cut.py 作業フォルダ 速さ 開始-終了 ×7   （秒は silencedetect で調べる）"""
import subprocess, sys, wave
import numpy as np
W, V, R, MAXGAP = sys.argv[1], sys.argv[2], 24000, .42
w = wave.open(f"{W}/all.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
assert w.getframerate() == R and w.getnchannels() == 1
for i, r in enumerate(sys.argv[3:]):
    a, b = map(float, r.split("-")); s = x[max(0, int((a - .04) * R)):int((b + .08) * R)].copy()
    h = R // 100; q = np.array([np.sqrt(np.mean(s[k * h:(k + 1) * h] ** 2)) < .012 for k in range(len(s) // h)])
    keep = np.ones(len(s), bool); k = 0
    while k < len(q):
        e = k
        while e < len(q) and q[e]: e += 1
        n = int((e - k) * h - MAXGAP * R)
        if n > 0 and k > 0 and e < len(q): m = (k + e) * h // 2; keep[m - n // 2:m + n // 2] = False
        k = max(e, k + 1)
    s = s[keep]; f = int(.02 * R); s[:f] *= np.linspace(0, 1, f); s[-f * 2:] *= np.linspace(1, 0, f * 2)
    with wave.open(f"{W}/_c.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(R); o.writeframes((s * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/_c.wav", "-af", f"atempo={V}", "-ar", str(R), "-ac", "1", f"{W}/t{i}.wav"], check=True)
