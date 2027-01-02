"""コメダ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[コメダ]は、", "なぜ[儲かる]?"]), (0, 1, 2, ["実は、[ただの喫茶店]", "ではありません"]), (1, 0, 1, ["国内のお店の", "[9割以上]は、"]), (1, 1, 2, ["[別のオーナー]が", "経営しています"]), (2, 0, 1, ["では、"]), (2, 1, 2, ["[本部]は何を", "しているのか?"]),
    (3, 0, 1, ["工場で[パンやコーヒー]を", "作り、"]), (3, 1, 2, ["[お店に届けて]", "いるんです"]), (4, 0, 1, ["お店が[売れるほど]、"]), (4, 1, 2, ["[本部のパンや豆]も", "売れていく"]), (5, 0, 1, ["だから[本部]は、"]), (5, 1, 2, ["全国のお店と[一緒に]", "[大きく]なれる"]),
    (6, 0, 1, ["[主役を支える側]にも、"]), (6, 1, 2, ["[大きな商売]が", "あるのです"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "コメダは", 130, k); text(im, (540, 316), "[なぜ儲かる!?]", 158, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if e["turn"] < t < c[1]: shout(im, (540, 235), "ただの店じゃない!!", 106, q(e["turn"] + .1) * w, 4)
        else: title(im, t)
    elif t < c[2]:
        if t < e["own"]: tag(im, (540, 205), "国内のお店が10軒なら…", 74, q(c[1] + .1), "#9A4B2A")
        else: shout(im, (540, 205), "9軒以上が別の人!", 126, q(e["own"]) * w, 3)
        note(im, "※国内店。2025年2月末で約94%とする資料など")
    elif t < c[3]:
        p = at("p", t)
        if t > e["what"]: shout(im, (540, 215), "何してるの?", 160, q(e["what"]) * w, -4, "#2F6BFF"); shout(im, (p[0] + 170, p[1] - 110), "?", 150, q(e["what"] + .15) * w, -14, "#FFB400")
        else: tag(im, (540, 215), "では、本部は…", 92, q(c[2] + .02), "#F08A4A")
    elif t < c[4]:
        if t < e["deli"]: shout(im, (540, 225), "自分で作る!!", 158, q(c[3] + .2) * w, 5, "#FF7A00")
        else: tag(im, (170, 100), "工場", 62, 1, "#F08A4A"); shout(im, (640, 930), "お届け!!", 130, q(e["deli"]) * w, 4)
    elif t < c[5]:
        if t < e["also"]: shout(im, (540, 225), "お店が売れる!", 145, q(e["sell"]) * w, 5)
        else: tag(im, (170, 100), "お店", 62, 1, "#9A4B2A"); shout(im, (620, 905), "本部も売れる!!", 118, q(e["also"]) * w, 4, "#FF7A00")
    elif t < c[6]:
        if t < e["grow"]: tag(im, (540, 215), "だから、本部は…", 88, q(c[5] + .05), "#F08A4A")
        else: shout(im, (540, 215), "一緒に大きく!!", 146, q(e["grow"]) * w, 5)
    else:
        if t < e["big"]: tag(im, (540, 215), "主役を支える側", 92, q(c[6] + .05), "#D8324A")
        else: shout(im, (540, 215), "大きな商売!!", 162, q(e["big"]) * w, 5)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 72), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 3, 1, None, 2, 3], 2)
def s_mach(t, g=.3): add(sfx, t, tone(110, .2, .06, ((1, 1), (2, .5), (3.2, .3))) + .4 * noise(.2, .03, 3), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); [s_coin(.1 + .33 * k, .15) for k in range(4)]; s_whoosh(e["turn"] - .1, .5, .4); s_boom(e["turn"] + .2, .9); s_boing(e["turn"] + .25, 320, .25)
    s_whoosh(c[1] - .05, .4, .28); [s_pop(c[1] + .08 + .06 * k, 330 + 40 * k, .22) for k in range(10)]; [s_pop(e["own"] - .05 + .07 * k, 480 + 45 * k, .26) for k in range(9)]; s_boom(e["own"], .6); s_thud(e["own"] + .62, .5)
    s_pop(c[2] + .05, 380); s_boing(e["what"], 420, .28); s_pop(e["what"] + .15, 620)
    s_whoosh(c[3], .4, .28); [(s_mach(c[3] + .1 + k * .52), s_pop(c[3] + .25 + k * .52, 360, .14)) for k in range(4)]; s_ok(c[3] + .25); s_jet(e["deli"] - .1, 1.2, .4); s_ring(e["deli"] + 1.0, .25, .05); s_ok(e["deli"] + 1.1)
    [s_thud(c[4] + .12 + k * .09, .25) for k in range(10)]; s_boom(e["sell"], .7); s_tada(e["sell"] + .05, .1); s_thud(e["also"] - .05, .6); [s_coin(e["also"] + .25 * k, .15) for k in range(6)]
    s_pop(c[5] + .05, 400); s_riser(e["grow"] - .05, .9, .4); s_boom(e["grow"] + .85, .8); s_ok(e["grow"] + .9)
    s_pop(c[6] + .05, 380); s_riser(e["sup"] - .1, .4, .3); s_thud(e["sup"] + .25, .7); s_boom(e["big"] - .05, .8); s_tada(e["big"], .16); [s_coin(e["big"] + .3 + .25 * k, .14) for k in range(4)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["turn"] - .2, e["turn"] + .2, 0), (e["what"] - .1, e["what"] + .1, 0), (e["deli"] - .2, e["deli"], 0), (e["also"] - .2, e["also"], 0), (e["big"] - .2, e["big"], 0))
