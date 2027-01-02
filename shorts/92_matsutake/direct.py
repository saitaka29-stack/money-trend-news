"""松茸：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[松茸]は、", "なぜ[高い]?"]), (0, 2, 3.5, ["昔は、今の", "[250倍以上]も"]), (0, 3.5, 4, ["とれていました"]), (1, 0, 2, ["[1941年]は、", "1万2000トン"]), (1, 2, 4, ["[2024年]は、", "たったの[45トン]"]), (2, 0, 1, ["減った[理由の1つ]は、"]), (2, 1, 2, ["[人が山に]", "入らなくなったこと"]),
    (3, 0, 1, ["昔は[燃料]に", "するため、"]), (3, 1, 2, ["山で[薪や枝]を", "集めていました"]), (4, 0, 1, ["[ガスや石油]に", "変わると、"]), (4, 1, 2, ["山に[落ち葉]が積もり、"]), (4, 2, 3, ["松茸の[苦手な場所]が", "増えたんです"]), (5, 0, 2, ["しかも、", "[人の手で育てる技術]は、"]), (5, 2, 3, ["[まだ確立]していません"]),
    (6, 0, 1, ["[松茸を高くした]のは、"]), (6, 1, 3, ["[山のお手入れ]を、", "やめてしまった、"]), (6, 3, 4, ["[私たちの暮らし]でした"])],
   [(0, 0, .55, ["Why are these", "[Japanese mushrooms]"]), (0, .55, 1, ["so [expensive?]"]), (0, 1, 2, ["Japan once picked", "[over 250 times more]"]), (1, 0, 2, ["In [1941,]", "12,000 tons"]), (1, 2, 4, ["In [2024,]", "just [45]"]), (2, 0, 1, ["[One reason?]"]), (2, 1, 2, ["People stopped going", "into the [mountains]"]),
    (3, 0, .5, ["They used to gather", "[firewood]"]), (3, .5, 1, ["and [branches]", "there for fuel"]), (4, 0, 1, ["Then [gas and oil]", "took over"]), (4, 1, 2, ["[Leaves] piled up,"]), (4, 2, 3, ["and matsutake", "[hate that]"]), (5, 0, .5, ["And there's still"]), (5, .5, 1, ["[no proven way]", "to farm them"]),
    (6, 0, .4, ["They got [expensive]"]), (6, .4, 1, ["when we stopped", "[caring for the forest]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 160), "松茸は", 150, k); text(im, (540, 326), "[なぜ高い!?]", 166, k)
    else: text(im, (540, 160), "JAPAN'S MUSHROOM", 98, k); text(im, (540, 310), "[WHY SO EXPENSIVE?]", 92, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if e["old"] < t < c[1]: shout(im, (540, 230), L("昔は250倍以上!!", "250x MORE!!"), L(116, 190), q(e["old"]) * w, 5, "#FF3B3B")
        else: title(im, t)
    elif t < c[2]:
        if t < e["y24"] - .05: shout(im, (540, 215), L("12,000トン!!", "12,000 TONS!!"), L(160, 165), q(_t(1, 1) + S[1]) * w, 4, "#2FA34F")
        elif t > e["few"] - .1: shout(im, (540, 215), L("たった45トン", "JUST 45 TONS"), L(150, 165), q(e["few"] - .1) * w, -4, "#5B6BD8")
        note(im, L("※農林水産省の統計より（国内の生産量）", "*Japan's harvest, government statistics"))
    elif t < c[3]:
        if t < e["off"]: tag(im, (540, 215), L("何があった?", "WHAT HAPPENED?"), 100, q(c[2] + .05), "#2E7D46")
        else: shout(im, (540, 215), L("人が来ない!?", "WHERE'D THEY GO?!"), L(155, 122), q(e["off"]) * w, 4)
    elif t < c[4]:
        if t < e["pick"]: tag(im, (540, 215), L("昔の山", "BACK THEN"), 110, q(c[3] + .05), "#8A5A33")
        else: shout(im, (540, 215), L("山がスッキリ!", "NICE AND CLEAN!"), L(142, 132), q(e["pick"]) * w, 4, "#2FA34F")
    elif t < c[5]:
        if t < e["mtn"]: tag(im, (540, 215), L("ガスが登場!", "GAS ARRIVES!"), 104, q(c[4] + .05), "#2F7FD8")
        else:
            tag(im, (190, 100), L("便利〜♪", "SO EASY!"), 58, 1, "#2F7FD8")
            if t > e["hate"] + .1: p = at("m", t); shout(im, (540, 905), L("ここ、苦手〜!", "I HATE IT HERE!"), L(118, 120), q(e["hate"] + .1) * w, 4)
            else: shout(im, (540, 905), L("ドサドサ…", "PILING UP…"), L(125, 125), q(e["mtn"] + .1), -4, "#E08A2A")
    elif t < c[6]:
        if t < e["yet"]: tag(im, (540, 215), L("育てればいいのでは?", "JUST FARM THEM?"), L(84, 96), q(c[5] + .05), "#3A86FF")
        else: shout(im, (540, 215), L("まだムリ〜!", "NOT YET!"), L(165, 200), q(e["yet"]) * w, 4)
    elif t < e["us"]: tag(im, (540, 215), L("松茸を高くしたのは…", "SO WHO DID THIS?"), L(84, 94), q(c[6] + .05), "#D8324A")
    else:
        shout(im, (540, 215), L("私たち!?", "IT WAS US?!"), L(190, 180), q(e["us"]) * w, 4); note(im, L("※松枯れなど、ほかの原因もあります", "*Other causes include pine disease"))
# ---------- 音 ----------
MUSIC = ([(57, 60, 62, 67), (55, 59, 62, 67), (53, 57, 60, 64), (55, 60, 62, 67)], [0, 1, 3, None, 2, 3, None, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_pop(.1, 420); s_coin(.5, .16); s_riser(e["old"] - .4, .35, .3); s_boom(e["old"], 1.0); [s_pop(e["old"] + .05 * k, 340 + 40 * k, .26) for k in range(14)]
    [s_pop(c[1] + .05 * k, 300 + 35 * k, .26) for k in range(12)]; s_boom(_t(1, 1) + S[1], .6); s_whoosh(e["y24"] - .1, .6, .5); s_thud(e["few"] - .05, .5); s_sad(e["few"] + .15, .2)
    s_pop(c[2] + .05, 360); s_boing(e["off"], 220, .28); [s_thud(e["off"] + .26 * k, .22) for k in range(5)]
    s_whoosh(c[3] - .05, .4, .28); [add(sfx, c[3] + .2 + .3 * k, tone(620 - 60 * (k % 2), .12, .03, ((1, 1), (2.4, .5))) + .4 * noise(.12, .012, 2), .28) for k in range(9)]; s_tada(e["pick"], .14)
    s_jet(c[4], .7, .35); s_ok(c[4] + .1); s_thud(e["mtn"] - .05, .5); [add(sfx, e["mtn"] + .17 * k, noise(.16, .05, 3), .2) for k in range(14)]; s_boing(e["hate"] + .1, 170, .3)
    s_pop(c[5] + .05, 400); s_glint(c[5] + .5, .08); s_ng(e["yet"], .36); s_boom(e["yet"], .6); s_whoosh(c[6] - .05, .4, .3); s_riser(e["up"], max(.2, e["us"] - e["up"]), .3); s_boom(e["us"], 1.0); s_boing(e["us"] + .05, 200, .28); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["old"] - .25, e["old"], 0), (e["y24"] - .1, e["few"] + .9, .1), (e["yet"] - .2, e["yet"] + .1, 0), (e["us"] - .25, e["us"], 0))
