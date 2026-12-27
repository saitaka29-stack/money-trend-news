# ダイヤの指輪：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。LANG2=en で英語版
import os
EN = os.environ.get("LANG2") == "en"; J = not EN; C = 1610
if EN: CAP = [(0, 0, .7, C, ["Must be", "[a diamond]"]), (0, .72, 1.1, C, ["[Says who?]"]),
    (1, 0, .3, C, ["In the 1960s,"]), (1, .3, .72, C, ["[fewer than 5%]", "of brides in Japan"]), (1, .72, 1.06, C, ["got one"]),
    (2, 0, .5, C, ["Then a", "[diamond company]"]), (2, .5, 1.08, C, ["launched a", "[huge ad campaign]"]),
    (3, 0, .46, C, ["It didn't sell", "a [stone]"]), (3, .46, 1.08, C, ["It sold", "[proof of love]"]),
    (4, 0, .4, C, ["By [1981],"]), (4, .4, 1.06, C, ["[about 60%]", "of brides had one"]),
    (5, 0, .5, C, ["Advertising"]), (5, .5, 1.1, C, ["had created", "[a new normal]"]),
    (6, 0, .24, C, ["Don't just sell", "a [thing]"]), (6, .24, .5, C, ["Sell", "[a tradition]"]), (6, .59, 1.1, C, ["That's why diamonds", "[still mean love]"])]
else: CAP = [(0, 0, .5, C, ["婚約指輪といえば", "[ダイヤ]"]), (0, .56, 1.08, C, ["それ、", "[誰が決めたの？]"]),
    (1, 0, .3, C, ["[1960年代]の日本で"]), (1, .3, .68, C, ["ダイヤの婚約指輪を", "もらう花嫁は"]), (1, .68, 1.06, C, ["[5％未満]でした"]),
    (2, 0, .46, C, ["そこへ", "[ダイヤの会社]が"]), (2, .46, 1.06, C, ["[大きな広告]を", "始めます"]),
    (3, 0, .55, C, ["売ったのは", "[石]ではなく"]), (3, .55, 1.08, C, ["[愛の証]"]),
    (4, 0, .55, C, ["すると", "[1981年]には"]), (4, .55, 1.06, C, ["[約60％]に"]),
    (5, 0, .38, C, ["広告が"]), (5, .38, 1.08, C, ["[新しい当たり前]を", "作ったんです"]),
    (6, 0, .37, C, ["物ではなく", "[習慣]を売る"]), (6, .47, 1.1, C, ["だから今日も、ダイヤは", "[愛の顔]をしています"])]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 69), (65, 69, 72, 76), (55, 59, 62, 67)], [0, 2, 1, 3, 2, None, 1, 2], 3)
def draw(im, t):
    if t < EV["ask"]:
        k = 1 + .03 * math.sin(t * 6)
        text(im, (540, 190), "婚約指輪は" if J else "ENGAGEMENT RING", 120 if J else 98, k); text(im, (540, 350), "[なぜダイヤ!?]" if J else "[WHY DIAMOND?]", 150 if J else 118, k)
    if S[1] <= t < S[2] - .15: text(im, (540, 190), "1960年代の日本" if J else "JAPAN, 1960s", 100, pop(t, S[1]))
    if EV["show"] + .3 <= t < S[2] - .15: text(im, (540, 350), "[5％未満]" if J else "[UNDER 5%]", 170 if J else 150, pop(t, EV["show"] + .3))
    if S[4] <= t < S[5] - .15:
        hit = [w + .3 for w in EV["waves"] if t > w + .3]; n = 1 + len(hit); p = 5 * n; done = n == 12
        text(im, (540, 190), "1960年代→1981年" if J else "1960s → 1981", 100, pop(t, S[4]))
        text(im, (540, 370), f"[{('約' if J else 'ABOUT ') if done else ''}{p}{'％' if J else '%'}]", 190 if J else 160, 1 + .12 * max(0, 1 - (t - max(hit or [0])) / .15))
    if S[3] + .15 <= t < EV["swap"] - .05: tag(im, (540, anchor("rock", t)[1] - 130), "石" if J else "A STONE", 80, pop(t, S[3] + .15), "#6B6F82")
    if EV["swap"] + .2 <= t < S[4] - .2: text(im, (540, 230), "[愛の証]" if J else "[PROOF OF LOVE]", 180 if J else 116, pop(t, EV["swap"] + .2))
    if EV["c2"] + .15 <= t < EV["back"]:
        d = EV["back"] - EV["c2"]; tag(im, (250, 890), "物" if J else "THING", 70, pop(t, EV["c2"] + .15), "#6B6F82")
        if t > EV["c2"] + d * .42: text(im, (540, 230), "[習慣を売る]" if J else "[SELL A TRADITION]", 150 if J else 102, pop(t, EV["c2"] + d * .42))
    if S[1] <= t < S[2] - .15 or S[4] <= t < S[5] - .15: text(im, (540, 80), "※資料をもとにした目安です" if J else "*Approximate figures", 34, stroke=5)
def sound():
    s_pop(.15, 500, .3); s_ng(EV["ask"], .22); s_pop(EV["ask"] + .15, 520, .35); s_pop(EV["ask"] + .3, 620, .35)
    for c in EV["cuts"][1:]: s_whoosh(c - .15, .45, .4)
    s_whoosh(EV["show"], .35, .35); s_ok(EV["show"] + .33, .2)
    s_whoosh(EV["rise"], .5, .6); s_thud(EV["rise"] + .5, .6); s_tick(EV["lit"], .3); s_tick(EV["lit"] + .22, .3); s_tada(EV["lit"] + .22)
    s_pop(S[3] + .3, 260, .3); s_whoosh(EV["swap"] - .1, .5, .4); s_tada(EV["swap"] + .1, .16)
    for k, w in enumerate(EV["waves"]): s_pop(w + .3, 360 + 40 * k, .28)
    s_tada(EV["wend"] + .4, .13); s_thud(S[5] + .4, .45)
    for k in range(3): s_pop(S[5] + .5 + k * .5, 420 + 60 * k, .2)
    d = EV["back"] - EV["c2"]; s_pop(EV["c2"] + .15, 300, .3); s_ok(EV["c2"] + d * .42, .2)
    s_pop(EV["back"] + .3, 560, .3); s_ok(EV["back"] + .6, .14)
