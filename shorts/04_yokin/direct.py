# 預金の金利：コマ割り・描き文字・ナレーション枠・効果音（common/overlay.py から読み込まれる）
import os
sys.path[:0] = [V, os.path.join(V, "../common")]
import manga2d as mg, panels as pn
from manga2d import letter, caption, balloon, INK
mg.W = W; WHT3 = (255, 255, 255); CAP = []
def base(t):
    page = Image.new("RGB", (X, Y), WHT3); f = fidx(t)
    for p in pn.panels(f / T["fps"]):
        x0, y0, x1, y1 = mg.bbox(p["poly"]); w, h = x1 - x0, y1 - y0
        im = mg.bg(p["bg"], w, h, f // 2 % 3, p["c"], mg.YEL if p["col"] == "Y" else WHT3).copy()
        if p["cam"]:
            fg = Image.open(f"{W}/f/{f:04d}_{p['id']}.png")
            if fg.size != (w, h): fg = fg.resize((w, h), Image.LANCZOS)
            im.paste(fg, (0, 0), fg)
        k = max(0, 1 - (t - p["t0"]) / .2) ** 2 if t < pn.LOOP else 0
        mg.panel(page, p["poly"], im, (p["frm"][0] * k, p["frm"][1] * k))
    # 切り替えの瞬間の揺れ
    for s, a in ((pn.UP, 16), (pn.OLD, 20), (pn.GAP, 14), (pn.EQ, 16)):
        if 0 <= t - s < .25: page = ImageChops.offset(page, int(a * math.cos(t * 90) * (1 - (t - s) / .25)), int(a * math.sin(t * 70) * (1 - (t - s) / .25)))
    return page
from PIL import ImageChops
RG = "ReggaeOne-Regular"
C = 1590
LINES = [(1, 0, .5, C + 160, ["日銀が"], None), (1, .5, 1.05, C + 160, ["[政策金利]を引き上げた"], None),
    (2, 0, .38, C + 60, ["大手3銀行の[普通預金]は"], "※三菱UFJ・三井住友・みずほ"), (2, .38, .62, C + 60, ["2月から[0.6%]"], "※2027年2月1日から"), (2, .62, 1.05, C, ["[34年ぶり]の高さ"], "※1992年以来（報道による）"),
    (3, 0, .47, C + 90, ["銀行は、[預かったお金]を"], None), (3, .47, .72, C + 90, ["[家を買う人]や"], None), (3, .72, 1.05, C + 90, ["[会社]に貸している"], None),
    (4, 0, .6, C, ["[貸す金利]と", "[預かる金利]の差"], None), (4, .6, 1.05, C, ["これが[利ざや]"], "※しくみを簡単にしたイメージです"),
    (5, 0, .3, C, ["だから銀行は"], None), (5, .3, 1.05, C, ["貸すもとになる", "[預金を集めたい]"], None),
    (6, 0, .52, C, ["あなたの[預金]は", "銀行にとって"], None), (6, .52, 1.1, C, ["大事な[仕入れ]です"], None)]
def tagm(im, xy, s, size, k):
    size = int(size * k)
    if size < 10: return
    f = mg.font(size, mg.RD); w = f.getlength(s) / 2 + size * .4; h = size * .75; d = ImageDraw.Draw(im); x, y = xy
    d.rectangle((x - w + 7, y - h + 7, x + w + 7, y + h + 7), fill=INK); d.rectangle((x - w, y - h, x + w, y + h), fill=WHT3, outline=INK, width=6); d.text((x, y), s, font=f, fill=INK, anchor="mm")
def draw(im, t):
    if t < pn.P2 or t >= pn.LOOP:
        u = 0 if t >= pn.LOOP else t; k = 1 + .025 * math.sin(u * 9)
        caption(im, 150, ["[100万円]を1年預けると"], 78)
        if t < pn.ASK or t >= pn.LOOP:
            letter(im, (540, 1330), "利息", 125, 5, WHT3, k); letter(im, (540, 1500), "6000円!?", 172, 5, mg.YEL, k); caption(im, 1680, ["※年0.6%・税引き前の計算"], 36)
            letter(im, (235, 400), "チャリン", 84, 24, WHT3, 1 + .06 * math.sin(u * 16), RG); letter(im, (850, 1130), "ジャラッ", 88, -14, WHT3, 1 + .06 * math.cos(u * 16), RG)
        else:
            letter(im, (540, 860), "利息6000円!?", 130, 5, mg.YEL)
            balloon(im, (540, 1190), "なぜ金利を上げる？", 72, pop(t, pn.ASK + .15), (0, 1))
        return
    if t < pn.P3:
        if t >= pn.UP: letter(im, (800, 190), "ドン!!", 170, -10, WHT3, pop(t, pn.UP), RG)
        k = pop(t, pn.P2 + .4); letter(im, (540, 1370), "政策金利", 100, 0, WHT3, min(1, k))
        letter(im, (250 if t >= pn.UP else 540, 1535), "1.25%", 140 if t < pn.UP else 92, 0, WHT3, min(1, k))
        if t >= pn.UP: letter(im, (470, 1535), "→", 80, 0, WHT3); letter(im, (760, 1525), "1.5%", 165, 4, mg.YEL, pop(t, pn.UP, .3))
    elif t < pn.OLD:
        for i in range(3): tagm(im, (26 + 163 + i * 356, 110), "ABC"[i] + "銀行", 44, pop(t, pn.P3 + .25 + i * .16))
        if t < pn.NEW: letter(im, (540, 1370), "今は 0.5%", 150, 3, WHT3, pop(t, pn.P3 + .5))
        else: letter(im, (540, 1370), "0.6%", 270, 4, mg.YEL, pop(t, pn.NEW, .3))
    elif t < pn.P4: letter(im, (540, 270), "34年ぶり!!", 158, 5, mg.YEL, pop(t, pn.OLD, .3)); letter(im, (170, 1270), "ワッ", 130, 18, WHT3, pop(t, pn.OLD + .2), RG); letter(im, (910, 1270), "ワッ", 130, -18, WHT3, pop(t, pn.OLD + .35), RG)
    elif t < pn.P5:
        tagm(im, (180, 90), "預ける", 58, pop(t, pn.P4 + .2))
        if t >= pn.HOU: tagm(im, (190, 760), "家を買う人", 50, pop(t, pn.HOU + .15))
        if t >= pn.COM: tagm(im, (170, 1530), "会社", 58, pop(t, pn.COM + .15))
    elif t < pn.P6:
        a, m, b, z = (anchor(n, t) for n in ("ta", "tm", "tb", "t0"))
        if a:
            tagm(im, (z[0], z[1] + 70), "貸す金利", 62, pop(t, pn.P5 + .2))
            if t > pn.at(4, .27): tagm(im, (b[0], b[1] + 70), "預かる金利", 62, pop(t, pn.at(4, .27)))
            if t >= pn.GAP:
                d = ImageDraw.Draw(im); x = a[0] + 190
                d.line([(x - 18, a[1]), (x + 14, a[1]), (x + 14, m[1]), (x - 18, m[1])], fill=INK, width=14)
                letter(im, (540, 290), "利ざや!", 215, 5, mg.YEL, pop(t, pn.GAP, .3)); letter(im, (x + 88, (a[1] + m[1]) / 2), "差", 110, 0, WHT3, pop(t, pn.GAP + .1))
    elif t < pn.P7:
        letter(im, (190, 1240), "ゴゴゴ", 110, 14, WHT3, 1 + .05 * math.sin(t * 20), RG)
        if t > pn.at(5, .3): balloon(im, (540, 290), "預金、\n集めたい！", 92, pop(t, pn.at(5, .3)), (.15, 1), True)
    else:
        if t < pn.EQ: letter(im, (540, 270), "あなたの預金", 130, 4, WHT3, pop(t, pn.P7 + .1))
        else: letter(im, (540, 240), "銀行の", 110, 4, WHT3, 1); letter(im, (540, 430), "仕入れ!!", 220, 4, mg.YEL, pop(t, pn.EQ, .3))
    for i, a, b, y, l, n in LINES:
        s = S[i] + D[i] * a if a else S[i] - .1; e = S[i] + D[i] * b
        if i < 6 and b > 1: e = S[i + 1] - .13
        if i == 6 and b > 1: e = pn.LOOP
        if s <= t < e: caption(im, y, l, 74, n)
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 3, 2, None, 1, 2], 3)
def sound():
    c = lambda t, g=.12: add(sfx, t, tone(2093, .25, .06, BELL) + tone(2637, .25, .05, BELL), g)
    for k in range(9): c(.02 + k * .28 + .05 * (k % 2), .11)
    s_whoosh(pn.ASK - .1, .55, .4); s_pop(pn.ASK + .15, 500, .35); s_whoosh(pn.P2 - .1, .6, .4); s_whoosh(pn.UP - .3, .4, .35); s_thud(pn.UP, .95); s_ok(pn.UP + .15)
    for i in range(3): s_thud(pn.P3 + .15 + i * .16, .35); s_pop(pn.NEW + i * .1, 420 + 90 * i, .3)
    s_thud(pn.OLD, .8); s_tada(pn.OLD + .05)
    for u in (pn.P4, pn.HOU, pn.COM): s_whoosh(u - .1, .5, .35); s_pop(u + .18, 460, .3); c(u + .4); c(u + .6)
    s_whoosh(pn.P5 - .1, .5, .35)
    for i in range(13): s_tick(pn.P5 + .12 + i * .035, .3)
    for i in range(6): s_tick(pn.at(4, .27) + .15 + i * .045, .3)
    s_thud(pn.GAP, .8); s_ok(pn.GAP + .1); s_whoosh(pn.P6 - .1, .6, .5)
    for k in range(10): c(pn.P6 + .2 + k * .26, .07)
    s_thud(pn.at(5, .3), .5); s_whoosh(pn.P7 - .1, .5, .35); s_whoosh(S[6] + .1, .35, .8); s_thud(pn.EQ, .8); s_tada(pn.EQ + .05); s_whoosh(pn.LOOP - .12, .5, .3); c(pn.LOOP + .05); c(pn.LOOP + .2)
