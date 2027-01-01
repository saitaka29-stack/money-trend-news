"""チーズ銀行：文字と音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
def q_(t): return lambda a, d=.2: pop(t, a, d)
CAP = caps([(0, 0, 1, ["この[銀行の金庫]、"]), (0, 1, 3, ["中身は全部", "[チーズ]です"]), (1, 0, 1, ["[イタリア]には、"]), (1, 1, 2, ["チーズを[預かって]、"]), (1, 2, 3, ["[お金を貸す銀行]が", "あります"]), (2, 0, 2, ["本場のチーズは、", "おいしくなるまで"]), (2, 2, 3, ["[1年から2年以上]も", "寝かせます"]),
    (3, 0, 1, ["でもその間も、"]), (3, 1, 2, ["[牛乳代や給料]は", "待ってくれません"]), (4, 0, 2, ["そこでチーズを", "[銀行に預けて]、"]), (4, 2, 2.6, ["価値の", "[7割から8割ほど]を、"]), (4, 2.6, 3, ["[先に借ります]"]), (5, 0, 1, ["もし[返せなければ]、"]), (5, 1, 2, ["銀行はその", "[チーズを売ります]"]), (6, 0, 1, ["[売れる物]は、"]), (6, 1, 2, ["[眠っている間]も、"]), (6, 2, 3, ["[お金を生む]のです"])], [])
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = q_(t); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t < e["all"] or t >= c[1]: text(im, (540, 160), "銀行の金庫、", 126); text(im, (540, 316), "[中身は…!?]", 160, 1 + .03 * math.sin(t * 9))
        else: shout(im, (540, 240), "全部チーズ!!", 168, q(e["all"] - .08) * w, 5)
    elif t < c[2]:
        if t < e["lend"]: tag(im, (540, 205), "イタリアの実話", 92, q(c[1] + .05), "#1F9E5A")
        else: shout(im, (540, 230), "お金を貸す!!", 160, q(e["lend"]) * w, 5, "#1FBF5B")
    elif t < c[3]:
        if t < e["one"]: tag(im, (540, 215), "寝かせ中…", 100, q(c[2] + .05), "#8A5A33")
        elif t < e["two"]: shout(im, (540, 235), "1年", 230, q(e["one"]) * w, -4, "#FF7A00")
        else: shout(im, (540, 235), "2年以上!!", 200, q(e["two"]) * w, 5)
    elif t < c[4]:
        if t < e["pay"]: tag(im, (540, 215), "でも、その間…", 92, q(c[3] + .05), "#4B5488")
        else:
            shout(im, (540, 215), "お金がない!!", 158, q(e["pay"]) * w, -4, "#2F6BFF"); l, r = at("l", t), at("r", t)
            bubble(im, (l[0] + 40, l[1] - 130), "牛乳代!", 62, q(e["pay"] + .15), (l[0], l[1] + 20), True); bubble(im, (r[0] - 20, r[1] - 200), "給料!", 66, q(e["pay"] + .4), (r[0], r[1] + 60), True)
    elif t < c[5]:
        if t < e["depo"]: tag(im, (540, 215), "そこで…", 100, q(c[4] + .03), "#1F9E5A")
        elif t < e["sev"]: shout(im, (540, 235), "預ける!!", 190, q(e["depo"]) * w, 5, "#FF7A00")
        else:
            n = min(8, max(1, int((t - e["sev"]) / .11) + 1)); a, b = at("c", t), at("b", t)
            if t < e["first"]: shout(im, (540, 230), "7〜8割!!", 200, q(e["sev"]) * w, 4)
            else: shout(im, (540, 230), "先に借りる!!", 160, q(e["first"]) * w, 5, "#1FBF5B")
            tag(im, (a[0], a[1] - 70), "価値10", 62, q(e["sev"]), "#FF7A00"); tag(im, (b[0], b[1] - 210), f"お金 {min(n, 8)}", 62, q(e["sev"]), "#1F9E5A"); note(im, "※割合は時期や条件で変わります")
    elif t < c[6]:
        if t < e["sell"] - .1:
            p = at("p", t); shout(im, (540, 225), "返せない…", 165, q(e["fail"]) * w, -4, "#2F6BFF")
        else: shout(im, (540, 235), "チーズを売る!!", 146, q(e["sell"] - .1) * w, 5)
    else:
        note(im, "※担保＝返せない時のために預ける物")
        if t < e["sleep"]: tag(im, (540, 215), "売れる物＝担保", 100, q(e["asset"]), "#FF7A00")
        elif t < e["money"]:
            a = at("c", t); tag(im, (540, 215), "寝ている間に…", 92, 1, "#5B3580"); [shout(im, (a[0] + 190 + 80 * i, a[1] - 40 - 95 * i), "Z", 90 + 30 * i, q(e["sleep"] + .12 * i) * w, -10, "#C9D4FF", "#2B3266") for i in range(3)]
        else: shout(im, (540, 235), "お金を生む!!", 165, q(e["money"]) * w, 5, "#FFB400")
MUSIC = ([(60, 64, 67, 71), (65, 69, 72, 76), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 2, 3, None, 1, 3, 2, None], 0)
def sound():
    c, e = EV["cut"], EV; s_thud(.02, .5); s_boom(e["open"], 1.0); s_whoosh(e["open"], .5, .4); [s_pop(e["open"] + .15 + k * .13, 360 + 50 * (k % 5), .28) for k in range(12)]; s_boom(e["all"] - .1, .8); s_boing(e["all"], 300, .25)
    s_whoosh(c[1] - .05, .4, .3); s_boing(tm_(1, 1), 380, .2); s_boom(e["lend"], .6); s_coin(e["lend"] + .15); s_coin(e["lend"] + .4, .15)
    [s_tick(c[2] + .2 + k * .2, .22) for k in range(9)]; s_thud(e["one"], .6); s_boom(e["two"] - .05, .85); s_glint(e["two"] + .1)
    s_sad(c[3] + .1, .16); s_boom(e["pay"], .75); [s_whoosh(e["pay"] + .12 * k, .25, .25) for k in range(6)]; s_ng(e["wait"])
    s_pop(c[4] + .05, 420); s_whoosh(e["depo"], .5, .5); s_ok(e["depo"] + .7); [s_pop(e["sev"] + .11 * k, 380 + 60 * k, .3) for k in range(8)]; s_boom(e["first"], .6); s_tada(e["first"] + .05)
    s_thud(c[5] + .05, .5); s_sad(e["fail"], .18); s_boom(e["sell"] - .1, .9); s_coin(e["sell"] + .2); s_coin(e["sell"] + .45, .16)
    s_boing(e["asset"], 420, .2); [s_pop(e["sleep"] + .12 * k, 300 - 40 * k, .2) for k in range(3)]; s_boom(e["money"] - .05, .8); s_tada(e["money"], .16); [s_coin(e["money"] + .2 + .2 * k, .15) for k in range(3)]; s_thud(e["loop"], .7)
def tm_(i, a): return S[i] + _t(i, a)
def gate(tt): e = EV; return gates(tt, (e["all"] - .25, e["all"] - .08, 0), (e["two"] - .2, e["two"], 0), (EV["cut"][3], e["pay"], .15), (e["sell"] - .3, e["sell"] - .1, 0), (e["sleep"], e["money"], .15))
