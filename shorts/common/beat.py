"""「音のフック」つきの曲を作る部品。direct.py の BGM() から使う（すべて自作の合成音）。
Song(長さ, 小節数) に hook=8分音符8個の音の高さ、voice=歌う楽器 を渡す。"""
import wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
R = 48000; rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(x, f, kind): return sosfilt(butter(2, f, kind, fs=R, output="sos"), x)
def fade(x, a=.005, b=.03):
    n, i, j = len(x), int(a * R), int(b * R); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[n - j:] *= np.linspace(1, 0, j); return x
_g = {}
def _load(name, lo_, hi_):
    """AI音声に演じさせた声の素材（goat.wav, hime.wav）を読み、音の高さの動きを調べておく"""
    w = wave.open(str(Path(__file__).with_name(name))); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; p = []
    for i in range(0, len(x) - 1200, 120):
        y = x[i:i + 1200] - x[i:i + 1200].mean(); c = np.correlate(y, y, "full")[1199:]; lo, hi = r // hi_, r // lo_; f = r / (lo + np.argmax(c[lo:hi])); p.append(f * 2 if f < lo_ * 1.95 else f)
    p = np.array([np.median(p[max(0, i - 4):i + 5]) for i in range(len(p))]); return x, r, np.interp(np.arange(len(x)), np.arange(len(p)) * 120 + 600, p)
def tune(src, m, d, lo=110, hi=520, wob=.025, rate=8.5, trem=.38, scoop=-1.6):
    """音程をそろえて歌わせる（再生の速さを細かく変えて、音の高さを合わせる）"""
    if src not in _g: _g[src] = _load(src, lo, hi)
    x, r, p = _g[src]; n = int(d * R); t = np.arange(n) / R; y = np.zeros(n); pos = .03 * r; b = 48
    tgt = hz(m) * (1 + wob * np.sin(2 * np.pi * rate * t) * np.minimum(1, t / .12)) * 2 ** (scoop * np.exp(-t / .03) / 12)
    for i in range(0, n, b):
        if pos > len(x) - .28 * r: pos -= .5 * r                # 長くのばすときは真ん中をくり返す
        v = tgt[i] / p[int(pos)] * r / R; q = pos + np.arange(min(b, n - i)) * v; y[i:i + b] = np.interp(q, np.arange(len(x)), x); pos = q[-1] + v
    y *= 1 - trem * (.5 + .5 * np.sin(2 * np.pi * rate * t)) * np.clip((t - .1) / .1, 0, 1)
    y = fade(y, .01, min(.07, d * .3)); return y / (np.abs(y).max() + 1e-9)
def goat(m, d): x = filt(tune("goat.wav", m, d), 5200, "low"); return x / np.abs(x).max()
def hime(m, d): return tune("hime.wav", m, d, 250, 640, .01, 5.6, .08, -.5)
def keitai(m, d):
    """昔のケータイの着信音風（2つの音をすばやく交互に）"""
    n = int(d * R); t = np.arange(n) / R; f = np.where((t * 26).astype(int) % 2, hz(m), hz(m + 12)); ph = np.cumsum(f) / R
    return fade(filt(np.where(ph % 1 < .25, 1., -1.) * np.exp(-t / .22), 6500, "low") * .6, .002, .02)
def pluck(m, d=.35):
    n = int(d * R); t = np.arange(n) / R; return fade(sum(a * np.sin(2 * np.pi * hz(m) * k * t) for k, a in ((1, 1), (2, .35), (4, .2))) * np.exp(-t / .1), .002)
def bass(m, d):
    n = int(d * R); t = np.arange(n) / R; return fade(np.tanh(1.8 * (np.sin(2 * np.pi * hz(m) * t) + .45 * np.sin(4 * np.pi * hz(m) * t))) * np.exp(-t / .35), .004)
def kick():
    t = np.arange(int(.28 * R)) / R; return np.sin(2 * np.pi * np.cumsum(48 + 130 * np.exp(-t / .025)) / R) * np.exp(-t / .1)
def clap():
    t = np.arange(int(.18 * R)) / R; e = sum(np.where(t >= o, np.exp(-(t - o) / s), 0) for o, s in ((0, .008), (.011, .008), (.022, .05)))
    return filt(rng.standard_normal(len(t)), (900, 4200), "band") * e
def hat(d=.025): t = np.arange(int(.09 * R)) / R; return filt(rng.standard_normal(len(t)), 7000, "high") * np.exp(-t / d)
def flush(d):
    """トイレの水が流れる音：ザーッという水と、吸いこまれるときのゴボゴボ"""
    n = int(d * R); t = np.arange(n) / R; u = t / d; x = rng.standard_normal(n); y = np.zeros(n)
    rush = filt(x, (350, 1500), "band") * 1.5 + filt(x, (1500, 3600), "band") * .35 * (1 - .6 * u)
    y += rush * np.minimum(1, t / (.16 * min(1, d))) * (1 - .25 * np.sin(2 * np.pi * (3 * t + 3 * t * u))) * np.clip((1 - u) / .5, 0, 1)
    for _ in range(int(64 * d)):                            # 泡のひとつひとつ（音が上がる「ポコッ」）
        s = rng.beta(2.2, 1.4) * (d - .09); m = int(rng.uniform(.035, .085) * R); q = np.arange(m) / m; f = rng.uniform(260, 820)
        k = int(s * R); y[k:k + m] += .9 * (s / d) * np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * q)) / R) * np.sin(np.pi * q) ** 1.5
    return fade(y / np.abs(y).max(), .02, .05)

class Song:
    def __init__(s, end, bars, key, chords, hook, voice, soft=True):
        s.N = int(end * R); s.bar = end / bars; s.bars = bars; s.key = key; s.ch = chords; s.hook = hook; s.voice = voice
        s.low, s.lead, s.dr = np.zeros(s.N), np.zeros(s.N), np.zeros(s.N)
    def put(s, buf, t, x, g): np.add.at(buf, (int(t * R) + np.arange(len(x))) % s.N, x * g)
    def sing(s, t, g=.5, notes=None, step=None):
        """フックを歌う。notes=[(8分音符の位置, 長さ, 音の高さ), ...]"""
        e = step or s.bar / 8
        for p, d, m in notes or s.hook: s.put(s.lead, t + p * e, s.voice(s.key + m, d * e * .96), g)
    def groove(s, full):
        """full(小節番号) -> 0=軽め 1=ふつう 2=全部のせ"""
        b, e = s.bar, s.bar / 8
        for i in range(s.bars):
            t, c, lv = i * b, s.ch[i % len(s.ch)], full(i)
            for k in ((0, 4) if lv == 0 else (0, 2, 4, 6)): s.put(s.dr, t + k * e, kick(), .62)
            for k in (2, 6): s.put(s.dr, t + k * e, clap(), .1 + .09 * lv)
            for k in range(8): s.put(s.dr, t + k * e, hat(.05 if k % 4 == 3 else .018), (.05 if k % 2 else .025) * (1 + .4 * lv))
            for k, n in ((0, 0), (1.5, 0), (3, 7), (5, 0), (6, 12), (7, 7)): s.put(s.low, t + k * e, bass(s.key - 24 + c[0] + n - (12 if c[0] + n > 14 else 0), e * 1.1), .25)
            for k in (1, 3, 5, 7):
                for n in c: s.put(s.low, t + k * e, pluck(s.key + n, .3), .055)
            if lv: [s.put(s.low, t + p * e, pluck(s.key + 12 + m, .4), .12) for p, d, m in s.hook]      # 同じメロディをうしろで鳴らして覚えさせる
            if i % 4 == 3: [s.put(s.dr, t + (6 + k * .5) * e, clap(), .05 + .03 * k) for k in range(4)]
    def mix(s):
        t = np.arange(s.N) / R; e = s.bar / 4; pump = 1 - .45 * np.exp(-(t % e) / .09)
        return s.low * pump + s.dr + s.lead
