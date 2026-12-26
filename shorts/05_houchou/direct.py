# 包丁：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1530
CAP = [(0, .33, 1.08, C, ["レストランを", "[クビ]になりました"]),
    (1, 0, .6, C, ["ある[人気イタリアン]", "チェーンの厨房には"]), (1, .6, 1.07, C, ["包丁が[1本もない]", "そうです"]),
    (2, 0, .57, C, ["野菜は[どこで切る]のか"]), (2, .57, 1.09, C, ["答えは、[工場]です"]),
    (3, 0, .5, C, ["工場で[まとめて準備]"]), (3, .5, 1.1, 1740, ["お店では", "[仕上げるだけ]"]),
    (4, 0, .47, C, ["すると厨房は[小さく]"]), (4, .47, 1.08, C, ["その分、[客席を]", "[増やせます]"]),
    (5, 0, .41, C, ["手間が減って、", "[席が増える]"]), (5, .41, 1.07, C, ["[安さを支える仕組み]", "の一つです"]),
    (6, 0, .48, C, ["速くやるよりも、", "[作業をなくす]"]), (6, .48, 1.17, C, ["だから今日も、包丁の", "[出番はありません]"])]
MUSIC = ([(57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65), (60, 64, 67, 71)], [0, None, 1, 2, None, 3, 2, None], 4)
def draw(im, t):
    if t < EV["kin"] + .1:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 170), "包丁、[クビ。]", 152, k)
    a = S[1] + D[1] * .6
    if a < t < S[2] - .1: x, y = anchor("rack", t); tag(im, (x, y - 150), "包丁 0本", 72, pop(t, a), RE)
    if EV["dive"] + .75 < t < S[3] + 1.3: text(im, (540, 230), "[工場で切る]", 130, pop(t, EV["dive"] + .75))
    if EV["shr"] < t < S[5] + .4: x, y = anchor("kit", t); tag(im, (190, y - 330), "厨房 小", 56, pop(t, EV["shr"]), "#2F7BF6")
    if EV["pops"][0] < t < S[5] + 2.0: x, y = anchor("hall", t); tag(im, (x + 60, y - 330), "客席 ふえる", 56, pop(t, EV["pops"][0]), GR)
    if EV["tag"] + 1.2 < t < S[6] - .15: text(im, (540, 230), "[安くできる]", 130, pop(t, EV["tag"] + 1.2))
    if EV["gone"] < t < EV["home"]: text(im, (540, 230), "[作業、消滅]", 130, pop(t, EV["gone"]))
    if S[1] <= t < S[6] - .1: text(im, (540, 90), "※報道をもとに簡単にしたイメージです", 34, stroke=5)
def sound():
    s_thud(.02, .5); s_ng(S[0] + .95, .3); s_thud(S[0] + 1.3, .5); s_whoosh(EV["kin"], .6, .7); s_pop(EV["kin"] + 1.0, 420, .35)
    for k in range(8): s_tick(S[1] + 2.2 + k * .16, .13)
    s_ng(S[1] + D[1] * .6, .22)
    for k in range(3): s_pop(S[2] - .35 + k * .15, 420 + k * 70, .3)
    s_whoosh(EV["dive"], .6, .8); s_thud(EV["dive"] + .75, .5)
    for k in range(int((S[4] - EV["dive"] - .8) / .19)): s_tick(EV["dive"] + .8 + k * .19, .15)
    s_whoosh(S[3] + 1.35, .4, .7)
    for k, a in enumerate(EV["dish"]): s_ok(a, .13)
    s_whoosh(EV["shr"], .5, .7); s_thud(EV["shr"] + .65, .45)
    for k, a in enumerate(EV["pops"]): s_pop(a, 400 + k * 70, .35)
    for k in range(3): s_pop(EV["tag"] + [0, .45, .85][k], 700 - k * 130, .3)
    s_tada(EV["tag"] + 1.25)
    for k in range(10): s_tick(EV["chop"] + k * .092, .3)
    s_whoosh(EV["gone"], .4, .3); s_pop(EV["gone"] + .15, 300, .4); s_whoosh(EV["home"], .5, .6)
