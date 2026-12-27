"""漫画風の見た目：kit.py の素材と輪郭を差し替える。シーン側は from manga import * と書く（kitの代わり）。
陰は網点（画面に固定）、物のまわりに太い線。光の計算をしないので1枚が速い。"""
import kit
from kit import *

LDIR = Vector((-.45, -.6, .66)).normalized(); DOT = 62   # DOT=画面の横幅に並ぶ網点の数
_c = {}
def mat(col, *a, flat=False, shade=None, **k):
    key = (col, flat, shade)
    if key in _c: return _c[key]
    m = bpy.data.materials.new("m" + col); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); L(em.outputs[0], out.inputs[0])
    base = srgb(col); em.inputs[0].default_value = base
    if not flat:
        def math_(op, x, y=None):
            n = N("ShaderNodeMath"); n.operation = op
            for i, v in enumerate((x, y)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L(v, n.inputs[i])
            return n.outputs[0]
        g = N("ShaderNodeNewGeometry"); d = N("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; d.inputs[1].default_value = LDIR; L(g.outputs["Normal"], d.inputs[0])
        tc = N("ShaderNodeTexCoord"); sp = N("ShaderNodeSeparateXYZ"); L(tc.outputs["Window"], sp.inputs[0])
        x = math_("MULTIPLY", sp.outputs[0], DOT * math.pi); y = math_("MULTIPLY", sp.outputs[1], DOT * math.pi * 16 / 9)
        pat = math_("MULTIPLY", math_("COSINE", x), math_("COSINE", y))
        f = math_("LESS_THAN", math_("ADD", d.outputs["Value"], math_("MULTIPLY", pat, .3)), .08)
        mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; L(f, mx.inputs[0])
        cs = [s for s in mx.inputs if s.type == "RGBA"]; cs[0].default_value = base
        cs[1].default_value = srgb(shade) if shade else (base[0] * .5, base[1] * .42, base[2] * .58, 1)
        L(next(s for s in mx.outputs if s.type == "RGBA"), em.inputs[0])
    _c[key] = m; return m

def _ink():
    m = bpy.data.materials.new("ink"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    out, mx, em, tr, g = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeNewGeometry")
    em.inputs[0].default_value = srgb("17121C"); L(g.outputs["Backfacing"], mx.inputs[0]); L(em.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    return m
INK = _ink()
EYE, WHITE, PINK = mat("14110F", flat=True), mat("FFFFFF", flat=True), mat("FF8FA0", flat=True)
kit.INKW = .04
def fin(o, m, parent=None, bevel=0):
    o.data.materials.append(m)
    if bevel:
        d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 3; d.limit_method = "ANGLE"
    if m not in (EYE, WHITE, PINK) and kit.INKW:
        o.data.materials.append(INK); s = o.modifiers.new("ink", "SOLIDIFY")
        s.thickness = kit.INKW; s.offset = 1; s.use_flip_normals = True; s.material_offset = 1; s.use_even_offset = True; s.thickness_clamp = 0
    o.data.shade_smooth(); o.parent = parent
    return o
def ink(w): kit.INKW = w     # 以後に作る物の線の太さ（0で線なし）
def shadow(r, parent, col="000000", sq=1):
    """足もとの平らな影"""
    w = kit.INKW; kit.INKW = 0; o = cyl(r, .01, (0, 0, .02), mat(col, flat=True), parent, bevel=0); o.scale = (1, sq, 1); kit.INKW = w
    return o
def cone(r1, r2, h, loc, m, parent=None, v=32, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, vertices=v, rotation=rot); return fin(bpy.context.object, m, parent, .03)
def sky(col): 
    bg.inputs[0].default_value = srgb(col); bg.inputs[1].default_value = 1

kit.mat, kit.fin, kit.EYE, kit.WHITE, kit.PINK = mat, fin, EYE, WHITE, PINK
Face.__init__.__defaults__ = (1, EYE, True)
SK, WOOD, STEEL = mat("FFCF9E"), mat("B9713A"), mat("C9D6E4", shade="7F92AE")
class Man:
    """人。帽子（top=シルクハット、band=はちまき、なければつば広帽）・ひげ・ベスト・つるはしを選べる"""
    def __init__(s, shirt, hat, beard=None, pick=True, vest=None, top=False, band=False, shad="E3A65C"):
        s.r = empty(HIDE); s.b = empty((0, 0, 0), s.r); b = s.b; shadow(.55, s.r, shad, .7)
        ball(.5, (0, 0, .68), mat(shirt), b, (1, .85, 1.1), 24); ball(.5, (0, 0, 1.5), SK, b)
        if vest:
            for q in (-1, 1): ball(.3, (q * .27, -.2, .72), mat(vest), b, (.75, .8, 1.35))
        s.f = Face(b, 0, -.47, 1.5, 1.15)
        if beard: ball(.3, (0, -.3, 1.17), mat(beard), b, (1.25, .7, .75))
        h = mat(hat or "FFFFFF")
        if hat is None: top = band = False
        if top: cyl(.68, .07, (0, 0, 1.84), h, b); cyl(.42, .62, (0, 0, 2.17), h, b, bevel=.04); cyl(.435, .14, (0, 0, 1.96), mat("E63946"), b)
        elif band: cyl(.5, .13, (0, 0, 1.78), h, b, bevel=.04); [ball(.11, (.1 + .2 * q, -.45, 1.86 + .05 * q), h, b, (1.3, .7, .8), 12) for q in (0, 1)]
        elif hat: cyl(.8, .07, (0, 0, 1.82), h, b); ball(.42, (0, 0, 1.9), h, b, (1, 1, .85)); 
        s.ft = [ball(.18, (q * .24, -.05, .12), mat("5B3A29"), s.r, (1, 1.4, .7)) for q in (-1, 1)]
        s.h = [ball(.15, (q * .6, -.12, .8), SK, b) for q in (-1, 1)]
        s.pk = empty((.62, .1, 1.1), b)
        if pick:
            cyl(.05, 1.5, (0, 0, .2), WOOD, s.pk, v=10); a = [(-.55, .72), (-.3, .95), (.3, .95), (.55, .72), (.3, .82), (-.3, .82)]; prism(a, .12, (0, 0, 0), STEEL, s.pk, .02).rotation_euler = (0, 0, .8)
            s.pk.rotation_euler = (.5, .25, 0)
    def pose(s, t, p, rz=0, run=0, ph=0, sad=False, k=1, jump=0):
        s.r.location = p; s.r.rotation_euler = (0, 0, rz); s.r.scale = (k,) * 3
        w = t * 15 + ph; s.b.location.z = jump + (abs(math.sin(w)) * .22 * run or .03 * math.sin(t * 5 + ph))
        s.b.rotation_euler = (.22 * run, .06 * math.sin(w) * run, 0)
        for i, f in enumerate(s.ft): f.location = (.24 * (2 * i - 1), -.05 - .3 * math.sin(w + i * math.pi) * run, .12 + jump + .25 * max(0, math.cos(w + i * math.pi)) * run)
        s.f.set(t, sad, ph)
    def hide(s): s.r.location = HIDE

def _tune(r, c):
    c.samples = 8; c.max_bounces = c.diffuse_bounces = c.glossy_bounces = 0; c.transparent_max_bounces = 24
    c.use_denoising = False; r.film_transparent = False; c.pixel_filter_type = "BLACKMAN_HARRIS"; c.filter_width = 1.4
def run(update, anchors): kit.run(update, anchors, _tune)
