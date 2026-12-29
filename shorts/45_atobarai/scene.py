"""年俸はなぜ後払い：巨大な金庫の前のボールくん → 7億ドルの契約書 → 97%が金庫へ → 利息ゼロの空の鉢 → 今のお金は木に育つ／袋がしぼむ → 新しい選手が集まる → 今の袋と10年後の袋 → また冒頭へ
本人や球団には似せない（野球ボールのキャラだけ）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_money import *
class Ball(Thing):
    """野球ボールのキャラ。cap=帽子の色"""
    def __init__(s, cap="3A6FD8"):
        s.base(.95, M("FFF9EE"), hz=.8, r=.17, fx=.36); ball(1.0, (0, 0, 1.05), M("FFF9EE"), s.b, seg=40)
        for q in (-1, 1):
            pt = [(q * (.98 - .36 * math.cos(a)), 1.05 + .8 * math.sin(a)) for a in [(-1 + .2 * i) * 1.05 for i in range(11)]]; pt = [(x, -math.sqrt(max(.01, 1.02 - x * x - (z - 1.05) ** 2)), z) for x, z in pt]; line(pt, .05, M("E0263C"), s.b)
            for x, y, z in pt[1:-1:2]: line([(x - .1, y - .02, z + .05), (x + .1, y - .02, z - .02)], .035, M("E0263C"), s.b)
        dome(.86, .62, (0, .05, 1.62), M(cap), s.b); ball(.55, (0, -.72, 1.68), M(cap), s.b, (1.1, .75, .12), 24); s.f = SFace(s.b, 0, -.97, 1.1, 1.35)
wall(0, "A9B4D0", "7C86AD"); V0 = Vault(); B0 = Ball()
wall(200, "BFE3A8"); PAP = empty(); box((3.6, .14, 4.6), (0, 0, 0), M("FFFDF2"), PAP, .04); [box((2.7, .18, .12), (0, 0, 1.0 - .42 * i), M("C9D2E6"), PAP, 0) for i in range(4)]; box((1.9, .18, .3), (0, 0, 1.6), M("3A6FD8"), PAP, 0); cyl(.42, .2, (1.0, 0, -1.55), M("E0263C"), PAP, 0, (math.pi / 2, 0, 0)); line([(-1.4 + .2 * i, -.1, -1.6 + .16 * math.sin(i * 2.1)) for i in range(9)], .05, M("1A1420"), PAP); B1 = Ball(); RN = Rain(18, lambda k: bill(k=1.0))
wall(400, "A9B4D0", "7C86AD"); V2 = Vault(); B2 = Ball(); BG2 = [Bag() for _ in range(3)]; SM = Bag()
wall(600, "C9D2E6"); T3 = Tree(1); B3 = Ball(); CAN = empty(); cyl(.5, .9, (0, 0, 0), M("3A86FF"), CAN, .05); line([(-.4, 0, -.2), (-.85, 0, .1), (-1.1, 0, .5)], .09, M("3A86FF"), CAN); torus(.36, .07, (.6, 0, .05), M("3A86FF"), CAN); DR = [drop(1.5) for _ in range(5)]
wall(800, "BFE3A8"); T4 = Tree(9); B4 = Ball(); wall(1000, "8E9BC9"); BIG = Bag(); CLK = empty(); cyl(.95, .25, (0, 0, 0), M("FFFFFF"), CLK, .04, (math.pi / 2, 0, 0)); torus(.95, .12, (0, 0, 0), M("8338EC"), CLK); HND = empty((0, -.18, 0), CLK); box((.1, .08, .7), (0, 0, .3), M("1A1420"), HND, 0)
wall(1200, "FFD98A"); MG = Shock(3, "26356B"); BB = Bag(); NEW = [Ball(c) for c in ("E0263C", "1FBF5B", "FFB400", "8338EC")]
wall(1400, "FFE0A8"); E1, E2 = Bag(), Bag("C9BBA0"); B6 = Ball(); [box((2.9, 1.8, 1.0), (1400 + q * 1.6, .6, .5), M(c), None, .08) for q, c in ((-1, "1FBF5B"), (1, "6B6478"))]; CR = crown(E1.b, (0, 0, 2.65), 1.3)
RAT = .25; DEAL = tm(1, 2.0, .3); PCT = tm(2, 1.0, .12); SHUT = tm(2, 2.0, .72); ZERO = tm(3, 1.0, .5); GRO = tm(4, .5, .5); FUT = tm(4, 1.0, 1.0); DIS = tm(4, 2.0, 1.5); TEAM = tm(5, 1.0, .4); NEWP = tm(5, 2.0, .65); NOW = tm(6, .7, .3); LAT = tm(6, 2.0, .72); DROP = END - .3
events(rat=RAT, deal=DEAL, pct=PCT, shut=SHUT, zero=ZERO, gro=GRO, fut=FUT, dis=DIS, team=TEAM, newp=NEWP, now=NOW, lat=LAT, drop=DROP)
ALL = [V0, B0, PAP, B1, RN, V2, B2, BG2, SM, T3, B3, CAN, DR, T4, B4, BIG, CLK, MG, BB, NEW, E1, E2, B6]
def hook(t):
    d = t >= DROP; g = not d and t > RAT; V0.put((-.25, .8, 0), t, "grin" if g else "", 1.12, wheel=.35 * math.sin(t * 9) if g else 0, rot=.012 * math.sin(t * 40) if g else 0)
    B0.put((1.75, -2.4, 0), t, "shock" if g else "", .95, arm=1 if g else 0, rot=.1 * math.sin(t * 13) if g else 0); return [shot(0, 14.0, 2.7 + (0 if d else shake(t, RAT, .16)), 4.0, bg=("dots",), v=(-.25, -1, 5.6), b=(1.75, -2.4, 2.4))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        g = t > DEAL; e = back(t, CUT[1] + .02, .35); PAP.location = (200, .8, 3.7); PAP.scale = (1.15, 1, max(.02, 1.15 * e)); PAP.rotation_euler = (0, .03 * math.sin(t * 6), 0); B1.put((200, -1.9, 0), t, "shock" if g else "", 1.05, arm=1 if g else 0)
        if g: RN.fall(200, t, DEAL - .1, k=1)
        return [shot(200, 13.8 - .5 * ease(t, DEAL, .3), 2.8 + shake(t, DEAL, .16), 3.8, bg=("burst",) if g else ("dots",))]
    if t < CUT[3]:
        s = t > SHUT; V2.put((400.3, 1.0, 0), t, "" if not s else "grin", 1.1, door=1 - ease(t, SHUT - .22, .24), wheel=6 * ease(t, SHUT + .05, .6), sq=bounce(t, SHUT, .1))
        for i, b in enumerate(BG2):
            a = PCT - .1 + (SHUT - PCT - .25) * i / 3; v = cl((t - a) / max(.35, (SHUT - PCT) * .42)); b.put((395.8 + 4.5 * v, -1.6 + 1.9 * v, 1.9 * math.sin(math.pi * v * .75)) if v < 1 else HIDE, t, "shock" if v > 0 else "", .95 * (1 - .45 * v), run=1 if v > 0 else 0, ph=i)
        if s: SM.put((402.0, -2.5, 0), t, "sad", .42)
        B2.put((401.0 - (1.75 if s else 0), -2.4, 0), t, "shock" if t > PCT else "", .95, arm=1 if t > PCT else 0)
        return [shot(400, 14.0, 2.7 + shake(t, SHUT, .2), 4.0, bg=("dots",), v=(400.3, -1, 5.6), s=(402.0, -2.5, 1.4))]
    if t < CUT[4]:
        g = t > ZERO; T3.put((598.7, .2, 0), t, .02, 1.5); B3.put((601.3, -.4, 0), t, "sad" if g else "", 1.15); CAN.location = (600.0, -1.2, 3.6); CAN.rotation_euler = (0, -.5, 0); CAN.scale = (1.1,) * 3
        for i, o in enumerate(DR): u = (t * 1.8 + i / 5) % 1; o.location = (598.9 + .12 * math.sin(i * 2), -1.0, 4.0 - 2.4 * u)
        return [shot(600, 13.0, 2.7 + shake(t, ZERO, .12), 3.6, bg=("gloom",) if g else ("dots",), p=(598.7, -.5, 2.0))]
    if t < CUT[5]:
        if t < FUT - .12:
            T4.put((799.0, .8, 0), t, .25 + .95 * ease(t, GRO - .25, .6), 1.08); B4.put((801.9, -1.2, 0), t, "", 1.05, arm=1 if t > GRO else 0); return [shot(800.2, 13.8, 2.8, 4.0, bg=("burst", "D9FFB0", "9BE06A") if t > GRO else ("dots",))]
        k = 1.65 - .57 * ease(t, DIS - .1, .7); BIG.put((999.3, 0, 0), t, "" if t < DIS else "shock", k, sq=bounce(t, FUT, .15) + (.05 * math.sin(t * 30) if DIS < t < DIS + .7 else 0)); CLK.location = (1001.95, -.4, 4.4 + .1 * math.sin(t * 5)); CLK.scale = (.8,) * 3; HND.rotation_euler = (0, -t * 6, 0)
        return [shot(1000, 13.4, 2.8 + shake(t, DIS, .12), 3.8, bg=("dots", "D9C7FF", "B79BF0"), g=(999.2, -1, 2.6 * k))]
    if t < CUT[6]:
        n = t > NEWP; MG.go((1200 if n else 1198.8, .6, 0), t, "laugh" if n else "", k=1.55, arm=1 if n else .3); BB.put((1201.5, -.2, 0) if not n else (1202.6, 1.0, 0), t, "", 1.05 if not n else .8, sq=bounce(t, TEAM, .15))
        for i, b in enumerate(NEW):
            v = cl((t - NEWP - .1 * i) / .4); x = (-2.35, -.8, .8, 2.35)[i]
            if v > 0: b.put((1200 + x, -2.0 - .35 * (i % 2), 5 * (1 - v) ** 1.5 + .3 * abs(math.sin(t * 9 + i)) * (v == 1)), t, "", .78, arm=1, ph=i, sq=bounce(t, NEWP + .4 + .1 * i, .2))
        return [shot(1200, 13.8, 2.6 + shake(t, NEWP + .4, .14), 3.9, bg=("burst",) if n else ("dots",), m=(1198.8, 0, 4.2))]
    g = t > LAT; f = ease(t, LAT - .1, .4); E1.put((1398.4, .5, 1.0), t, "", 1.1 + .12 * f, arm=1 if g else 0, rot=.05 * math.sin(t * 9) if g else 0); E2.put((1401.6, .5, 1.0), t, "sad" if g else "", 1.1 - .42 * f); B6.put((1400, -2.4, 0), t, "shock" if g else "", 1.0, arm=1 if g else 0)
    return [shot(1400, 13.8, 2.6 + shake(t, LAT, .14), 4.0, bg=("burst",) if g else ("dots",), a=(1398.4, 0, 4.9), b=(1401.6, 0, 4.9))]
if __name__ == "__main__": run(update)
