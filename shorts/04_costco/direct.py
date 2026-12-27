# コストコ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。EN=英語版
C = 1560; U = 1620
if EN:
    CAP = [(0, .42, 1.06, C, ["a dollar fifty", "for [40 years]"]), (1, 0, 1.12, C, ["and that includes", "[a drink]"]),
        (2, 0, 1.1, C, ["They sell over", "[200 million] a year"]), (3, 0, 1.15, C, ["So, [where's", "the money?]"]),
        (4, 0, 1.12, C, ["Look at [the card]", "you show at the door"]), (5, 0, .42, 1650, ["[Membership fees]"]), (5, .42, 1.08, 1650, ["equal [about half]", "of operating profit"]),
        (6, 0, .34, U, ["Low prices keep", "[members happy]"]), (6, .34, .72, U, ["and members", "[keep paying]"]), (6, .72, 1.12, C, ["That's why the price", "[never moves]"])]
else:
    CAP = [(0, .3, .72, C, ["アメリカでは", "[40年ずっと]"]), (0, .72, 1.05, C, ["[1ドル50セント]"]), (1, 0, 1.1, C, ["[飲み物もついて]", "この値段"]),
        (2, 0, .3, C, ["しかも、1年で"]), (2, .3, 1.08, C, ["[2億セット以上]", "売れています"]), (3, 0, 1.12, C, ["じゃあ、", "[どこで儲けるの？]"]),
        (4, 0, .55, C, ["秘密は、", "入口で見せる"]), (4, .55, 1.1, C, ["[会員カード]"]), (5, 0, .42, 1650, ["[年会費]の収入は"]), (5, .42, 1.06, 1650, ["本業の利益の", "[約半分]にあたる"]),
        (6, 0, .27, U, ["[安さ]で喜ばせて"]), (6, .27, .59, U, ["[会費]で続く"]), (6, .59, 1.12, C, ["だから今日も、", "[値段は動きません]"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 1, None, 3, 1, 2, None], 3)
def draw(im, t):
    if t < S[0] + D[0] * (.42 if EN else .3):
        k = 1 + .03 * math.sin(t * 6); a, b = ("Prices go up.", "[Why not this!?]") if EN else ("まわりは値上げ", "[なぜ動かない!?]"); text(im, (540, 1470), a, 125, k); text(im, (540, 1630), b, 135, k)
    if S[2] <= t < S[2] + D[2] + .1: text(im, (540, 90), "*Fiscal 2025, worldwide" if EN else "※2025年度・世界の合計", 36, stroke=5)
    if EV["grow"] + .5 < t < S[6] - .1: tag(im, (anchor("profit", t)[0], anchor("profit", t)[1] - 40), "Operating profit" if EN else "本業の利益", 44 if EN else 50, pop(t, EV["grow"] + .5), "#2F6BE6")
    if EV["half"] < t < S[6] - .1:
        x, y = anchor("fee", t); tag(im, (x, y + 200), "Member fees" if EN else "年会費の収入", 44 if EN else 50, pop(t, EV["half"]), "#FF7F11")
        text(im, (540, 90), "*Fiscal 2026: $5.9B vs $11.7B. Fees are revenue." if EN else "※2026年度 約59億ドルと約117億ドル。会費は「収入」", 38, stroke=5)
def sound():
    for k in range(5): s_pop(.3 + k * (S[1] - .6) / 5, 380 + k * 70, .16)
    s_whoosh(EV["cup"] - .1, .3); s_pop(EV["cup"] + .1, 520, .4); s_whoosh(S[2] - .15, .5)
    for k in range(10): s_pop(S[2] + k * .1, 360 + k * 45, .16)
    s_ng(S[3], .18); s_whoosh(EV["door"], .6, .7); s_tada(EV["door"] + .55)
    for k in range(10): s_ok(EV["grow"] + .25 + k * .11, .06)
    s_thud(EV["half"], .4); s_ok(EV["half"] + .1, .2)
    for k in (0, .7): s_thud(EV["push"] + .3 + k, .3)
    s_whoosh(EV["home"], .5, .9); s_ok(EV["home"] + .95)
