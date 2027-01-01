"""腕時計：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ロレックス]は、", "なぜ[買えない]?"]), (0, 1, 1.45, ["お金があっても、"]), (0, 1.45, 2, ["[買えない]んです"]), (1, 0, 1, ["[数が少ない]から?"]), (1, 1, 2, ["年に[100万本以上]と", "言われています"]),
    (2, 0, .35, ["それでも、"]), (2, .35, 1, ["[欲しい人]のほうが", "ずっと多い"]), (3, 0, .3, ["なら、"]), (3, .3, 1, ["[もっと作れば]", "いいですよね?"]), (4, 0, 1, ["でも会社は、"]), (4, 1, 1.58, ["[品質]を落としてまでは"]), (4, 1.58, 2, ["[増やさない]と", "説明しました"]),
    (5, 0, 1, ["一方で、"]), (5, 1, 1.45, ["[わざと絞っている]と"]), (5, 1.45, 2, ["見る[専門家]もいます"]), (6, 0, 1, ["[簡単に増やさない]"]), (6, 1, 1.4, ["だから、"]), (6, 1.4, 2, ["みんなが", "[欲しがり続ける]んです"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "ロレックスは", 138, k); text(im, (540, 330), "[なぜ買えない!?]", 132, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if e["no"] < t < c[1]: shout(im, (540, 250), "売る物がない!?", 140, q(e["no"]) * w, 5)
        else: title(im, t)
        if .7 < t < e["no"]: bubble(im, (400, 690), "お金あるよ!", 60, q(.7), (at("b", t)[0] - 90, at("b", t)[1] + 40))
    elif t < c[2]:
        if t < e["mil"]: tag(im, (540, 215), "数が少ない…?", 92, q(c[1] + .1), "#3E7BD6")
        else: n = int(100 * ease_(t, e["mil"], .55)); shout(im, (540, 235), f"年{n}万本以上!!", 122, q(e["mil"]) * w, 4)
        note(im, "※推定です。会社は本数を公表していません")
    elif t < c[3]:
        if t < e["want"]: tag(im, (540, 215), "それでも…", 92, q(c[2] + .05), "#8338EC")
        else: shout(im, (540, 225), "欲しい人、多すぎ!!", 106, q(e["want"]) * w, 4)
    elif t < c[4]:
        shout(im, (540, 200), "もっと作って!!", 136, q(e["more"]) * w, -4, "#FF9A00")
        if t > e["more"] + .3: p = at("a", t); bubble(im, (280, 560), "100本!", 56, q(e["more"] + .3), (p[0], p[1] - 20)); p = at("b", t); bubble(im, (830, 500), "ぼくも!", 56, q(e["more"] + .5), (p[0], p[1] - 20))
    elif t < c[5]:
        if t < e["qual"]: tag(im, (540, 215), "会社の説明は…", 88, q(c[4] + .05), "#26356B")
        elif t < e["stop"]: shout(im, (540, 230), "品質チェック!", 150, q(e["qual"]) * w, 5, "#2F6BFF")
        else: shout(im, (540, 230), "品質が先!!", 190, q(e["stop"]) * w, 5, "#1FBF5B")
        p = at("l", t); tag(im, (p[0] - 20, p[1] - 70), "増産", 54, q(c[4] + .3), "#FF4D4D"); note(im, "※2021年の会社の説明をもとにしています")
    elif t < c[6]:
        if t < e["less"]: tag(im, (540, 170), "一方で…", 84, q(c[5] + .05), "#5B4A8A")
        else: shout(im, (540, 175), "わざと絞ってる!?", 118, q(e["less"]) * w, 4, "#C9B8FF", "#2B1F52"); p = at("e", t); bubble(im, (800, p[1] - 130), "あやしい…", 56, q(e["less"] + .35), (p[0], p[1] - 10))
        note(im, "※スイスの銀行の分析など。見方は分かれます")
    else:
        if t < e["want6"]: tag(im, (540, 215), "簡単に増やさない", 88, q(c[6] + .1), "#8338EC")
        else: shout(im, (540, 230), "だから欲しい!!", 140, q(e["want6"]) * w, 5)

# ---------- 音 ----------
MUSIC = ([(62, 65, 69, 74), (60, 64, 67, 72), (58, 62, 65, 70), (57, 61, 64, 69)], [0, None, 2, 1, 3, None, 2, 1], 0)
def tk(a, b, d=.25): [s_tick(a + k * d, .28) for k in range(int((b - a) / d))]
def sound():
    c, e = EV["cut"], EV; s_boom(0, .14); s_pop(.95, 480, .16); tk(.6, e["no"] - .2); s_boom(e["no"], .95); s_ng(e["no"] + .2, .22); [s_pop(e["no"] + .35 + k * .1, 300 - 40 * k, .15) for k in range(3)]
    s_whoosh(c[1], .4, .3); [s_thud(c[1] + .2 + k * .6, .2) for k in range(3)]; s_boom(e["mil"], .8); [s_pop(e["mil"] + k * .06, 440 + 40 * k, .16) for k in range(10)]; s_tada(e["mil"] + .6, .11)
    s_whoosh(e["want"] - .3, .6, .6); [s_thud(e["want"] + k * .09, .22) for k in range(12)]; s_boom(e["want"], .8); s_boing(e["want"] + .3, 260, .22)
    s_boing(e["more"], 330, .3); s_pop(e["more"] + .3, 520); s_pop(e["more"] + .5, 620); s_boing(e["more"] + .8, 390, .2)
    s_whoosh(c[4], .4, .3); s_glint(e["qual"], .13); s_glint(e["qual"] + .7, .07); s_thud(e["stop"], .8); s_ok(e["stop"] + .12)
    [s_pop(c[5] + .05 + k * .16, 520 - 40 * k, .15) for k in range(4)]; s_sad(e["less"], .12); add(sfx, e["less"], noise(.5, .15, 2), .2); s_pop(e["less"] + 1.3, 380, .2)
    tk(c[6] + .1, e["want6"] - .3); s_riser(e["want6"] - .5, .45, .25); s_boom(e["want6"], .9); s_glint(e["want6"] + .1, .12); s_tada(e["want6"] + .15, .12); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, 1.0, .1), (e["no"] - .2, e["no"] + .3, 0), (e["mil"] - .2, e["mil"], 0), (e["stop"] - .2, e["stop"], 0), (e["less"] - .15, e["less"] + .1, 0), (e["want6"] - .5, e["want6"], 0))
