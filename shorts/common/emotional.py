"""感動系BGM。ピアノの独奏で始まり、後半で弦楽器が重なる（録音素材は使わず、すべて計算で作る）。
direct.py で SCORE = dict(key=移調, chords=[10小節], melody=[10小節], climax=盛り上がる小節) を書くと使われる。"""
import numpy as np
R = 48000
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def piano(m, d, v):
    """倍音ごとに減り方を変えたピアノ。弱く弾くほど丸い音にする"""
    f = hz(m); n = int((d + 1.1) * R); t = np.arange(n) / R; x = np.zeros(n)
    for k in range(1, 13):
        fk = f * k * np.sqrt(1 + .0004 * k * k)
        if fk > 9000: break
        a = k ** -(1.9 - .5 * v) * (1 if k % 7 else .3); dec = 3.2 * (220 / f) ** .5 / (1 + .32 * k)
        for q in (-.35, .35): x += a * .5 * np.sin(2 * np.pi * (fk + q) * t + k) * (.65 * np.exp(-t / dec) + .35 * np.exp(-t / (dec * 3)))
    x *= np.minimum(1, t / .006) * np.minimum(1, np.maximum(0, (d + 1.1 - t) / .9))
    return x * v

def strings(m, d, v, rng):
    """少しずつ音程のちがう5人の弦。ゆっくり入り、ゆっくり消える"""
    f = hz(m); n = int((d + .9) * R); t = np.arange(n) / R; out = np.zeros((2, n))
    for i in range(5):
        fi = f * 2 ** (rng.uniform(-9, 9) / 1200); vib = .0028 * np.sin(2 * np.pi * rng.uniform(4.6, 5.6) * t + rng.uniform(0, 6)) * np.minimum(1, t / .8)
        ph = 2 * np.pi * np.cumsum(fi * (1 + vib)) / R; s = np.zeros(n)
        for k in range(1, 11):
            if fi * k > 7500: break
            s += np.sin(k * ph + rng.uniform(0, 6)) / k / (1 + (fi * k / 2100) ** 2)
        p = i / 4; out[0] += s * np.cos(p * np.pi / 2); out[1] += s * np.sin(p * np.pi / 2)
    e = np.minimum(1, t / .5) ** 1.5 * np.minimum(1, np.maximum(0, (d + .9 - t) / .9))
    return out * e * v * .3

def score(END, key, chords, melody, climax):
    rng = np.random.default_rng(7); N = int(END * R); L = np.zeros((2, N + 6 * R)); bar = END / 10; b = bar / 4
    def put(t, x, g=1., pan=.5):
        i = max(0, int(t * R)); x = x if x.ndim == 2 else np.stack([x * np.cos(pan * np.pi / 2), x * np.sin(pan * np.pi / 2)]) * 1.3
        x = x[:, :L.shape[1] - i]; L[:, i:i + x.shape[1]] += x * g
    for i, ch in enumerate(chords):
        parts = ch if isinstance(ch[0], (list, tuple)) else [ch]; w = 4 / len(parts); q = i - climax
        lev = .5 if i < 2 else .6 if q < -1 else .75 if q < 0 else 1.
        if i == 9: lev = .7
        for j, c in enumerate(parts):
            t0 = i * bar + j * w * b; bass, top = c[0] + key, [x + key for x in c[1:]]
            put(t0, piano(bass, w * b, .55 * lev), .34, .35)
            if q >= 0: put(t0, piano(bass - 12, w * b, .6 * lev), .32, .35)
            ar = [top[0], top[1], top[2], top[1] + 12, top[2], top[1], top[2], top[1]]     # 分散和音
            for k in range(int(w * 2)):
                if i == 9 and k > 4: break
                put(t0 + (k * .5) * b + rng.uniform(0, .012), piano(ar[k] , b * .9, .42 * lev * rng.uniform(.85, 1.05)), .30, .42)
            if i >= 3:                                                # 弦の和音（小節ごとに厚く）
                g = {3: .10, 4: .15, 5: .2}.get(i, .34 if i < 9 else .24)
                if q == -1: g = .24
                put(t0 - .12, strings(bass, w * b, 1, rng), g)
                for x in top: put(t0 - .12, strings(x, w * b, 1, rng), g * .62)
        for (at, d, m) in melody[i]:
            if at * b + i * bar > END - .4: continue
            put(i * bar + at * b, piano(m + key, d * b, .8 * (lev * .5 + .5)), .62, .56)
            if q >= 0:
                put(i * bar + at * b, piano(m + key + 12, d * b, .4), .28, .62); put(i * bar + at * b - .08, strings(m + key, d * b, 1, rng), .40 if i < 9 else .25)
        if q == 0:                                                   # 盛り上がりの直前に、風のようなふくらみ
            n = int(1.6 * R); s = np.convolve(rng.standard_normal(n), np.ones(9) / 9, "same") * (np.arange(n) / n) ** 3; put(i * bar - 1.6, s, .16)
            put(i * bar, piano(24 + key, 3, .9), .5)
    n = int(2.6 * R); t = np.arange(n) / R; wet = np.zeros_like(L); size = 1 << int(np.ceil(np.log2(L.shape[1] + n)))
    for c in (0, 1):                                                  # ホールの響き
        ir = rng.standard_normal(n) * np.exp(-t / .55) * np.minimum(1, t / .02); ir = np.convolve(ir, np.ones(5) / 5, "same"); ir /= np.sqrt((ir ** 2).sum())
        wet[c] = np.fft.irfft(np.fft.rfft(L[c], size) * np.fft.rfft(ir, size), size)[:L.shape[1]]
    out = (L + wet * .42)[:, :N]; f = int(.7 * R); out[:, -f:] *= np.linspace(1, 0, f) ** 1.2
    return out / np.abs(out).max()
