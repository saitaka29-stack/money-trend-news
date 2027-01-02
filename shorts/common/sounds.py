"""音が主役の動画用の部品（すべて自作）。direct.py の先頭で exec して使う。buf を渡せば BGM 側にも入る"""
def band(n, lo, hi):
    F = np.fft.rfft(rng.standard_normal(n)); f = np.maximum(np.fft.rfftfreq(n, 1 / R), 1)
    F *= np.exp(-((np.log(f / np.sqrt(lo * hi)) / np.log(hi / lo) * 1.7) ** 2)); x = np.fft.irfft(F, n); return x / np.abs(x).max()
def clap(tail=1):
    n = int(.22 * R); t = np.arange(n) / R; c = rng.uniform(900, 1700)
    return band(n, c * .6, c * 1.9) * (np.exp(-t / .012) + .12 * tail * np.exp(-t / .06)) * np.minimum(1, t / .0006)
CL = [clap() for _ in range(40)]
def s_clap(t, g=.9, n=1, buf=None, spread=.016):
    for _ in range(n): add(sfx if buf is None else buf, t + (rng.uniform(0, spread) if n > 1 else 0), CL[rng.integers(40)] * (1 if n > 1 else 1.15), g)
def s_crowd(a, b, g=.2, rate=260, rise=.6):
    """大喝采。a→b でふくらみ、b でぴたっと止まる"""
    t = a
    while t < b:
        k = min(1, (t - a) / rise); add(sfx, t, CL[rng.integers(40)], g * (1.5 - .8 * k) * rng.uniform(.5, 1)); t += rng.exponential(1 / (8 + rate * k * k))
def formant(src, F):
    X = np.fft.rfft(src); f = np.fft.rfftfreq(len(src), 1 / R); H = sum(a / (1 + ((f - c) / w) ** 2) for c, w, a in F); return np.fft.irfft(X * H, len(src))
VOW = dict(a=((820, 90, 1), (1250, 110, .7), (2700, 200, .25)), o=((500, 80, 1), (900, 90, .6), (2500, 200, .15)), i=((320, 60, 1), (2300, 160, .5), (3000, 200, .3)), e=((520, 80, 1), (1900, 140, .55), (2600, 200, .25)))
def ha(f0, d=.15, v="a", size=1.):
    """「ハ」1音。f0=高さ、size>1 で小さいキャラの声"""
    n = int((d + .05) * R); t = np.arange(n) / R; f = f0 * (1 + .10 * np.exp(-t / .03) - .16 * t / d) * (1 + .012 * np.sin(2 * np.pi * 27 * t))
    ph = np.cumsum(f) / R; src = sum(np.sin(2 * np.pi * k * ph) / k ** .8 for k in range(1, 26) if k * f0 < 9000)
    on = .045; ve = np.clip((t - on * .6) / .018, 0, 1) * np.clip((d + .03 - t) / .05, 0, 1); br = np.exp(-((t - on * .6) / .028) ** 2) + .10 * ve
    x = formant(src * ve + rng.standard_normal(n) * br * .9, [(c * size, w, a) for c, w, a in VOW[v]]); return x / (np.abs(x).max() + 1e-9)
def s_laugh(t, f0=220, n=5, g=.3, v="a", gap=.17, size=1., buf=None):
    for k in range(n): add(sfx if buf is None else buf, t + k * gap * (1 + .03 * k), ha(f0 * (1.12 - .05 * k) * rng.uniform(.97, 1.03), .8 * gap, v, size), g * (1 - .09 * k))
def kick():
    t = np.arange(int(.4 * R)) / R; return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t / .03)))) * np.exp(-t / .13)
def bassn(f, d=.22):
    t = np.arange(int(d * R)) / R; return np.tanh(2 * np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t)) * np.exp(-t / .16) * np.minimum(1, t / .004)
def pluck(f, d=.4, dec=.1):
    t = np.arange(int(d * R)) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .3), (4, .2))) * np.exp(-t / dec) * np.minimum(1, t / .002)
def hum(d, a, b, up=.35):
    """電気自動車の「ヒュイーン」。a→b Hz"""
    n = int(d * R); t = np.arange(n) / R; f = a + (b - a) * (1 - np.exp(-t / (d * up))); ph = 2 * np.pi * np.cumsum(f) / R
    x = np.sin(ph) + .55 * np.sin(1.5 * ph) + .35 * np.sin(2.006 * ph) + .18 * np.sin(3.01 * ph); return x * (1 + .15 * np.sin(2 * np.pi * 6 * t)) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .2) / 2
def s_coin(t, g=.3): add(sfx, t, tone(1976, .3, .07, BELL), g); add(sfx, t + .08, tone(2637, .7, .17, BELL), g)
def mute(buf, a, b, e=.02):
    """a〜b を無音にする"""
    t = np.arange(N) / R; buf *= 1 - np.clip((t - a) / e + 1, 0, 1) * np.clip((b - t) / e, 0, 1)
# ---- 笑い声の素材（音声AIに笑わせたもの。実在の人の録音ではない） ----
def load(name):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{HERE}/laugh/{name}.mp3", "-ac", "1", "-ar", str(R), "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16) / 32768; return x / np.abs(x).max()
def speed(x, r): return np.interp(np.arange(int(len(x) / r)) * r, np.arange(len(x)), x)      # r>1 で高く速い声
def syll(x):
    """笑い声を「ハ」1音ずつに切る"""
    k = int(.03 * R); e = np.sqrt(np.convolve(x * x, np.ones(k) / k, "same")); on = e > .22 * e.max(); d = np.flatnonzero(np.diff(on.astype(int))); out = []
    for a, b in zip(d[::2], d[1::2]):
        if .05 * R < b - a < .3 * R: s = x[max(0, a - int(.03 * R)):b + int(.05 * R)].copy(); n = int(.03 * R); s[-n:] *= np.linspace(1, 0, n); out.append(s / np.abs(s).max())
    return out
def s_lol(t, name, g=.5, r=1., d=None, buf=None):
    x = speed(load(name), r)
    if d: x = x[:int(d * R)].copy(); n = min(len(x), int(.12 * R)); x[-n:] *= np.linspace(1, 0, n)
    add(sfx if buf is None else buf, t, x, g)
def s_aud(t, d, g=.3, n=12):
    """客席がどっと笑う"""
    for k in range(n): s_lol(t + rng.uniform(0, .22), ("man", "deep", "girl", "man2")[k % 4], g * rng.uniform(.5, 1), rng.uniform(.88, 1.22), d + rng.uniform(-.1, .1))
def room(x, wet=.25, dec=.28):
    """劇場の響き"""
    n = int(.9 * R); h = rng.standard_normal(n) * np.exp(-np.arange(n) / R / dec); h = np.convolve(h, np.ones(6) / 6, "same"); h /= np.sqrt((h ** 2).sum()); m = 1 << int(np.ceil(np.log2(len(x) + n)))
    return x + wet * np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(h, m), m)[:len(x)]
