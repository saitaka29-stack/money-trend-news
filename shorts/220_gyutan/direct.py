"""牛タン：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[仙台名物]の牛タン"]), (0, 1, 2, ["実は…"]), (0, 2, 3, ["[仙台の牛じゃない]", "ことが多いんです"]), (1, 0, 1, ["専門店の多くが使うのは"]), (1, 1, 2, ["[アメリカ]など"]), (1, 2, 3, ["[外国の牛]"]),
    (2, 0, 1, ["牛の舌は、"]), (2, 1, 2, ["[1頭に1本]だけ"]), (2, 2, 3, ["国産だけでは、"]), (2, 3, 4, ["とても[足りません]"]), (3, 0, 2, ["じゃあ、", "[なんで仙台]なの?"]),
    (4, 0, 1, ["[戦後まもなく]、"]), (4, 1, 2, ["[仙台の料理人]が、"]), (4, 2, 2.55, ["塩味の[炭火焼き]で"]), (4, 2.55, 3, ["[店を開いた]のが"]), (4, 3, 4, ["[始まり]と言われています"]),
    (5, 0, 1, ["仙台で生まれたのは、"]), (5, 1, 2, ["牛じゃなくて、"]), (5, 2, 3, ["[食べ方]だったんです"]), (6, 0, 1, ["名物は、"]), (6, 1, 2, ["[食べ方ひとつ]で作れる"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "牛タンは", 130, k); text(im, (540, 316), "[なぜ仙台!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["fl"] < t < c[1]: bubble(im, (770, 1460), "バレた!?", 88, q(e["fl"] + .1) * w, (560, 1290), True)
    elif t < c[2]:
        if t < e["frm"] - .25: tag(im, (540, 215), "どこから来たの?", 96, q(c[1] + .05), "#E0583C")
        elif t < e["abr"]: shout(im, (540, 225), "アメリカなど!", 133, q(e["frm"]) * w, -4, "#FF3B3B")
        else: shout(im, (540, 225), "外国の牛!!", 170, q(e["abr"]) * w, 5, "#FF7A00")
        note(im, "※産地は、お店によって違います")
    elif t < c[3]:
        if t < e["one"]: tag(im, (540, 215), "牛の舌は…", 110, q(c[2] + .05), "#35A65A")
        elif t < e["few"] - .05: shout(im, (540, 225), "1頭に1本!", 165, q(e["one"]) * w, -4, "#FF3B3B")
        elif t < e["lack"]: tag(im, (540, 215), "食べたい人は…", 100, q(e["few"]), "#3A86FF")
        else: shout(im, (540, 225), "足りない!!", 185, q(e["lack"]) * w, 5)
    elif t < c[4]: shout(im, (540, 225), "なんで!?", 200, q(c[3]) * w, -5, "#8338EC")
    elif t < c[5]:
        if t < e["chef"]: tag(im, (540, 215), "戦後まもなく…", 104, q(c[4] + .05), "#7C5A3A")
        elif t < e["salt"] - .1: shout(im, (540, 225), "仙台の料理人!", 133, q(e["chef"]) * w, -4, "#2FA36B")
        elif t < e["salt"] + .55: shout(im, (540, 225), "塩パラパラ", 165, q(e["salt"]) * w, 4, "#FFFFFF", "#4B5488")
        elif t < e["open"]: shout(im, (540, 225), "ジュ〜〜ッ!!", 165, q(e["salt"] + .55) * w, -5, "#FF6A1A")
        else: shout(im, (540, 225), "開店!!", 200, q(e["open"]) * w, 5)
        note(im, "※1948年ごろの話。始まりには諸説あります")
    elif t < c[6]:
        if t < e["no"]: tag(im, (540, 215), "仙台生まれは…", 100, q(c[5] + .05), "#2FA36B")
        elif t < e["eat"]: shout(im, (540, 225), "牛じゃない!", 165, q(e["no"]) * w, -4, "#5A6BD8")
        else: shout(im, (540, 225), "食べ方だ!!", 185, q(e["eat"]) * w, 5)
    else: shout(im, (540, 225), "食べ方で名物に!", 118, q(e["make"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (57, 60, 64, 69), (55, 59, 62, 67)], [0, 2, 1, None, 3, 2, None, 1], 0)
def sizzle(t, d, g=.3):
    n = int(d * R); z = np.diff(rng.standard_normal(n), prepend=0); q = np.arange(n) / R; add(sfx, t, z * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * q))) * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .3), g * .5)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_pop(.1, 420); s_boing(.35, 300, .15); s_boing(e["real"], 420, .2); s_whoosh(e["fl"] - .2, .4, .3); s_boom(e["fl"], 1.0)
    s_jet(c[1] - .05, 1.3, .55); s_thud(c[1] + .95, .5); [s_pop(e["frm"] - .2 + .16 * k, 320 + 80 * k, .3) for k in range(3)]; s_ok(e["frm"]); s_boom(e["abr"], .7)
    s_pop(c[2] + .05, 260); s_boing(e["one"] - .03, 520, .28); s_pop(e["one"] + .15, 560); [s_pop(e["few"] + .07 * k, 300 + 50 * k, .25) for k in range(5)]; s_ng(e["lack"], .28); s_thud(e["lack"], .6)
    s_boom(c[3] + .05, .8); s_boing(e["why"], 360, .22)
    s_whoosh(c[4] - .05, .4, .3); s_boom(e["chef"], .7); s_glint(e["chef"] + .05, .15); [s_tick(e["salt"] - .1 + .06 * k, .18) for k in range(10)]; s_thud(e["salt"] + .55, .5); sizzle(e["salt"] + .5, e["open"] - e["salt"] - .4, .32); s_boom(e["open"], .7); s_tada(e["open"] + .05, .12)
    s_ok(c[5] + .05); s_ng(e["no"], .28); s_whoosh(e["no"] + .25, .6, .5); s_whoosh(e["eat"] - .2, .4, .25); s_boom(e["eat"] + .1, 1.0); sizzle(e["eat"] + .1, 1.1, .28)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .05, 400); s_boom(e["make"], .7); s_tada(e["make"] + .05, .16); [s_coin(e["make"] + .2 + .2 * k, .13) for k in range(3)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["fl"] - .14, e["fl"] + .1, 0), (EV["cut"][4], e["chef"], .35), (e["open"] - .1, e["open"] + .05, 0), (e["eat"] - .2, e["eat"] + .08, 0))
