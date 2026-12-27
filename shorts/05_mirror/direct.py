# エレベーターの鏡：効果音とBGM（絵と字幕は scene.js）
CAP = []; BEAT = END / 64; HM = BEAT * 1.5
MUSIC = ([(60, 63, 67, 72), (56, 60, 63, 68), (58, 62, 65, 70), (55, 59, 62, 67)], [0, 3, 2, None, 1, 3, None, 2], 2)
def draw(im, t): pass
def s_don(t, g=1): add(sfx, t, tone(55, .9, .25, ((1, 1), (2, .5), (3, .25))) + .6 * noise(.9, .1, 8), .95 * g)
def s_kiri(t, g=1): s_whoosh(t - .1, .25 * g, .2); [add(sfx, t + k * .045, tone(f, .8, .22, BELL), .17 * g) for k, f in enumerate((1568, 2093, 3136))]   # 決め音「キリッ!」
def s_clock(t, k, g=.4): add(sfx, t, tone(1900 if k % 2 else 1450, .06, .012, MAR) + .5 * noise(.06, .006), g)
def s_boil(t, d, g=.2): add(sfx, t, np.convolve(rng.standard_normal(int(d * R)), np.ones(60) / 60, "same") * (1 + .7 * np.sin(np.arange(int(d * R)) / R * 60)) * np.minimum(1, np.arange(int(d * R))[::-1] / 2000), g * 4)
def sound():
    s_boil(0, HM, .25); s_pop(BEAT * .5, 300, .4); s_whoosh(HM - .25, .5, .3); s_don(HM); s_kiri(HM + .2, .8); s_kiri(HM + .7)
    a = S[1]; s_whoosh(a - .2, .4, .3)
    for i in range(4): s_pop(a + .1 + i * BEAT * .75, 300 + 50 * i, .45)
    s_thud(a + 1.12)
    for i in range(26): add(sfx, a + 1.35 + i * .055, noise(.07, .015, 3), .3)
    a = S[2]; s_whoosh(a - .2, .4, .3); s_whoosh(a + .1, .6, 1.5); s_boil(a, 1.6, .22); s_pop(a + .55, 520, .4); s_don(a + 1.75, 1.1); s_ng(a + 2.05, .22)
    a = S[3]; s_thud(a - .1); s_don(a + .85, .6); s_kiri(a + .95)
    for i in range(3): s_whoosh(a + 2.05 + i * BEAT, .35, .25); s_kiri(a + 2.33 + i * BEAT, .8)
    a = S[4]; s_thud(a - .02); s_thud(a + .08); s_don(a + .45, .5)
    t = math.ceil((a - .1) / BEAT); [s_clock(k * BEAT, k) for k in range(t, int((S[4] + D[4]) / BEAT))]
    s_boil(a + 1.25, .7, .3); add(sfx, a + 1.95, np.sin(2 * np.pi * np.cumsum(np.geomspace(700, 160, int(.6 * R))) / R) * env(int(.6 * R), .3), .25); s_whoosh(a + 1.9, .35, .6)
    a = S[5]; [s_clock(k * BEAT / 2, k, .5) for k in range(math.ceil(a / BEAT * 2), int((a + .95) / BEAT * 2))]
    s_ng(a + .95); s_don(a + 1.4, .7)
    a = S[6]; s_thud(a - .05); s_whoosh(a + 1.0, .5, .3); s_don(a + 1.2); s_kiri(a + 1.32, .9)
    u = math.ceil((a + 2.4) / BEAT) * BEAT                      # 拍に合わせて「キリッ!」をくり返す
    while u < END - .3: s_kiri(u, .95); s_thud(u, .4); s_whoosh(u + BEAT * .7, .25, .25); s_boil(u + BEAT * 1.1, BEAT * .8, .13); u += 2 * BEAT
