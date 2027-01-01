"""カジノの水槽：文字と音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
def q_(t): return lambda a, d=.2: pop(t, a, d)
CAP = caps([(0, 0, 1, ["[カジノ]に入った犯人、"]), (0, 1, 2, ["入口は、"]), (0, 2, 3, ["[魚の水槽]でした"]), (1, 0, 1, ["北米のある[カジノ]で、"]), (1, 1, 2, ["[本当に起きた]", "事件です"]), (2, 0, 1, ["水槽には、"]), (2, 1, 2, ["[水温やエサ]を", "管理する機械が"]), (2, 2, 3, ["ついていました"]), (3, 0, 1, ["その機械は、"]), (3, 1, 2, ["[ネット]に", "つながっていたのです"]),
    (4, 0, 1, ["犯人は[そこから入り]、"]), (4, 1, 2, ["データを[外国へ]、"]), (4, 2, 3, ["送り出しました"]), (5, 0, 1, ["気づいたきっかけは、"]), (5, 1, 2, ["[水槽だけ]が、"]), (5, 2, 3, ["[変な相手]と", "通信していたこと"]), (6, 0, 1, ["[守りの強さ]は、"]), (6, 1, 2, ["[一番弱い場所]で", "決まります"])], [])
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = q_(t); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t < e["fish"] - .05 or t >= c[1]: text(im, (540, 150), "カジノに侵入!", 122); text(im, (540, 300), "[入口はどこ!?]", 148, 1 + .03 * math.sin(t * 9))
        else: shout(im, (540, 235), "水槽から!?", 190, q(e["fish"] - .05) * w, 5)
    elif t < c[2]:
        if t < e["real"]: tag(im, (540, 215), "北米のカジノ", 96, q(c[1] + .05), "#6A3FC0")
        else: shout(im, (540, 160), "本当の話!!", 165, q(e["real"]) * w, 5); note(im, "※2017年にセキュリティ会社が報告。店名は非公開")
    elif t < c[3]:
        if t < e["mach"] - .1: tag(im, (270, 250), "水温", 84, q(tm_(2, 1)), "#3A86FF"); tag(im, (620, 250), "エサ", 84, q(e["feed"]), "#FF7A00")
        else: shout(im, (540, 235), "自動の機械!!", 160, q(e["mach"] - .1) * w, 5, "#2F6BFF")
    elif t < c[4]:
        if t < e["net"]: tag(im, (540, 215), "でも、この機械…", 88, q(c[3] + .05), "#3A86FF")
        else: shout(im, (540, 215), "ネット接続!!", 165, q(e["net"]) * w, -4)
    elif t < c[5]:
        if t < e["into"] - .15: tag(im, (540, 190), "まさか…", 110, q(c[4] + .03), "#4B5488")
        elif t < e["data"] - .08: shout(im, (540, 190), "侵入!!", 240, q(e["into"] - .15) * w, 5)
        else: shout(im, (540, 220), "データが外国へ!!", 118, q(e["data"] - .08) * w, 4); tag(im, (840, 430), "外国 →", 70, q(e["send"]), "#1F9E5A"); note(im, "※約10GBが送られたと報告")
    elif t < c[6]:
        if t < e["only"] - .05: tag(im, (540, 215), "なぜバレた?", 110, q(c[5] + .05), "#3A4A80")
        elif t < e["odd"]: shout(im, (540, 235), "水槽だけ…", 175, q(e["only"]) * w, -4, "#FFB400")
        else: shout(im, (540, 235), "通信先が変!!", 160, q(e["odd"]) * w, 5)
    else:
        if t < e["weak"] - .05: tag(im, (540, 205), "守りの強さ", 110, q(c[6] + .05), "#3A4A80")
        elif t < e["snap"]: shout(im, (540, 215), "一番弱い所は?", 140, q(e["weak"]) * w, -4, "#FF7A00")
        else: shout(im, (540, 215), "そこで決まる!!", 145, q(e["snap"]) * w, 5)
def tm_(i, a): return S[i] + _t(i, a)
def s_beep(t, f=1200, g=.14): add(sfx, t, tone(f, .12, .07, ((1, 1), (3, .3))), g)
MUSIC = ([(57, 60, 64, 67), (53, 57, 60, 64), (62, 65, 69, 72), (52, 56, 59, 62)], [0, None, 2, 3, None, 2, 1, None], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(.03, .8); s_ring(.1, .8, .05); s_riser(e["ent"], e["fish"] - e["ent"] - .1, .35); s_boom(e["fish"] - .05, 1.0); s_boing(e["fish"] + .05, 330, .3)
    s_whoosh(c[1] - .05, .4, .3); s_glint(c[1] + .15, .08); s_boom(e["real"], .85); [s_pop(c[2] + .3 + k * .33, 500 + 70 * (k % 3), .2) for k in range(6)]; s_boom(e["mach"] - .1, .65); s_ok(e["mach"])
    s_thud(c[3] + .05, .4); s_boom(e["net"], .7); [s_beep(e["net"] + .15 + k * .13, 1000 + 250 * (k % 3)) for k in range(7)]
    s_sad(c[4], .12); s_boom(e["into"] - .15, .95); s_boing(e["into"], 180, .3); s_whoosh(e["data"] - .1, .6, .5); [s_whoosh(e["data"] + .2 * k, .3, .25) for k in range(6)]; s_ng(e["send"])
    s_pop(c[5] + .05, 420); s_thud(e["only"], .7); [s_ring(e["only"] + .1 + k * .5, .3, .07) for k in range(5)]; s_boom(e["odd"], .8)
    s_thud(c[6] + .05, .6); s_riser(e["weak"] - .1, e["snap"] - e["weak"], .35); s_boom(e["snap"], 1.0); s_glint(e["snap"] + .02, .14); s_thud(e["snap"] + .3, .8); s_whoosh(e["loop"] - .1, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["fish"] - .3, e["fish"] - .05, 0), (e["real"] - .2, e["real"], 0), (e["net"] - .25, e["net"], 0), (EV["cut"][4], e["into"] - .15, 0), (e["only"] - .25, e["only"], 0), (e["snap"] - .25, e["snap"] + .2, 0))
