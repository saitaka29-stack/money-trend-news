"""AIの約束：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[AI]が"]), (0, 1, 2, ["間違えて約束した", "[割引]"]), (0, 2, 3, ["お金を払うのは"]), (0, 3, 4, ["[誰でしょう？]"]), (1, 0, 1, ["カナダの航空会社で"]), (1, 1, 2, ["[本当にあった話]です"]), (2, 0, 1, ["サイトの[AI]が"]), (2, 1, 2, ["買ったあとでも", "[割引を申請できます]"]), (2, 2, 3, ["と案内しました"]),
    (3, 0, 1, ["信じて買ったお客さんは"]), (3, 1, 2, ["あとから[断られて]", "しまいます"]), (4, 0, 1, ["会社の言い分は"]), (4, 1, 2, ["AIの発言に"]), (4, 2, 3, ["[責任は負えません]"]), (5, 0, 1, ["でも判断は"]), (5, 1, 2, ["[会社の負け]"]), (5, 2, 3, ["[約9万円]の支払いを"]), (5, 3, 4, ["命じられました"]), (6, 0, 1, ["AIに[仕事]は任せても"]), (6, 1, 2, ["[責任]までは", "任せられません。"])],
   [(0, 0, .55, ["An AI [promised a", "discount] by mistake"]), (0, .55, 1, ["So [who has to pay?]"]), (1, 0, 1, ["This [really happened]", "at an airline in Canada"]), (2, 0, 1, ["The website's [AI] said", "buy now"]), (2, 1, 2, ["and claim your", "[discount later]"]), (3, 0, 1, ["The customer", "[trusted it]"]), (3, 1, 2, ["paid full price"]), (3, 2, 3, ["and then got", "[turned down]"]),
    (4, 0, 1, ["The airline said"]), (4, 1, 1.45, ["we're", "[not responsible]"]), (4, 1.45, 2, ["for what the", "[chatbot] says"]), (5, 0, .15, ["[They lost]"]), (5, .15, .5, ["The airline was", "ordered to pay"]), (5, .5, 1, ["about [800", "Canadian dollars]"]), (6, 0, .5, ["You can hand", "the [work] to AI"]), (6, .5, 1, ["But not the", "[responsibility.]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("AIの大まちがい", "AI PROMISED IT."), L(120, 112), k); text(im, (540, 315), L("[払うのは誰!?]", "[WHO PAYS?!]"), L(142, 150), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < EV["who"] or t >= EV["drop"]:
        title(im, t)
        if t < 5 and t > .25: bubble(im, (540, 480), L("あとで割引できますよ!", "You get a discount later!"), 62, q(.25), (at("rb", t)[0], at("rb", t)[1] + 40))
    elif t < c[1]:
        shout(im, (540, 270), L("誰が払うの!?", "WHO PAYS?!"), L(165, 200), q(EV["who2"] if t > EV["who2"] else EV["who"]) * w, 6)
        note(im, L("※AIの案内ミスです。動きはイメージです", "*The AI gave wrong info. Scenes are illustrative"))
    elif t < c[2]:
        tag(im, (540, 170), L("カナダ 2022年〜2024年", "CANADA, 2022-2024"), 66, q(c[1] + .08), "#FF3B3B")
        if t > EV["real"]: shout(im, (540, 380), L("実話です!!", "TRUE STORY!!"), L(190, 170), q(EV["real"]) * w, 5)
    elif t < c[3]:
        if t > EV["later"]: bubble(im, (590, 210), L("買ったあとでもOK!", "Buy now, save later!"), 66, q(EV["later"]), (at("rb", t)[0], at("rb", t)[1] - 30)); 
        else: bubble(im, (590, 210), L("何でも聞いてね!", "Ask me anything!"), 66, q(c[2] + .12), (at("rb", t)[0], at("rb", t)[1] - 30))
        note(im, L("※セリフは要約です", "*Lines are paraphrased"))
    elif t < c[4]:
        if t > EV["deny"]: shout(im, (540, 260), L("できません!!", "DENIED!!"), L(180, 220), q(EV["deny"]) * w, 6)
        elif at("cs", t): bubble(im, (430, 420), L("割引お願いします!", "My discount, please!"), 62, q(c[3] + .12), (at("cs", t)[0], at("cs", t)[1]))
    elif t < c[5]:
        if t > EV["blame"]: bubble(im, (520, 230), L("AIが言ったことです!", "The chatbot said it!"), 70, q(EV["blame"]), (at("st", t)[0], at("st", t)[1]), True)
        if t > EV["blame"] + .5: shout(im, (780, 520), L("ええっ!?", "ME?!"), 130, q(EV["blame"] + .5) * w, 8, "#3A86FF")
        if t < EV["blame"]: shout(im, (540, 290), L("会社の言い分…", "THEIR EXCUSE..."), L(130, 150), q(c[4] + .08), 4, "#8338EC")
    elif t < c[6]:
        if t > EV["lose"]: shout(im, (540, 170), L("会社の負け!!", "AIRLINE LOSES!!"), L(165, 160), q(EV["lose"]) * w, 5)
        if t > EV["pay"] + .1: shout(im, (540, 1080), L("約9万円!!", "ABOUT $800!!"), L(170, 160), q(EV["pay"] + .1) * w, 5)
        note(im, L("※812カナダドル。裁判所ではなく公的な審判所の判断", "*C$812, incl. fees. Decided by a public tribunal"))
    else:
        tag(im, (540, 150), L("仕事は任せてOK", "THE WORK? SURE."), 80, q(c[6] + .08), "#1FBF5B")
        if t > EV["h6"] + .3: shout(im, (540, 1068), L("責任は人のもの!!", "THIS STAYS WITH YOU!!"), L(116, 115), q(EV["h6"] + .3) * w, 4)
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (67, 71, 74, 79)], [0, 2, None, 1, 3, None, 2, 1], 0)
def s_bot(t, g=.14): [add(sfx, t + k * .07, tone(f, .08, .05, ((1, 1), (3, .3))), g) for k, f in enumerate((880, 1320, 1100, 1760))]
def sound():
    c, e = EV["cut"], EV; s_boom(0, .8); s_bot(.25, .2); s_glint(.6, .1); s_whoosh(e["who"] - .05, .35, .3); s_boom(e["who"], .5); s_boom(e["who2"], .8); s_boing(e["who2"] + .1, 300, .2); s_jet(c[1], 1.4, .45); s_pop(c[1] + .08, 400, .3); s_boom(e["real"], .7); s_tada(e["real"] + .05, .13)
    s_bot(c[2] + .12); s_bot(e["later"], .18); s_ok(e["later"] + .3, .2); s_glint(e["later"] + .1, .08); s_pop(c[3] + .12, 480, .3); s_boom(e["deny"], 1); s_ng(e["deny"] + .1, .3); s_sad(e["deny"] + .45, .18)
    s_whoosh(c[4] - .05, .3, .3); s_pop(c[4] + .08, 300, .3); s_boom(e["blame"], .7); s_boing(e["blame"] + .5, 340, .28); s_riser(e["lose"] - .45, .42, .3) if e["lose"] - c[5] > .4 else None; [s_thud(e["lose"] + k * .35, .8) for k in range(3)]; s_boom(e["lose"], .9)
    s_whoosh(e["pay"] - .05, .3, .3); s_boom(e["pay"] + .1, .6); [s_coin(e["pay"] + .2 + k * .17, .13) for k in range(int((c[6] - e["pay"] - .4) / .17))]
    s_bot(c[6] + .1); s_ok(c[6] + .3, .2); s_whoosh(e["h6"] - .05, .4, .35); s_boom(e["h6"] + .3, 1.1); s_thud(e["h6"] + .3, .7); s_tada(e["h6"] + .5, .13); s_whoosh(e["drop"] - .05, .5, .35)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .3, 0), (e["who2"] - .15, e["who2"], 0), (e["deny"] - .1, c[4], .15), (c[5], e["lose"] + .3, 0), (e["h6"], e["h6"] + .35, 0))
