"""全文の音声を7文に切り分ける。 使い方: python3 split.py 作業フォルダ 開始-終了 ×7（silencedetectで見つけた秒）
文の中の間は0.42秒までに詰め、1.12倍速・24kHz・モノラルで t0.wav〜t6.wav に書く。
最後に --pitch を付けると声の高さも1.12倍にする（gemini-3.8-flash-lite-tts は声が低いので、3.8-flash に揃える）
--rate 0.95 のように付けると、その倍率で速さと高さを変える（予告編風の低くゆっくりした声）"""
import subprocess, sys, wave
import numpy as np
W = sys.argv[1]; R = 24000
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{W}/all.wav", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16); H = R // 100
RATE = float(sys.argv[sys.argv.index("--rate") + 1]) if "--rate" in sys.argv else 1.12
AF = f"asetrate={R * RATE:.0f},aresample={R}" if "--pitch" in sys.argv or "--rate" in sys.argv else "atempo=1.12"
for i, r in enumerate(sys.argv[2:9]):
    a, b = (float(v) if v else len(x) / R for v in r.split("-"))
    y = x[int(max(0, a - .04) * R):int((b + .08) * R)]; y = y[:len(y) // H * H].reshape(-1, H)
    q = np.sqrt((y.astype(float) ** 2).mean(1)) < 32768 * 10 ** (-38 / 20)
    if i == 6:                                       # 末尾の無音を落とす
        n = len(q) - np.argmax(~q[::-1]) + 8; y, q = y[:n], q[:n]
    keep, run = [], 0
    for k, s in enumerate(q):
        run = run + 1 if s else 0
        if run <= 42: keep.append(k)
    p = f"{W}/_s.raw"; y[keep].tofile(p)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(R), "-ac", "1", "-i", p, "-af", AF, "-ar", str(R), f"{W}/t{i}.wav"], check=True)
