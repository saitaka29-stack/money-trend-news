"""漫画ショートの登場人物。put() で位置・表情・手足を決める"""
from comic import *
SKIN = ["FFD2A6", "F3B98A", "C98A5B", "FFDFBF", "8D5A3B"]; CL = ["FF5A5F", "3A86FF", "2EC4B6", "FFB400", "8338EC", "FF7BAC"]; HR = ["4A2E20", "221A1A", "D98A3D", "6B4226", "15151C", "B5482F"]

class Person:
    def __init__(s, i, staff=False):
        """staff: True か制服の色（"2FA36B" など）で、帽子と眼鏡つきになる"""
        uni = staff if isinstance(staff, str) else "26356B"
        s.o = empty(); s.b = empty((0, 0, 0), s.o); sk, c, h = M(SKIN[i % 5]), M(uni if staff else CL[i % 6]), M(HR[i % 6])
        ball(.5, (0, 0, .62), c, s.b, (1, .85, 1.1), 32); ball(.52, (0, 0, 1.45), sk, s.b, (1, .95, .95), 32)
        ball(.55, (0, .1, 1.57), h, s.b, (1, .97, .9), 32)
        if i % 3 == 1: [ball(.2, (q * .52, .1, 1.7), h, s.b) for q in (-1, 1)]
        if i % 3 == 2: ball(.24, (0, .1, 2.12), h, s.b)
        s.f = Face(s.b, 0, -.47, 1.42, 1.1); s.h = [ball(.14, (q * .56, -.1, .75), sk, s.b) for q in (-1, 1)]
        s.ft = [ball(.17, (q * .22, -.05, .1), M("2A2438"), s.o, (1, 1.4, .8)) for q in (-1, 1)]
        if staff:
            cyl(.5, .22, (0, .02, 2.0), M(uni), s.b); cyl(.53, .07, (0, -.06, 1.89), M("FFD23F"), s.b); box((.16, .1, .16), (0, -.42, .95), M("FF4D4D"), s.b)
            s.g = empty((0, -.6, 1.42), s.b)
            for q in (-1, 1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.2, minor_radius=.035, location=(q * .235, 0, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("FF3D3D"), s.g)
            box((.1, .05, .05), (0, 0, .03), M("FF3D3D"), s.g, 0)
    def put(s, loc, t, ph=0, sit=False, sad=False, up=0, k=1, rot=0, sq=0, arm=None, hands=None, turn=0):
        """arm: 0=ふつう 1=ばんざい"""
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        s.b.location.z = .05 * abs(math.sin(t * 7 + ph)) + up; a = up and 1 if arm is None else arm
        for q, h in zip((-1, 1), s.h): h.location = (q * (.56 + .1 * a), -.1 - .1 * a, .75 + 1.05 * a + a * .1 * math.sin(t * 22 + q))
        if hands:
            for h, p in zip(s.h, hands): h.location = p
        for q, f in zip((-1, 1), s.ft): f.location = (q * .22, -.62 if sit else -.05, .28 if sit else .1)
        s.f.set(t, sad, ph)
    def off(s): s.o.location = HIDE
