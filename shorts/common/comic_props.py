"""漫画ショートの小道具。comic_cast.py のあとに読み込む"""
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def m(i, j, en):
    """文iの中の時刻。日本語は句jの頭、英語は文の長さに対する割合"""
    return S[i] + (P[i][j][0] if JA else D[i] * en)
K0 = M("1A1420")
def floor(x, c): box((18, 14, .3), (x, -2.5, -.15), M(c), bevel=0)
def torus(R_, r, loc, mt, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot); return fin(bpy.context.object, mt, parent)
def cone(r1, r2, h, loc, mt, parent=None, rot=(0, 0, 0), v=32):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot, vertices=v); return fin(bpy.context.object, mt, parent, .02)
def join(obs):
    """複数の形を1つにまとめる（たくさん並べる用）"""
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); return bpy.context.object
def copies(o, n):
    r = [o]
    for _ in range(n - 1): c = o.copy(); sc.collection.objects.link(c); r.append(c)
    return r
def tears(face_parent, k=1, y=-.6, z=.9, dx=.3): return [ball(.09 * k, (q * dx, y, z), M("58C4FF"), face_parent, (1, .6, 1.5), 14) for q in (-1, 1)]
def cry(ts, t, z, on=True, d=.55):
    for i, b in enumerate(ts): u = (t * 1.8 + i * .5) % 1; b.location.z = z - d * u; b.hide_render = not on
def squash(t, t0, a=.18): q = t - t0; return a * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
def shake(t, t0, a=.12): q = t - t0; return a * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
def save(**k): json.dump(k, open(f"{W}/events.json", "w"))
CUT = [s - .12 for s in S]; BREAK = END - .36
