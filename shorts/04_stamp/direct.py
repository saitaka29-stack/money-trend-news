# スタンプカード：効果音とBGM（絵と字幕は scene.js）。 python3 common/overlay.py 04_stamp W x --audio
CAP = []; BEAT = END / 64
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 3, 1, None, 2, 3], 3)
def draw(im, t): pass
def s_pon(t, hi=0, g=1):                                      # この動画の決め音「ポン！」
    s_thud(t, .55 * g); s_pop(t, 520 + 130 * hi, .5 * g); add(sfx, t, noise(.06, .012, 2), .22 * g)
def s_don(t, g=1): add(sfx, t, tone(55, .9, .25, ((1, 1), (2, .5), (3, .25))) + .6 * noise(.9, .1, 8), .95 * g)
def sound():
    s_pon(BEAT / 2, 0); s_pon(BEAT * 1.5, 1); s_whoosh(BEAT * 1.5 + .12, .3, .3); s_ok(BEAT * 1.5 + .45, .1)
    s_don(S[0] + 2.9); s_whoosh(S[0] + 3.3, .3)
    a = S[1]; s_whoosh(a - .2, .4, .3); s_thud(a + .02); s_whoosh(a + .4, .2, .4); s_whoosh(a + .8, .3, .6); s_thud(a + 1.25); s_thud(a + 1.25 + BEAT)
    a = S[2]; s_whoosh(a - .2, .4, .3); s_pop(a + .75, 420); s_whoosh(a + 1.8, .4, .3); s_pop(a + 2.05, 500); s_pon(a + 3.2, 0); s_pon(a + 3.52, 1)
    a = S[3]; s_thud(a - .02); s_thud(a + .08)
    for i in range(8): s_pop(a + .55 + i * .11, 360 * 2 ** (i / 12 * 1.5), .3); s_tick(a + .55 + i * .11, .15)
    s_don(a + 1.95, .7); s_ok(a + 2.0)
    a = S[4]; s_don(a - .1, .6); s_whoosh(a + .5, .4, .3)
    for i in range(24):
        u = a + .7 + i * .105
        if u < a + 3.0: s_tick(u, .2); add(sfx, u, tone(110, .08, .03), .16)
    s_ng(a + 2.12); s_thud(a + 2.12); s_don(a + 3.12, .7); s_tada(a + 3.15); s_whoosh(a + 4.3, .4, .3)
    for i in range(12): s_tick(a + 4.45 + i * .05, .15)
    a = S[5]; s_don(a - .05, .5); s_pop(a + .05, 700, .35); s_whoosh(a + 1.2, .6, .5); s_don(a + 1.36, .7); s_thud(a + 2.2); s_thud(a + 2.5)
    a = S[6]; s_thud(a - .05, .5); s_whoosh(a + .2, .5, .3); s_don(a + .5, 1.1); s_pon(a + .5)
    e = BEAT / 2; h = math.ceil((a + 1.45) / e) * e; u = h        # 拍に合わせて「ポン！ポン！」をくり返す
    while u + e < END - .3: s_pon(u, 0, .75); s_pon(u + e, 1, .75); s_whoosh(u + e + .1, .16, .25); u += 3 * e
