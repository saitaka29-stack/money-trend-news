"""切腹最中：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["119人中[118人]が"]), (0, 1, 2, ["この[名前]に", "[反対]しました"]), (1, 0, 1, ["その名も、"]), (1, 1, 2, ["[切腹最中]"]), (1, 2, 3, ["東京・[新橋]の和菓子です"]), (2, 0, 1, ["お店の近くは、"]), (2, 1, 2, ["[忠臣蔵]の殿様が", "切腹した場所"]),
    (3, 0, 1, ["でも、"]), (3, 1, 2, ["[縁起が悪い]と、"]), (3, 2, 3, ["周りは[大反対]"]), (4, 0, 1, ["ところが、"]), (4, 1, 1.5, ["会社員が[おわび]の"]), (4, 1.5, 2, ["[手土産]に使い始めます"]), (5, 0, 1, ["多い日には、"]), (5, 1, 2, ["1日に[7000個]も", "売れたそうです"]),
    (6, 0, 1, ["[忘れられない名前]は、"]), (6, 1, 2, ["[最強の宣伝]なのです。"])]
else: _c = [(0, 0, .52, ["[118 out of 119]", "people"]), (0, .52, 1, ["said [no]", "to this name"]), (1, 0, 1, ["It's called", "[Seppuku Monaka,]"]), (1, 1, 2, ["the [harakiri cake,]"]), (1, 2, 3, ["a sweet from [Tokyo]"]), (2, 0, .4, ["The shop is near"]), (2, .4, 1, ["where a [samurai lord]", "met his end"]),
    (3, 0, .5, ["But almost everyone", "said the name"]), (3, .5, 1, ["was [bad luck]"]), (4, 0, .66, ["Then [office workers]", "started bringing it"]), (4, .66, 1, ["to [apologize]"]), (5, 0, 1, ["On busy days,"]), (5, 1, 2, ["the shop reportedly", "sold [7,000] of them"]), (6, 0, .5, ["A name", "[nobody forgets]"]), (6, .5, 1, ["is the", "[strongest ad]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    text(im, (540, 165), L("119人中118人が反対", "118 OF 119 SAID NO!"), L(96, 82), k); text(im, (540, 310), L("[その名前とは!?]", "[WHAT NAME?!]"), L(132, 132), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t > EV["up"]: shout(im, (540, 530), L("反対!!", "NO!!"), L(190, 250), q(EV["up"] + .05) * w, 9)
        if t > S[0] + D[0] * .7: y = at("yes", t); bubble(im, (840, 1000), L("賛成…", "I'm in..."), 56, q(S[0] + D[0] * .7), (y[0], y[1] - 5))
        title(im, t)
        text(im, (540, 1838), L("※お店が行ったアンケートの話として紹介されている数字", "*From the shop's own survey, as told in interviews"), 34)
    elif t < c[2]:
        if t > EV["open"]: b = at("be", t); shout(im, (190, 1290), L("パカッ!", "POP!"), L(150, 200), q(EV["open"]) * w, 9, "#FFE03A")
        if t < EV["rev"]: shout(im, (540, 300), L("その名も…", "INTRODUCING..."), L(170, 170), q(c[1] + .05), 4, "#FFE03A")
        else: tag(im, (540, 130), L("東京・新橋の和菓子", "A SWEET FROM TOKYO"), 62, q(EV["rev"] + .3), "#7A3B50")
    elif t < c[3]:
        tag(im, (540, 170), L("名前の由来", "WHERE THE NAME COMES FROM"), L(84, 54), q(c[2] + .08), "#3E5C9A"); l = at("ld", t)
        if t > c[2] + .7: shout(im, (540, 420), L("忠臣蔵の殿様", "A SAMURAI LORD"), L(150, 160), q(c[2] + .7), 4, "#FFE03A")
    elif t < c[4]:
        if t < EV["noo"]: shout(im, (540, 250), L("縁起が悪い!", "BAD LUCK!"), L(170, 230), q(EV["bad"]) * w, 5, "#8FA2FF"); bubble(im, (240, 560), L("やめて!", "Don't!"), 60, q(c[3] + .3), (at("a", t)[0] + 40, at("a", t)[1]), True) if t > c[3] + .3 else None
        else: shout(im, (540, 270), L("大反対!!", "NO WAY!!"), L(230, 260), q(EV["noo"]) * w, 6)
    elif t < c[5]:
        if t < EV["laf"]:
            x = at("cl", t); bubble(im, (770, 440), L("どうしてくれる!", "Explain this!"), 58, q(c[4] + .1), (x[0], x[1] - 20), True)
            if t > c[4] + .5: bubble(im, (290, 640), L("すみません…!", "So sorry...!"), 56, q(c[4] + .5), (at("wk", t)[0], at("wk", t)[1] + 20))
        else: shout(im, (540, 260), L("ぷっ!!", "PFFT!!"), 260, q(EV["laf"]) * w, 7, "#FF3D7F"); bubble(im, (760, 560), L("腹を切ったか!", "Ha! Seppuku?!"), 58, q(EV["laf"] + .25), (at("cl", t)[0], at("cl", t)[1] - 10)) if t > EV["laf"] + .25 else None
    elif t < c[6]:
        n = int(7000 * min(1, max(0, (t - c[5] - .1) / max(.5, EV["cnt"] + .9 - c[5]))) ** 1.6)
        shout(im, (540, 230), L(f"{n}個!!" if n >= 7000 else f"{n}個", f"{n:,}!!" if n >= 7000 else f"{n:,}"), L(190, 280), 1 if n < 7000 else w, 5)
        text(im, (540, 1838), L("※お店への取材記事より。多い日の数", "*Peak-day figure from an interview with the shop"), 38)
    elif t < EV["brk"]:
        if t > EV["ad"]: shout(im, (540, 240), L("名前が宣伝!!", "THE NAME IS THE AD!"), L(172, 142), q(EV["ad"]) * w, 5)
    else: title(im, t)

# ---------- 音：和風（拍子木と太鼓） ----------
MUSIC = ([(57, 60, 64, 69), (57, 62, 64, 69), (53, 57, 60, 64), (52, 57, 59, 64)], [0, None, 3, 2, None, 1, 2, None], 0)
def s_clap(t, g=.35): add(sfx, t, tone(1180, .22, .03, ((1, 1), (2.2, .6), (3.7, .3))) + .4 * noise(.22, .008, 2), g)
def s_drum(t, g=.7): add(sfx, t, tone(98, .6, .16, ((1, 1), (1.6, .4))) + .4 * noise(.6, .02, 5), g)
def sound():
    c, e = EV["cut"], EV
    s_drum(.02, .6); s_whoosh(e["up"] - .1, .5, .35); s_boom(e["up"] + .1, .8)
    for k in range(9): s_pop(e["up"] + .02 * k, 260 + 40 * (k % 4), .13)
    s_boing(S[0] + D[0] * .7, 420, .24)
    for k in range(5): s_clap(c[1] + .05 + (e["rev"] - c[1]) * (1 - .62 ** k) * 1.05, .22)
    s_drum(e["rev"], .9); s_clap(e["rev"], .4); s_pop(e["open"], 300, .4); s_tada(e["open"] + .06, .14)
    s_drum(c[2] + .05, .4); s_glint(c[2] + .7, .07); s_drum(c[2] + .7, .45)
    s_boom(e["bad"], .6); [s_pop(c[3] + .1 + .1 * k, 350 + 60 * k, .2) for k in range(4)]; s_boom(e["noo"], .85); s_ng(e["noo"] + .1, .24)
    s_ng(c[4] + .08, .22); s_whoosh(e["giv"], .35, .35); s_riser(e["laf"] - .3, .28, .3); s_boing(e["laf"], 480, .36); s_tada(e["laf"] + .08, .18)
    m = e["cnt"] + .9 - c[5]
    for k in range(28): s_coin(c[5] + .1 + m * k / 28, .07)
    s_drum(c[5] + .1 + m, .9); s_glint(c[5] + .15 + m, .12)
    s_whoosh(c[6], .35, .3); s_drum(c[6] + .15, .5); s_riser(e["ad"] - .3, .28, .3); s_boom(e["ad"], .85); s_clap(e["ad"], .4); s_glint(e["ad"] + .1, .12); s_whoosh(e["brk"], .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["up"] + .1, 0), (c[1], e["rev"], 0), (c[2], c[3], .7), (e["noo"], c[4], .4), (c[4], e["laf"] - .3, .35), (e["laf"] - .3, e["laf"], 0), (e["ad"] - .3, e["ad"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
