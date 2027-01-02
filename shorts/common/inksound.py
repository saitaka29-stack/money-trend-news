"""漫画ショートの音：声・BGM・効果音を混ぜて mix.wav にする。音はすべて自作の合成音（権利の心配なし）。
MUSIC=dict(bpm, root, chords, lead, drop, stop=[(開始,終了)…]) / SFX=[(名前, 秒, 音量)…] は scene.py に書く"""
import json, wave
import numpy as np
R = 48000; rng = np.random.default_rng(7); TAU = 2 * np.pi
def A(d): return np.arange(int(d * R)) / R
def dec(x, k, a=.002): t = np.arange(len(x)) / R; return x * np.exp(-t / k) * np.minimum(1, t / a)
def sweep(f0, f1, d, k=None): t = A(d); f = f0 * (f1 / f0) ** (t / d) if k is None else f1 + (f0 - f1) * np.exp(-t / k); return np.sin(TAU * np.cumsum(f) / R)
def nz(d): return rng.standard_normal(int(d * R))
def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(F * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))
def rev(x, d=.9, g=.35): n = len(x) + int(d * R); ir = band(nz(d), 200, 5000) * np.exp(-A(d) / (d / 5)); ir /= np.sqrt(np.sum(ir ** 2)); m = 1 << (n - 1).bit_length(); return np.r_[x, np.zeros(n - len(x))] + g * np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:n]
sq = lambda f, t: np.tanh(4 * np.sin(TAU * f * t))
def bell(f, d=.9, k=.25): t = A(d); return dec(sum(a * np.sin(TAU * f * h * t) for h, a in ((1, 1), (2.76, .5), (5.4, .25))), k)
def boom_(f=52, d=1.3, k=.33): return np.tanh(2.4 * dec(sweep(210, f, d, .035), k))
def cat(*xs):
    """(秒, 音) を重ねる"""
    n = max(int(t * R) + len(x) for t, x in xs); o = np.zeros(n)
    for t, x in xs: i = int(t * R); o[i:i + len(x)] += x
    return o
S = dict(
    don=lambda: rev(cat((0, boom_()), (0, dec(band(nz(.3), 300, 7000), .03) * .5)), 1., .3),
    bigdon=lambda: rev(cat((0, boom_(40, 1.9, .55) * 1.2), (0, dec(band(nz(.7), 150, 6000), .09) * .6), (.09, boom_(46, 1.2, .3) * .6)), 1.8, .5),
    vine=lambda: rev(cat((0, np.tanh(3 * dec(sweep(140, 62, 1.5, .09), .4))), (0, dec(sq(73, A(1.)), .2) * .25)), 1.6, .6),
    whoosh=lambda: band(nz(.42), 500, 3800) * np.sin(np.pi * A(.42) / .42) ** 2 * 1.5,
    swish=lambda: band(nz(.16), 1800, 9000) * np.sin(np.pi * A(.16) / .16) ** 2 * 1.3,
    pop=lambda: sweep(380, 980, .1) * np.sin(np.pi * A(.1) / .1),
    tick=lambda: dec(band(nz(.05), 2500, 9000), .008),
    ding=lambda: rev(cat((0, bell(1568)), (.07, bell(2093))), .8, .2) * .6,
    riser=lambda: (band(nz(1.1), 900, 9000) * .5 + sweep(180, 1400, 1.1) * .35) * (A(1.1) / 1.1) ** 2,
    cash=lambda: rev(cat((0, dec(band(nz(.07), 1500, 9000), .015)), (.07, dec(band(nz(.08), 1500, 9000), .02)), (.13, bell(2637, 1., .3) * .6), (.13, bell(3322, 1., .3) * .5)), .7, .2),
    coin=lambda: cat((0, bell(1976, .12, .05)), (.06, bell(2637, .4, .1))) * .6,
    splash=lambda: rev(cat((0, dec(band(nz(1.3), 250, 5200), .3, .02) * 1.1), (0, boom_(60, .6, .12) * .7)), .9, .3),
    fire=lambda: band(nz(2.1), 50, 900) * np.minimum(1, A(2.1) / .15) * np.minimum(1, (2.1 - A(2.1)) / .4) * 1.6 + sweep(900, 260, 2.1) * .12,
    down=lambda: sweep(900, 150, .7) * np.sin(np.pi * A(.7) / .7) ** .5 * .5,
    boing=lambda: np.sin(TAU * np.cumsum(240 + 130 * np.sin(TAU * 13 * A(.55)) * np.exp(-A(.55) / .2) + 300 * A(.55)) / R) * np.exp(-A(.55) / .16) * .7,
    clang=lambda: rev(dec(sum(a * np.sin(TAU * f * A(1.1)) for f, a in ((820, 1), (1370, .8), (2210, .6), (3480, .4), (5120, .3))), .22) * .5 + np.r_[dec(nz(.05), .01), np.zeros(int(1.1 * R) - int(.05 * R))] * .5, 1., .3),
    cheer=lambda: band(nz(1.5), 500, 2600) * (1 + .5 * np.sin(TAU * 7 * A(1.5))) * np.minimum(1, A(1.5) / .12) * np.exp(-A(1.5) / .6) * .9,
    tada=lambda: rev(cat(*[(i * .065, dec(sq(f, A(.55)), .2) * .22) for i, f in enumerate((523, 659, 784, 1047, 1319))]), .9, .35),
    scratch=lambda: band(nz(.34), 700, 4500) * np.abs(np.sin(TAU * 5.5 * A(.34))) * 1.2,
    gloom=lambda: rev(dec(sum(sq(f, A(1.3)) for f in (110, 116.5, 164.8)) * .16, .4, .01), 1., .5),
    ring=lambda: sum(np.sin(TAU * f * A(.7)) for f in (1180, 1480)) * (np.sin(TAU * 20 * A(.7)) > 0) * .22 * np.minimum(1, (.7 - A(.7)) / .05),
    pinpon=lambda: rev(cat((0, bell(1319, .7, .2)), (.24, bell(1047, 1., .3))), .6, .2) * .6,
    rip=lambda: band(nz(.4), 1200, 8000) * (.4 + .6 * (np.sin(TAU * 38 * A(.4)) > 0)) * np.linspace(.4, 1, len(A(.4))),
    stamp=lambda: cat((0, boom_(85, .4, .08)), (0, dec(band(nz(.1), 500, 5000), .018) * .8)),
    roll=lambda: cat(*[(i * .045, dec(band(nz(.04), 2000, 9000), .008) * (.4 + i * .03)) for i in range(20)]),
    siren=lambda: np.sin(TAU * np.cumsum(880 + 260 * np.sin(TAU * 1.9 * A(1.5))) / R) * .22 * np.minimum(1, (1.5 - A(1.5)) / .3),
    dash=lambda: cat(*[(i * .085, cat((0, boom_(95, .09, .03) * .5), (0, dec(band(nz(.05), 800, 5000), .012) * .5))) for i in range(9)]),
    heart=lambda: cat((0, boom_(48, .3, .08)), (.17, boom_(44, .3, .08) * .7)))
def music(END, bpm, root, chords, lead, drop, stop=(), style="phonk"):
    N = int(END * R); bars = round(END * bpm / 240); st = END / bars / 16; o = np.zeros(N); kick = np.zeros(N); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def add(b, k, x, g): i = int(k * st * R); np.add.at(b, (i + np.arange(len(x))) % N, x * g)
    K = np.tanh(2.2 * dec(sweep(190, 48, .32, .03), .1)); C = cat((0, dec(band(nz(.2), 900, 6500), .05)), (.011, dec(band(nz(.12), 900, 6500), .03))); Hh = dec(band(nz(.05), 7000, 16000), .012); Ho = dec(band(nz(.2), 6000, 15000), .05)
    kp, bp = ((0, 3, 6, 10), (0, 3, 6, 10, 13)) if style == "phonk" else ((0, 4, 8, 12), (2, 6, 10, 14)) if style == "house" else ((0, 7, 10), (0, 7, 10, 14))
    cow = lambda f, d=.32: dec(band(sq(f, A(d)) + sq(f * 1.483, A(d)) * .7, 450, 5500), .075)
    pl = lambda f, d=.4: dec(sum(np.sin(TAU * f * h * A(d)) / h ** 1.4 for h in range(1, 7)), .09)
    for b in range(bars):
        t0 = b * 16; on = t0 * st >= drop - .05; ch = chords[b % len(chords)]
        for s in range(16):
            k = t0 + s; L = lead[(b % (len(lead) // 16)) * 16 + s]
            if L is not None: add(o, k, (cow if style != "house" else pl)(hz(root + L + (0 if style == "house" else 0))), .17 if on else .09)
            if on and s in kp: add(kick, k, K, .55)
            if on and s in bp: x = np.tanh(2.6 * dec(np.sin(TAU * hz(root - 36 + ch) * A(st * 2.6)), .22, .006)); add(o, k, x, .3)
            if on and s in (4, 12): add(o, k, C, .3)
            if s % 2 == 0: add(o, k, Hh, .11 if on else .06)
            if on and s in (2, 10) and style != "phonk": add(o, k, Ho, .1)
            if on and b % 4 == 3 and s >= 12: [add(o, k + q / 3, Hh, .1) for q in range(3)]
            if style != "phonk" and s in (3, 6, 11, 14): [add(o, k, pl(hz(root - 12 + ch + n), .25), .06) for n in (0, 3, 7)]
    g = np.ones(N); e = np.abs(kick); g -= .45 * np.clip(np.convolve(e, np.ones(4800) / 4800, "same") * 5, 0, 1); o = o * g + kick
    for a, z in stop: i, j = int(a * R), int(z * R); f = 400; m = np.ones(N); m[i:j] = 0; m = np.convolve(m, np.ones(f) / f, "same"); o *= m
    return o
def mix(W, MUSIC, SFX):
    T = json.load(open(f"{W}/timeline.json")); END = T["end"]; N = int(END * R); voice, fx = np.zeros(N), np.zeros(N)
    for i, s in enumerate(T["start"]):
        w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
        x = np.interp(np.arange(int(len(x) * R / r)) * r / R, np.arange(len(x)), x); x *= .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); j = int(s * R); x = x[:N - j]; voice[j:j + len(x)] += x
    for n, t, *g in SFX: x = S[n]() * (g[0] if g else .5); j = int(max(0, t) * R); x = x[:max(0, N - j)]; fx[j:j + len(x)] += x
    k = int(.12 * R); d = 1 - .5 * np.clip(np.convolve(np.abs(voice), np.ones(k) / k, "same") * 22, 0, 1); m = music(END, **MUSIC); f = int(.03 * R); fx[-f:] *= np.linspace(1, 0, f)
    y = np.tanh(voice * 1.25 + fx * .62 * (.25 + .75 * d) + m * .5 * d)
    with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 31000).astype(np.int16).tobytes())
