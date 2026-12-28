"""全文音声を7文に切り分ける（文の中の長すぎる間も詰められる）。
使い方: python3 cut.py 全文.wav 作業フォルダ ja|en 速さ "開始-終了" ×7   文の中の間を詰める所は "a-b+c-d"（間は0.28秒になる）"""
import subprocess, sys, wave
import numpy as np
src, W, lang, tempo = sys.argv[1:5]
w = wave.open(src); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)[::w.getnchannels()].astype(float)
for i, q in enumerate(sys.argv[5:]):
    out = []
    for p in q.split("+"):
        a, b = map(float, p.split("-")); y = x[int(max(0, a - .05) * r):int((b + .1) * r)].copy(); n = int(.02 * r)
        y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); out += [np.zeros(int(.13 * r))] * bool(out) + [y]
    f = f"{W}/t{i}{'' if lang == 'ja' else '_' + lang}.wav"; tmp = f"{W}/_c.wav"
    with wave.open(tmp, "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(r); o.writeframes(np.concatenate(out).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", f"atempo={tempo}", "-ar", "24000", "-ac", "1", f], check=True)
