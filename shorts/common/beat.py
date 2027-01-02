"""「音のフック」つきの曲を作る部品。direct.py の BGM() から使う（すべて自作の合成音）。
Song(長さ, 小節数) に hook=8分音符8個の音の高さ、voice=歌う楽器 を渡す。"""
import numpy as np
from scipy.signal import butter, sosfilt
R = 48000; rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(x, f, kind): return sosfilt(butter(2, f, kind, fs=R, output="sos"), x)
def fade(x, a=.005, b=.03):
    n, i, j = len(x), int(a * R), int(b * R); x = x.copy(); x[:i] *= np.linspace(0, 1, i); x[n - j:] *= np.linspace(1, 0, j); return x
def sing(m, d, formants, trem=0, trate=8, vib=.0, vrate=5.5, nasal=.06, slide=0, breath=.02):
    """のどの音（のこぎり波）を、口の形（フォルマント）に通した歌声"""
    n = int(d * R); t = np.arange(n) / R
    f = hz(m) * (1 + vib * np.sin(2 * np.pi * vrate * t) * np.minimum(1, t / .15)) * 2 ** (slide * np.exp(-t / .05) / 12 - .8 * (t / d) ** 6 / 12)
    f = f * (1 + .035 * trem * np.sin(2 * np.pi * trate * t))
    ph = np.cumsum(f) / R; src = 2 * (ph % 1) - 1 + breath * 8 * rng.standard_normal(n)
    out = sum(g * filt(src, (c * .86, c * 1.16), "band") for c, g in formants)
    hum = filt(src, 420, "low"); k = np.clip((t - nasal * .4) / max(nasal, .001), 0, 1)      # 「ム」→「エ」
    x = (hum * .7 * (1 - k) + out * k) * (1 - trem * (.5 + .5 * np.sin(2 * np.pi * trate * t)) * np.minimum(1, t / .06))
    x = fade(x, .012, min(.07, d * .3)); return x / (np.abs(x).max() + 1e-9)
def goat(m, d): return sing(m, d, ((720, 1), (1750, .9), (2700, .55), (3600, .25)), trem=.62, trate=9.5, nasal=.07, slide=-3)
def hime(m, d): return sing(m, d, ((850, 1), (1250, .7), (2900, .3)), vib=.014, nasal=.03, slide=-1, breath=.006)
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
def flush(d, swirl=1.0):
    """水が流れる音"""
    n = int(d * R); t = np.arange(n) / R; x = rng.standard_normal(n); u = t / d
    lo, mi, hi = filt(x, (180, 700), "band"), filt(x, (700, 2200), "band"), filt(x, (2200, 7500), "band")
    w = 1 + .35 * swirl * np.sin(2 * np.pi * (5 * t + 4 * t * u))
    y = (lo * 1.3 * w + mi * (1 - .5 * u) * w + hi * .7 * (1 - u) ** 1.5) * np.minimum(1, t / .08) * np.clip((1 - u) / .35, 0, 1) ** 1.2
    return y / np.abs(y).max()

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
