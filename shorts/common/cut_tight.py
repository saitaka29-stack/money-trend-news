"""声を7文に切り分け、文中の長い間も詰める。 使い方: python3 cut_tight.py 全文.wav 出力フォルダ 速さ 開始-終了 ×7"""
import subprocess, sys, wave
import numpy as np
SRC, OUT, SPD, *SEG = sys.argv[1:]; KEEP, TH = .2, 10 ** (-38 / 20)
w = wave.open(SRC); R = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)
def tight(y):
    h = R // 100; n = len(y) // h; loud = np.abs(y[:n * h].reshape(n, h) / 32768.).max(1) > TH
    on = np.flatnonzero(loud); a, b = max(0, on[0] - 4), min(n, on[-1] + 9); keep = []; run = 0
    for i in range(a, b):   # 無音が続いたら KEEP 秒を超える真ん中だけ捨てる
        run = 0 if loud[i] else run + 1
        keep.append(run <= KEEP * 100 - 5 or loud[i:i + 5].any() or i > on[-1])
    out = np.concatenate([y[i * h:(i + 1) * h] for i, k in zip(range(a, b), keep) if k]).astype(float)
    f = R // 100; out[:f] *= np.linspace(0, 1, f); out[-3 * f:] *= np.linspace(1, 0, 3 * f); return out.astype(np.int16)
for i, s in enumerate(SEG):
    a, b = map(float, s.split("-")); y = tight(x[int(a * R):int(b * R)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(R), "-ac", "1", "-i", "-", "-af", f"atempo={SPD}", "-ar", "24000", "-c:a", "pcm_s16le", f"{OUT}/t{i}.wav"], input=y.tobytes(), check=True)
