# 04 関税の返金（漫画版）：音だけ。絵と字幕は scenes.js が描き終えている
CAP = []; JA = W.rstrip("/").endswith("JA")
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, 1, 3, None, 2, 3, 1], 0)
def draw(im, t): pass
def sound():
    q = lambda i, k: S[i] + D[i] * k
    for s in S[1:]: s_whoosh(s - .22, .45, .4); s_thud(s + .02, .3)
    s_whoosh(END - .3, .5, .35)
    for k in range(10): s_tick(.1 + k * .13, .12)
    s_ng(q(0, .74 if JA else .82), .22)
    if JA:
        for k in range(12): s_pop(S[1] + .5 + k * .08, 380 + k * 40, .14)
        s_thud(q(1, .5) + .55, .9); s_tada(q(1, .5) + .6)
    hit, d, m = (q(2, .8), 3, 4) if JA else (q(3, .02), 4, 1)   # 11社が出る時刻、扉の行、「ぼくじゃないの」の行
    for k in range(18): s_pop(q(2, .02) + k * .045, 500 + k * 22, .1)
    s_thud(hit, 1.); s_ng(hit + .1, .22)
    for k in range(int(D[d] * 6)): s_tick(S[d] + k / 6, .1)
    s_ok(q(d, .24 if JA else .35)); s_ok(q(d, .5 if JA else .62)); s_ng(q(m, .5), .25)
    for k in range(3): s_ok(S[5] + .15 + k * .45, .1)
    s_pop(q(5, .6 if JA else .46), 300, .3)
    u = q(6, .2 if JA else .1); s_whoosh(u - .05, 1.3, .9); s_thud(u, .6); s_tada(S[6] + D[6] - .75)
