# お弁当の値上げ：描き文字・ナレーション枠・効果音
import os
sys.path[:0] = [V, os.path.join(V, "../common")]
import panels as pn
from page import *
AC = mg.YEL; CAP = []; J = (pn.STAIR + .2, pn.STAIR + .87, pn.STAIR + 1.37); base = make_base(W, T, pn, ((pn.YRS, 16), (J[2], 18), (pn.KORE, 20), (pn.POWER, 18), (pn.JUN, 14)))
C = 1590
LINES = [(1, 0, .23, C, ["[横浜名物]"], None), (1, .23, .52, C, ["[シウマイ弁当]"], None), (1, .52, 1.05, C + 40, ["2月に、[3年続けて]の値上げ"], "※2027年2月1日から1210円（税込）"),
    (2, 0, .33, C + 110, ["理由は[ホタテ]や"], None), (2, .33, .58, C + 110, ["[豚肉]"], None), (2, .58, 1.05, C + 110, ["[包む材料]の値上がり"], None),
    (3, 0, .33, C, ["でも[値上げ]は"], None), (3, .33, 1.05, C, ["お客さんが", "[離れる危険]もある"], None),
    (4, 0, .38, C, ["そこで効くのが"], None), (4, .38, .68, C, ["[「これじゃなきゃ」]"], None), (4, .68, 1.05, C, ["と[思われる力]"], None),
    (5, 0, .55, C, ["値上げしても", "[選ばれる力]を"], None), (5, .55, 1.05, C, ["[価格決定力]という"], None),
    (6, 0, .275, C + 60, ["[値段]を上げる前に"], None), (6, .275, .64, C + 60, ["[選ばれる理由]をつくる"], None), (6, .64, 1.1, C + 60, ["これが[商売の順番]"], None)]
def draw(im, t):
    if t < pn.P2 or t >= pn.LOOP:
        u = 0 if t >= pn.LOOP else t; k = 1 + .025 * math.sin(u * 9); caption(im, 150, ["このお弁当、[2年で]"], 78)
        letter(im, (290, 1390), "950円", 110, 4, WH); letter(im, (520, 1385), "→", 90, 4, WH); letter(im, (560, 1570), "1210円!?", 182, 4, AC, k)
        if t >= pn.WHY and t < pn.LOOP: balloon(im, (790, 1275), "何が起きた？", 50, pop(t, pn.WHY), (-.4, -1), True)
    elif t < pn.STAIR:
        letter(im, (540, 270), "横浜名物!", 190, 5, AC, pop(t, pn.P2 + .1, .3)); letter(im, (200, 1290), "ホカッ", 105, 12, WH, pop(t, pn.P2 + .3), RG)
    elif t < pn.P3:
        letter(im, (540, 250), "3年連続!", 195, 4, WH, pop(t, pn.STAIR + .1, .3))
        for i, (y, p) in enumerate((("2025", "1070円"), ("2026", "1180円"), ("2027", "1210円"))):
            a = anchor(f"s{i}", t)
            if a: x = (205, 540, 875)[i]; tagm(im, (x, a[1]), y, 46, pop(t, J[i])); letter(im, (x, a[1] + 105), p, 74 if i < 2 else 80, 0, WH, pop(t, J[i] + .06))
    elif t < pn.P4:
        for i, (s, y, u) in enumerate((("ホタテ", 105, pn.P3 + .25), ("豚肉", 740, pn.BUTA), ("包む材料", 1245, pn.HAKO))): tagm(im, ((170, 150, 190)[i], y), s, 58, pop(t, u))
    elif t < pn.P5:
        if t < pn.AWAY: letter(im, (540, 300), "でも…", 190, 4, WH, pop(t, pn.P4 + .1))
        else: letter(im, (540, 300), "高いなあ…", 150, 4, WH, pop(t, pn.AWAY)); letter(im, (830, 1320), "スタスタ", 100, -8, WH, pop(t, pn.AWAY + .25), RG)
    elif t < pn.P6:
        if t < pn.KORE: letter(im, (540, 270), "似たお弁当の中で", 112, 4, WH, pop(t, pn.P5 + .1))
        else: balloon(im, (540, 360), "これじゃ\nなきゃ!!", 125, pop(t, pn.KORE), (-.35, 1), True)
    elif t < pn.P7:
        if t < pn.POWER: letter(im, (540, 270), "値上げしても…", 130, 4, WH, pop(t, pn.P6 + .1))
        else: letter(im, (540, 270), "価格決定力!!", 160, 4, AC, pop(t, pn.POWER, .3))
    else:
        letter(im, (135, 140), "1", 150, 0, AC, pop(t, pn.RIYU, .3)); letter(im, (135, 1010), "2", 150, 0, AC, pop(t, pn.JUN, .3))
        if t >= pn.RIYU: letter(im, (610, 135), "選ばれる理由", 112, 3, WH, pop(t, pn.RIYU + .05))
        if t < pn.JUN: balloon(im, (800, 1130), "まだ!", 74, pop(t, pn.P7 + .35), (-.4, 1))
        else: letter(im, (600, 1080), "そのあと値段", 105, 3, WH, pop(t, pn.JUN + .05))
    captions(im, t, pn, LINES)
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 69), (62, 65, 69, 72), (55, 59, 62, 67)], [0, None, 2, 1, 3, 2, None, 1], 0)
def sound():
    for k in range(3): s_pop(.5 + .45 * k, 380 + 70 * k, .3)
    s_thud(pn.YRS, .8); s_ok(pn.YRS + .1); s_pop(pn.WHY, 520, .4); s_whoosh(pn.P2 - .1, .5, .35); s_tada(pn.P2 + .1); s_whoosh(pn.STAIR - .1, .5, .35)
    for i, u in enumerate(J): s_thud(u, .4 + .2 * i); s_pop(u, 380 + 90 * i, .35)
    for k in range(3): s_whoosh(pn.P3 - .1 + k * .1, .3, .3)
    for i, u in enumerate((pn.P3 + .25, pn.BUTA, pn.HAKO)): s_pop(u, 420 + 60 * i, .4); s_ng(u + .1, .15)
    s_whoosh(pn.P4 - .1, .5, .35); s_ng(pn.AWAY, .25)
    for k in range(9): s_tick(pn.AWAY + .1 + k * .17, .25)
    s_whoosh(pn.P5 - .1, .5, .35); s_thud(pn.KORE, .9); s_tada(pn.KORE + .05); s_whoosh(pn.P6 - .1, .5, .35); s_thud(pn.POWER, .9); s_tada(pn.POWER + .05)
    s_whoosh(pn.P7 - .1, .5, .35); s_ok(pn.RIYU); s_pop(pn.RIYU + .1, 500, .35); s_thud(pn.JUN, .7); s_ok(pn.JUN + .1); s_whoosh(pn.LOOP - .12, .5, .3)
