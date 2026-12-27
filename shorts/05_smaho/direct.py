# スマホとAI：描き文字・ナレーション枠・効果音
import os
sys.path[:0] = [V, os.path.join(V, "../common")]
import panels as pn
from page import *
AC = mg.YEL; CAP = []; base = make_base(W, T, pn, ((pn.WHO, 18), (pn.MEM, 12), (pn.HALF + .25, 18), (pn.UPP, 14), (pn.TUG, 14)))
C = 1590
LINES = [(1, 0, .33, C, ["スマホの中には"], None), (1, .33, 1.05, C, ["[メモリ]という", "記憶の部品がある"], None),
    (2, 0, .57, C, ["[AIを動かす施設]も"], None), (2, .57, 1.05, C + 40, ["メモリを[大量]に使う"], None),
    (3, 0, .59, C, ["工場は[AI向けを優先]"], None), (3, .59, 1.05, C + 60, ["[スマホ向け]が足りない"], None),
    (4, 0, .36, C, ["[安いスマホ]では"], None), (4, .36, 1.05, C, ["部品代の[半分以上]が", "メモリ、という調査も"], "※Counterpoint調べ 各年7〜9月期"),
    (5, 0, .36, C, ["[欲しい人]が増えて"], None), (5, .36, .68, C + 60, ["[物]が足りないと"], None), (5, .68, 1.05, C + 110, ["[値段]は上がる"], None),
    (6, 0, .38, C, ["あなたの[スマホ]は"], None), (6, .38, 1.1, C, ["[AI]と部品を", "[取り合っている]"], "※値上げには円安などの影響もあります")]
def draw(im, t):
    A = lambda n: anchor(n, t)
    if t < pn.P2 or t >= pn.LOOP:
        u = 0 if t >= pn.LOOP else t; k = 1 + .025 * math.sin(u * 9)
        if t < pn.WHO or t >= pn.LOOP:
            letter(im, (540, 190), "スマホ値上げ", 142, 4, WH, 1); letter(im, (200, 560), "ゴゴ", 105, 14, WH, 1 + .06 * math.sin(u * 16), RG); letter(im, (890, 560), "ゴゴ", 105, -14, WH, 1 + .06 * math.cos(u * 16), RG)
            letter(im, (540, 1560), "犯人は誰?", 185, 4, AC, k)
        else: letter(im, (540, 190), "犯人は…", 170, 4, WH, 1); letter(im, (540, 1660), "AIかも!?", 200, 4, AC, pop(t, pn.at(0, .74), .3))
    elif t < pn.P3:
        if t >= pn.MEM: letter(im, (540, 270), "メモリ", 215, 4, AC, pop(t, pn.MEM, .3)); balloon(im, (700, 1290), "写真もアプリも\nここが覚える", 50, pop(t, pn.at(1, .55)), (.3, -1))
        else: letter(im, (540, 270), "スマホの中身", 145, 4, WH, pop(t, pn.P2 + .1))
    elif t < pn.P4:
        if t < pn.EAT: letter(im, (540, 270), "AIの施設", 180, 4, WH, pop(t, pn.P3 + .15))
        else: letter(im, (230, 930), "バク", 135, 12, WH, 1 + .15 * math.sin(t * 16), RG); letter(im, (850, 960), "バク", 135, -12, WH, 1 - .15 * math.sin(t * 16), RG)
    elif t < pn.P5:
        if t < pn.LACK: letter(im, (540, 300), "AIが優先!", 175, 4, AC, pop(t, pn.at(3, .24), .3)); tagm(im, (300, 1330), "作る側", 56, pop(t, pn.P4 + .25)); tagm(im, (780, 1330), "AI向け", 56, pop(t, pn.P4 + .4))
        else: tagm(im, (170, 110), "AI向け", 56); tagm(im, (200, 980), "スマホ向け", 56, pop(t, pn.LACK + .15)); letter(im, (790, 1010), "しーん…", 100, -4, WH, pop(t, pn.LACK + .3), RG)
    elif t < pn.P6:
        letter(im, (540, 200), "部品代のうち", 110, 3, WH, pop(t, pn.P5 + .1)); letter(im, (540, 370), "メモリの割合", 130, 3, AC, pop(t, pn.P5 + .2))
        if A("b0"):
            tagm(im, (A("b0")[0], A("b0")[1] + 75), "2025年", 58, pop(t, pn.P5 + .25)); tagm(im, (A("b1")[0], A("b1")[1] + 75), "2026年", 58, pop(t, pn.P5 + .35))
            letter(im, A("m0"), "20%", 105, 0, WH, pop(t, pn.P5 + .5)); letter(im, (A("m1")[0] - 14, A("m1")[1]), "54%", 138, 4, WH, pop(t, pn.HALF + .25, .3))
    elif t < pn.P7:
        if t < pn.FEW: letter(im, (540, 300), "欲しい!!", 215, 5, WH, pop(t, pn.P6 + .1, .3))
        else:
            tagm(im, (225, 105), "欲しい人 ↑", 58)
            if t < pn.UPP: letter(im, (540, 900), "これだけ!?", 135, -3, WH, pop(t, pn.FEW + .15))
            else: letter(im, (900, 1275), "グーン", 88, 14, WH, pop(t, pn.UPP + .1), RG)
            tagm(im, (140 if t >= pn.UPP else 160, 760), "物 ↓", 58, pop(t, pn.FEW + .1))
    else:
        letter(im, (540, 270), "あなたのスマホ" if t < pn.TUG else "取り合い中!!", 128 if t < pn.TUG else 165, 4, WH, pop(t, pn.P7 + .1 if t < pn.TUG else pn.TUG, .3)); letter(im, (540, 1290), "グググ…", 120, 6, WH, 1 + .06 * math.sin(t * 22), RG)
    captions(im, t, pn, LINES)
MUSIC = ([(57, 60, 64, 67), (55, 59, 62, 67), (53, 57, 60, 64), (52, 56, 59, 64)], [0, None, 1, 2, 3, None, 2, 1], 2)
def sound():
    for k in range(4): add(sfx, .05 + k * .5, tone(58, .5, .25, ((1, 1), (2, .5), (3, .3))), .35)
    s_whoosh(pn.WHO - .1, .55, .4); s_thud(pn.WHO + .08, .8); s_ng(pn.at(0, .74), .25); s_whoosh(pn.P2 - .1, .5, .4); s_pop(pn.MEM, 380, .4); s_tada(pn.MEM + .1); s_whoosh(pn.P3 - .1, .5, .35)
    for k in range(12): s_tick(pn.P3 + .15 + k * .13, .16)
    s_whoosh(pn.EAT - .1, .5, .3)
    for k in range(5): s_pop(pn.EAT + .15 + k * .3, 240, .35)
    s_whoosh(pn.P4 - .1, .5, .35); s_ok(pn.at(3, .24))
    for k in range(7): s_tick(pn.P4 + .3 + k * .28, .25)
    s_whoosh(pn.LACK - .1, .4, .35); s_ng(pn.LACK + .25, .25); s_whoosh(pn.P5 - .1, .5, .35); s_pop(pn.P5 + .4, 420); s_whoosh(pn.HALF, .5, .4); s_thud(pn.HALF + .25, .8); s_ok(pn.HALF + .35)
    s_whoosh(pn.P6 - .1, .5, .3)
    for k in range(4): s_pop(pn.P6 + .15 + k * .2, 420 + 70 * k, .3)
    s_whoosh(pn.FEW - .1, .5, .3); s_ng(pn.FEW + .2, .2); s_whoosh(pn.UPP - .1, .6, .5); s_ok(pn.UPP + .3); s_whoosh(pn.P7 - .1, .5, .3); s_thud(pn.TUG, .8)
    for k in range(6): s_thud(pn.TUG + .3 + k * .25, .25)
    s_whoosh(pn.LOOP - .12, .5, .3)
