# 人類の金ぜんぶ：字幕・ラベル・音（common/overlay.py から読み込まれる）
sys.path.insert(0, V + "/../common")
from cine import vtext, label, note, star, grade, dim, bgm_wa, boom, splash, shine
CAP = []; bgm = lambda: bgm_wa(END, ((50, 57, 65), (53, 60, 65), (48, 55, 64), (50, 57, 62)), 10)
q = lambda i, k: S[i] + D[i] * k
def draw(im, t):
    grade(im); L = 400; A = lambda k: anchor(k, t)
    vtext(im, t, 0, S[1] - .1, ["人類の金、", "[これで全部]"], L + 40, 160, 128, first=True)
    vtext(im, t, S[1], q(1, .42), ["一辺およそ", "[二十二メートル]"], L, 160, 98); vtext(im, t, q(1, .42), S[2] - .1, ["大きな鳥居より", "[少し高い]だけ"], L, 160, 98)
    dim(im, t, S[1] + .9, S[2] - .15, A("cb"), A("ct"), "[約22m]", side=0); dim(im, t, q(1, .48), S[2] - .15, A("tb"), A("tt"), "16.6m", (255, 253, 246), 1)
    note(im, t, S[1], S[2] - .1, "※World Gold Council 推計（2025年末）", 1440); note(im, t, q(1, .48), S[2] - .1, "鳥居は、厳島神社の大鳥居の高さで比較", 1500)
    for a, b, c in ((S[2], q(2, .17), ["[指輪]も"]), (q(2, .17), q(2, .36), ["[金貨]も"]), (q(2, .36), q(2, .68), ["金庫の", "[延べ棒]も"]), (q(2, .68), S[3] - .1, ["ぜんぶ入れて", "[この大きさ]"])): vtext(im, t, a, b, c, L, 160, 112)
    vtext(im, t, S[3], EV["rise"] - .05, ["しかも", "金は"], L, 160, 112); vtext(im, t, EV["rise"] - .05, EV["stop"] - .05, ["[値段]が", "上がっても"], L, 160, 112); vtext(im, t, EV["stop"] - .05, S[4] - .1, ["急には", "[増やせない]"], L, 160, 112)
    p, c = A("price"), A("cube"); label(im, t, EV["rise"] + .8, S[4] - .15, "値段 [↑]", (p[0] - 20, p[1] - 45), 60); label(im, t, EV["stop"] + .1, S[4] - .15, "量 [→]", (c[0], c[1] + 480), 60)
    vtext(im, t, S[4], q(4, .43), ["欲しい人は", "[世界中]に"], L - 40, 160, 104); vtext(im, t, q(4, .43), EV["high"] - .03, ["量は", "[これだけ]"], L - 40, 160, 112); vtext(im, t, EV["high"] - .03, S[5] - .1, ["だから", "[高い]"], L - 40, 160, 124)
    vtext(im, t, S[5] - .1, S[6] - .1, ["[希少性]"], 645, 60, 168)
    if S[5] - .1 < t < S[6] - .1: star(im, (505, 610), 1.2 * math.sin(math.pi * min(1, (t - S[5] + .1) / 1.6)))
    vtext(im, t, S[6], q(6, .60), ["値段を決めるのは", "[すごさ]だけではなく"], L + 20, 160, 84); vtext(im, t, q(6, .60), END - .1, ["[足りなさ]です"], L, 160, 122)
def sound():
    add(sfx, EV["hit"] - .02, boom(), 1.5); add(sfx, EV["hit"], splash(2.6), 1.1); add(sfx, S[1] + .9, shine(), .4); s_pop(q(1, .48), 500, .3)
    for a in EV["item"]:
        s_whoosh(a, .45, .8)
        for k in range(7): add(sfx, a + .75 + k * .09, tone(1500 + 210 * (k * 3 % 5), .35, .07, BELL), .09)
    add(sfx, q(2, .68), boom(), .6)
    for k in range(9): s_pop(EV["rise"] + k * .1, 320 + k * 60, .22)
    add(sfx, EV["stop"] + .95, tone(1568, .5, .12, BELL), .15); s_whoosh(S[4] - .3, .5, .6); add(sfx, S[4], splash(2.5), .3); add(sfx, EV["high"], boom(), .8)
    s_whoosh(S[5] - .3, .5, .4); add(sfx, S[5] - .05, shine(), .6); add(sfx, S[5], boom(), 1.0); s_whoosh(S[6] - .3, .5, .6); s_whoosh(EV["up"], .6, 1.0)
