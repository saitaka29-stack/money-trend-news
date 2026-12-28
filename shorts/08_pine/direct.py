# パイナップル：字幕・効果音・曲。主役の音は王様のファンファーレ。船が着くと曲がへたり、王冠が落ちて鳴る
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(V)), "common/sfx.py")).read(), "sfx.py", "exec"))
C = 1610
if EN:
    CAP = [(0, .56, 1.12, C, ["[not eat them]"]), (1, 0, .4, C, ["In [1700s Britain]"]), (1, .4, 1.08, C, ["they were incredibly", "[hard to grow]"]), (2, 0, 1.12, C, ["Just [having one]", "showed you were [rich]"]),
        (3, 0, .5, C, ["So some businesses"]), (3, .5, 1.12, C, ["[rented them out]", "for the night"]), (4, 0, .55, C, ["You [showed it off]", "at your party"]), (4, .55, 1.08, C, ["then it went to", "[the next house]"]),
        (5, 0, .62, C, ["Then [steamships]", "brought in plenty"]), (5, .62, 1.08, C, ["and [the magic faded]"]), (6, 0, .42, C, ["People pay for [rare]"]), (6, .42, 1.2, C, ["That's how a fruit", "[became king]"])]
    HOOK = ("A pineapple", "[for RENT!?]"); DONT, LUX, RENT, NEXTT, CHEAP, NOTE = "DON'T EAT ME!", "SUPER RARE!", "1 NIGHT ONLY", "NEXT HOUSE!", "TOO MANY!", "*Britain in the 1700s. Scenes are illustrative."
else:
    CAP = [(0, .56, 1.1, C, ["[食べずに、借りる物]", "だったんです"]), (1, 0, .4, C, ["300年ほど前の", "[イギリス]では"]), (1, .4, .72, C, ["[育てる]のが", "とても難しく"]), (1, .72, 1.06, C, ["[超高級品]"]), (2, 0, .4, C, ["持っているだけで"]), (2, .4, 1.14, C, ["[お金持ちの証]でした"]),
        (3, 0, .45, C, ["そこで現れたのが"]), (3, .45, 1.1, C, ["[一晩だけ貸し出す]", "商売"]), (4, 0, .36, C, ["パーティーで[飾って]"]), (4, .36, .66, C, ["[見せびらかして]"]), (4, .66, 1.12, C, ["また[次の家]へ"]),
        (5, 0, .56, C, ["でも、[船でたくさん]", "届くようになると"]), (5, .56, 1.08, C, ["[特別]では", "なくなりました"]), (6, 0, .5, C, ["人は、[珍しさ]にも", "お金を払う"]), (6, .5, 1.18, C, ["だから昔、パイナップルは", "[王様]でした"])]
    HOOK = ("パイナップルを", "[借りる!?]"); DONT, LUX, RENT, NEXTT, CHEAP, NOTE = "食べないで!", "めったにない!", "一晩レンタル", "次の家へ!", "いっぱい来た!", "※1700年代ごろのイギリスの話をもとにしたイメージです"
MUSIC = ([(60, 64, 67, 72), (59, 62, 67, 74), (57, 60, 64, 72), (53, 60, 65, 69)], [0, 2, 1, 2, 3, 2, 1, 2], 2)
quiet += [(EV["arr"] - .05, S[5] - .1), (EV["fall"] - .05, S[6] - .1)]
base = music
def harp(f): return tone(f, .5, .13, ((1, 1), (2, .7), (3, .5), (4, .35), (6, .2)))
def music(*a):
    b = base(*a); bar = END / 16
    for q in range(16):
        for e, m in ((0, (67, 72)), (4, (71, 74)), (6, (72, 76))):
            for x in m: add(b, q * bar + e * bar / 8, harp(440 * 2 ** ((x + 2 - 69) / 12)), .035, True)
    return mood(b)
def draw(im, t):
    if t < S[1] - .16:
        k = 1 + .03 * math.sin(t * 6)
        text(im, (540, 170), HOOK[0], 125, k); text(im, (540, 330), HOOK[1], 165, k)
        if shown(t, EV["fork"], EV["tag"] + .5): x, y = anchor("king", t); tag(im, (800, 850), DONT, 70, pop(t, EV["fork"]), RE)
    if shown(t, S[1], S[3] - .16): text(im, (540, 90), NOTE, 36, stroke=5)
    if shown(t, S[1] + D[1] * .7, S[2] - .16): tag(im, (540, 330), LUX, 110, pop(t, S[1] + D[1] * .7), "#B8860B")
    if shown(t, EV["hand"] - .2, S[4] - .16): tag(im, (540, 330), RENT, 100, pop(t, EV["hand"] - .2), RE)
    if shown(t, EV["next"], EV["arr"]): tag(im, (540, 330), NEXTT, 100, pop(t, EV["next"] + .05), "#2F6BE6")
    if shown(t, EV["pour"] + .3, EV["back"]): tag(im, (540, 250), CHEAP, 105, pop(t, EV["pour"] + .3), RE)
def sound():
    s_fanfare(.0, .13); s_whoosh(EV["fork"] - .05, .4, .3); s_boing(EV["fork"] + .35, .5); s_ok(EV["tag"], .25); s_pop(EV["tag"] + .4, 500, .3)
    s_wave(S[1] - .2, 2.4, .35); s_wave(S[1] + 1.4, 2.2, .3)
    for k in range(7): s_pop(EV["grow"] + k * .17, 300 + 60 * k, .28)
    s_tada(S[1] + D[1] * .7, .2); s_whoosh(EV["show"] - .05, .5, .4)
    for k, m in enumerate((72, 76, 79)): add(sfx, EV["show"] + .3 + k * .01, brass(m, .6), .05)
    for k in range(3): s_tick(S[3] + .1 + k * .15, .15)
    for k in range(4): add(sfx, EV["hand"] - .3 + k * .09, tone(1900 + 200 * k, .4, .09, BELL), .12)
    s_ok(EV["hand"] + .45, .22); s_pop(S[4] - .15, 700, .5); s_tada(S[4], .18)
    t = EV["next"]; s_whoosh(t - .1, .4, .4); k = 0
    while t < EV["arr"] - .1: add(sfx, t, tone(620 if k % 2 else 480, .1, .02, ((1, 1), (2.7, .4))), .4); t += .17; k += 1
    add(sfx, EV["arr"] - .05, brass(41, .7) + .8 * brass(48, .7), .11); s_wave(EV["arr"] - .3, 1.3, .3)
    t = EV["pour"] + .35; k = 0
    while t < EV["back"] - .45: s_pop(t + .25, 260 + (k * 53) % 260, .13); t += .115; k += 1
    f = EV["fall"]; add(sfx, f, swoop(1100, 260, .5), .22); [add(sfx, f + .5 + a, tone(1400 - 180 * k, .5, .12, BELL), .3 * .6 ** k) for k, a in enumerate((0, .16, .27))]; s_ng(f + .55, .3)
    s_whoosh(EV["back"], .3, .4); s_ok(EV["crown"] + .28, .25); s_fanfare(EV["crown"] + .3, .055)
