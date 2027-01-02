# ナンバーを「NULL」にした男に、他人の罰金が届く（2D漫画）。差し色は緑と赤
exec(open("common/inkcars.py").read())
GR, GR2, NV, NV2 = 0xFF18A36B, 0xFF35BD86, 0xFF1B1630, 0xFF33295E
def man(c, x, y, k, t, **q): person(c, x, y, k, q.pop("rot", 0), t, **{**dict(hair="spiky", top="tee", tc=GR, glass="clear"), **q})
CODE = "0101 NULL 110 0011 101"
def binary(c, t, col, n=9):
    for i in range(n): x = 60 + i * 120; [text(c, str((i * 7 + j * 3 + int(t * 3 + i)) % 2), x, (j * 150 + t * (160 + 30 * (i % 3)) + i * 70) % 2100 - 90, 76, col, f="M") for j in range(14)]
def hook(c, u, t):
    rays(c, 540, 800, RE, 0xFFFF6060, t, 18, .5); h = 380 + 130 * u; man(c, 540, 900, 1.65, t, rot=4 * sin(t * 24), e="pop", m="shock", b=-1, sweat=4, lh=(-170, -40), rh=(170, -40), lk="open", rk="open")
    pile(c, 1900, h + 160, 3, 70, k=.95); g = rnd(6)
    for i in range(13): x, y0, r = g.uniform(40, 1040), g.uniform(0, 1500), g.uniform(-40, 40); y = (y0 + t * 1500) % 1650 - 200; abs(x - 540) > 210 and bill(c, x, y, .8, r + 30 * sin(t * 6 + i))
    title(c, ["罰金、全部", "オレ!?"], t, -.3, 250, 190, (WH, YE), -5)
def dont(c, u, t):
    c.drawColor(WH); focus(c, t, 540, 850, 380, BK, 130); names = ("他人A", "他人B", "他人C", "他人D", "他人E")
    for i, (x, y, r) in enumerate(((270, 640, -14), (800, 600, 12), (230, 1080, 9), (840, 1090, -8), (540, 850, 3))): z = slam(u, .04 + i * .17, .14); z and bill(c, x, y, 1.6 * z, r + 2 * sin(t * 8 + i), "罰金", names[i])
    title(c, ["他人の分!?"], t, p(0, 1) + .1, 260, 190, (RE,), -5)
def dosa(c, u, t):
    rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .5); h = 1150 * out(u, 0, .7); dx, dy = shake(u, 0, 26, .9); c.translate(dx, dy); pile(c, 1750, h, 9, 120, 1100, .95); man(c, 540, 1560 - h * .93, .85, t, rot=-8, e="pop", m="shock", b=-1, leg=False, lh=(-170, -40), rh=(170, -40), lk="open", rk="open"); sfx(c, "ドサドサッ!!", 540, 260, 190, t, p(0, 2) + .05, -7, RE, jit=12)
def why(c, u, t): rays(c, 540, 800, NV, NV2, t, 18, .3); man(c, 540, 880, 1.8, t, e="normal", m="wavy", b=-.6, look=.5 * sin(t * 4), rh=(70, 100), rk="fist"); title(c, ["原因は…？"], t, p(1), 260, 170, (WH,), -4)
def car_(c, u, t): ht(c, "up", 20, TE, 0, .9); cloud(c, 180, 480, 1); cloud(c, 900, 560, .8); ink(c, box(-50, 1120, 1200, 900), 0xFFE7E4EC, 12); z = 1 + .5 * ease(u, .3, .7); carfront(c, 540, 930 - 60 * (z - 1), 1.8 * z, 0, GR, t=t, plate="？？？" if u < 2 else "", pk=1.); title(c, ["車のナンバー"], t, p(1, 1), 270, 150, (WH,), -4)
def null_(c, u, t):
    rays(c, 540, 800, GR, GR2, t, 18, .5); focus(c, t, 540, 800, 560, BK, 110); dx, dy = shake(u, .05, 30)
    with at(c, 540 + dx, 800 + dy, slam(u, 0, .15), -5): ink(c, box(-460, -230, 920, 460, 44), WH, 20, (-24, -24)); [ink(c, oval(a * 380, b * 165, 20), GY, 7) for a in (-1, 1) for b in (-1, 1)]; text(c, "NULL", 0, 14, 225, BK)
    title(c, ["ヌル!!"], t, p(1, 2) + .05, 300, 220, (YE,), -6)
def comp(c, u, t): c.drawColor(0xFF0E3B2C); binary(c, t, 0xFF1F7A58); pc(c, 540, 860, 1.65, t, "happy", "open"); title(c, ["コンピューター語"], t, p(2), 260, 120, (WH,), -3)
def form(c, rows, t, hot=None, y0=-150):
    """名簿の画面"""
    for i, (a, b) in enumerate(rows): y = y0 + i * 100; ink(c, box(-340, y - 42, 680, 84, 6), YE if i == hot else WH, 7); text(c, a, -215, y, 50, BK, f="M"); line(c, [(-100, y - 42), (-100, y + 42)], 6); text(c, b, 120, y, 56, RE if b == "NULL" else BK)
def nodata(c, u, t):
    c.drawColor(0xFF0E3B2C); binary(c, t, 0xFF1F7A58)
    with at(c, 540, 840, 1.25 * pop(u, 0, .2)): ink(c, box(-370, -290, 740, 560, 26), GY, 12, (-20, -20)); ink(c, box(-370, -290, 740, 76, 20), GR, 9); text(c, "車のリスト", 0, -250, 50, WH, f="M"); form(c, [("車 1", "A-123"), ("車 2", "B-456"), ("車 3", "NULL"), ("車 4", "C-789")], t, 2)
    title(c, ["＝データなし"], t, p(2, 2), 260, 160, (YE,), -4)
def smug(c, u, t): rays(c, 540, 800, GR, GR2, t, 18, .5); man(c, 540, 860, 1.75, t, e="smirk", m="grin", b=.9, look=.5, rh=(150, 40), rk="thumb"); [glint(c, x, y, 70, .6 + .4 * sin(t * 8 + x)) for x, y in ((150, 620), (940, 560), (900, 1130))]; say(c, "オレ、|天才！", 870, 760, 78, t, p(3) + .35, (680, 900), "shout", YE); title(c, ["NULL号!"], t, p(3) + .1, 250, 180, (WH,), -5)
def pay(c, u, t):
    ht(c, "up", 20, YE, 0, .9); man(c, 300, 900, 1.3, t, e="normal", m="smile", look=.8, rh=(200, 60), rk="open"); pc(c, 800, 900, .85, t, "normal", "smile"); a = ease(u, .25, .6); bill(c, mix(470, 760, a), mix(900, 860, a), .9 * (1 - .75 * a), -10 + 20 * a, "罰金", "NULL"); title(c, ["1回だけ支払い"], t, p(3, 2), 260, 130, (WH,), -4); u > .95 and sfx(c, "ピッ", 820, 600, 190, t, p(3, 2) + .95, 6, RE)
def think(c, u, t): c.drawColor(BK); c.drawColor(NV); pc(c, 540, 860, 1.9, t, "shock", "o"); text(c, "！", 540, 330, 300 * slam(u, .02, .1) or 1, YE, 50)
def found(c, u, t):
    c.drawColor(0xFF0E3B2C); binary(c, t, 0xFF1F7A58)
    for i in range(9): x, y = 200 + (i % 3) * 340, 650 + (i // 3) * 270; z = pop(u, .03 + i * .07, .15); z and bill(c, x, y, .78 * z, 4 * sin(t * 9 + i), "違反", "なし" if u < .85 else "NULL", WH if u < .85 else YE)
    title(c, ["番号がない", "違反の山"], t, p(4, 1), 230, 140, (WH, YE), -4); note(c, "※本人の説明と報道にもとづきます", 1335)
def owner(c, u, t):
    rays(c, 540, 850, RE, 0xFFFF6060, t, 18, .7); g = rnd(12); man(c, 540, 880, 1.25, t, e="pop", m="shock", b=-1, sweat=3, lh=(-60, 60), rh=(60, 60), lk="open", rk="open")
    for i in range(16): a = i * 2.4; d = 1000 * (1 - ((u * 1.1 + i * .061) % 1)) + 210; bill(c, 540 + d * cos(a), 880 + d * sin(a), .72, i * 40 + t * 200, "違反", "NULL", YE)
    dx, dy = shake(u, .1, 24)
    with at(c, 540 + dx, 300 + dy, slam(u, .1), -5): ink(c, box(-440, -115, 880, 230, 18), WH, 16); text(c, "持ち主、発見!", 0, 4, 124, RE)
def total(c, u, t):
    rays(c, 540, 850, NV, NV2, t, 18, .3); v = int(12000 * out(u, .1, 1.5)); dx, dy = shake(u, .1, 16, 1.5); pile(c, 1750, 700 * out(u, 0, 1.5), 9, 90, 1150, .8)
    with at(c, 540 + dx, 560 + dy, 1 + .16 * (v >= 11990), -5): text(c, f"{v:,}", 0, -60, 190, YE, 48, st2=22); text(c, "ドル", 0, 150, 150, WH, 40, st2=18)
    title(c, ["請求 合計"], t, p(5), 240, 130, (WH,), -4); note(c, "※約1万〜1万2000ドルと諸説。当時のレートで100万円あまり", 1335)
def unknown(c, u, t):
    c.drawColor(WH); ht(c, "edge", 20, RE, .1, 1.); focus(c, t, 540, 860, 480, BK, 130); dx, dy = shake(u, .05, 30, .5); man(c, 540 + dx, 900 + dy, 1.9, t, e="shock", m="open", b=1, sweat=3, lh=(-150, 110), rh=(150, 110), lk="open", rk="open"); title(c, ["知らん!!"], t, p(5, 2), 290, 260, (YE,), -7)
def blank(c, u, t):
    rays(c, 540, 800, YE, 0xFFFFE66E, t, 18, .4)
    with at(c, 540, 820, 1.25): ink(c, box(-370, -290, 740, 560, 26), WH, 12, (-20, -20)); text(c, "申しこみ書", 0, -245, 54, BK, f="M"); form(c, [("名前", "山田"), ("電話", "？"), ("番号", ""), ("住所", "東京")], t, 2, -140); ink(c, box(-340, 18, 680, 84, 6), None, 14 + 6 * sin(t * 12), line=RE)
    title(c, ["空欄、どうする？"], t, p(6), 260, 120, (RE,), -4)
def miss(c, u, t): rays(c, 540, 800, RE, 0xFFFF6060, t, 18, .8); k = out(u, 0, .45); bill(c, 540, mix(300, 840, k), .5 + 2.6 * k, -180 * (1 - k) - 5, "ミス", "")
def you(c, u, t):
    rays(c, 540, 800, GR, GR2, t, 18, .5); focus(c, t, 540, 850, 520, BK, 110); dx, dy = shake(u, .05, 30)
    with at(c, 540 + dx, 860 + dy, slam(u, 0, .15), -4): ink(c, box(-430, -290, 860, 580, 14), WH, 16, (-20, -20)); line(c, [(-430, -290), (0, 50), (430, -290)], 14); ink(c, box(-330, 80, 660, 160, 10), YE, 10); text(c, "あなた 行き", 0, 162, 104, RE)
    title(c, ["誰かに届く!!"], t, p(6, 2) + .05, 280, 170, (WH,), -5)
def loop_(c, u, t): hook(c, 0, 0); speed(c, t, -90, WH, 40, 4000)
SHOTS = [(0, hook), (p(0, 1), dont), (p(0, 2), dosa), (p(1), why), (p(1, 1), car_), (p(1, 2), null_), (p(2), comp), (p(2, 2), nodata), (p(3), smug), (p(3, 1), pay), (p(4), think), (p(4, 1), found), (p(4, 2), owner), (p(5), total), (p(5, 2), unknown), (p(6), blank), (p(6, 1), miss), (p(6, 2), you), (END - .25, loop_)]
CAPS = [(0, "この男に"), (p(0, 1), "[他人の罰金]が"), (p(0, 2), "山のように届いた"), (p(1), "原因は"), (p(1, 1), "車のナンバー"), (p(1, 2), "[「NULL」]という文字"), (p(2), "NULLは"), (p(2, 1), "コンピューターの世界で"), (p(2, 2), "[データなし]という意味"), (p(3), "面白いと思って選び"), (p(3, 1), "ある日"), (p(3, 2), "自分の罰金を[1回]払った"), (p(4), "すると"), (p(4, 1), "[ナンバー不明]の違反が"), (p(4, 2), "全部[この人のもの]に"), (p(5), "請求は"), (p(5, 1), "合計およそ[1万2000ドル]"), (p(5, 2), "[身に覚えは、ない]"), (p(6), "[空欄の扱い]を決めないと"), (p(6, 1), "ミスは"), (p(6, 2), "[誰かに届く]んです"), (END - .25, "")]
BPM = 126; ST = END / round(END * BPM / 240) / 16
MUSIC = dict(bpm=BPM, root=71, style="house", chords=[0, -4, 3, -2], drop=p(0, 2), stop=[(p(1, 1) + .55, p(1, 2)), (p(4) - .05, p(4, 1)), (p(5, 2) - .1, p(5, 2) + .35)], lead=[0, None, 3, None, 7, None, None, 7, None, 10, None, 7, 5, None, 3, None, 0, None, 3, None, 7, None, None, 12, None, 10, None, 7, 10, None, 5, None])
def hits(a, b, pat): return [(n, k * ST, g) for k in range(int(END / ST)) if a <= k * ST < b and (q := pat.get(k % 16)) for n, g in [q]]
FL = {0: ("thud", .45), 3: ("flap", .55), 6: ("flap", .55), 8: ("thud", .4), 11: ("flap", .55), 14: ("flap", .5)}
SFX = [("thud", 0, .9), ("flap", .12, .9), ("thud", .24, .9), ("flap", .36, .9), ("thud", .48, .9), ("riser", p(0, 2) - .95, .4)] + [("stamp", p(0, 1) + .04 + i * .17, .55) for i in range(5)] + [("bigdon", p(0, 2), .95), ("scratch", p(1) - .05, .6), ("pop", p(1, 1), .5), ("whoosh", p(1, 1) + .3, .5), ("bigdon", p(1, 2), 1.), ("clang", p(1, 2) + .05, .4), ("beep", p(2), .6), ("beep", p(2) + .15, .5), ("error", p(2, 2) + .05, .6), ("vine", p(3), .6), ("ding", p(3) + .35, .5), ("swish", p(3, 2) + .2, .5), ("beep", p(3, 2) + .95, .9), ("cash", p(3, 2) + 1.05, .45), ("error", p(4), .9), ("don", p(4, 1), .7)] + [("pop", p(4, 1) + .03 + i * .07, .35) for i in range(9)] + [("siren", p(4, 2), .5), ("bigdon", p(4, 2) + .1, .9), ("roll", p(5) + .1, .5), ("roll", p(5) + .9, .5), ("cash", p(5) + 1.55, .7), ("bigdon", p(5, 2), 1.), ("boing", p(5, 2) + .4, .4), ("vine", p(6), .6), ("tick", p(6) + .7, .8), ("tick", p(6) + 1., .8), ("whoosh", p(6, 1), .6), ("bigdon", p(6, 2), 1.), ("tada", p(6, 2) + .12, .45), ("whoosh", END - .4, .5)] + hits(p(0, 2), p(1) - .1, FL) + hits(p(4, 1), p(5), FL) + hits(p(5) + .2, p(5, 2) - .2, FL)
