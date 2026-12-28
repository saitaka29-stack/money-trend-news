"""日英2言語の声を文ごとに切り分け、共通のタイムラインを作る（3D映像を1回だけ描いて共用するため）。
使い方: python3 voice2.py 作業フォルダ 日本語.wav 英語.wav cuts.json
cuts.json = {"ja": [文の境目の秒 ×8], "en": [同じ]}  境目は silencedetect で探した無音の中ほど。
出力: ja_0.wav.. en_0.wav.. と timeline.json（start, dur=長い方, dur_ja, dur_en）"""
import json, subprocess, sys
import numpy as np, wave
W, JA, EN, C = sys.argv[1:5]; C = json.load(open(C)); R = 24000
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(R), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16) / 32768
def tight(x, gap=.2, th=.012):
    """前後の無音を切り、文の中の長い間を gap 秒に縮める"""
    n = 240; e = np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0, len(x) - n, n)]) > th
    idx = np.flatnonzero(e); keep = np.zeros(len(e), bool); lim = int(gap * 100)
    for a, b in zip(idx, idx[1:]):
        keep[a] = 1
        if b - a <= lim: keep[a:b] = 1
        else: keep[a:a + lim // 2 + 2] = 1; keep[b - lim // 2 + 2:b] = 1
    keep[idx[-1]:idx[-1] + 8] = 1; keep[max(0, idx[0] - 3):idx[0]] = 1
    return np.concatenate([x[i * n:(i + 1) * n] for i in np.flatnonzero(keep)])
def tempo(x, k):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(R), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "s16le", "-"], input=(x * 32000).astype(np.int16).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.int16) / 32000
xs = {l: [tight(x[int(a * R):int(b * R)]) for a, b in zip(C[l], C[l][1:])] for l, x in (("ja", load(JA)), ("en", load(EN)))}
sec = lambda l, i: len(xs[l][i]) / R
D = {"ja": [], "en": []}; S = []; M = []; t = .1
# 基準の速さ：1秒あたりの読みやすさが似るように、言語ごとに全体の速さを決める
want = 27.; base = {l: min(1.22, max(.97, sum(sec(l, i) for i in range(7)) / want)) for l in xs}
for i in range(7):
    d = {l: sec(l, i) / base[l] for l in xs}; slot = max(min(d.values()) * 1.12, max(d.values()) / 1.08)
    for l in xs:
        k = min(base[l] * 1.1, max(base[l] * .9, sec(l, i) / slot)); y = tempo(xs[l][i], k); D[l].append(round(len(y) / R, 3))
        with wave.open(f"{W}/{l}_{i}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y, -1, 1) * 32000).astype(np.int16).tobytes())
    m = max(D["ja"][i], D["en"][i]); S.append(round(t, 3)); M.append(m); t += m + (.28 if i < 6 else .85)
n = round(t * 12)
json.dump(dict(start=S, dur=M, dur_ja=D["ja"], dur_en=D["en"], end=n / 12, frames=n, fps=12), open(f"{W}/timeline.json", "w"))
print("base", base); print("ja", D["ja"]); print("en", D["en"]); print("start", S, "end", n / 12)
