# 日英共通：ラベルと音。文字は direct.py の LB から（common/overlay.py の中で実行される）
E8 = END / 128; SFXDUCK = .58
def draw(im, t):
    if t < S[1] - .15 or t > EV["burst"]:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 210), LB["t1"], LB["s1"], k); text(im, (540, 370), LB["t2"], LB["s2"], k)
    if t > EV["burst"]: return
    a, b = EV["cm"][0], EV["out"]
    if S[1] + .1 < t < S[2] - .15: tag(im, (540, 250), LB["exp"], 60, pop(t, S[1] + .1), "#3A86FF")
    if EV["inn"] + .4 < t < b:
        for n, c in (("mine", "#FF3D7F"), ("other", "#5B6475")):
            x, y = anchor(n, t); tag(im, (x, y + LB["dy"]), LB[n], LB["sz"], pop(t, EV["inn"] + .4), c)
    if a - .1 < t < S[3] - .1: tag(im, (540, 250), LB["pay"], 58, pop(t, a - .1), "#FFB400", DK); text(im, (540, 345), LB["img"], 36)
    if EV["same"] < t < EV["eff"][0] - .1: text(im, (540, 270), LB["same"], 120, pop(t, EV["same"]))
    if EV["eff"][0] < t < b: tag(im, (540, 270), LB["eff"], 88, pop(t, EV["eff"][0]), "#FF3D7F")
    if EV["drop"] + .1 < t < S[5] - .1: tag(im, (540, 270), LB["bad"], 88, pop(t, EV["drop"] + .1), RE)
    if S[5] + .1 < t < S[6] - .1:                                   # 完成までのゲージ
        n = sum(t >= h for h in EV["h5"]); v = .4 + .2 * n; done = n == 3
        d = ImageDraw.Draw(im); d.rounded_rectangle((170, 330, 910, 400), 35, fill=DK, outline=WH, width=6)
        d.rounded_rectangle((182, 342, 182 + 716 * v, 388), 23, fill=GR if done else YE)
        text(im, (540, 235), LB["done"] if done else f"{round(v * 100)}%", 118 if done else 92, pop(t, EV["h5"][n - 1]) if n else 1)
    if EV["love"] < t < EV["burst"]: text(im, (540, 270), LB["love"], LB["sl"], pop(t, EV["love"]))

# ---------- 音：木を打つ音がそのままリズムになる ----------
def wood(f, dec=.045):
    n = int(.25 * R); x = tone(f, .25, dec, ((1, 1), (2.42, .55), (4.3, .25))); x += .7 * tone(f * .32, .25, .06); c = noise(.25, .004); return x + 1.2 * c
def s_knock(t, g=.55, f=430):
    add(sfx, t, wood(f), g); add(sfx, t, tone(2890, .3, .05, ((1, 1), (1.51, .6), (2.7, .3))), g * .13)      # 木＋金づちの響き
def s_coin(t, f, g=.13): add(sfx, t, tone(f, .3, .06, BELL), g); add(sfx, t + .045, tone(f * 1.5, .35, .09, BELL), g)
def slide(t, d, a, b, g):
    n = int(d * R); w = np.geomspace(a, b, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(w) / R) * np.sin(np.pi * np.arange(n) / n) ** .5, g)
def s_whoosh(t, g=.5, d=.5):
    """雑音の風切り音は息づかいに聞こえるので、木琴を軽くすべらせる音にする"""
    for k, f in enumerate((523, 659, 784, 1047, 1319)): add(sfx, t + k * d * .13, tone(f, .3, .06, MAR), g * .22)
def sound():
    for k, h in enumerate(EV["h0"]): s_knock(h, (.75, .85, 1.15)[k], (380, 430, 520)[k])
    add(sfx, 0, wood(330), .6); s_thud(EV["h0"][2], .45); s_ok(EV["h0"][2] + .1, .12)
    s_whoosh(S[1] - .15, .6, .5)
    for k in range(4): s_knock(S[1] + .22 + k * .06, .2, 260 + 30 * k)
    for k, h in enumerate(EV["h1"]): s_knock(h, .8, 370 + 45 * k)
    s_ok(EV["h1"][-1] + .1, .2); s_whoosh(EV["inn"], .5, .5)
    PEN = (784, 880, 988, 1175, 1319, 1568, 1760, 1976)
    for k, h in enumerate(EV["cm"]): s_coin(h, PEN[k], .15)
    s_pop(EV["cm"][-1] + E8, 700, .35)
    for k in (0, 1): s_pop(EV["same"] + k * .13, 520 + k * 130, .4)
    for k, h in enumerate(EV["eff"]): s_knock(h, .8, 430 + 50 * k)
    s_whoosh(EV["out"], .5, .5)
    slide(EV["drop"], .35, 600, 190, .16); s_thud(EV["drop"] + .33, .6); s_knock(EV["drop"] + .33, .5, 230)
    s_thud(EV["dr2"] + .33, .45); s_knock(EV["dr2"] + .33, .5, 200)
    for k in range(8): s_coin(EV["drain"] + k * .08, PEN[7 - k] * .5, .08)
    s_ng(EV["drain"] + .75, .25)
    for k, h in enumerate(EV["h5"]): s_knock(h, .85 + .15 * k, 400 + 70 * k)
    s_tada(EV["done"] + .08, .2); s_thud(EV["done"], .8); s_whoosh(EV["done"] + .05, .4, .7)
    for k in range(5): s_pop(EV["love"] + .1 + k * 2 * E8, 480 + 60 * k, .16)
    s_whoosh(EV["burst"], .6, .45); s_pop(EV["burst"], 300, .4)

def music(chords, pat, root):
    """場面で楽器が増減する。1拍の刻みは打つ音と同じ E8"""
    mel, low, per = np.zeros(N), np.zeros(N), np.zeros(N); mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)
    for b in range(16):
        c = chords[b % 4]; t0 = b * 8 * E8
        for k, p in enumerate(pat):
            if p is not None: add(mel, t0 + k * E8, tone(mid(c[p] + 12), .5, .12, MAR), .17, True)
            add(per, t0 + k * E8, noise(.05, .012), .03 if k % 2 else .014, True)
        for k in (0, 3, 6): add(low, t0 + k * E8, tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .2))), .3, True)
        for k, f, g in ((2, 520, .1), (5, 640, .06), (6, 520, .1), (7, 700, .05)): add(per, t0 + k * E8, wood(f, .03), g, True)
        for k in (0, 4): add(per, t0 + k * E8, tone(68, .3, .08), .3, True)
    def auto(p):                                                    # (時刻, 音量) の階段を、なめらかに
        g = np.zeros(N)
        for u, v in p: g[int(max(0, u) * R):] = v
        k = int(.03 * R); return np.convolve(g, np.ones(k) / k, "same")
    e = EV; quiet = [(e["same"] - .12, 0), (e["eff"][0], 1), (e["drop"], 0)]
    out = mel * auto([(0, 0), (e["h0"][2], .8), (S[1] - .1, 0), (e["inn"], 1)] + quiet + [(e["done"], 1.15), (e["burst"], 0)])
    out += low * auto([(0, 0), (e["h0"][2], 1), (e["inn"], 1)] + quiet + [(e["done"], 1), (e["burst"], 0)])
    out += per * auto([(0, 0), (e["h0"][2], 1)] + quiet + [(e["h5"][0], 1), (e["burst"], 0)])
    n = int((e["h5"][0] - e["drop"]) * R); x = np.arange(n) / R                                          # 未完成の場面：低い持続音だけ
    add(out, e["drop"], sum(np.sin(2 * np.pi * f * x) for f in (110, 130.8, 164.8)) * np.minimum(1, x / .4) * np.minimum(1, (n / R - x) / .3), .05)
    return out
