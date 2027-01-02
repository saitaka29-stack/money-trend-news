# 当たりくじを盗んだ責任者（2D漫画）。実在の人物には似せない
NAVY = 0xFF1B1F3A; KANE = p(4, 2)
def man(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="part", top="guard", hat=cap()), **q})
def vault(c, x, y, k, r=0):
    with at(c, x, y, k): ink(c, box(-330, -330, 660, 660, 24), GY, 14, (-40, -30)); ink(c, oval(0, 0, 265), WH, 14, (-30, -24)); [ink(c, oval(225 * cos(pi * i / 6), 225 * sin(pi * i / 6), 17), GY, 7) for i in range(12)]
    with at(c, x, y, k, r): [line(c, [(0, 0), (150 * cos(2 * pi * i / 5), 150 * sin(2 * pi * i / 5))], 34) for i in range(5)]; [ink(c, oval(150 * cos(2 * pi * i / 5), 150 * sin(2 * pi * i / 5), 27), YE, 8) for i in range(5)]; ink(c, oval(0, 0, 58), YE, 10)
def hook(c, u, t):
    c.drawColor(NAVY); rays(c, 540, 820, NAVY, 0xFF2A3058, t, 16, .3); vault(c, 560, 760, 1.15, t * 70); x = 400 + 20 * sin(t * 4)
    man(c, x, 870, 1.35, t, e="smirk", m="grin", b=.9, look=-.8 if int(t * 2.2) % 2 == 0 else .8, lh=(-150, 140), rh=(190, 30)); z = 1 + .12 * ease(u, 0, 1.4); ticket(c, 790, 905, 1.15 * z, 10 + 4 * sin(t * 9)); glint(c, 930, 800, 110, .7 + .4 * sin(t * 9), WH, t * 50); title(c, ["当たりくじ", "盗まれた!!"], t, -.3, 230, 170, (YE, WH), -5)
def who(c, u, t):
    a = p(0, 2); rays(c, 540, 820, RE, 0xFFFF6060, t, 18, .3); focus(c, t, 540, 800, 480, BK, 130); dx, dy = shake(t, a, 30, .5); man(c, 540 + dx, 850 + dy, 2.05, t, e="smirk", m="grin", b=1, lh=(-95, 260), rh=(95, 260)); title(c, ["犯人は", "守る人!!"], t, a + .05, 235, 175, (WH, YE), -6)
def camp(c, u, t):
    ht(c, "up", 20, OR, 0, .9); shop(c, 540, 930, 1.7, RE, "バーガー", t); burger(c, 540, 215, 1., 4 * sin(t * 4), t, "happy"); person(c, 190, 960, .8, 0, t, "star", "open", hair="bob", top="tee", tc=YE, rh=(140, -40), rk="open"); person(c, 900, 960, .8, 0, t, "star", "open", hair="spiky", top="tee", tc=WH, lh=(-140, -40), lk="open")
def car(c, x, y, k): 
    with at(c, x, y, k): ink(c, svg("M-230,50 L-220,-20 Q-150,-40 -110,-50 L-50,-120 Q40,-136 100,-110 L150,-44 Q230,-36 236,10 L236,50 Z"), RE, 10, (-20, -14)); ink(c, svg("M-86,-50 L-38,-104 L16,-108 L16,-50 Z"), 0xFFDDF3FF, 7); ink(c, svg("M32,-50 L32,-108 Q70,-106 90,-96 L122,-50 Z"), 0xFFDDF3FF, 7); [(ink(c, oval(a, 52, 46), BK, 8), ink(c, oval(a, 52, 20), WH, 6)) for a in (-130, 140)]
def prize(c, u, t):
    rays(c, 540, 820, YE, 0xFFFFE66E, t, 18, .5); rain(c, t, lambda c, x, y, k, r: bills(c, x, y, k * .8, r), 18, 800, 5); z = slam(u, 0, .15); car(c, 300, 1120, 1.15 * pop(u, .35, .2)); [bills(c, 800 + 8 * (i % 3), 1180 - i * 34, 1.25 * pop(u, .5 + i * .05, .12)) for i in range(8)]; dx, dy = shake(t, p(1, 1), 24); ticket(c, 540 + dx, 680 + dy, 2.3 * z, -6 + 2 * sin(t * 6)); title(c, ["豪華賞品!!"], t, p(1, 1) + .1, 260, 190, (RE,), -5)
def hakobu(c, u, t):
    ht(c, "up", 20, GY, 0, .8); f = t * 7; line(c, [(0, 1290), (W, 1290)], 10); cloud(c, 850 - 30 * u, 420, 1.); x = 330 + 150 * u; man(c, x, 700 - 14 * abs(sin(f)), 1.2, t, e="normal", m="flat", b=.3, look=.8, rh=(120, 265), lh=(-120, 200), lf=(-70 * sin(f), 470 - 30 * max(0, cos(f))), rf=(70 * sin(f), 470 - 30 * max(0, -cos(f))))
    with at(c, x + 150, 1055): ink(c, box(-34, -36, 68, 40, 12), None, 12); ink(c, box(-130, -10, 260, 180, 16), YE, 10, (-26, -14)); text(c, "当たり", 0, 80, 70, RE, 14, WH)
    title(c, ["運ぶ係の男"], t, p(2) + .15, 250, 160, (WH,), -4)
def seal(c, u, t): rays(c, 540, 800, WH, 0xFFE4E1EA, t, 18, .4); focus(c, t, 540, 800, 480, BK, 110); dx, dy = shake(u, 0, 20); sticker(c, 540 + dx, 810 + dy, 3.3 * slam(u, 0, .15), 6 * sin(t * 4)); title(c, ["これが封のシール"], t, p(2, 1) + .1, 260, 130, (YE,), -4)
def todoku(c, u, t):
    rays(c, 540, 820, TE, 0xFF35CDBB, t, 18, .4); man(c, 560, 660, 1.35, t, e="shock" if u < .5 else "smirk", m="o" if u < .5 else "grin", b=-.3 if u < .5 else 1, look=-.4, lh=(-120, 290), rh=(110, 290), leg=False); k = pop(u, 0, .2)
    with at(c, 540, 1180, 1.35 * k, 2 * sin(t * 12) * (u < .4)): ink(c, box(-210, -90, 420, 230, 8), 0xFFE0B070, 11, (-34, -20)); ink(c, poly([(-210, -90), (-280, -170), (-60, -170), (0, -90)]), 0xFFF0C890, 9); ink(c, poly([(210, -90), (280, -170), (60, -170), (0, -90)]), 0xFFF0C890, 9); [sticker(c, a, b, .5, r) for a, b, r in ((-90, -125, -14), (0, -150, 4), (92, -122, 18))]; text(c, "あて先ミス", 0, 30, 66, RE)
    title(c, ["まちがい配達!?"], t, p(2, 2) + .05, 240, 140, (WH,), -5)
def te(c, u, t):
    c.drawColor(WH); A, B, D = [[(45, 60), (1035, 60), (1035, 420), (45, 500)], [(45, 530), (1035, 450), (1035, 870), (45, 800)], [(45, 830), (1035, 900), (1035, 1290), (45, 1290)]]
    o = ease(u, .15, .4); a, b = p(3, 1), p(3, 2)
    panel(c, A, lambda c: (ht(c, "diag", 18, YE, .1, .9), envelope(c, 360, 330, .95, -4, o, o < .3), hand(c, 640 - 70 * o, 210 - 60 * o, 2., "fist", -60), sfx(c, "ビリッ", 820, 210, 150, t, p(3) + .2, -8, WH)))
    if t >= a: panel(c, B, lambda c: (ht(c, "diag", 18, RE, .1, .8), envelope(c, 640, 815, .78, 4, .8, False, .72 * out(t, a + .05, .4)), sfx(c, "スッ…", 240, 660, 150, t, a + .1, -6, WH), glint(c, 830, 560, 70, pop(t, a + .4), YE, t * 50)))
    if t >= b: dx, dy = shake(t, b + .25, 18); panel(c, D, lambda c: (ht(c, "diag", 18, TE, .1, .8), envelope(c, 380 + dx, 1090 + dy, 1., -3, 0, t > b + .25), sfx(c, "ペタッ", 800, 1060, 170, t, b + .25, -8, WH), t < b + .25 and sticker(c, 380, 1000, 1.2)))
    if t >= b: note(c, "※手口は諸説あります", 1298)
def pass_(c, u, t):
    ht(c, "edge", 20, BK, 0, .9); man(c, 260, 790, 1.2, t, e="smirk", m="grin", b=.9, look=.8, rh=(190, 200)); k = ease(u, .45, .5); person(c, 830, 790, 1.2, 0, t, "star" if u > .8 else "normal", "open", look=-.8, hair="spiky", top="tee", tc=YE, lh=(-190, 200)); ticket(c, 470 + 150 * k, 1010, .95, -8 + 16 * k); sfx(c, "こっそり…", 540, 290, 210, t, p(4) + .15, -5, WH)
def higai(c, u, t):
    rays(c, 540, 800, RE, 0xFFFF6060, t, 18, .5); rain(c, t, lambda c, x, y, k, r: bills(c, x, y, k, r), 34, 1100, 8); v = int(2400 * out(u, .15, 1.)); dx, dy = shake(u, .15, 18, 1.); text(c, "被害", 540, 380, 170, WH, 46, st2=18)
    with at(c, 540 + dx, 760 + dy, 1, -5): text(c, f"{v}万", 0, -60, 215, YE, 54, st2=28); text(c, "ドル以上", 0, 170, 160, WH, 46, st2=20)
def tel(c, u, t):
    c.drawColor(NAVY); focus(c, t, 540, 820, 430, WH, 120)
    with at(c, 540, 850, 1.6, 5 * sin(t * 60)): ink(c, svg("M-200,140 Q-190,-40 -90,-60 L90,-60 Q190,-40 200,140 Z"), RE, 12, (-30, -16)); ink(c, oval(0, 46, 66), WH, 9); [c.drawCircle(44 * cos(i * pi / 4), 46 + 44 * sin(i * pi / 4), 9, P(BK)) for i in range(8)]; ink(c, svg("M-220,-70 Q-230,-170 -130,-160 Q0,-200 130,-160 Q230,-170 220,-70 L120,-70 Q110,-110 0,-116 Q-110,-110 -120,-70 Z"), BK, 10, line=WH)
    sfx(c, "プルルル!!", 540, 330, 210, t, p(5), -6, YE, jit=14)
def fbi(c, u, t):
    c.drawColor(NAVY); c.drawPath(poly([(540, 1500), (-200, 0), (1280, 0)]), P(0xFFFFF3B0)); focus(c, t, 540, 800, 560, BK, 90); text(c, "FBI", 540, 290, 330, YE, 76, st2=30)
    for x, y, k, h in ((220, 830, 1.15, "short"), (860, 830, 1.15, "bob"), (540, 790, 1.4, "part")): z = out(u, 0, .25); person(c, x, y + 300 * (1 - z), k, 0, t, "normal", "flat", 1, hair=h, top="coat", tc=BK, tie=BK, glass="dark", lh=(-100, 250), rh=(100, 250))
def taiho(c, u, t):
    a = p(5, 3); rays(c, 540, 820, YE, 0xFFFFE66E, t, 18, .5); focus(c, t, 540, 820, 500, BK, 120); dx, dy = shake(t, a, 32, .5); man(c, 540 + dx, 800 + dy, 1.7, t, e="shock", m="shock", b=-1, face_tone=True, sweat=3, lh=(-52, 215), rh=(52, 215), hat=None, leg=False, rot=4 * sin(t * 30) * (u < .6))
    for s in (-1, 1): ink(c, oval(540 + s * 92 + dx, 1140 + dy, 50, 34), None, 24); c.drawPath(oval(540 + s * 92 + dx, 1140 + dy, 50, 34), P(GY, 11))
    title(c, ["逮捕!!"], t, a + .03, 300, 300, (RE,), -7); sfx(c, "ガチャン", 800, 1280, 105, t, a + .25, -8, WH)
def trust(c, u, t):
    ht(c, "up", 20, 0xFF7CC8FF, 0, .8); man(c, 300, 790, 1.2, t, e="happy", m="open", look=.5, rh=(190, 180)); person(c, 790, 790, 1.2, 0, t, "happy", "smile", look=-.5, hair="bob", top="suit", tc=BK, tie=YE, lh=(-190, 180)); title(c, ["信頼してる人", "にこそ…"], t, p(6), 235, 150, (WH, YE), -4)
def check(c, u, t):
    a = p(6, 1); rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .4); person(c, 190, 1030, .9, 0, t, "happy", "open", hair="bob", top="suit", tc=BK, tie=YE, rh=(140, 80), rk="thumb", leg=False); man(c, 900, 1030, .9, t, e="happy", m="open", lh=(-140, 80), lk="thumb", leg=False)
    with at(c, 540, 850, slam(u, 0, .15), -3): ink(c, box(-270, -330, 540, 720, 22), WH, 14, (-26, -20)); ink(c, box(-90, -370, 180, 76, 18), GY, 10)
    for i, s in enumerate(("2人で見る", "記録を残す", "抜き打ち")):
        with at(c, 540, 690 + i * 165, 1, -3):
            ink(c, box(-225, -42, 84, 84, 8), WH, 9); text(c, s, 55, 0, 66, BK, f="M"); k = slam(t, a + .3 + i * .3, .12)
            if k: 
                with at(c, -183, -8, k): line(c, [(-34, 0), (-8, 30), (46, -44)], 34, WH); line(c, [(-34, 0), (-8, 30), (46, -44)], 20, RE)
    title(c, ["確認の仕組み!!"], t, a + .03, 250, 160, (RE,), -5)
def loop_(c, u, t): hook(c, 0, 0); speed(c, t, 0, WH, 40, 4000)
SHOTS = [(0, hook), (p(0, 2), who), (p(1), camp), (p(1, 1), prize), (p(2), hakobu), (p(2, 1), seal), (p(2, 2), todoku), (p(3), te), (p(4), pass_), (KANE, higai), (p(5), tel), (p(5, 2), fbi), (p(5, 3), taiho), (p(6), trust), (p(6, 1), check), (END - .25, loop_)]
CAPS = [(0, "当たりくじを[盗んでいた]のは"), (p(0, 2), "くじを[守る責任者]でした"), (p(1), "アメリカの/有名ハンバーガー店"), (p(1, 1), "[賞品が当たる]/キャンペーン"), (p(2), "当たり券を運ぶ男に"), (p(2, 1), "[封をするシール]が"), (p(2, 2), "[まちがって]届いた"), (p(3), "男は封筒を開け"), (p(3, 1), "[当たりを抜き]"), (p(3, 2), "また封をした/と言われています"), (p(4), "当たり券は[知り合い]へ"), (KANE, "被害は/[2400万ドル以上]とされます"), (p(5), "でも、[1本の通報]で"), (p(5, 2), "[FBI]が動き"), (p(5, 3), "2001年に[逮捕]"), (p(6), "信頼している人にこそ"), (p(6, 1), "[確認の仕組み]が必要"), (END - .25, "")]
MUSIC = dict(bpm=140, root=67, style="trap", chords=[0, 0, 1, -2], drop=p(0, 2), stop=[(p(4, 2) - .45, p(4, 2)), (p(5) - .3, p(5, 2))], lead=[0, None, None, 1, None, None, 0, None, None, -5, None, None, 0, None, 1, None, 0, None, None, 1, None, None, 3, None, None, 1, None, 0, None, None, -2, None])
SFX = [("bigdon", 0, .7), ("ding", .2, .5), ("riser", p(0, 2) - 1.1, .5), ("vine", p(0, 2), 1.), ("don", p(0, 2), .5), ("whoosh", p(1), .4), ("don", p(1, 1), .7), ("tada", p(1, 1) + .1, .5), ("coin", p(1, 1) + .5, .5), ("dash", p(2), .4), ("stamp", p(2, 1), .8), ("pinpon", p(2, 2), .8), ("boing", p(2, 2) + .5, .4), ("rip", p(3) + .2, .8), ("swish", p(3, 1) + .1, .8), ("ding", p(3, 1) + .4, .4), ("stamp", p(3, 2) + .25, .9), ("gloom", p(4), .5), ("bigdon", KANE, .8), ("roll", KANE + .15, .5), ("cash", KANE + 1.1, .6), ("ring", p(5), .8), ("ring", p(5) + .8, .8), ("vine", p(5, 2), .9), ("siren", p(5, 2), .45), ("bigdon", p(5, 3), 1.), ("clang", p(5, 3) + .25, .6), ("ding", p(6), .3), ("don", p(6, 1), .8)] + [("stamp", p(6, 1) + .3 + i * .3, .6) for i in range(3)] + [("tada", p(6, 1) + 1.05, .45), ("whoosh", END - .4, .5)]
