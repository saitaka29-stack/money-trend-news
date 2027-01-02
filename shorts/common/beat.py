# 漫画ショート用のビート音源（すべて自作）。sound.py の先頭で exec し、LAYERS と NOTES を決めると BGM が差し替わる。
# song(小節数, 楽器ごとの16分音符パターン, 区間ごとに鳴らす楽器)  動画の長さ＝小節数なので、そのままループする
SAW = tuple((k, 1 / k) for k in range(1, 9)); SQ = tuple((k, 1 / k) for k in (1, 3, 5, 7))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def b_kick(): n = int(.32 * R); q = 46 + 120 * np.exp(-np.arange(n) / R / .03); return np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .12) * 1.5
def b_snare(): return .55 * noise(.2, .05) + .5 * tone(190, .2, .05)
def b_clap(): x = noise(.22, .05); x[:int(.03 * R)] *= np.sign(np.sin(np.arange(int(.03 * R)) / R * 2 * np.pi * 50)) * .5 + .5; return .7 * x
def b_snap(): return .35 * tone(2100, .1, .012) + .5 * noise(.1, .012)
def b_hat(): return .16 * noise(.05, .012)
def b_open(): return .16 * noise(.2, .07)
def b_bass(m): x = tone(hz(m), .34, .16, SAW[:5]); return np.convolve(np.tanh(x * 1.6), np.ones(12) / 12, "same") * .7
def b_pluck(m): return tone(hz(m), .4, .11, ((1, 1), (2, .5), (3, .3), (4, .15))) * .3
def b_bell(m): return tone(hz(m), .8, .2, BELL) * .2
def b_lead(m): return tone(hz(m), .22, .1, SQ) * .2
def b_ring(_=0):                                            # 黒電話のベル（16分音符ひとつ分）
    n = int(.13 * R); t = np.arange(n) / R; return (np.sin(2 * np.pi * 1480 * t) + .8 * np.sin(2 * np.pi * 1870 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 27 * t))) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 200) * .12
BK = dict(kick=b_kick, snare=b_snare, clap=b_clap, snap=b_snap, hat=b_hat, open=b_open, bass=b_bass, pluck=b_pluck, bell=b_bell, lead=b_lead, ring=b_ring)
def song(bars, pats, layers):
    """pats: 楽器→16分×n小節の列（打楽器は 1/0、音程のある楽器は音番号かNone）。layers: [(開始秒, 楽器の並び)]"""
    b = np.zeros(N); st = END / bars / 16
    for i in range(bars * 16):
        t = i * st; on = [l for a, l in layers if a <= t + .02][-1].split()
        for k in on:
            v = pats[k][i % len(pats[k])]
            if v is None or v == 0: continue
            add(b, t + (st * .12 if i % 2 else 0), BK[k.split("_")[0]](v) if k.split("_")[0] in ("bass", "pluck", "bell", "lead", "ring") else BK[k](), 1, True)
    m = np.ones(N)                                          # 楽器なしの区間は余韻も消して「無音」を作る
    for (a, l), z in zip(layers, [x[0] for x in layers[1:]] + [END]):
        if not l: m[int(a * R):int(z * R)] = 0
    m = np.convolve(m, np.ones(960) / 960, "same"); b *= m
    return b / np.sqrt(np.mean(b[np.abs(b) > .005] ** 2)) * .17
X4 = [1, 0, 0, 0] * 4; BACK = [0, 0, 0, 0, 1, 0, 0, 0] * 2; HATS = [1, 0, 1, 0] * 4; OFF = [0, 0, 1, 0] * 4
st16 = lambda bars: END / bars / 16
def snap16(t, bars, every=4): s = st16(bars) * every; return round(t / s) * s   # 拍に合わせる
# ---- 200〜202で追加：題材の音を楽器にする（BK["ring"]=… と差し替えて ring 層で鳴らす） ----
def formant(f, amp, v0, n):                                  # f: 各時刻の高さ、v0: 声の色（フォルマント）の動き
    ph = 2 * np.pi * np.cumsum(f) / R; return sum(np.exp(-((f * k - v0) / 520) ** 2) * np.sin(ph * k) + (.25 / k) * np.sin(ph * k) for k in range(1, 11)) * amp
def b_meow(m, d=.26, g=.3):                                  # 「ニャ」
    n = int(d * R); u = np.arange(n) / n; f = hz(m) * (1 + .10 * np.sin(np.pi * np.minimum(1, u * 1.5)) - .14 * u ** 3)
    return formant(f, np.minimum(1, u * 14) * np.minimum(1, (1 - u) * 5), 900 + 1300 * np.sin(np.pi * u), n) * g
def lay(*a):                                                 # 長さの違う音を重ねる
    o = np.zeros(max(map(len, a)))
    for x in a: o[:len(x)] += x
    return o
def b_key(_=0): return lay(.5 * noise(.03, .006), .35 * tone(900 + 500 * rng.random(), .04, .008))   # キーボードの「カタ」
def b_enter(m=72): return lay(.9 * noise(.09, .018), .9 * tone(150, .2, .04), tone(hz(m), .5, .12, BELL) * .22)   # 「ッターン！」
def b_step(_=0): return lay(tone(74, .22, .06, ((1, 1), (2, .5))) * .9, .35 * noise(.08, .02, 5))   # 甲板の足音「ド」
