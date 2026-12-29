"""売れた瞬間に切り刻まれた絵：落札と同時に絵が細切れ → 額縁の中のシュレッダー → 犯人は画家本人 → 半分で停止 → 買った人は引き取る → 3年後に約18倍 → 物語にお金を払う → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_fun import *
from PIL import Image, ImageDraw
def paint(path):
    """オリジナルの絵：花を持つネコ（実在の作品には似せない）"""
    k = 2; im = Image.new("RGB", (800 * k, 1000 * k), "#FFF6DC"); d = ImageDraw.Draw(im); q = lambda *a: tuple(v * k for v in a); I = "#1A1420"
    d.rectangle(q(0, 720, 800, 1000), fill="#7BD389"); d.ellipse(q(560, 60, 720, 220), fill="#FFB400")
    d.ellipse(q(190, 480, 570, 960), fill="#3A86FF", outline=I, width=14 * k)
    for a in (((215, 330), (225, 130), (370, 240)), ((545, 330), (535, 130), (390, 240))): d.polygon([(x * k, y * k) for x, y in a], fill="#3A86FF", outline=I, width=14 * k)
    d.ellipse(q(180, 200, 580, 570), fill="#3A86FF", outline=I, width=14 * k); d.ellipse(q(265, 400, 495, 545), fill="#FFFFFF")
    for x in (285, 435): d.ellipse(q(x, 315, x + 45, 385), fill=I)
    d.polygon([(355 * k, 420 * k), (405 * k, 420 * k), (380 * k, 450 * k)], fill="#FF5A5F"); d.line(q(380, 450, 380, 480), fill=I, width=9 * k); d.arc(q(320, 445, 380, 500), 0, 180, fill=I, width=9 * k); d.arc(q(380, 445, 440, 500), 0, 180, fill=I, width=9 * k)
    d.line(q(630, 900, 620, 600), fill="#1F8A4C", width=20 * k); [d.ellipse(q(620 + 62 * math.cos(a) - 42, 570 + 62 * math.sin(a) - 42, 620 + 62 * math.cos(a) + 42, 570 + 62 * math.sin(a) + 42), fill="#FF3B5C", outline=I, width=7 * k) for a in [i * math.pi / 3 for i in range(6)]]; d.ellipse(q(585, 535, 655, 605), fill="#FFD23F", outline=I, width=7 * k)
    d.ellipse(q(520, 660, 640, 760), fill="#3A86FF", outline=I, width=12 * k); im.resize((800, 1000), Image.LANCZOS).save(path)
PNG = f"{W}/art_{os.getpid()}.png"; paint(PNG); IMG = bpy.data.images.load(PNG); IMG.pack(); os.remove(PNG)
MA = bpy.data.materials.new("art"); MA.use_nodes = True; nt = MA.node_tree; nt.nodes.clear(); d_, o_, x_ = (nt.nodes.new(n) for n in ("ShaderNodeBsdfDiffuse", "ShaderNodeOutputMaterial", "ShaderNodeTexImage")); x_.image = IMG; nt.links.new(x_.outputs[0], d_.inputs[0]); nt.links.new(d_.outputs[0], o_.inputs[0])
AW, AH, NS, NR = 2.72, 3.4, 13, 30
class Art:
    """額縁の中の絵。s=0〜1 で下から細切れになって出てくる。額縁の下の部分が顔つきのシュレッダー"""
    def __init__(s, face=True, open_=False):
        s.o = empty(); g, g2 = M("FFC23A"), M("E8930C"); s.op = open_; h = AH / 2
        box((AW + .1, .08, AH + .1), (0, .22, 0), M("3A3050"), s.o, 0)
        for q in (-1, 1): box((.48, .5, AH + .9), (q * (AW / 2 + .2), .05, .02), g, s.o, .1); box((.14, .56, AH + .2), (q * (AW / 2 + .2), .02, 0), g2, s.o, .04); [ball(.34, (q * (AW / 2 + .2), -.05, z * (h + .25)), g2, s.o, (1, .8, 1), 20) for z in (-1, 1)]
        box((AW + .7, .5, .5), (0, .05, h + .22), g, s.o, .1); box((AW + .1, .56, .14), (0, .02, h + .22), g2, s.o, .04)
        if open_:
            box((AW + .8, .3, 1.15), (0, .42, -h - .42), M("3A3050"), s.o, .05); s.ro = [cyl(.2, AW - .1, (0, y, -h - .3), M("8E99AB"), s.o, .02, (0, math.pi / 2, 0), 16) for y in (-.27, .25)]; s.te = [cyl(.33, .07, (-AW / 2 + .25 + i * .245, -.27, -h - .3), M("DDE4F0" if i % 2 else "FF5A5F"), s.o, 0, (0, math.pi / 2, 0), 9) for i in range(10)]
            s.f = Face(s.o, 0, -.62, -h - .86, 1.7); box((AW + .9, .7, .5), (0, -.2, -h - .88), g, s.o, .1)
        else: box((AW + .9, .74, .78), (0, -.02, -h - .33), g, s.o, .12); box((AW + .1, .8, .1), (0, -.02, -h - .02), g2, s.o, .03); s.f = Face(s.o, 0, -.43, -h - .33, 1.9)
        v, f, uv = [], [], []
        for i in range(NS):
            for r in range(NR + 1): v += [(0, 0, 0)] * 2
            for r in range(NR): a = i * (NR + 1) * 2 + r * 2; f.append((a, a + 2, a + 3, a + 1)); uv += [(i / NS, 1 - r / NR), (i / NS, 1 - (r + 1) / NR), ((i + 1) / NS, 1 - (r + 1) / NR), ((i + 1) / NS, 1 - r / NR)]
        me = s.me = bpy.data.meshes.new("art"); me.from_pydata(v, [], f); l = me.uv_layers.new(); l.data.foreach_set("uv", [c for p in uv for c in p]); o = bpy.data.objects.new("art", me); sc.collection.objects.link(o); o.parent = s.o; me.materials.append(MA)
    def put(s, loc, t, cut=0, k=1, rot=0, turn=0, sad=False, wave=1, spin=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad); co = []; drop = cut * AH; w = AW / NS; edge = -AH / 2 - (.72 if not s.op else .3)
        for i in range(NS):
            for r in range(NR + 1):
                z = AH / 2 - drop - r / NR * AH * (1 + (.0 if cut == 0 else .0)); x = -AW / 2 + i * w; b = cl((edge - z) / .35); y = -.02 - (.12 * b if not s.op else 0); g = w * .2 * b; sw = b * wave * .11 * math.sin(t * 9 + i * 1.7 + z * 2.2) * min(1, (edge - z)); fan = b * (i - NS / 2 + .5) * .028 * min(1.5, edge - z)
                co += [x + g + sw + fan, y - abs(sw), z, x + w - g + sw + fan, y - abs(sw), z]
        s.me.vertices.foreach_set("co", co); s.me.update()
        if s.op:
            for c in s.te: c.rotation_euler = (spin, math.pi / 2, 0)
def gavel():
    e = empty(); cyl(.07, 1.1, (0, 0, -.35), M("8A5A34"), e, .01, v=14); cyl(.27, .8, (0, 0, .25), M("B5733F"), e, .05, (0, math.pi / 2, 0)); [cyl(.29, .12, (q * .32, 0, .25), M("FFD23F"), e, .02, (0, math.pi / 2, 0)) for q in (-1, 1)]; return e
class Painter(Emo):
    """正体不明の画家：フードとサングラス（実在の人物には似せない）"""
    def __init__(s):
        super().__init__(3); b = s.b; ball(.64, (0, .13, 1.5), M("4B3F72"), b, (1.02, .95, 1.05), 32); ball(.56, (0, 0, .62), M("4B3F72"), b, (.98, .9, 1.1), 32); [box((.36, .1, .26), (q * .22, -.53, 1.47), M("14110F"), b, .06) for q in (-1, 1)]; box((.2, .08, .07), (0, -.55, 1.5), M("14110F"), b, 0)
        line([(-.17, -.52, 1.22), (0, -.56, 1.17), (.2, -.52, 1.29)], .03, M("14110F"), b)
def driver(): e = empty(); cyl(.13, .5, (0, 0, -.2), M("FF3B3B"), e, .04, v=14); cyl(.05, .7, (0, 0, .35), M("DDE4F0"), e, 0, v=10); return e
A1, A2 = Art(), Art(open_=True); PT = Painter(); G = gavel(); DR = driver(); BU = Emo(5); CR = [Emo(i) for i in (0, 3, 2, 7, 9)]; CO = [coin(1.3) for _ in range(16)]; SM = [puff("C3CBE3") for _ in range(4)]; HO = Emo(1)
floor(0, "6B2740"); box((14, .3, 16), (0, 2.2, 5), M("B0405C"), bevel=0); box((14, .5, .25), (0, 2.0, .2), M("FFD23F"), bevel=0)
HD = [(ball(.66, (x, y, 0), M(HR[i % 6]), None, (1, 1, .95), 24), i) for i, (x, y) in enumerate(((-2.5, -3.2), (-.85, -3.5), (.85, -3.2), (2.5, -3.5)))]
for o, i in HD: ball(.85, (0, 0, -1.0), M(CL[(i + 2) % 6]), o, (1, .7, .8), 24); [ball(.17, (q * .95, 0, .1), M(SKIN[i % 5]), o, seg=14) for q in (-1, 1)]
floor(400, "4A4668"); floor(600, "6B2740"); floor(800, "E8C48A"); box((60, 40, .3), (1000, -2, -.15), M("4A7FD0"), bevel=0); floor(1200, "FFE7C2"); floor(700, "6B2740")
BAR = [box((1.7, 1.2, 1), HIDE, M(c), None, 0) for c in ("8E99AB", "FFB400")]
[cyl(1.35, .9, (1200 + q * 1.62, .4, .45), M("FFFFFF" if q < 0 else "FFD23F"), None, .08) for q in (-1, 1)]; PL = empty(); box((1.7, .2, 2.1), (0, 0, 0), M("8E99AB"), PL, .06); box((1.4, .26, 1.8), (0, 0, 0), M("FFFFFF"), PL, .02); PF = Face(PL, 0, -.18, .05, 1.5)

SOLD = tm(0, 1.0, 1.0); SHR = tm(0, 2.0, 2.0); INN = tm(1, 1.0, .75); WHO = tm(2, 1.0, 1.0); HIM = tm(2, 2.0, 1.25); STOP = tm(3, .75, .55); HALF = tm(3, 1.35, 1.35); KEEP = tm(4, .5, .5); FULLP = tm(4, 1.0, 1.0); YR = tm(5, 1.0, 1.0); UP = tm(5, 2.0, 2.0); STORY = tm(6, 2.0, 1.55); WIN = tm(6, 3.0, 1.95); DROP = END - .3
events(sold=SOLD, shr=SHR, inn=INN, who=WHO, him=HIM, stop=STOP, half=HALF, keep=KEEP, fullp=FULLP, yr=YR, up=UP, story=STORY, win=WIN, drop=DROP)
def jit(t, a=.03): return a * math.sin(t * 63), a * math.sin(t * 51 + 1)
def hook(t):
    loop = t >= DROP; g = t >= SHR and not loop; c = .34 + .03 * (t - DROP) if loop else (.34 + .05 * t if t < SHR else min(.52, .34 + .05 * SHR + .5 * (t - SHR))); x, z = jit(t, .05 if g else .022)
    A1.put((x, .4, 3.8 + z), t, c, 1.08, .012 * math.sin(t * 40), 0, True, 1.4)
    for o, i in HD: o.location.z = .35 + (.35 * abs(math.sin(t * 10 + i)) if g else .08 * abs(math.sin(t * 6 + i)))
    return [shot(0, 13.4 - .9 * ease(t, SHR, .2) * (not loop), 2.7 + (shake(t, SHR, .16) if g else 0), 3.0, bg=("burst",), f=(0, 0, 1.9), s=(1.9, -.5, .4))]
def update(t):
    hideall(A1, A2, PT, G, DR, BU, *CR, *CO, *SM, HO, *BAR, PL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        g = t > INN; e = ease(t, CUT[1] + .1, max(.3, INN - CUT[1] - .1)); x, z = jit(t, .03 if g else 0); A2.put((200 + x, 0, 3.0 + z), t, .3 + .12 * cl((t - CUT[1]) / 3), 1.15, 0, 0, False, 1, t * 16)
        return [shot(200, 13.6 - 4.4 * e, 3.0 - 2.35 * e + shake(t, INN, .1), 3.3 - 1.6 * e, bg=("burst", "D6C2FF", "A98BEA") if g else ("dots", "D6C2FF", "A98BEA"), r=(200, -.6, .72))]
    if t < CUT[3]:
        g = t > HIM; PT.go((400, -.3, .25 * abs(math.sin((t - HIM) * 8)) if g else 0), t, "", k=2.05, turn=(1 - ease(t, HIM - .12, .2)) * 2.7, hands=[(-.62, -.35, 1.05), (.66, -.4, 1.35)], sq=bounce(t, HIM, .14)); [setattr(m, "hide_render", True) for m in PT.f.m]
        if g: DR.location = (401.45, -1.3, 3.2 + .25 * abs(math.sin((t - HIM) * 8))); DR.scale = (1.7,) * 3; DR.rotation_euler = (0, .35 + .15 * math.sin(t * 12), 0)
        return [shot(400, 13.6 - 1.3 * ease(t, HIM, .15), 2.5 + shake(t, HIM, .14), 3.2, bg=("burst",) if g else ("gloom", "8E9BC9", "4B5488"), p=(400, -.5, 4.6))]
    if t < CUT[4]:
        s_ = t > STOP; x, z = (0, 0) if s_ else jit(t, .05); c = min(.5, .3 + .2 * cl((t - CUT[3]) / (STOP - CUT[3]))); A1.put((600 + x, .4, 4.0 + z), t, c, 1.15, 0, 0, s_, .35 * math.exp(-max(0, t - STOP) * 1.5) + .1 if s_ else 1.4)
        if s_:
            for i, o in enumerate(SM): u = ((t - STOP) * .7 + i / 4) % 1; o.location = (600 + (-1) ** i * (1.7 + .5 * u), -.6, 1.7 + 1.8 * u); o.scale = ((.3 + .5 * u) * (1 - max(0, u - .7) * 3.2),) * 3
        return [shot(600, 13.4 - 1.0 * ease(t, STOP, .12), 2.5 + shake(t, STOP, .15), 3.0, bg=("dots", "FFD0DA", "FF9BB0"), f=(600, 0, 1.9), s=(600, -.5, .2))]
    if t < CUT[5]:
        g = t > KEEP; f = t > FULLP; e = ease(t, KEEP - .1, .25); A1.put((800.95 - .25 * e, .3, 3.35), t, .5, .92, 0, 0, not g, .25)
        BU.go((798.25 + .3 * e, -1.0, .3 * abs(math.sin((t - KEEP) * 9)) if g else 0), t, "laugh" if f else "", k=1.6, turn=.35, hands=[(-.6, -.2, .8), (.9, -.45, 1.35)] if g else [(-.3, -.6, .95), (.3, -.6, .95)], arm=0)
        if f:
            for i in range(9): u = ((t - FULLP) * 1.1 - i * .07); (setattr(CO[i], "location", (799.1 + 3.1 * u, -2, 1.4 + 1.7 * math.sin(math.pi * u))), setattr(CO[i], "rotation_euler", (0, 0, t * 13 + i))) if 0 < u < 1 else None
        return [shot(800, 13.6 - .7 * ease(t, FULLP, .2), 2.5, 3.3, bg=("burst", "9BF0C8", "52D9A0") if g else ("dots", "BFE9FF", "6CC3F5"), b=(798.5, -1, 4.6))]
    if t < CUT[6]:
        # 1億5千万円 → 約29億円。棒の高さは約18倍
        h0 = .62; h1 = h0 * 17.8; g = cl((t - UP) / .85); g = 1 - (1 - g) ** 3; h = h0 + (h1 - h0) * g; e = ease(t, CUT[5] + .05, .3); BAR[0].location = (998.45, 0, h0 / 2 * e); BAR[0].scale = (1, 1, max(.01, h0 * e))
        BAR[1].location = (1001.2, 0, h / 2); BAR[1].scale = (1, 1, h); ks = .72 + .75 * g; A1.put((1001.2 - .5 * g, 0, h + 2.8 * ks), t, .5, ks, .04 * math.sin(t * 14) * (0 < g < 1), 0, False, .5); H_ = 13.6 + 22 * g; cz = 2.5 + 6.3 * g
        return [shot(1000, H_, cz + shake(t, UP + .85, .3), cz + .8 + .5 * g, bg=("burst",) if g > 0 else ("dots", "BFE9FF", "6CC3F5"), a=(998.45, -.7, h0), b=(1001.2 - .5 * g, -.7, h + .4))]
    g = t > STORY; PL.location = (1198.38, 0, 2.1); PF.set(t, g); PL.scale = (1.05,) * 3; A1.put((1201.62, .2, 3.45 + (.1 * abs(math.sin(t * 8)) if g else 0)), t, .5, .72, .03 * math.sin(t * 8) if g else 0, 0, False, .6)
    n = 0 if not g else min(16, 1 + int((t - STORY) * 14))
    for i in range(n): f = t - STORY - i / 14; z = .13 + .26 * (i // 5); CO[i].location = (1201.62 - 1.3 + .62 * (i % 5) + .1 * (i // 5 % 2), -1.45, max(z, 7 - 14 * f * f)); CO[i].scale = (1.05,) * 3; CO[i].rotation_euler = (0, 0, 0)
    for i, (p, x) in enumerate(zip(CR[:3], (0, 1.3, 2.6))): v = ease(t, STORY + .1 + i * .08, .4); p.go((1199.2 + (i - 1) * 1.2 + 1.6 * v, -3.3, .25 * abs(math.sin(t * 9 + i)) if g else 0), t, "", k=.72, turn=math.pi - .35 * v, arm=1 if v > .8 else 0)
    return [shot(1200, 13.6 - .6 * ease(t, WIN, .25), 2.7 + shake(t, WIN, .12), 3.6, bg=("burst",) if g else ("dots", "FFE3A6", "FFC861"), a=(1198.38, -.3, 3.4), b=(1201.62, -.3, 5.4))]
run(update)
