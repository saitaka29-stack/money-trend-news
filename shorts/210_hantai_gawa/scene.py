# 国じゅうの車が、同じ朝に反対側へ（2D漫画）。差し色は青と黄
import os; exec(open("common/inkcars.py").read())
BL, BL2 = 0xFF1F6FD6, 0xFF3F8BEA
def sven(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="part", hc=YE, top="suit", tc=BL, tie=YE, legs=BK), **q})
def girl(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="bob", hc=YE, top="tee", tc=RE), **q})
def hook(c, u, t):
    j = shake(u, 0, 26, .6)
    with at(c, 540 + j[0], 960 + j[1], 1.12): c.translate(-540, -960); road2(c, t, 0, 0, e="shock")
    for s in (0, 1):
        for i in range(4): y = 190 + i * 430 + (215 if s else 0); [line(c, [((375, 705)[s] + a, y + (150, -150)[s]), ((375, 705)[s] + a, y + (260, -260)[s])], 13) for a in (-58, 58)]
    title(c, ["車が全部", "反対側へ!?"], t, -.3, 260, 178, (WH, YE), -5); sfx(c, "キキーッ!", 540, 1180, 210, t, -.2, -7, RE, jit=10)
def nation(c, u, t):
    c.drawColor(BL); ht(c, "up", 20, BL2, .2, .9); g = rnd(5)
    for i in range(6):
        for s in range(5): x = 110 + s * 215; up = s % 2; cartop(c, x, (i * 360 + s * 130 + (-1 if up else 1) * t * 420) % 2160 - 180, .8, 0 if up else 180, COLS[(i + s * 2) % 6], "normal", t + i)
    title(c, ["国じゅう"], t, p(0, 1), 420, 220, (YE,), -6)
def switch(c, u, t):
    k = ease(u, .22, .55); j = shake(u, .25, 20, .6)
    with at(c, 540 + j[0], 960 + j[1], .92): c.translate(-540, -960); road2(c, t, k, 0, e="shock" if u < 1 else "happy", n=6)
    sfx(c, "ズザザッ!!", 540, 330, 210, t, p(0, 2) + .25, -7, YE, jit=10)
def flag(c, x, y, w, h, t):
    c.save(); c.clipPath(box(x, y, w, h)); c.drawRect(skia.Rect(x, y, x + w, y + h), P(BL)); c.drawRect(skia.Rect(x + w * .3, y, x + w * .44, y + h), P(YE)); c.drawRect(skia.Rect(x, y + h * .4, x + w, y + h * .6), P(YE)); c.restore(); c.drawPath(box(x, y, w, h), P(BK, 11))
def year(c, u, t):
    ht(c, "up", 20, GY, 0, .8); cloud(c, 190, 640 - 10 * u, 1.); cloud(c, 900, 560 + 8 * u, .9)
    for i, (x, h, q) in enumerate(((60, 420, RE), (290, 560, YE), (520, 470, OR), (750, 600, WH), (970, 440, TE))): ink(c, poly([(x - 110, 1400), (x - 110, 1180 - h), (x, 1080 - h), (x + 110, 1180 - h), (x + 110, 1400)]), q, 10, (-30, 0)); [ink(c, box(x - 62 + 74 * (a % 2), 1230 - h + 120 * (a // 2), 46, 70, 4), 0xFFCFE9FF, 6) for a in range(6)]
    ink(c, box(-50, 1290, 1200, 900), 0xFFE7E4EC, 12); [c.drawRect(skia.Rect(x - 80, 1640, x + 80, 1664), P(BK)) for x in (150, 540, 930)]
    carfront(c, 330 + 200 * u, 1190, 1.05, 2 * sin(t * 12), RE, t=t); z = slam(u, 0)
    with at(c, 540, 300, z, -5): ink(c, box(-340, -135, 680, 270, 16), YE, 14); text(c, "1967年", 0, 4, 150, BK)
def swe(c, u, t): rays(c, 540, 800, BL, BL2, t, 18, .4); dx, dy = shake(u, 0, 20); flag(c, 130 + dx, 420 + dy, 820, 540, t); sven(c, 540, 1040, .95, t, e="happy", m="open", leg=False, lh=(-150, 20), rh=(150, 20), lk="open", rk="open"); title(c, ["スウェーデン"], t, p(1, 1), 260, 150, (WH,), -4)
def sign(c, u, t, d, s_, col, kk):
    c.drawColor(WH); ht(c, "edge", 20, col, .1, 1.); focus(c, t, 540, 800, 560, BK, 80); z = kk; line(c, [(540, 900), (540, 1900)], 60); line(c, [(540, 900), (540, 1900)], 38, GY)
    with at(c, 540, 780, max(.06, abs(z)), 0, 1): ink(c, oval(0, 0, 370), WH, 12); ink(c, oval(0, 0, 340), col, 10); arrow(c, 0, 0, 1.45, d, WH)
    title(c, [s_], t, p(1, 2) if d < 0 else p(1, 3), 250, 190, (WH,), -5)
def left(c, u, t): sign(c, u, t, -1, "左側通行", RE, slam(u, 0, .15))
def right(c, u, t): sign(c, u, t, 1, "右側通行", BL, cos(pi * (1 - cl(u / .25)) * 2.5) if u < .25 else 1)
def few(c, u, t):
    w = lambda i, s: ease(u, .25 + .1 * i, .35) if (i * 2 + s) % 3 == 0 else 0.
    road2(c, t, 0, 0, e="shock" if u > .6 else "normal", half=w); title(c, ["少しずつ", "変えたら…"], t, p(2) + .1, 250, 165, (WH, WH), -4)
def crash(c, u, t):
    rays(c, 540, 860, RE, 0xFFFF6060, t, 18, .4); focus(c, t, 540, 860, 430, BK, 120); d = 210 + 300 * (1 - cl(u / .12)) ; q = shake(u, .1, 40, .6)
    carfront(c, 540 - d + q[0], 940 + q[1], 1.15, -14, YE, "shock", "shock", t); carfront(c, 540 + d + q[0], 940 - q[1], 1.15, 14, TE, "shock", "shock", t); u > .1 and boom(c, 540, 820, 250, u, .1); title(c, ["ガッシャーン!"], t, p(2, 1) + .1, 300, 170, (YE,), -7); note(c, "※もしもの想像図です", 1310)
def idea(c, u, t): rays(c, 540, 700, YE, 0xFFFFE66E, t, 18, .6); sven(c, 540, 850, 1.8, t, e="star", m="open", rh=(150, -60), rk="point"); title(c, ["だから！"], t, p(3), 270, 220, (RE,), -5)
def mic(c, x, y, k=1, r=0):
    with at(c, x, y, k, r): ink(c, box(-17, 0, 34, 130, 10), BK, 6); ink(c, oval(0, -20, 40), GY, 8)
def song(c, u, t):
    rays(c, 540, 820, 0xFF7B3FE4, 0xFF9560F0, t * 2, 18, .7); b = abs(sin(t * 2 * pi * 1.07)); girl(c, 540, 760 - 24 * b, 1.55, t, rot=7 * sin(t * 6.7), e="happy", m="open", talk=True, lh=(-40, 130), rh=(200, -50), rk="open"); mic(c, 468, 905 - 24 * b, 1.3, 12)
    [note8(c, (120, 900, 200, 980, 90, 850)[i], 1000 - ((t * 330 + i * 210) % 800), 1.3, 14 * sin(t * 5 + i), [YE, RE, WH, TE][i % 4] if i % 4 != 2 else BK) for i in range(6)]; crowd(c, t, 1230, 6, .5, 5); title(c, ["右へ〜♪ 右へ〜♪"], t, p(3, 1) + .1, 240, 120, (YE,), -4)
def milk(c, x, y, k, r):
    with at(c, x, y, k, r): ink(c, poly([(-90, -90), (-50, -170), (50, -170), (90, -90), (90, 150), (-90, 150)]), WH, 9, (-22, 0)); ink(c, box(-50, -205, 100, 38, 4), WH, 8); line(c, [(-90, -90), (90, -90)], 8); arrow(c, 0, 30, .36, 1, BL, 16); text(c, "牛乳", 0, 118, 46, BK)
def pants(c, x, y, k, r):
    with at(c, x, y, k, r): ink(c, poly([(-140, -90), (140, -90), (150, 30), (60, 90), (0, 40), (-60, 90), (-150, 30)]), YE, 9, (-20, -10)); line(c, [(-140, -58), (140, -58)], 7); arrow(c, 0, -10, .28, 1, BL, 18)
def poster(c, x, y, k, r):
    with at(c, x, y, k, r): ink(c, box(-120, -160, 240, 320, 4), BL, 9); text(c, "右へ！", 0, -95, 70, WH, 12); arrow(c, 0, 45, .58, 1, YE)
def goods(c, u, t):
    rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .5); L = [(poster, 250, 480, 1.25, -8), (milk, 800, 520, 1.3, 9), (pants, 290, 1000, 1.25, 7), (poster, 810, 1010, 1.25, -6), (milk, 540, 790, 1.15, -5)]
    for i, (f, x, y, k, r) in enumerate(L): z = slam(u, .05 + i * .17, .14); z and f(c, x, y, k * z, r + 3 * sin(t * 7 + i))
    title(c, ["右へ! 右へ! 右へ!"], t, p(3, 2) + .1, 230, 110, (RE,), -3); note(c, "※牛乳パックや下着にもマークが入った", 1300)
def night(c, u, t):
    road2(c, t, 0, 0, e="closed", night=True); ink(c, oval(880, 330, 90), YE, 9, (-24, 10)); g = rnd(4); [text(c, "Z", x + 20 * sin(t * 3 + y), y - 40 * ((t + x / 300) % 1), 90, WH, 18, f="R") for x, y in ((470, 420), (800, 720), (470, 860), (800, 1150))]
    title(c, ["全車 ストップ"], t, p(4, 1), 250, 140, (YE,), -4) if t >= p(4, 1) else None
def five(c, u, t):
    c.drawColor(0xFF15123A); ht(c, "down", 22, 0xFF5A4BC0, 0, .8); m = 59 + cl((u - .25) / .12); z = 1 + .12 * u; clock(c, 540, 800, 400 * z, 4, m if m < 60 else 60, WH, t); title(c, ["朝5時"], t, p(4, 2), 270, 200, (YE,), -4)
def go(c, u, t):
    k = ease(u, .03, .42); j = shake(u, .05, 34, .7)
    with at(c, 540 + j[0], 960 + j[1], 1): c.translate(-540, -960); road2(c, t, k, 0, e="happy" if u > .5 else "shock", n=5)
    speed(c, t, 180, BK, 34, 4200, 420); title(c, ["全員 右へ!!"], t, p(4, 3), 300, 200, (YE,), -6); u > .55 and sfx(c, "ピタッ!", 540, 1150, 220, t, p(4, 3) + .55, -6, WH)
def calm(c, u, t):
    c.drawColor(0xFF9BD8FF); ht(c, "down", 20, WH, 0, .9); cloud(c, 190, 330, 1.1); cloud(c, 880, 420, .9); ink(c, box(-50, 1180, 1200, 900), 0xFFE7E4EC, 12); ink(c, oval(540, 2400, 1, 1), WH, 0)
    for i, (x, q) in enumerate(((240, YE), (840, RE))): carfront(c, x, 1120 - 12 * abs(sin(t * 7 + i)), 1.1, 0, q, "normal", "open", t)
    girl(c, 410, 720, 1.05, t, e="happy", m="open", leg=False, lh=(-150, -50), rh=(140, -60), lk="open", rk="open"); sven(c, 690, 700, 1.05, t, e="happy", m="open", leg=False, lh=(-140, -60), rh=(150, -50), lk="open", rk="open"); title(c, ["あれ、平和!?"], t, p(5) + .1, 270, 160, (WH,), -4)
def graph(c, u, t):
    c.drawColor(WH); ht(c, "up", 20, YE, 0, .7); line(c, [(110, 1230), (970, 1230)], 14); a = out(u, .05, .4); b = out(u, p(5, 2) - p(5, 1) - .1, .45)
    lo, hi = 130 * 3.5, 198 * 3.5; ink(c, box(200, 1230 - hi * a, 270, hi * a), GY, 11, (-34, 0)); ink(c, box(610, 1230 - 125 * 3.5 * b, 270, 125 * 3.5 * b), BL, 11, (-34, 0)); line(c, [(200, 1230 - lo * a), (470, 1230 - lo * a)], 8)
    a > .9 and (text(c, "130〜198件", 335, 470, 80, WH, 24), text(c, "いつもの月曜", 335, 1275, 54, BK, f="M")); text(c, "翌日", 745, 1275, 54, BK, f="M"); b > .9 and text(c, "125件", 745, 720, 130, YE, 36, st2=16)
    title(c, ["事故の数"], t, p(5, 1), 260, 150, (WH,), -4)
    ink(c, box(0, 1310, W, 50), WH, 0); text(c, "※数週間〜数年で、元の水準に戻ったとされます", 540, 1335, 36, BK, f="M")
def lever(c, x, y, a):
    ink(c, box(x - 170, y, 340, 150, 14), GY, 11, (-30, 0)); ex, ey = x + 360 * sin(a), y - 360 * cos(a); line(c, [(x, y + 10), (ex, ey)], 52); line(c, [(x, y + 10), (ex, ey)], 30, GY); ink(c, oval(ex, ey, 58), RE, 10); return ex, ey
def big(c, u, t):
    rays(c, 540, 900, 0xFF1B1630, 0xFF33295E, t, 18, .3); ex, ey = lever(c, 640, 1130, -.5); sven(c, 270, 800, 1.25, t, e="normal", m="grin", b=.8, look=.8, rh=((ex - 270) / 1.25, (ey - 800) / 1.25), lh=(-120, 240)); title(c, ["大きな変更は"], t, p(6), 250, 145, (WH,), -4)
def tell(c, u, t):
    rays(c, 540, 1000, OR, 0xFFFFA544, t, 18, .5); sven(c, 300, 860, 1.5, t, e="happy", m="open", b=.5, look=.8, talk=True, leg=False, rh=(150, 120))
    with at(c, 560, 1000, 1.25, -12 + 3 * sin(t * 30)): ink(c, poly([(-60, -36), (150, -130), (150, 130), (-60, 36)]), YE, 10, (-14, -20)); ink(c, oval(150, 0, 30, 130), WH, 9)
    for i in range(3): q = skia.Path(); q.addArc(skia.Rect(620 - i * 30 - 130, 960 - 150 - i * 90, 900 + i * 90, 960 + 150 + i * 90), -50, 76); c.drawPath(q, P(BK, 24)); c.drawPath(q, P(WH, 12))
    crowd(c, t, 1260, 6, .5, 3, "normal", "o", False); title(c, ["全員に!!"], t, p(6, 1), 280, 210, (WH,), -6)
def pull(c, u, t):
    if u < .36:
        rays(c, 540, 900, YE, 0xFFFFE66E, t, 18, .5); a = -.9 + 1.2 * cl(u / .14); j = shake(u, .1, 34); ex, ey = lever(c, 540 + j[0], 1130 + j[1], a); sven(c, 330, 800, 1.25, t, e="star", m="open", b=.9, look=.8, rh=((ex - 330) / 1.25, (ey - 800) / 1.25)); sfx(c, "ガコン!", 540, 290, 240, t, p(6, 2) + .08, -7, RE)
    else:
        v = u - .36; k = ease(v, 0, .35); j = shake(v, .05, 34, .6)
        with at(c, 540 + j[0], 960 + j[1], 1): c.translate(-540, -960); road2(c, t, k, 0, e="happy", n=5)
        title(c, ["一気に!!"], t, p(6, 2) + .4, 300, 240, (YE,), -6)
def loop_(c, u, t): hook(c, 9, 0); speed(c, t, 90, WH, 40, 4000)
SHOTS = [(0, hook), (p(0, 1), nation), (p(0, 2), switch), (p(1), year), (p(1, 1), swe), (p(1, 2), left), (p(1, 3), right), (p(2), few), (p(2, 1), crash), (p(3), idea), (p(3, 1), song), (p(3, 2), goods), (p(4), night), (p(4, 2), five), (p(4, 3), go), (p(5), calm), (p(5, 1), graph), (p(6), big), (p(6, 1), tell), (p(6, 2), pull), (END - .25, loop_)]
CAPS = [(0, "ある朝"), (p(0, 1), "[国じゅうの車]が"), (p(0, 2), "いっせいに/道の[反対側]へ移った"), (p(1), "1967年の"), (p(1, 1), "スウェーデン"), (p(1, 2), "左側通行を"), (p(1, 3), "[右側通行]に変えた日"), (p(2), "少しずつ変えたら"), (p(2, 1), "[正面衝突]してしまう"), (p(3), "だから"), (p(3, 1), "[覚えやすい歌]まで作って"), (p(3, 2), "何度も知らせた"), (p(4), "当日は"), (p(4, 1), "夜中から[車を止め]"), (p(4, 2), "朝5時"), (p(4, 3), "[全員で右へ]"), (p(5), "大混乱は起きず"), (p(5, 1), "翌日の事故は"), (p(5, 2), "[いつもより少ない]くらい"), (p(6), "大きな変更は"), (p(6, 1), "[全員に知らせて]"), (p(6, 2), "[一気に変える]んです"), (END - .25, "")]
MUSIC = dict(bpm=132, root=69, style="phonk", chords=[0, 0, -4, -2], drop=p(0, 2) + .2, stop=[(p(2, 1) - .12, p(2, 1) + .55), (p(4, 2) - .05, p(4, 3))], lead=[0, None, None, 7, None, None, 3, None, 5, None, 3, None, 0, None, None, None, 0, None, None, 7, None, None, 10, None, 8, None, 7, None, 3, None, 5, None])
ST = END / round(END * 132 / 240) / 16
def hk(a, b, pat): return [(n, k * ST, .2) for k in range(int(END / ST)) if a <= k * ST < b and (n := pat.get(k % 32))]
SFX = [("skid", 0, .75), ("honk2", .12, .5), ("riser", p(0, 2) - .9, .4), ("skid", p(0, 2) + .15, .55), ("bigdon", p(0, 2) + .25, .9), ("stamp", p(1), .7), ("tada", p(1, 1), .4), ("don", p(1, 2), .6), ("swish", p(1, 3), .7), ("ding", p(1, 3) + .25, .5), ("gloom", p(2) + .2, .5), ("skid", p(2, 1) - .5, .55), ("crash", p(2, 1) + .08, 1.), ("ding", p(3), .6), ("tune", p(3, 1), .5), ("cheer", p(3, 1) + .5, .3)] + [("stamp", p(3, 2) + .05 + i * .17, .5) for i in range(5)] + [("honk", p(4) + .1, .3), ("down", p(4, 1), .5), ("clock", p(4, 2) + .02, .9), ("clock", p(4, 2) + .3, .9), ("bigdon", p(4, 3), 1.), ("skid", p(4, 3) + .02, .55), ("honk2", p(4, 3) + .6, .35), ("cheer", p(5), .4), ("boing", p(5) + .1, .35), ("roll", p(5, 1) + .05, .4), ("don", p(5, 2) + .1, .6), ("cash", p(5, 2) + .3, .35), ("vine", p(6), .7), ("don", p(6, 1), .6), ("honk", p(6, 1) + .15, .3), ("riser", p(6, 2) - .9, .4), ("clang", p(6, 2) + .1, .7), ("bigdon", p(6, 2) + .36, 1.), ("skid", p(6, 2) + .38, .5), ("honk2", p(6, 2) + .85, .35), ("whoosh", END - .4, .5)] + hk(p(1), p(2) - .2, {0: "honk", 3: "honk", 6: "hi", 16: "honk", 19: "honk", 22: "hi"}) + hk(p(5), p(6), {0: "honk", 3: "honk", 6: "hi", 16: "honk", 19: "honk", 22: "hi"})
