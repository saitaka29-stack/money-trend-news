// エレベーターの鏡：場面。差し色は、怒り=赤 → 鏡が来たら=青 に変わる
const {start: S, dur: D, end: END} = TL, BEAT = END / 64, beat = t => 1 - (((t % BEAT) + BEAT) % BEAT) / BEAT;
const BG = (col = PAP) => { c.fillStyle = col; c.fillRect(0, 0, X, Y); };
const dots = (r = .2) => { c.fillStyle = tone(18, r); c.fillRect(0, 0, X, Y); };
function mirror(x, y, w, h, t, f, { mood = "happy", bw = 46, gleam = 1 } = {}) { // f=鏡の中
  const o = rr(x - w / 2, y - h / 2, w, h, 60), i = rr(x - w / 2 + bw, y - h / 2 + bw, w - bw * 2, h - bw * 2, 34);
  c.save(); c.beginPath(); o(); i(); c.fillStyle = PAP; c.fill("evenodd"); c.restore();
  clip(i, () => { if (f) f(); if (gleam) { const g = ((t * .8) % 1.6) * (w + 700) - 500; c.globalAlpha = .3; c.fillStyle = BLU; for (const [a, b] of [[0, 90], [120, 34]]) { c.beginPath(); c.moveTo(x - w / 2 + g + a, y + h / 2); c.lineTo(x - w / 2 + g + a + b, y + h / 2); c.lineTo(x - w / 2 + g + a + b + 260, y - h / 2); c.lineTo(x - w / 2 + g + a + 260, y - h / 2); c.fill(); } c.globalAlpha = 1; } });
  shape(o, null, 14); shape(i, null, 10); c.setLineDash([2, 34]); shape(rr(x - w / 2 + bw / 2, y - h / 2 + bw / 2, w - bw, h - bw, 48), null, 15, BLU); c.setLineDash([]);
  const cy = y - h / 2 + 6; for (const d of [-1, 1]) shape(ell(x + 118 * d, cy + 4, 46, 34, .3 * d), BLU, 10); shape(ell(x, cy, 104, 76), PAP, 12); at(x, cy - 8, 0, .72, .72, () => face(124, mood, t));
}
function lift(x, y, w, h, t, { mood = "normal", num = "12", open = 0 } = {}) {
  shape(rr(x - w / 2 - 44, y - h / 2 - 130, w + 88, h + 130, 16), PAP, 13); clip(rr(x - w / 2 - 44, y - h / 2 - 130, w + 88, h + 130, 16), () => { c.fillStyle = tone(14, .3); c.fillRect(x - w / 2 - 44, y - h / 2 - 130, w + 88, h + 130); });
  shape(rr(x - 105, y - h / 2 - 108, 210, 84, 14), INK, 8); c.font = "58px Dela"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = RED; c.fillText("▼" + num, x, y - h / 2 - 64);
  shape(rr(x - w / 2, y - h / 2, w, h, 4), INK, 11); for (const d of [-1, 1]) shape(rr(d < 0 ? x - w / 2 - open * w * .4 : x + open * w * .4, y - h / 2, w / 2, h, 2), PAP, 10);
  if (!open) { shape(ell(x, y - h * .12, w * .4, h * .22), PAP, 0); at(x, y - h * .14, 0, 1, 1, () => face(w * .42, mood, t)); }
}
function clock(x, y, r, a, t, { col = INK, mood = "normal" } = {}) { for (const d of [-1, 1]) shape(ell(x + r * .6 * d, y - r * .92, r * .3, r * .24, .7 * d), col, 9); shape(ell(x, y, r), PAP, 15); for (let i = 0; i < 12; i++) at(x, y, i * TAU / 12, 1, 1, () => shape(() => { c.moveTo(0, -r * .86); c.lineTo(0, -r * (i % 3 ? .78 : .7)); }, null, 9));
  at(x, y + r * .22, 0, 1, 1, () => face(r * .62, mood, t)); at(x, y, a, 1, 1, () => shape(() => { c.moveTo(0, r * .1); c.lineTo(0, -r * .66); }, null, 15, RED)); shape(ell(x, y, 13), INK, 0); }
const tick = t => { const k = t / BEAT; return (Math.floor(k) + back(clamp((k % 1) * 4))) * TAU / 12; };
function paper(x, y, r, s) { at(x, y, r, s, s, () => { shape(rr(-95, -65, 190, 130, 6), PAP, 8); c.font = "62px Dela"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = RED; c.fillText("苦情", 0, 2); }); }

// 0: 怒る3人 → 鏡がドン！ → 全員キメ顔
const HM = BEAT * 1.5, TRIO = [[215, 1090, .74, 1], [865, 1090, .74, 2], [540, 1010, .92, 0]];
function trio(t, hit) { const h = t - hit; for (const [x, y, s, k] of TRIO) { const v = h - .1 - [.2, 0, .1][k], cool = v > 0;
    if (!cool) flame(x, y - 210 * s, 120 * s * (1 + .15 * Math.sin(t * 13 + k)), t + k); person(x + (cool ? 0 : Math.sin(t * 55 + k * 2) * 5), y + (cool ? 0 : -14 * beat(t)), s, t, { kind: k, mood: h > 0 && !cool ? "wow" : cool ? "cool" : "angry", hand: cool ? eo(seg(v, 0, .22)) : 0, rot: cool ? .05 * Math.sin(t * 4 + k) : 0 }); }
  if (h > .3) for (const [x, y, r, a] of [[180, 760, 62, 0], [905, 770, 74, .5], [390, 640, 44, 1], [715, 620, 50, 1.4]]) { const q = back(seg(h, .3 + a * .15, .2)) * (.75 + .25 * Math.sin(t * 9 + a * 5)); star(x, y, r * q, BLU, 7); } }
function sc0(t) { const hit = t >= HM; BG(); grad(1280, 1930, 0, .42, hit ? BLU : INK); focus(540, 960, 620, t, { n: 120, w: 24, col: INK });
  if (!hit) { trio(t, HM); if (t > 0) { ono("遅い!", 220, 560, 150, { rot: -.2, col: RED, out: INK, k: 1 + .1 * beat(t) }); ono("遅い!!", 830, 560, 160, { rot: .15, col: RED, out: INK, k: back(seg(t, BEAT * .5, .12)) * (1 + .1 * beat(t)) }); } else { ono("遅い!", 220, 560, 150, { rot: -.2, col: RED, out: INK }); } }
  const dy = -1500 * (1 - ei(seg(t, HM - .2, .2))); if (t > HM - .2) at(0, dy, 0, 1, 1, () => mirror(540, 985, 1020, 940, t, hit ? () => { BG(); focus(540, 960, 480, t, { n: 90, w: 15, col: BLU }); trio(t, HM); } : null));
  if (hit) { ono("ドン!!", 540, 1340, 185, { k: back(seg(t, HM, .13)) * (1 - seg(t, HM + .55, .1)), out: INK, col: BLU, rot: -.06 }); ono("キリッ!", 790, 1310, 150, { k: back(seg(t, HM + .7, .15)) * (1 + .05 * beat(t)), rot: -.1, col: BLU, out: INK }); }
  box(["エレベーターが遅いのに"], 400, 185, 60, 1, { bg: INK, fg: PAP, rot: -.03 }); big("なぜ、怒らない!?", 540, 345, 122, { k: 1 + .04 * beat(t), col: hit ? BLU : RED, out: INK });
}
const P1 = [[30, 130], [1050, 130], [1050, 830], [30, 920]], P2 = [[30, 955], [1050, 865], [1050, 1890], [30, 1890]];
function sc1(t) { const a = S[1]; BG(INK); focus(540, 1300, 330, t, { col: "#fff", n: 90, w: 13 });
  panel(P1, t, a - .15, [0, -900], () => { BG(); grad(130, 900, .38, .05); shape(() => c.rect(330, 300, 420, 800), PAP, 13); for (let i = 0; i < 12; i++) shape(() => c.rect(372 + (i % 3) * 122, 345 + Math.floor(i / 3) * 128, 90, 84), (i + Math.floor(t * 5)) % 4 ? tone(13, .33) : RED, 8);
    [["遅い!", 185, 270, 74], ["まだ!?", 890, 330, 74], ["おそーい!", 215, 580, 66], ["来ない!", 880, 640, 70]].forEach(([s, x, y, z], i) => { const u = a + .1 + i * BEAT * .75; bubble([s], x, y, 185, 105, z, back(seg(t, u, .14)) * (1 + .06 * beat(t + i * .2)), { spiky: true }); }); });
  const b = a + 1.1; panel(P2, t, b, [0, 1100], () => { BG(); focus(540, 1190, 380, t, { n: 90 }); person(540, 1120, .74, t, { kind: 2, mood: "wow" });
    for (let i = 0; i < 26; i++) { const u = b + .05 + i * .055, k = seg(t, u, .22); if (k > 0) paper(110 + rnd(i * 3) * 860, lerp(700, 1420 - Math.floor(i / 7) * 58 + rnd(i) * 40, ei(k)), (rnd(i * 5) - .5) * .9, 1.05); } });
  ono("ドサドサ!!", 560, 985, 125, { k: back(seg(t, b + .4, .16)) * (1 + .05 * beat(t)), rot: -.08, out: INK, col: RED });
}
function sc2(t) { const a = S[2], b = a + 1.75; BG(INK); focus(540, 1300, 330, t, { col: "#fff", n: 90, w: 13 });
  panel(P1, t, a - .15, [-1100, 0], () => { BG(); speed(130, 900, t, { n: 34, v: 3800 }); const j = Math.sin(t * 60) * 5; lift(300 + j, 600, 330, 420, t, { mood: "fire", num: String(19 - Math.floor((t - a) * 7) % 18) }); ono("高速化!", 750, 420, 165, { k: back(seg(t, a + .55, .18)) * (1 + .05 * beat(t)), rot: -.12, col: RED, out: INK }); ono("ゴゴゴゴ", 760, 650, 115, { k: back(seg(t, a + .9, .18)), rot: .06, dy: .14 }); });
  panel(P2, t, a + 1.35, [1100, 0], () => { BG(); focus(560, 1200, 400, t, { n: 100 }); person(210, 1250, .56, t, { kind: 2, mood: "wow" });
    const y = -900 * (1 - ei(seg(t, b - .2, .2))), q = squash(t, b); at(690, 1420 + y, 0, 1 + q * .6, 1 - q, () => { shape(() => { c.moveTo(-90, -330); c.quadraticCurveTo(-300, -200, -290, -60); c.quadraticCurveTo(-280, 10, 0, 10); c.quadraticCurveTo(280, 10, 290, -60); c.quadraticCurveTo(300, -200, 90, -330); c.closePath(); }, PAP, 14); shape(poly([[-90, -335], [-140, -430], [-60, -400], [0, -445], [60, -400], [140, -430], [90, -335]]), PAP, 12); shape(rr(-110, -350, 220, 36, 16), INK, 6); big("¥", 0, -150, 230, { col: RED, out: INK }); }); });
  if (t > b) ono("ズシンッ!!", 560, 985, 160, { k: back(seg(t, b, .13)), rot: -.06, col: PAP, edge: INK, out: RED });
}
const squash = (t, h) => t >= h && t < h + .18 ? .2 * (1 - (t - h) / .18) : 0;
function sc3(t) { const a = S[3], b = a + 2.25; // ただの鏡 → 3人が順に髪を直す
  if (t < b) { BG(INK); focus(540, 900, 520, t, { col: t > a + .95 ? BLU : "#fff", n: 110, w: 18 }); const k = back(seg(t, a + .85, .22)); ono("そこで…", 540, 330, 170, { col: PAP, edge: INK, out: RED, k: back(seg(t, a - .1, .2)) * (t < a + .85 ? 1 : 0) });
    if (k > 0) { at(540, 900, .03 * Math.sin(t * 5), k, k, () => mirror(0, 0, 560, 800, t, () => { c.fillStyle = PAP; c.fillRect(-540, -960, X, Y); c.fillStyle = tone(20, .2, BLU); c.fillRect(-540, -960, X, Y); shape(poly([[-140, 260], [-40, 260], [160, -240], [60, -240]]), BLU, 0); }, { mood: "grin" })); for (const [x, y, r, d] of [[200, 600, 90, 0], [890, 760, 110, 1], [250, 1220, 70, 2]]) star(x, y, r * back(seg(t, a + 1.05 + d * .12, .2)) * (.8 + .2 * Math.sin(t * 10 + d)), BLU, 8); big("ただの鏡", 540, 300, 170, { k, col: BLU, out: PAP, edge: INK }); } return; }
  BG(); [["サッ", 1, 520], ["キリッ", 2, 380], ["シャキーン!", 0, 0]].forEach(([s, kd], i) => { const u = b + i * BEAT * 1.0, y0 = 130 + i * 440, p = [[30, y0 + (i ? 20 : 0)], [1050, y0 - (i ? 40 : 0)], [1050, y0 + 365], [30, y0 + 425]]; if (i === 2) { p[2][1] = p[3][1] = 1890; }
    panel(p, t, u - .12, [i % 2 ? 1100 : -1100, 0], () => { BG(); if (i % 2) dots(.18); else speed(y0, y0 + (i ? 900 : 440), t, { n: i ? 30 : 16, v: 2600, col: BLU }); const x = i % 2 ? 730 : 330; person(x, y0 + 262, .62, t, { kind: kd, mood: "cool", hand: eo(seg(t, u + .02, .2)) }); star(i % 2 ? 480 : 640, y0 + 100, 60 * back(seg(t, u + .15, .2)), BLU, 7); ono(s, i % 2 ? 290 : i ? 785 : 800, y0 + 235, i === 2 ? 84 : 165, { k: back(seg(t, u + .08, .14)) * (1 + .05 * beat(t)), rot: i % 2 ? -.15 : .1, col: BLU, out: INK }); }); });
}
function sc4(t) { const a = S[4], b = a + 1.3; BG(); const L = [[30, 130], [525, 130], [525, 1890], [30, 1890]], R = [[555, 130], [1050, 130], [1050, 1890], [555, 1890]], k = eo(seg(t, b + .25, .7));
  panel(L, t, a - .15, [0, -1500], () => { BG(); dots(.2); clock(277, 520, 165, tick(t), t, { mood: "normal" }); }); panel(R, t, a - .05, [0, 1500], () => { BG(); c.fillStyle = tone(18, .22, BLU); c.fillRect(0, 0, X, Y); clock(802, 520, 165, tick(t), t, { mood: "normal" }); });
  box(["鏡なし"], 277, 235, 62, back(seg(t, a, .18))); box(["鏡あり"], 802, 235, 62, back(seg(t, a + .1, .18)), { bg: BLU, fg: INK });
  const e = seg(t, a + .45, .15); if (e > 0) { shape(burst(540, 740, 235 * back(e), 16, .5, 3), INK, 0); big("同じ!", 540, 740, 116, { k: back(e) * (1 + .05 * beat(t)), col: PAP, edge: INK }); }
  if (t > b - .1) { flame(277, 1330, 130 * back(seg(t, b - .1, .25)) * (1 + .08 * beat(t)), t); big("苦情", 277, 1300, 96, { col: RED, out: INK }); const z = lerp(1, .2, k); flame(802, 1330, 130 * back(seg(t, b - .1, .25)) * z, t + 2, k > .9 ? "#888" : RED); big("苦情", 802, 1300, 96 * lerp(1, .55, k), { col: k > .5 ? BLU : RED, out: INK }); ono("シュン…", 800, 1060, 98, { k: back(seg(t, b + .75, .2)), rot: .1, col: BLU, out: INK }); }
}
function sc5(t) { const a = S[5], x = a + .95, b = a + 1.4; if (t < b) { BG(); dots(.2); clock(540, 800, 330, tick(t * 2), t, { mood: "wow" }); big("遅さ", 540, 1220, 230, { k: back(seg(t, a, .18)), out: INK }); const k = seg(t, x, .12); if (k > 0) for (const [w, q] of [[74, INK], [48, RED]]) shape(() => { c.moveTo(170, 480); c.lineTo(lerp(170, 910, k), lerp(480, 1300, k)); if (k >= 1) { c.moveTo(910, 480); c.lineTo(170, 1300); } }, null, w, q); return; }
  BG(); c.fillStyle = tone(18, .24, BLU); c.fillRect(0, 0, X, Y); person(540, 1080, 1.25, t, { kind: 0, mood: "bored", rot: .06 * Math.sin(t * 2.4) }); ono("ふぁ〜…", 780, 545, 112, { rot: .12, k: back(seg(t, b + .35, .2)) }); big("退屈", 540, 330, 270, { k: back(seg(t, b, .16)) * (1 + .04 * beat(t)), col: BLU, out: INK }); }
const LES = 2.4;
function sc6(t) { const a = S[6], g = a + 1.2, b = a + LES;
  if (t < b) { const k = back(seg(t, g, .22)), on = t > g; BG(INK); focus(540, 900, 540, t, { col: on ? BLU : "#fff", n: 120, w: 20 }); // 矢印が「機械」から「気持ち」へガコン！
    at(270, 1130, 0, .82, .82, () => lift(0, 0, 330, 440, t, { mood: on ? "happy" : "tired" })); at(815, 1090, 0, .62, .62, () => { shape(ell(0, 60, 370, 440), PAP, 14); clip(ell(0, 60, 364, 434), () => { c.fillStyle = tone(18, .2, BLU); c.fillRect(-500, -500, 1000, 1200); person(0, 80, 1, t, { kind: 0, mood: on ? "cool" : "bored", hand: on ? eo(seg(t, g + .1, .2)) : 0 }); }); });
    at(540, 760, lerp(.85, -.85, k), 1, 1, () => { shape(poly([[-42, -140], [42, -140], [42, 60], [108, 60], [0, 200], [-108, 60], [-42, 60]]), on ? BLU : RED, 16); shape(poly([[-42, -140], [42, -140], [42, 60], [108, 60], [0, 200], [-108, 60], [-42, 60]]), null, 7, PAP); });
    if (on) ono("ガコンッ!!", 550, 1355, 150, { k: back(seg(t, g, .13)), col: BLU, edge: PAP, out: INK, rot: -.05 });
    box(["直す場所を", "[変える]"], 540, 330, 110, back(seg(t, a - .05, .2)), { hi: BLU }); return; }
  // 鏡の前に次々やって来て、毎回「キリッ!」
  BG(); grad(1300, 1930, 0, .42, BLU); const per = BEAT * 2, tb = Math.ceil(b / BEAT) * BEAT - .4 * per, q = (t - tb) / per, n = Math.floor(q), u = q - n, sl = eo(seg(u, .76, .24)), cool = u > .4;
  mirror(540, 960, 940, 960, t, () => { BG(); focus(540, 960, 400, t, { n: 90, w: 15, col: cool ? BLU : RED }); for (let i = 0; i < 2; i++) { const now = !i && cool; if (!i && !cool || i) flame(540 + (i - sl) * 900, 720, 130, t); person(540 + (i - sl) * 900, 1000, 1.08, t, { kind: ((n + i) % 3 + 3) % 3, mood: now ? "cool" : "angry", hand: now ? eo(seg(u, .4, .14)) : 0 }); } }, { mood: cool ? "grin" : "normal" });
  if (cool && u < .9) { ono("キリッ!", 300, 1360, 150, { k: back(seg(u, .4, .1)), rot: -.12, col: BLU, out: INK }); star(850, 640, 95 * back(seg(u, .42, .14)), BLU, 8); star(230, 700, 60 * back(seg(u, .47, .14)), BLU, 7); }
  box(["だから今日も…"], 540, 235, 84, back(seg(t, b, .2)), { bg: INK, fg: PAP, rot: -.03 });
}
const CAP = [[0, 0, 1.2, ["エレベーターが[遅い!]"]], [0, 1.38, 2.6, ["そんな[苦情]を"]], [0, 2.6, 4.2, ["[鏡]で減らした話"], BLU],
  [1, 0, 1.15, ["あるビルで、"]], [1, 1.15, 3.05, ["待ち時間への[苦情]が", "止まりません"]],
  [2, 0, 1.7, ["機械を[速く]するには"]], [2, 1.8, 3.5, ["[大きなお金]がかかる"]],
  [3, .1, 1.95, ["置いたのは、[ただの鏡]"], BLU], [3, 2.3, 4.6, ["みんな[髪を直し]はじめた"], BLU],
  [4, 0, 1.25, ["待つ時間は、[同じ]"]], [4, 1.35, 3.65, ["なのに、[苦情は減った]", "と言われています"], BLU],
  [5, 0, 1.38, ["困っていたのは"]], [5, 1.42, 2.95, ["遅さより、[退屈]"], BLU],
  [6, 1.22, 2.38, ["[答え]も変わる"], BLU], [6, 3.3, 4.85, ["[鏡]はそこにあります"], BLU]];
const HITS = [[HM, 40], [S[1], 16], [S[1] + 1.15, 24], [S[2], 14], [S[2] + 1.75, 40], [S[3] + .87, 26], [S[3] + 2.25, 14], [S[3] + 2.25 + BEAT, 14], [S[3] + 2.25 + BEAT * 2, 20], [S[4], 14], [S[4] + .47, 18], [S[5], 14], [S[5] + .97, 18], [S[5] + 1.42, 24], [S[6] + 1.22, 34]];
const LOOP = END - .28;
function render(t) { const cut = S.map(s => s - .15), F = [sc0, sc1, sc2, sc3, sc4, sc5, sc6];
  let i = 0; while (i < 6 && t >= cut[i + 1]) i++;
  stage(t, HITS, () => t >= LOOP ? sc0(t - END) : F[i](t));
  if (i > 0 && i < 5) note("※有名な逸話をもとにしています（諸説あり）"); if (t < LOOP) captions(t, S, CAP); }
