# ニンジン：字幕・効果音・曲。主役の音は「ポリッ」。曲の2拍目と4拍目もかじる音。電話の前だけ曲が止まる
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(V)), "common/sfx.py")).read(), "sfx.py", "exec"))
C = 1610
if EN:
    CAP = [(0, .55, 1.14, C, ["[aren't babies]"]), (1, 0, .46, C, ["Most are [big carrots]"]), (1, .46, 1.1, C, ["cut and", "[polished down]"]), (2, 0, 1.1, C, ["It started with a", "California [farmer's problem]"]),
        (3, 0, .42, C, ["Tons of his carrots"]), (3, .42, 1.08, C, ["were [too bent or broken]", "to sell"]), (4, 0, .34, C, ["So he [cut] some small"]), (4, .34, .56, C, ["[peeled] them"]), (4, .56, 1.1, C, ["and sent them", "to [a store]"]),
        (5, 0, .5, C, ["The next day,", "[the store called]"]), (5, .5, 1.08, C, ["They [only wanted those]"]), (6, 0, .56, C, ["Same carrot, [new shape],", "[new value]"]), (6, .56, 1.2, C, ["That's why", "[the little ones win]"])]
    HOOK = ("Baby carrots?", "[NOT babies!?]"); ADULT, BEFORE, UNSOLD, CUT, CALL, WANT, NOTE = "I'M GROWN UP!", "", "UNSOLD", "CUT + PEEL", "RING RING!", "MORE, PLEASE!", "*As told by the farmer himself"; ON, N2 = "CRUNCH!", "*How most baby carrots sold in stores are made"
else:
    CAP = [(0, .62, 1.1, C, ["[赤ちゃん]では", "ありません"]), (1, 0, .62, C, ["正体は、", "[大きなニンジン]を"]), (1, .62, 1.1, C, ["切って、[削ったもの]"]), (2, 0, 1.12, C, ["始まりは、アメリカの", "[農家の悩み]でした"]),
        (3, 0, .5, C, ["[曲がったり、折れたり]", "したニンジンが"]), (3, .5, 1.08, C, ["大量に", "[売れ残っていた]んです"]), (4, 0, .42, C, ["そこで、[小さく切って]"]), (4, .42, .66, C, ["[皮をむいて]"]), (4, .66, 1.08, C, ["お店に", "[届けてみると]"]),
        (5, 0, .5, C, ["次の日、", "[お店から電話]が"]), (5, .5, 1.08, C, ["[あれだけ欲しい]", "と言われたそうです"]), (6, 0, .46, C, ["価値は、", "[形を変えて]作れる"]), (6, .46, 1.18, C, ["だから今日も、小さな", "ニンジンは[大人気]です"])]
    HOOK = ("このニンジン", "[赤ちゃんじゃない!?]"); ADULT, BEFORE, UNSOLD, CUT, CALL, WANT, NOTE = "大人です!", "", "売れ残り", "切る+むく", "プルルル!", "もっと欲しい!", "※考えた農家本人が語った話です"; ON, N2 = "ポリッ!", "※お店で売られる多くのベビーキャロットの作り方です"
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, None, 1, 2, 3, None, 2, 1], 3)
quiet += [(S[4] + D[4] + .08, S[5] - .05)]
base = music
def music(*a): return mood(groove(base(*a), [(2, crunch(0), .2), (6, crunch(1), .2), (7, crunch(2), .1)]))
def draw(im, t):
    if t < S[1] - .16:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 200), HOOK[0], 125, k); text(im, (540, 370), HOOK[1], 150, k)
        if shown(t, .04, .75): text(im, (740, 640 - 60 * t), "[" + ON + "]", 120, pop(t, .04, .14))
        if t > EV["adult"] + .1: tag(im, (540, 620), ADULT, 80, pop(t, EV["adult"] + .1), "#3A2418")
    if shown(t, S[1], S[2] - .16): text(im, (540, 90), N2, 36, stroke=5)
    if shown(t, S[3] + D[3] * .55, S[4] - .16): tag(im, (540, 330), UNSOLD, 120, pop(t, S[3] + D[3] * .55), RE)
    if shown(t, S[4] + .1, EV["ring"]): tag(im, (540, 270), CUT, 90, pop(t, S[4] + .1), GR)
    if shown(t, EV["ring"], EV["pick"]): text(im, (540, 520), "[" + CALL + "]", 140, pop(t, EV["ring"], .15) * (1 + .03 * math.sin(t * 40)))
    if shown(t, S[5], EV["back"]): text(im, (540, 90), NOTE, 36, stroke=5)
    if shown(t, EV["want"], EV["back"]): tag(im, (560, 260), WANT, 80, pop(t, EV["want"]), "#FF7F11")
def sound():
    s_crunch(.02, 1.0); s_crunch(.3, .7, 1); [s_tick(.5 + k * .13, .1) for k in range(8)]
    for k in range(3): add(sfx, EV["adult"] + k * .1, tone(330 - 40 * k, .3, .06, ((1, 1), (2, .5))), .4); s_pop(EV["adult"] + .02 + k * .1, 500, .3)
    s_boing(EV["adult"] + .3, .35)
    for k in range(4): s_thud(EV["chop"] + k * .22, .6); s_crunch(EV["chop"] + k * .22, .5, k % 3)
    s_whoosh(EV["morph"], .5, .4); s_tada(EV["morph"] + .25, .22)
    add(sfx, S[2] + .2, swoop(420, 170, .7), .28); s_wave(S[2], 2.2, .15)
    for k in range(12): s_pop(S[3] + k * D[3] * .5 / 12, 240 + (k * 47) % 160, .3)
    s_thud(S[3] + D[3] * .55, .8); s_ng(S[3] + D[3] * .55, .35)
    t = EV["run"]; k = 0
    while t < EV["ring"] - .1: add(sfx, t, tone(150 if k % 2 else 210, .12, .04, ((1, 1), (2, .6), (3, .4))) + .5 * noise(.12, .03, 3), .32); t += .16; k += 1
    for k in range(5): s_crunch(EV["run"] + .5 + k * .62, .4, k % 3)
    for k in range(6): s_pop(EV["run"] + .7 + k * .4, 520 + 40 * k, .22)
    s_bell(EV["ring"], .7, .2); s_bell(EV["ring"] + 1.0, max(.1, min(.7, EV["pick"] - EV["ring"] - 1.0)), .13); s_tick(EV["pick"], .4); s_pop(EV["pick"] + .05, 380, .3)
    s_whoosh(EV["want"] - .05, .3, .3); s_ok(EV["want"] + .1, .25); s_tada(EV["want"] + .3, .12)
    s_whoosh(EV["back"], .3, .4); s_tada(S[6], .13); s_whoosh(EV["home"] - .1, .3, .4)
    for k in range(5): s_crunch(EV["home"] + .3 + k * .55, .3, k % 3)
