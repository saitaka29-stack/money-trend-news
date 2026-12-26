# 1兆円：字幕・高さの数字・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, .42, 1.06, C, ["[どこまで届く]と", "思いますか？"]),
    (1, 0, .48, C, ["百万円の札束は"]), (1, .48, 1.06, C, ["たったの[1センチ]"]),
    (2, 0, .54, C, ["1億円で、[1メートル]"]), (2, .54, 1.06, C, ["まだ、[子どもの背丈]", "くらい"]),
    (3, 0, .53, C, ["1000億円で、[1キロ]"]), (3, .53, 1.06, C, ["[東京タワー]を", "軽く超えます"]),
    (4, 0, .53, C, ["そして1兆円は、[10キロ]"]), (4, .53, 1.05, 1760, ["富士山もエベレストも", "[はるか下]"]),
    (5, 0, .36, C, ["同じ[お金持ち]でも"]), (5, .36, 1.05, C, ["1億と1兆は", "[1万倍]ちがう"]),
    (6, 0, .5, C, ["大きな数字は", "[見える形]に変える"]), (6, .5, 1.12, 1760, ["それだけで", "[伝わり方]は変わります"])]
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 1, 2, 3, None, 2, 3, 1], 4)
cl = lambda x: max(0., min(1., x))
def draw(im, t):
    if t < EV["up"] + .55 or t > EV["land"] + .1:
        k = (1 + .03 * math.sin((t if t < 5 else t - END) * 6)) * (1 if t < 5 else pop(t, EV["land"] + .1))
        if k > .05: text(im, (540, 250), "[1兆円]を積むと", 118, k); text(im, (540, 420), "どこまで届く!?", 128, k)
    c = EV["cut"]; f = fidx(t); x = None
    if S[1] + .75 < t < c[1]:
        x, y = anchor("cm", t); tag(im, (x + 110, y + 215), "厚さ 1センチ", 66, pop(t, S[1] + .75), RE)
    if c[1] < t < c[2]: x, y, v = *anchor("tc", t), f"{EV['m1'][f] * 100:.0f}cm"
    if c[2] < t < c[3]: x, y, v = *anchor("td", t), f"{EV['m3'][f]:,.0f}m"
    if c[3] < t < c[4]: x, y, v = *anchor("te", t), f"{EV['m4'][f]:,.0f}m"
    if c[1] < t < c[4]: tag(im, (x, y - 75), v, 66, 1, RE)
    if S[3] + D[3] * .5 < t < c[3]: x, y = anchor("tk", t); tag(im, (x, y - 45), "333m", 44, pop(t, S[3] + D[3] * .5), "#FF7A1A")
    for i, (n, s) in enumerate((("fuji", "3,776m"), ("eve", "8,849m"))):
        a = EV["keys"][i + 1]
        if a < t < c[4]: x, y = anchor(n, t); tag(im, (x, y - 50), s, 44, pop(t, a), "#2F6FE0")
    if c[4] + .1 < t < S[5] + D[5] * .3: x, y = anchor("sm", t); tag(im, (x, y - 60), "1億円", 60, pop(t, c[4] + .1), GR)
    if EV["top"] + .7 < t < EV["fall"]: tag(im, (540, 420), "1兆円", 104, pop(t, EV["top"] + .7), RE)
    if c[2] < t < c[4]: text(im, (540, 95), "※お札1枚を約0.1mmとした目安・太さはイメージ", 36)
def sound():
    s_tick(.02); s_whoosh(EV["up"], .7, 1.6)
    for k in range(9): s_tick(EV["up"] + .3 + k * .13, .12)
    s_thud(EV["cut"][0] + .4); s_pop(S[1] + .55, 500, .35); s_ok(S[1] + D[1] * .55)
    for k in range(12): s_pop(S[2] + .15 + k * .09, 300 + k * 35, .13)
    s_ok(S[2] + 1.25); s_pop(S[2] + D[2] * .5, 480); s_pop(S[2] + D[2] * .75, 560)
    n = int(EV["g3"] / .1); [s_pop(EV["a3"] + k * .1, 260 + k * 22, .13) for k in range(n)]; s_ok(EV["a3"] + EV["g3"])
    n = int(EV["g4"] / .1); [s_pop(EV["a4"] + k * .1, 240 + k * 18, .12) for k in range(n)]
    s_ok(EV["keys"][1]); s_ok(EV["keys"][2]); s_tada(EV["keys"][3])
    for q in EV["cut"][1:4]: s_whoosh(q - .15, .4, .4)
    s_pop(EV["cut"][4] + .1, 420, .35); s_whoosh(S[5] + D[5] * .25, .8, 1.6); s_tada(EV["top"] + .7, .12)
    s_whoosh(EV["fall"] + .2, .9, EV["land"] - EV["fall"]); s_thud(EV["land"], .9)
