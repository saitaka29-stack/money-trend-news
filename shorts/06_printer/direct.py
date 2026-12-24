# プリンターのインク：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1600
CAP = [(0, .62, 1.06, C, ["不思議に", "思いませんか？"]),
    (1, 0, .56, C, ["実は、本体は[もうけ]が", "ほとんど出ない値段で"]), (1, .56, 1.07, C, ["売られる[ことがあります]"]),
    (2, 0, .4, C, ["では、[どこで稼ぐ]のか"]), (2, .4, .82, C, ["答えは、あとから", "[何度も買う]"]), (2, .82, 1.07, C, ["[インク]です"]),
    (3, 0, .4, C, ["本体が安いと", "[買いやすい]"]), (3, .4, 1.06, C, ["使い続けるほど", "[インクが売れていく]"]),
    (4, 0, .5, C, ["最近は逆に", "[本体を高め]にして"]), (4, .5, 1.05, C, ["[インクを安く]した", "モデルもあります"]),
    (5, 0, .4, C, ["だから、選ぶときは"]), (5, .4, 1.07, C, ["[本体＋インク]を", "足した値段で見る"]),
    (6, 0, .55, C, ["[安い入り口]の先に", "もうけがある"]), (6, .55, 1.12, C, ["それが", "[プリンターの商売]です"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (57, 60, 64, 69), (55, 59, 62, 67)], [0, 1, None, 2, 3, None, 2, 1], 3)
def draw(im, t):
    if t < S[1] - .3:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 220), "プリンターは安いのに", 98, k); text(im, (540, 380), "[インクが高い!?]", 142, k)
    if t < S[1] - .3 or fidx(t) / T["fps"] >= EV["back"]:     # 3D側のコマと同時に切り替える
        x, y = anchor("p0", t); tag(im, (x, y), "安い!", 66, 1, "#2F6BFF")
        if EV["fall"] - .1 < t < END - .95: x, y = anchor("i0", t); tag(im, (x, y), "高い!", 74, pop(t, EV["fall"] - .1), RE)
    if S[1] + .2 < t < S[3] - .15: x, y = anchor("p1", t); tag(im, (x, y - 30), "本体", 56, pop(t, S[1] + .2), "#2F6BFF")
    if S[1] + .2 < t < S[4] - .3:
        x, y = anchor("pig", t); s, b = ("メーカーのもうけ", DK) if t < EV["coin1"] + .5 else ("もうけ ほぼなし", RE) if t < S[2] else ("もうけは…?", RE) if t < EV["ans"] else ("メーカーのもうけ", GR)
        tag(im, (x - 20, y - 30), s, 44, 1, b)
    if EV["ans"] + .5 < t < S[3] - .15: x, y = anchor("inks", t); tag(im, (x - 30, y + 330), "インク", 62, pop(t, EV["ans"] + .5), RE)
    if S[4] + .1 < t < S[5] - .3:
        x, y = anchor("p2", t); tag(im, (x, y - 40), "本体は高め", 66, pop(t, S[4] + D[4] * .22), "#2F6BFF")
        if t > S[4] + D[4] * .55: x, y = anchor("bot", t); tag(im, (x, y + 75), "インクは安め", 66, pop(t, S[4] + D[4] * .55), GR)
        text(im, (540, 230), "大容量タンクの機種", 96, pop(t, S[4] + .1))
    if S[5] <= t < S[6] - .35:
        x, y = anchor("l", t); tag(im, (x, y + 95), "本体が安い機種", 42, pop(t, S[5] + .3), DK); x, y = anchor("r", t); tag(im, (x, y + 95), "本体が高めの機種", 42, pop(t, S[5] + .3), DK)
        if t > EV["sum"]: text(im, (540, 290), "[合計で見る!]", 130, pop(t, EV["sum"]))
    if S[5] <= t < S[6] - .35: text(im, (540, 90), "※値段の割合はイメージです", 34, stroke=5)
def sound():
    s_whoosh(EV["fall"] - .3, .4, .35); s_thud(EV["fall"] + .1, .9); s_pop(EV["fall"] + .15, 620, .35); s_pop(.05, 420, .25)
    s_whoosh(S[1] - .25, .5, .5); s_pop(S[1] + .4, 420, .25); s_whoosh(EV["coin1"], .25, .4); s_ok(EV["coin1"] + .42, .12); s_ng(EV["coin1"] + .6, .3)
    for i, a in enumerate(EV["drop"]): s_thud(a + .28, .35); s_pop(a + .3, 420 + i * 70, .25)
    s_tada(EV["ans"] + .85)
    for i, a in enumerate(EV["eat"]): s_pop(a, 360 + i * 30, .28); s_ok(a + .64, .17); s_whoosh(a + .2, .16, .4)
    s_whoosh(S[4] - .3, .5, .5); s_pop(S[4], 380, .3)
    for i in range(4): s_pop(S[4] + D[4] * .5 + i * .1, 450 + i * 60, .28)
    s_whoosh(S[5] - .3, .5, .5)
    for a in EV["stk"]: s_thud(a + .2, .4)
    s_ok(EV["sum"], .2); s_whoosh(S[6] - .35, .5, .5); s_whoosh(EV["open"], .4, .6); s_tada(EV["open"] + .75)
    s_whoosh(EV["back"] - .1, .5, .35); s_thud(EV["back"] + .05, .4); s_whoosh(END - 1.0, .3, .6)
