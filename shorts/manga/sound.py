"""漫画ショートの音の部品（すべて自作の合成音。素材は使わない）。
使い方: python3 sound.py 動画フォルダ 作業フォルダ   → W/mix.wav（声＋効果音＋曲、-14 LUFS）"""
import json, os, re, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt
V, W = sys.argv[1:3]; T = json.load(open(f"{W}/timeline.json")); S, D, E = T["start"], T["dur"], T["end"]
R = 48000; N = round(E * R); rng = np.random.default_rng(7)
bus = {k: np.zeros((N, 2)) for k in ("voice", "sfx", "bgm")}
def add(b, t, x, g=1., pan=0.):          # pan -1 左 .. 1 右
    i = round(t * R)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]
    if len(x) == 0: return
    if x.ndim == 1: x = x[:, None] * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414
    bus[b][i:i + len(x)] += x * g
def T_(d): return np.arange(int(d * R)) / R
def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, "highpass", fs=R, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, "lowpass", fs=R, output="sos"), x, axis=0)
    return x
def ad(n, a, d): t = np.arange(n) / R; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def norm(x, p=1.): return x / (np.abs(x).max() + 1e-9) * p
def noise(d): return rng.standard_normal(int(d * R))
def fade(x, a=.01, b=.03): x = x.copy(); n, m = int(a * R), int(b * R); s = (slice(None), None) if x.ndim == 2 else slice(None); x[:n] *= np.linspace(0, 1, n)[s]; x[-m:] *= np.linspace(1, 0, m)[s]; return x
def reverb(x, d=1.2, wet=.35, lp=5000, pre=.012):   # モノラル→広がりのあるステレオ
    if x.ndim == 1: x = np.stack([x, x], 1)
    n = int(d * R); ir = filt(rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / R / (d / 5))[:, None], 200, lp); ir /= np.sqrt((ir ** 2).sum(0)); y = np.zeros((len(x) + n + int(pre * R), 2)); y[:len(x)] = x
    y[int(pre * R):int(pre * R) + len(x) + n - 1] += fftconvolve(x, ir, axes=0) * wet; return y
def hz(m): return 440 * 2 ** ((m - 69) / 12)

# ---- かじる音：小さな割れを何百も重ねる ----
def bite(seed=0, d=.42, n=150, big=1.):
    r = np.random.default_rng(seed); x = np.zeros(int((d + .05) * R)); ts = np.concatenate([r.exponential(.006, 26), .02 + r.exponential(d * .28, n)]); am = np.concatenate([r.uniform(.5, 1, 26), (r.pareto(1.6, n) + .15).clip(0, 3) * .28])
    for t, a in zip(ts, am):
        if t > d: continue
        L = int(r.uniform(.002, .011) * R); u = np.arange(L) / R; f = r.uniform(900, 9500); g = r.standard_normal(L) * .8 + 1.6 * np.sin(2 * np.pi * f * u + r.uniform(0, 6)); g *= np.exp(-u / (L / R / 4)); i = int(t * R); x[i:i + L] += (g * a * np.exp(-t / (d * .55)))[:len(x) - i]
    u = np.arange(len(x)) / R; x += big * 1.1 * np.sin(2 * np.pi * (210 * u + 5 * np.exp(-u * 40))) * np.exp(-u / .035) + .5 * big * filt(r.standard_normal(len(x)), 350, 900) * np.exp(-u / .07); return norm(x)
def munch(seed=3): # ガブッ＋もぐ
    x = np.zeros(int(1.25 * R)); 
    for t, s, g in ((0, seed, 1), (.55, seed + 1, .85), (.8, seed + 2, .4)): b = bite(s, .42 if g > .5 else .25) * g; i = int(t * R); x[i:i + len(b)] += b[:len(x) - i]
    return x
def muffled(x): return filt(x, 90, 750, 4)
def bright(x): return x + 1.9 * filt(x, 2500, None, 2)
def wide(x, k=.35): d = int(.011 * R); y = np.stack([x, x], 1); y[d:, 1] = (1 - k) * x[d:] + k * x[:-d]; return y

# ---- 効果音 ----
def whoosh(d=.45, f0=500, f1=5000):
    n = int(d * R); x = rng.standard_normal(n); y = np.zeros(n); lo = bp = 0.; f = np.geomspace(f0, f1, n)
    for i in range(n): k = 2 * np.sin(np.pi * f[i] / R / 1); lo += k * bp; hi = x[i] - lo - .5 * bp; bp += k * hi; y[i] = bp
    return norm(y * np.sin(np.pi * np.arange(n) / n) ** 2)
def impact(d=1., f=62): u = T_(d); return norm(np.sin(2 * np.pi * (f * u + 9 * (1 - np.exp(-u * 26)))) * np.exp(-u / .2) + .6 * filt(noise(d), 200, 3500) * np.exp(-u / .05) + .35 * filt(noise(d), 1500) * np.exp(-u / .012))
def popn(f=500): u = T_(.12); q = np.geomspace(f, f * 2.2, len(u)); return np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * u / .12)
def click(): u = T_(.09); return norm(noise(.09) * np.exp(-u / .003) + .7 * np.sin(2 * np.pi * 1900 * u) * np.exp(-u / .012) + .8 * np.sin(2 * np.pi * 340 * u) * np.exp(-u / .02))
def clunk(): x = np.zeros(int(.5 * R)); [x.__setitem__(slice(int(t * R), int(t * R) + int(.09 * R)), x[int(t * R):int(t * R) + int(.09 * R)] + g * click()) for t, g in ((0, .7), (.07, 1), (.1, .5))]; return norm(x + .8 * impact(.5, 95))
def step(): u = T_(.09); return norm(np.sin(2 * np.pi * 120 * u) * np.exp(-u / .02) + .7 * filt(noise(.09), 500, 4500) * np.exp(-u / .012))
def heart(): x = np.zeros(int(.5 * R)); u = T_(.2); b = lambda f: (np.sin(2 * np.pi * f * u) + .55 * np.sin(4 * np.pi * f * u) + .3 * np.sin(8 * np.pi * f * u)) * np.exp(-u / .055); x[:len(u)] += b(70); i = int(.17 * R); x[i:i + len(u)] += .75 * b(82); return norm(x)
def door(d=.8): u = T_(d); return norm(filt(noise(d), 1200, 8000) * (np.exp(-u / .22) + .2) * np.minimum(1, u / .02) * np.minimum(1, (d - u) / .1))
def bell(m, d=1.2, dec=.4, br=1.): u = T_(d); f = hz(m); return (np.sin(2 * np.pi * f * u + 1.6 * br * np.exp(-u / .12) * np.sin(2 * np.pi * f * 3.5 * u)) + .35 * np.sin(4 * np.pi * f * u) * np.exp(-u / .2)) * ad(len(u), .002, dec)
def buzzer(): u = T_(.5); g = ((u < .17) | (u > .23)) * 1.; return filt(np.sign(np.sin(2 * np.pi * 150 * u)) + np.sign(np.sin(2 * np.pi * 155 * u)), 100, 2600) * g * .4
def tada(): x = np.zeros(int(2 * R)); [x.__setitem__(slice(int(t * R), int(t * R) + len(b)), x[int(t * R):int(t * R) + len(b)] + b) for t, ms in ((0, (60, 64, 67)), (.13, (60, 64, 67)), (.26, (65, 69, 72)), (.42, (67, 72, 76, 79))) for m in ms for b in [brass(m, .1 if t < .4 else 1.1)]]; return norm(x)
def crowd(d=2.): n = int(d * R); u = np.arange(n) / R; x = filt(noise(d), 500, 2600) * (.7 + .3 * np.sin(u * 23) * np.sin(u * 7)); c = np.zeros(n); [c.__setitem__(slice(i, i + 700), c[i:i + 700] + rng.uniform(.4, 1) * rng.standard_normal(min(700, n - i)) * np.exp(-np.arange(min(700, n - i)) / 130)) for i in rng.integers(0, n - 800, int(170 * d))]; return norm(norm(x) * .35 + norm(filt(c, 700, 6000))) * np.minimum(1, u / .15) * np.minimum(1, (d - u) / .6)
# ---- 楽器 ----
def add_harm(f, d, amps, det=(0,)): u = T_(d); return sum(a * np.sin(2 * np.pi * f * 2 ** (c / 1200) * (k + 1) * u + k * i) for i, c in enumerate(det) for k, a in enumerate(amps) if f * (k + 1) < 14000) / len(det)
def reed(m, d): x = add_harm(hz(m), d + .06, (1, .75, .62, .42, .4, .25, .2, .14, .1, .08), (-9, 0, 10)); n = len(x); u = np.arange(n) / R; return x * np.minimum(1, u / .018) * np.minimum(1, (d + .06 - u) / .05) * (.92 + .08 * np.sin(2 * np.pi * 5.5 * u))   # アコーディオン
def brass(m, d): x = add_harm(hz(m), d + .08, (1, .85, .75, .5, .35, .22, .12, .07), (-4, 4)); u = np.arange(len(x)) / R; k = np.minimum(1, u / .03); return (x * k * (.8 + .5 * np.exp(-u / .06))) * np.minimum(1, (d + .08 - u) / .07)
def tuba(m, d): x = add_harm(hz(m), d + .05, (1, .8, .45, .25, .1)); u = np.arange(len(x)) / R; return x * np.minimum(1, u / .015) * np.exp(-u / .35) * np.minimum(1, (d + .05 - u) / .04)
def clar(m, d): x = add_harm(hz(m), d + .05, (1, .06, .6, .05, .38, .03, .2, .02, .1)); u = np.arange(len(x)) / R; return x * np.minimum(1, u / .015) * np.minimum(1, (d + .05 - u) / .04) * (1 + .03 * np.sin(2 * np.pi * 5 * u))
def pluck(m, d=.5, dec=.13): u = T_(d); f = hz(m); return (np.sin(2 * np.pi * f * u) + .3 * np.sin(8 * np.pi * f * u) * np.exp(-u / .03) + .4 * np.sin(4 * np.pi * f * u) * np.exp(-u / .08)) * ad(len(u), .002, dec)
def bass(m, d=.3): x = add_harm(hz(m), d, (1, .7, .5, .32, .2, .12)); return fade(x * ad(len(x), .004, d * .8), .003, .02)
def epiano(m, d): u = T_(d); f = hz(m); return fade((np.sin(2 * np.pi * f * u + .9 * np.exp(-u / .25) * np.sin(2 * np.pi * f * u)) + .15 * np.sin(2 * np.pi * f * 7 * u) * np.exp(-u / .05)) * ad(len(u), .003, .6), .002, .03)
def kick(): u = T_(.28); return np.sin(2 * np.pi * (48 * u + 4.2 * (1 - np.exp(-u * 45)))) * np.exp(-u / .09) + .25 * filt(noise(.28), 1500) * np.exp(-u / .004)
def snare(): u = T_(.2); return .6 * np.sin(2 * np.pi * 190 * u) * np.exp(-u / .04) + .55 * filt(noise(.2), 1500, 9000) * np.exp(-u / .055)
def hat(o=0): u = T_(.12); return filt(noise(.12), 7000) * np.exp(-u / (.045 if o else .014))
class Song:                              # 曲を別に組み立ててから貼る
    def __init__(s, d): s.x = np.zeros((int((d + 1.5) * R), 2)); s.d = d
    def n(s, t, x, g=1., pan=0.):
        i = int(t * R)
        if i < 0 or t >= s.d: return
        x = x[:len(s.x) - i]; s.x[i:i + len(x)] += x[:, None] * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414 * g
    def out(s, wet=.15, tail=.05, lp=6000): y = reverb(s.x, 1.1, wet, lp)[:int((s.d + tail) * R)]; return fade(norm(y), .004, max(.02, tail))

def finish():
    for i in range(len(S)):
        p = f"{W}/t{i}.wav"
        if not os.path.exists(p): continue
        w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
        x = np.interp(np.arange(int(len(x) * R / r)) / R, np.arange(len(x)) / r, x); x = filt(x, 80) ; x = x + .25 * filt(x, 3500); add("voice", S[i], np.tanh(1.3 * x * .15 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))) / 1.3)
    k = np.ones(int(.12 * R)) / int(.12 * R); e = np.convolve(np.abs(bus["voice"][:, 0]), k, "same"); duck = (1 - .72 * np.clip(e * 26, 0, 1))[:, None]; dk2 = (1 - .58 * np.clip(e * 26, 0, 1))[:, None]
    m = bus["voice"] + bus["sfx"] * dk2 + bus["bgm"] * duck; m = np.where(np.abs(m) < .7, m, np.sign(m) * (.7 + .29 * np.tanh((np.abs(m) - .7) / .29)))
    on = np.abs(e) > .02; q = lambda x: 20 * np.log10(np.sqrt(np.mean(x[on] ** 2)) + 1e-9); print("声と背景の差(dB)", round(q(bus["voice"]) - q(bus["sfx"] * dk2 + bus["bgm"] * duck), 1), "文ごと", [round(20 * np.log10(np.sqrt(np.mean(bus["voice"][(z := slice(int(a * R), int((a + d) * R)))] ** 2)) / np.sqrt(np.mean((bus["sfx"][z] * dk2[z] + bus["bgm"][z] * duck[z]) ** 2) + 1e-9)), 1) for a, d in zip(S, D)])
    def save(p, x):
        with wave.open(p, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    save(f"{W}/raw.wav", m); o = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{W}/raw.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/raw.wav", "-af", f"volume={-14 - I}dB,aresample=192000,alimiter=limit=0.78:attack=2:release=60:level=false,aresample=48000", f"{W}/mix.wav"], check=True); print("元の音量", I)
if __name__ == "__main__":
    exec(compile(open(f"{V}/sound.py").read(), f"{V}/sound.py", "exec")); finish()
