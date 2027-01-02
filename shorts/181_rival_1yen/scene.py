# ライバル店に行くと1円バーガー（2D漫画）。店名とロゴは出さない。赤=ライバル、だいだい=自分の店
def me(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="spiky", top="apron", tc=WH, tie=OR, hat=visor(OR)), **q})
def riv(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="part", top="suit", tc=BK, tie=RE, stache=True), **q})
def guest(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="bob", top="tee", tc=YE), **q})
def yen(c, t=0): c.drawColor(YE); text(c, "約", 0, -130, 70, BK); text(c, "1円", 0, -30, 120, RE, 22, WH); burger(c, 0, 110, .68, 0, t, "happy")
def hook(c, u, t):
    rays(c, 560, 760, RE, 0xFFFF6060, t, 18, .3); shop(c, 760, 930, 1.35, RE, "ライバル店", t); z = 1 + .15 * ease(u, 0, 1.5); phone(c, 330, 960, 1.35 * z, -10 + 3 * sin(t * 20) * (u < .5), YE, lambda c: yen(c, t)); [glint(c, x, y, r, .6 + .5 * abs(sin(t * 6 + x))) for x, y, r in ((120, 620, 80), (540, 680, 60), (560, 1250, 70))]
    title(c, ["近づくだけで", "約1円!?"], t, -.3, 235, 170, (WH, YE), -5)
def one(c, u, t):
    rays(c, 540, 760, YE, 0xFFFFE66E, t, 18, .5); focus(c, t, 540, 800, 520, BK, 100); dx, dy = shake(t, p(0, 1), 26); burger(c, 540 + dx, 850 + dy, 2.9 * slam(u, 0, .15), 4 * sin(t * 5), t, "star" if u > 1 else "happy")
    title(c, ["約1円!!"], t, p(0, 1) + .03, 330, 270, (RE,), -7)
def year(c, u, t):
    ht(c, "up", 20, GY, 0, .8); cloud(c, 190, 560 - 8 * u, 1); cloud(c, 900, 500 + 8 * u, .8); shop(c, 640, 1000, 1.5, OR, "うちの店", t); me(c, 220, 880, .95, t, e="normal", m="smile", look=.5, rh=(150, 80), rk="open")
    with at(c, 540, 260, slam(u, 0), -5): ink(c, box(-330, -125, 660, 250, 16), YE, 14); text(c, "2018年", 0, 4, 140, BK)
def real(c, u, t):
    rays(c, 540, 900, OR, 0xFFFFA544, t, 18, .4); focus(c, t, 540, 860, 540, BK, 90); dx, dy = shake(t, p(1, 2), 22); me(c, 400 + dx, 900 + dy, 1.75, t, e="smirk", m="grin", b=.9, look=.6, rh=(160, 60), rk="thumb"); say(c, "実話|です！", 850, 520, 96, t, p(1, 2) + .05, (590, 860), "shout", YE)
US = [(70, 470), (230, 450), (420, 470), (600, 480), (690, 520), (770, 570), (850, 520), (960, 440), (1005, 500), (930, 600), (900, 690), (840, 790), (860, 900), (830, 960), (770, 850), (640, 860), (560, 980), (480, 890), (380, 860), (230, 830), (120, 740), (70, 600)]
PIN = [(x, y) for x, y in rnd(21).uniform((80, 450), (1000, 960), (420, 2)) if poly(US).contains(float(x), float(y))]
def pin(c, x, y, k, col=RE): 
    with at(c, x, y, k): ink(c, svg("M0,0 C-14,-34 -38,-46 -38,-76 A38,38 0 0 1 38,-76 C38,-46 14,-34 0,0 Z"), col, 7); c.drawCircle(0, -76, 14, P(WH))
def nation(c, u, t):
    ht(c, "up", 20, 0xFF7CC8FF, .1, .9); ink(c, poly(US), WH, 12, (-26, -22)); n = len(PIN)
    for i, (x, y) in enumerate(sorted(PIN, key=lambda q: q[1])): z = pop(u, .15 + ((i * 37) % n) / n * 1.3, .15); z and pin(c, x, y, .72 * z)
    v = int(14000 * out(u, .1, 1.5)); dx, dy = shake(u, .1, 14, 1.4); text(c, f"{v:,}店", 540 + dx, 250 + dy, 170, RE, 44, st2=20); text(c, "以上", 850, 385, 80, WH, 28); riv(c, 540, 1180, .8, t, e="smirk", m="grin", b=.9, leg=False, lh=(-130, 180), rh=(130, 180))
def lose(c, u, t):
    ht(c, "edge", 20, BK, .1, 1.)
    for i, x in enumerate((130, 420, 710, 1000)): shop(c, x, 760 - 50 * (i % 2), 1.15, RE, "ライバル", t)
    riv(c, 540, 480, 1.25, t, e="smirk", m="grin", b=1, leg=False, lh=(-240, 120), rh=(240, 120)); c.drawPath(box(0, 1020, W, 900), P(WH)); line(c, [(0, 1020), (W, 1020)], 10)
    me(c, 540, 1130, .5, t, e="shock", m="wavy", b=-1, sweat=3, lh=(-60, 230), rh=(60, 230)); title(c, ["数では負ける…"], t, p(2, 2), 200, 130, (WH,), -3)
def idea(c, u, t): rays(c, 540, 700, YE, 0xFFFFE66E, t, 18, .6); me(c, 540, 870, 1.8, t, e="star", m="open", b=.5, rh=(150, -60), rk="point"); sfx(c, "ピコーン!", 540, 290, 190, t, p(3), -6, WH)
def circle(c, u, t):
    c.drawColor(0xFFEFF6E6); 
    for x in (150, 930): c.drawRect(skia.Rect(x - 60, 0, x + 60, H), P(WH)); line(c, [(x - 60, 0), (x - 60, H)], 6); line(c, [(x + 60, 0), (x + 60, H)], 6)
    for y in (420, 1240): c.drawRect(skia.Rect(0, y - 60, W, y + 60), P(WH)); line(c, [(0, y - 60), (W, y - 60)], 6); line(c, [(0, y + 60), (W, y + 60)], 6)
    k = out(u, .2, .7); r = 430 * k * (1 + .015 * sin(t * 9)); c.drawPath(oval(540, 830, r), P(RE, 0, .22)); c.drawPath(oval(540, 830, r), P(RE, 14)); [c.drawPath(oval(540, 830, 430 * ((t * .6 + i / 3) % 1)), P(RE, 6, .6)) for i in range(3)]; shop(c, 540, 850, .85, RE, "ライバル店", t)
    if u > .8: line(c, [(540, 1000), (965 * 1, 1000)], 10); text(c, "約180m", 770, 1060, 92, YE, 28, st2=14)
    x = mix(1180, 830, ease(u, 1., 1.2)); wk = abs(sin(t * 9)) * 14; guest(c, x, 640 - wk, .62, t, e="star" if u > 2.1 else "normal", m="open", look=-1, lh=(-130, 90), lf=(-40 + 50 * sin(t * 9) * (u < 2.2), 470), rf=(40 - 50 * sin(t * 9) * (u < 2.2), 470)); u > 2.1 and phone(c, x - 90, 640, .3, -12, YE)
    title(c, ["近くで開くと…"], t, p(3, 1) + .1, 230, 120, (WH,), -4); note(c, "※期間限定・アプリからの注文が条件（2018年12月）", 1295)
def deal(c, u, t):
    rays(c, 540, 800, RE, 0xFFFF6060, t, 18, .6); dx, dy = shake(t, p(3, 2), 20); phone(c, 540 + dx, 850 + dy, 1.95 * slam(u, 0, .14), -5, YE, lambda c: yen(c, t)); rain(c, t, lambda c, x, y, k, r: coin(c, x, y, 40 * k, "円", abs(cos(r / 50))), 16, 900, 6); title(c, ["割引 発動!!"], t, p(3, 2) + .05, 250, 190, (YE,), -6)
def tap(c, u, t):
    ht(c, "up", 20, YE, 0, .9); guest(c, 540, 850, 1.75, t, e="happy" if u > .8 else "normal", m="open", b=.2, lh=(-60, 240), rh=(95, 230 - 20 * abs(sin(t * 8))), rk="point", rr=-50); phone(c, 470, 1190, .72, -8, YE, lambda c: (c.drawColor(OR), text(c, "注文", 0, 0, 96, WH, 20))); sfx(c, "ポチッ", 560, 290, 230, t, p(4) + .6, -7, WH)
def spin(c, u, t):
    rays(c, 540, 850, TE, 0xFF35CDBB, t * 3, 18, 1); k = cos(u * 15); guest(c, 540, 800, 1.45, t, e="star", m="open", lh=(-150, 130), rh=(150, 130)) if abs(k) < 0 else None
    with at(c, 540, 800, (k if abs(k) > .12 else .12) * 1.45, 0, 1.45): guest(c, 0, 0, 1, t, e="star", m="open", lh=(-170, 110), rh=(170, 110), lk="open", rk="open")
    for i, y in enumerate((700, 950, 1180)): q = skia.Path(); q.addArc(skia.Rect(160, y - 90, 920, y + 90), (u * 900 + i * 120) % 360, 220); c.drawPath(q, P(BK, 30)); c.drawPath(q, P(WH, 14))
    sfx(c, "クルッ!", 540, 290, 240, t, p(4, 1), -8, YE)
def run(c, u, t):
    c.drawColor(WH); ht(c, "down", 20, YE, 0, .8); speed(c, t, 0, BK, 60, 3800, 330)
    shop(c, 830 - 60 * u, 900, 1.15, OR, "うちの店", t); riv(c, 120, 860, .78, t, e="pop", m="shock", look=.8, sweat=2, leg=False)
    f = t * 17; guest(c, 440 + 90 * u, 830 - 30 * abs(sin(f)), 1.2, t, rot=14, e="happy", m="open", look=1, lh=(-150 - 30 * sin(f), 170), rh=(150 + 30 * sin(f), 120), lf=(-110 * sin(f) - 20, 430 - 60 * max(0, cos(f))), rf=(110 * sin(f) + 20, 430 - 60 * max(0, -cos(f)))); sfx(c, "ダダダダ", 540, 300, 220, t, p(4, 2), -6, RE, jit=12)
def dl(c, u, t):
    rays(c, 540, 820, 0xFF2D7FE0, 0xFF4C98F0, t, 18, .5); rain(c, t, lambda c, x, y, k, r: phone(c, x, y, k * .36, r * .15, YE, lambda c: burger(c, 0, 0, .7)), 20, -700 if False else 800, 9)
    v = int(150 * out(u, .5, 1.9)); dx, dy = shake(u, .5, 14, 1.8)
    with at(c, 540, 300, pop(u, 0, .2), -4): ink(c, box(-330, -95, 660, 190, 16), WH, 12); text(c, "たった9日間で", 0, 3, 84, BK)
    with at(c, 540 + dx, 780 + dy, 1 + .18 * (v >= 150), -5): text(c, f"約{v}万", 0, -60, 188, YE, 48, st2=26); text(c, "ダウンロード", 0, 150, 120, WH, 36, st2=16)
    me(c, 540, 1100, .55, t, e="star", m="open", leg=False, lh=(-150, -40), rh=(150, -40), lk="open", rk="open"); note(c, "※会社側の発表による", 1298)
def foe(c, u, t):
    rays(c, 540, 700, 0xFF1B1630, 0xFF33295E, t, 18, .2); focus(c, t, 540, 800, 560, WH, 90, wid=.008); z = 1 + .1 * u; shop(c, 540, 1000, 1.9 * z, RE, "ライバル店", t); title(c, ["強い相手は…"], t, p(6), 210, 140, (WH,), -4)
def sign(c, u, t):
    a = p(6, 2); rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .4); dx, dy = shake(t, a, 26); shop(c, 330, 1130, .9, RE, "ライバル店", t); riv(c, 890, 980, .72, t, e="pop", m="shock", sweat=2, b=-1, leg=False, lh=(-80, 60), rh=(80, 60))
    line(c, [(600, 690), (600, 1370)], 46); line(c, [(600, 690), (600, 1370)], 28, GY); k = slam(t, a, .15) if t >= a else 0
    if t < a: k2 = cos(u * 12)
    with at(c, 540 + dx, 560 + dy, k if t >= a else max(.1, abs(k2)), -3 if t >= a else 0, None if t >= a else 1): ink(c, poly([(-430, -170), (230, -170), (230, -260), (470, 0), (230, 260), (230, 170), (-430, 170)]), OR, 16, (-10, -30)); text(c, "うちの店はこちら" if t >= a else "？", -70, 4, 84 if t >= a else 200, WH, 26)
    me(c, 130, 1180, .5, t, e="smirk", m="grin", b=.9, rk="thumb", rh=(140, 80), leg=False); title(c, ["最高の看板!!"], t, a + .05, 210, 180, (RE,), -5)
def loop_(c, u, t): hook(c, 0, 0); speed(c, t, 0, WH, 40, 4000)
SHOTS = [(0, hook), (p(0, 1), one), (p(1), year), (p(1, 2), real), (p(2), nation), (p(2, 2), lose), (p(3), idea), (p(3, 1), circle), (p(3, 2), deal), (p(4), tap), (p(4, 1), spin), (p(4, 2), run), (p(5), dl), (p(6), foe), (p(6, 1), sign), (END - .25, loop_)]
CAPS = [(0, "[ライバルの店]に近づくと"), (p(0, 1), "うちのバーガーが[約1円]に"), (p(1), "2018年/ハンバーガーチェーンが"), (p(1, 2), "[実際に]やった作戦"), (p(2), "ライバルの店は"), (p(2, 1), "国中に[1万4000以上]"), (p(2, 2), "数では、かなわない"), (p(3), "そこで！"), (p(3, 1), "ライバル店の[約180m以内]で/アプリを開くと"), (p(3, 2), "[割引]が出るようにした"), (p(4), "注文したお客さんは"), (p(4, 1), "[くるっと]向きを変えて"), (p(4, 2), "[自分の店]へ！"), (p(5), "9日間でおよそ[150万回]/ダウンロード"), (p(6), "強い相手は"), (p(6, 1), "使い方しだいで"), (p(6, 2), "[最高の看板]になる"), (END - .25, "")]
MUSIC = dict(bpm=128, root=72, style="house", chords=[-3, -7, 0, -5], drop=p(0, 1), stop=[(p(2, 2), p(3)), (p(6, 1) + .25, p(6, 2))], lead=[0, None, 4, None, 7, None, 4, 9, None, 7, None, 4, 0, None, 2, None, 0, None, 4, None, 7, None, 12, 9, None, 7, None, 9, 7, None, 4, None])
SFX = [("don", 0, .8), ("ding", .15, .5), ("riser", p(0, 1) - 1.1, .4), ("bigdon", p(0, 1), .9), ("cash", p(0, 1) + .1, .6), ("stamp", p(1), .7), ("vine", p(1, 2), .7), ("roll", p(2) + .2, .5), ("roll", p(2) + 1., .5), ("don", p(2, 1) + .6, .5), ("scratch", p(2, 2) - .05, .6), ("gloom", p(2, 2) + .1, .8), ("ding", p(3), .7), ("whoosh", p(3, 1), .5), ("pop", p(3, 1) + .8, .5), ("ding", p(3, 1) + 2.1, .4), ("don", p(3, 2), .8), ("cash", p(3, 2) + .05, .6), ("pop", p(4) + .6, .8), ("boing", p(4, 1), .6), ("whoosh", p(4, 1), .5), ("dash", p(4, 2), .9), ("whoosh", p(4, 2), .5), ("roll", p(5) + .5, .5), ("riser", p(5) + .9, .5), ("bigdon", p(5) + 2.15, .8), ("cheer", p(5) + 2.2, .4), ("vine", p(6), .7), ("swish", p(6, 1), .6), ("swish", p(6, 1) + .25, .6), ("bigdon", p(6, 2), 1.), ("tada", p(6, 2) + .12, .5), ("whoosh", END - .4, .5)]
