# 宇宙ステーションとタコス（2D漫画）
HAZ = 22.95                                              # 「それでも」の頭
def boss(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="bald", stache=True, top="suit", tc=BK, tie=YE), **q})
def hook(c, u, t):
    c.drawColor(0xFF1B1630); stars(c, 80, 3, t); rays(c, 560, 620, 0xFF1B1630, 0xFF2C2450, t); stars(c, 60, 9, t)
    focus(c, t, 560, 640, 470, WH, 120, wid=.008); sea(c, t, 1180)
    target(c, 540, 1235, .95 + .03 * sin(t * 5)); k = 1 + .22 * u / 2; j = rnd(int(t * 24)).uniform(-8, 8, 2)
    station(c, 640 - 50 * u + j[0], 700 + 60 * u + j[1], 1.25 * k, 24, t, 560, "shock")
    title(c, ["当たったら", "全国民タダ!?"], t, -.3, 265, 158, (WH, YE), -5)
def free(c, u, t):
    rays(c, 540, 760, YE, 0xFFFFE66E, t, 16, .5); rain(c, t, lambda c, x, y, k, r: taco(c, x, y, k * .5, r), 22, 800)
    crowd(c, t, 1150, 5, .78, 5, "star" if u > .8 else "happy"); dx, dy = shake(t, p(0, 1), 26); taco(c, 540 + dx, 720 + dy, 2.5 * slam(u, 0, .15), -6 + 3 * sin(t * 6), "happy", t); sfx(c, "無料!!", 540, 300, 270, t, p(0, 1) + .05, -7, RE)
def year(c, u, t):
    ht(c, "up", 20, GY, 0, .8); cloud(c, 170, 620 - 10 * u, 1.); cloud(c, 930, 520 + 8 * u, .8); shop(c, 620, 1010, 1.55, RE, "タコス", t)
    boss(c, 210, 880, .95, t, e="normal", m="smile", look=.6, rh=(150, 90), rk="open")
    with at(c, 540, 290, slam(u, 0), -5): ink(c, box(-330, -130, 660, 260, 16), YE, 14); text(c, "2001年", 0, 4, 140, BK)
def vow(c, u, t):
    rays(c, 540, 980, RE, 0xFFFF6060, t, 18, .3); focus(c, t, 540, 860, 520, BK, 90); dx, dy = shake(t, p(1, 2), 24, .5)
    boss(c, 400 + dx, 900 + dy, 1.75, t, e="star", m="open", b=.8, look=.5, talk=True, rh=(190, -40), rk="point", rr=12, lh=(-130, 230))
    say(c, "本気で|約束します！", 860, 560, 84, t, p(1, 2), (590, 900), "shout", YE)
def orbit(c, u, t):
    c.drawColor(0xFF1B1630); stars(c, 110, 5, t); ink(c, oval(540, 2150, 1150), 0xFF3E8BE8, 14, (-60, -50)); [cloud(c, x, y, k) for x, y, k in ((260, 1180, .7), (760, 1120, .8))]
    station(c, 540 + 40 * sin(t), 720 + 20 * sin(t * 1.7), 1.45, -12 + 6 * sin(t * .9), t, 0, "closed"); text(c, "z", 760, 500 - 30 * u, 90, WH, f="R"); text(c, "Z", 850, 420 - 40 * u, 130, WH, f="R")
    with at(c, 540, 260, slam(u, .15), -4): ink(c, box(-370, -95, 740, 190, 10), WH, 12); text(c, "お役目 終了", 0, 2, 118, RE)
def fall(c, u, t):
    c.drawColor(0xFF1B1630); speed(c, t, -90, WH, 90, 4200, 0, 15); dx, dy = shake(int(u * 24) / 24 % .3, 0, 20, .31); station(c, 540 + dx, 250 + 420 * out(u, 0, 1.2) + dy, 1.5, 8 * sin(t * 9), t, 620, "pop")
    sfx(c, "ゴゴゴゴ", 540, 1120, 250, t, p(2, 1) + .2, -6, YE, jit=12)
def plan(c, u, t):
    ht(c, "up", 20, 0xFF7CC8FF, 0, .9); cloud(c, 200, 330, 1.1); cloud(c, 880, 430, .9); by = 1060 + 14 * sin(t * 3); k = ease(u, .25, .5)
    with at(c, 560, by, 1, 3 * sin(t * 3)): boss(c, -20, -430, .95, t, e="smirk", m="grin", b=.6, look=.5, lh=(-120, -60), lk="point", rh=(120, 200)); boat(c, 0, 0, 1.45)
    sea(c, t, 1140); title(c, ["海に、的を。"], t, p(3) + .1, 250, 150, (WH,), -4)
def mato(c, u, t):
    c.drawColor(0xFF8CD0FF); g = rnd(4); [c.drawPath(oval(x := g.uniform(0, W), y := g.uniform(0, H), g.uniform(50, 130), 9), P(WH)) for _ in range(38)]; focus(c, t, 540, 760, 640, WH, 80)
    a = p(3, 2); k = pop(u, 0, .2); dr = 1 - .05 * abs(sin(t * 5)); target(c, 540, 770, 1.45 * k * dr, 1, 5 * sin(t * 2.4)); q = ease(u, .25, .35)
    if q:
        for col, w in ((WH, 26), (BK, 11)): line(c, [(540 - 385 * q, 1210), (540 + 385 * q, 1210)], w, col); line(c, [(972, 770 - 385 * q), (972, 770 + 385 * q)], w, col)
        text(c, "12m", 540, 1210, 130, YE, 34, st2=18); text(c, "12m", 900, 770, 92, YE, 32, st2=18)
    title(c, ["デカい的!!"], t, p(3, 1) + .1, 240, 190, (YE,), -5)
    if t > a: sfx(c, "ザバーン", 540, 450, 190, t, a, 6, WH)
def iff(c, u, t):
    rays(c, 540, 1100, 0xFF1B1630, 0xFF33295E, t, 16); focus(c, t, 540, 800, 480, WH, 90); target(c, 540, 1180, 1.2); station(c, 540, 430 + 620 * (u / .8) ** 2, 1.1, 16, t, 480, "shock"); text(c, "もし…", 330, 250, 150, WH, 40)
def yama(c, u, t):
    rays(c, 540, 900, OR, 0xFFFFA544, t, 18, .3); g = rnd(8); n = int(70 * out(u, 0, 1.1))
    for i in range(n): r = int((math.sqrt(8 * i + 1) - 1) / 2); q = i - r * (r + 1) / 2; x = 540 + (q - r / 2) * 128 + g.uniform(-8, 8); y = 640 + r * 74; z = pop(u, i / 70 * .8, .15); taco(c, x, y, .78 * z, g.uniform(-14, 14))
    v = int(28100 * out(u, .1, 1.2)); s = f"{v//10000}億{v%10000:04d}万" if v >= 10000 else f"{v}万"
    dx, dy = shake(u, 0, 18, 1.2); text(c, s, 540 + dx, 255 + dy, 145, YE, 42, st2=20); text(c, "人分のタコス", 540, 420, 110, WH, 32)
def cost(c, u, t):
    ht(c, "edge", 20, BK, .1, 1.); gloom(c, 0, 0, W, 620, 50); dx, dy = shake(t, p(4, 3), 30, .5); boss(c, 540 + dx, 900 + dy, 1.75, t, e="shock", m="shock", b=-1, face_tone=True, sweat=3, lh=(-95, 60), rh=(95, 60), lk="open", rk="open")
    title(c, ["約12億円!!"], t, p(4, 3), 300, 210, (RE,), -5); note(c, "※費用は約1000万ドル（当時のレートで計算）", 1310)
def hoken(c, u, t):
    rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .4); k = slam(t, p(5, 1) + .1, .16); boss(c, 360, 800, 1.45, t, e="smirk", m="grin", b=.9, look=.6, rh=(150, 60), lh=(-120, 200)); dx, dy = shake(t, p(5, 1) + .1, 22)
    if k: shield(c, 760 + dx, 790 + dy, 1.35 * k); glint(c, 900, 560, 110, pop(t, p(5, 1) + .35), WH, t * 60)
    sfx(c, "ガキン!!", 540, 290, 230, t, p(5, 1) + .12, -6, WH)
def hush(c, u, t):
    c.drawColor(WH); A, B, D = [[(40, 60), (1040, 60), (1040, 430), (40, 520)], [(40, 550), (1040, 460), (1040, 900), (40, 830)], [(40, 860), (1040, 930), (1040, 1330), (40, 1330)]]
    panel(c, A, lambda c: (ht(c, "up", 20, GY, 0, .9), boss(c, 540, 300, 1.9, t * .3, e="shock", m="wavy", b=-1, sweat=2, arms=False)))
    if u > .14: panel(c, B, lambda c: (c.drawColor(0xFF1B1630), speed(c, t, -90, WH, 40, 2600), station(c, 540, 640 + 80 * u, .85, 10, t, 260, "shock")))
    if u > .3: panel(c, D, lambda c: (sea(c, t * .4, 1090), target(c, 540, 1180, 1.1 + .2 * u)))
def miss(c, u, t):
    ht(c, "up", 20, 0xFF7CC8FF, 0, .9); a = p(5, 3); dx, dy = shake(t, a, 34, .5); c.translate(dx, dy); sea(c, t, 1060); splash(c, 820, 1080, 250, t, a + .03); c.save(); c.clipRect(skia.Rect(0, 0, W, 1085)); station(c, 830, 940 + 260 * u, .62, 150, t, 0, "x"); c.restore(); target(c, 210, 1200, .62); title(c, ["大外れ!!"], t, a, 300, 250, (RE,), -7); sfx(c, "ドボーン", 430, 720, 200, t, a + .1, -10, WH)
def wadai(c, u, t):
    rays(c, 540, 800, RE, 0xFFFF6060, t, 18, .5)
    for i, (x, y, r, k, h) in enumerate(((230, 640, -14, 1.05, "話題!"), (840, 560, 11, 1.1, "大外れ"), (260, 1130, 9, 1., "タコス"), (830, 1120, -9, 1., "実話"))): z = slam(u, .05 + i * .16, .14); z and paper(c, x, y, k * z, r + 2 * sin(t * 3 + i), h, lambda c, i=i: (taco(c, -65, -10, .55) if i % 2 == 0 else station(c, -65, -15, .24, 12, t)))
    z = pop(u, .75, .2); z and tv(c, 540, 860, 1.25 * z, -3 + 3 * sin(t * 8), lambda c: (c.drawColor(YE), taco(c, -30, 10, 1.15, 0, "happy", t))); sfx(c, "ザワザワ", 540, 270, 190, t, HAZ + .15, -5, YE)
def dare(c, u, t):
    rays(c, 540, 1000, 0xFF2D7FE0, 0xFF4C98F0, t, 18, .3); speed(c, t, -65, WH, 30, 2600, 300); y = 860 - 90 * sin(min(1, u / 1.0) * pi / 2); boss(c, 540, y, 1.5, t, rot=-8, e="star", m="open", b=.6, talk=True, lh=(-170, -60), rh=(180, -80), lk="open", rk="point", lf=(-110, 400), rf=(120, 380)); title(c, ["大胆な約束"], t, p(6), 290, 180, (WH,), -5)
def sonae(c, u, t):
    d = t - p(6, 1); rays(c, 540, 820, YE, 0xFFFFE66E, t, 18, .4); dx, dy = shake(t, p(6, 1), 26); shield(c, 540 + dx, 800 + dy, 2.05 * slam(d, 0, .15), "備え"); boss(c, 540, 1100, .62, t, e="happy", m="open", lh=(-150, 30), rh=(150, 30), lk="thumb", rk="thumb"); title(c, ["備えがあるから", "できる！"], t, p(6, 1) + .05, 235, 130, (WH, RE), -4)
def loop_(c, u, t): hook(c, 0, 0); speed(c, t, -90, WH, 40, 4000)
SHOTS = [(0, hook), (p(0, 1), free), (p(1), year), (p(1, 2), vow), (p(2), orbit), (p(2, 1), fall), (p(3), plan), (p(3, 1), mato), (p(4), iff), (p(4, 1), yama), (p(4, 2), cost), (p(5), hoken), (p(5, 2), hush), (p(5, 3), miss), (HAZ, wadai), (p(6), dare), (p(6, 1), sonae), (END - .25, loop_)]
CAPS = [(0, "宇宙ステーションが/[的に当たったら]"), (p(0, 1), "全国民に[タコス無料]"), (p(1), "2001年/アメリカのタコス店が"), (p(1, 2), "[本当に]そう約束"), (p(2), "役目を終えた/宇宙ステーション"), (p(2, 1), "[海へ落ちてくる]時のこと"), (p(3), "店は"), (p(3, 1), "[12メートル四方]の的を"), (p(3, 2), "海に浮かべた"), (p(4), "もし当たれば"), (p(4, 1), "[2億8100万人分]"), (p(4, 2), "費用はおよそ[12億円]"), (p(5), "でも店は、先に"), (p(5, 1), "[保険]をかけていた"), (p(5, 2), "結果は…"), (p(5, 3), "[大外れ！]"), (HAZ, "それでも/[大きな話題]に"), (p(6), "大胆な約束は"), (p(6, 1), "[備えがあるから]できる"), (END - .25, "")]
MUSIC = dict(bpm=135, root=69, chords=[0, 0, -4, -2], drop=p(0, 1), stop=[(p(5, 2) - .05, p(5, 3))], lead=[0, None, None, 0, None, None, 3, None, 5, None, 3, None, 0, None, -2, None, 0, None, None, 0, None, None, 7, None, 5, None, 3, None, 5, None, 3, None])
SFX = [("bigdon", 0, .7), ("fire", 0, .45), ("don", p(0, 1), .9), ("cheer", p(0, 1) + .1, .4), ("tada", p(0, 1) + .1, .45), ("stamp", p(1), .7), ("whoosh", p(1, 2) - .25, .4), ("vine", p(1, 2), .8), ("ding", p(2) + .2, .35), ("fire", p(2, 1), .7), ("down", p(2, 1), .4), ("pop", p(3), .5), ("don", p(3, 1), .6), ("swish", p(3, 1) + .25, .5), ("splash", p(3, 2), .6), ("riser", p(4) - .3, .5), ("roll", p(4, 1), .5), ("coin", p(4, 1) + 1.1, .5), ("vine", p(4, 3), 1.), ("gloom", p(4, 3), .6), ("clang", p(5, 1) + .1, .7), ("don", p(5, 1) + .1, .6), ("heart", p(5, 2) + .08, .5), ("bigdon", p(5, 3), 1.), ("splash", p(5, 3) + .05, .9), ("boing", p(5, 3) + .3, .4)] + [("stamp", HAZ + .05 + i * .16, .5) for i in range(4)] + [("cheer", HAZ + .7, .4), ("whoosh", p(6), .5), ("riser", p(6, 1) - 1.1, .4), ("bigdon", p(6, 1), .8), ("tada", p(6, 1) + .15, .5), ("whoosh", END - .4, .5)]
