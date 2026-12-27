// スタンプカード：場面。S[i]=各文の開始秒, D[i]=長さ, END=全体の長さ
const {start: S, dur: D, end: END} = TL, BEAT = END / 64;
const beat = t => 1 - (t % BEAT) / BEAT;                       // 拍の頭で1
// ---- キャラ ----
function pon(x, y, s, t, { mood = "grin", rot = 0, sq = 0, arms = [[-1, -.2], [1, -.2]], legs = true, dark = 0 } = {}) { // 原点=ゴム印の底
  at(x, y, rot, s * (1 + sq * .5), s * (1 - sq), () => {
    if (legs) for (const d of [-1, 1]) { limb([[62 * d, -10], [72 * d, 40], [72 * d, 68]]); shoe(74 * d, 76, d); }
    arms.forEach(([a, b], i) => { const d = i ? 1 : -1; limb([[110 * d, -120], [170 * d, -120 + 40 * b], [110 * d + 105 * a, -120 + 110 * b]]); hand(110 * d + 105 * a, -120 + 110 * b); });
    shape(rr(-132, -44, 264, 34, 6), RED, 11, dark ? PAP : INK);
    const body = () => { c.moveTo(-130, -44); c.lineTo(-130, -84); c.quadraticCurveTo(-116, -98, -112, -240); c.quadraticCurveTo(-108, -286, -52, -290); c.lineTo(52, -290); c.quadraticCurveTo(108, -286, 112, -240); c.quadraticCurveTo(116, -98, 130, -84); c.lineTo(130, -44); c.closePath(); };
    shape(() => { c.moveTo(-34, -286); c.lineTo(-26, -330); c.lineTo(26, -330); c.lineTo(34, -286); c.closePath(); }, INK, 11);
    shape(ell(0, -372, 74, 56), INK, dark ? 7 : 11, dark ? PAP : INK); shape(ell(-26, -390, 20, 11, -.4), PAP, 0);
    shape(body, dark ? INK : PAP, 11, dark ? PAP : INK);
    clip(body, () => { c.fillStyle = tone(12, .3, dark ? "#555" : INK); c.beginPath(); c.moveTo(74, -300); c.quadraticCurveTo(100, -150, 60, -40); c.lineTo(150, -40); c.lineTo(150, -300); c.fill(); });
    at(0, -190, 0, 1, 1, () => face(118, mood, t));
  });
}
function mark(x, y, r, k = 1, seed = 0) { if (k <= 0) return; at(x, y, (rnd(seed + 2) - .5) * .5, k, k, () => { shape(ell(0, 0, r * .92), RED, 0); shape(ell(0, 0, r * .74), null, r * .07, PAP);
  for (const d of [-1, 1]) shape(ell(r * .24 * d, -r * .14, r * .09, r * .15), PAP, 0); shape(() => c.arc(0, r * .08, r * .32, .25, Math.PI - .25), null, r * .1, PAP); }); }
const slotAt = (n, w, h, i) => { const col = n / 2, g = w * .92 / col; return [(i % col - (col - 1) / 2) * g, h * (.08 + .28 * Math.floor(i / col)), Math.min(g * .43, h * .128)]; };
function card(x, y, w, h, n, fills, t, { mood = "normal", rot = 0, run = 0, k = 1, legs = false, arms = null, num = true, sy = 1 } = {}) { // fills: 各マスの大きさ0-1
  at(x, y, rot, k, k * sy, () => {
    if (legs) for (const d of [-1, 1]) { const a = run ? Math.sin(t * 22 + (d > 0 ? Math.PI : 0)) : 0, kx = w * .2 * d + a * 90, ky = h / 2 + 96 - Math.max(0, Math.cos(t * 22 + (d > 0 ? Math.PI : 0))) * (run ? 55 : 0); limb([[w * .2 * d, h / 2 - 8], [w * .2 * d + a * 30 + 20, h / 2 + 50], [kx, ky]], 36); shoe(kx, ky + 8, 1); }
    if (arms) arms.forEach(([a, b], i) => { const d = i ? 1 : -1, q = run ? Math.sin(t * 22 + i * Math.PI) * 50 : 0; limb([[w / 2 * d, 0], [w / 2 * d + 45 * d, 34], [w / 2 * d + a * 80, b * 90 + q]], 36); hand(w / 2 * d + a * 80, b * 90 + q, 30); });
    c.fillStyle = INK; c.beginPath(); c.roundRect(-w / 2 + 14, -h / 2 + 16, w, h, 34); c.fill();
    shape(rr(-w / 2, -h / 2, w, h, 34), PAP, 13);
    clip(rr(-w / 2, -h / 2, w, h, 34), () => { c.fillStyle = tone(16, .17); c.fillRect(-w / 2, -h / 2, w, h * .47); c.fillStyle = INK; c.fillRect(-w / 2, -h / 2 + h * .455, w, 8); });
    shape(ell(0, -h * .25, w * .27, h * .185), PAP, 0);
    at(0, -h * .27, 0, 1, 1, () => face(h * .3, mood, t));
    for (let i = 0; i < n; i++) { const [a, b, r] = slotAt(n, w, h, i); c.setLineDash([r * .3, r * .22]); shape(ell(a, b, r), PAP, 6, "#555"); c.setLineDash([]);
      if (num) { c.font = `${r}px Dela`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#b5b5b5"; c.fillText(i + 1, a, b + 2); } mark(a, b, r, back(fills[i] || 0), i); }
  });
}
const toWorld = (x, y, rot, [a, b]) => [x + a * Math.cos(rot) - b * Math.sin(rot), y + a * Math.sin(rot) + b * Math.cos(rot)];
function hop(t, th, up) { const k = seg(t, th - .2, .2), r = seg(t, th + .07, .2); return t < th ? -up * (1 - k * k) : -up * eo(r) * .9; } // 落ちて押して跳ねる
const squash = (t, th) => t >= th && t < th + .16 ? .24 * (1 - (t - th) / .16) : t < th && t > th - .12 ? -.12 : 0;
// お客（少年漫画風の顔）
function hero(x, y, s, t, { mood = "fire", rot = 0 } = {}) {
  at(x, y, rot, s, s, () => {
    shape(() => { c.moveTo(-330, 560); c.quadraticCurveTo(-300, 330, -90, 290); c.lineTo(90, 290); c.quadraticCurveTo(300, 330, 330, 560); c.closePath(); }, INK, 12);
    shape(() => { c.moveTo(-84, 180); c.lineTo(-92, 300); c.lineTo(0, 390); c.lineTo(92, 300); c.lineTo(84, 180); c.closePath(); }, PAP, 11);
    clip(() => { c.moveTo(-84, 180); c.lineTo(-92, 300); c.lineTo(0, 390); c.lineTo(92, 300); c.lineTo(84, 180); c.closePath(); }, () => { c.fillStyle = tone(12, .34); c.fillRect(-100, 180, 200, 105); });
    for (const d of [-1, 1]) shape(ell(196 * d, 10, 34, 54, .12 * d), PAP, 11);
    const f = () => { c.moveTo(-192, -120); c.quadraticCurveTo(-206, 60, -160, 140); c.quadraticCurveTo(-90, 236, 0, 252); c.quadraticCurveTo(90, 236, 160, 140); c.quadraticCurveTo(206, 60, 192, -120); c.closePath(); };
    shape(f, PAP, 12); clip(f, () => { c.fillStyle = tone(12, .27); c.beginPath(); c.moveTo(200, -100); c.lineTo(134, 20); c.lineTo(150, 120); c.lineTo(60, 260); c.lineTo(260, 260); c.fill(); c.fillRect(-220, -130, 440, 62); });
    for (const d of [-1, 1]) at(88 * d, 6, 0, 1, 1, () => { const wow = mood === "wow";
      shape(() => { c.moveTo(-58, -8); c.quadraticCurveTo(-6, wow ? -76 : -52, 56, -14); c.quadraticCurveTo(58, 40, 8, wow ? 56 : 44); c.quadraticCurveTo(-46, 42, -58, -8); }, PAP, 7);
      if (wow) shape(ell(0, 0, 13, 17), INK, 0); else { shape(ell(0, 0, 32, 38), INK, 0); if (mood === "fire") flame(0, 20, 21, t + d); else { shape(ell(-10, -13, 11, 14), PAP, 0); shape(ell(11, 14, 6), PAP, 0); } }
      shape(() => { c.moveTo(-64, -10); c.quadraticCurveTo(-6, wow ? -82 : -58, 62, -18); }, null, 15);
      shape(poly(wow ? [[-62, -92], [50, -104], [56, -84], [-56, -74]] : [[-66 * d, -52 - 0], [60 * d, -92], [66 * d, -68], [-60 * d, -26]]), INK, 5); });
    shape(() => { c.moveTo(6, 74); c.lineTo(-10, 100); c.lineTo(8, 104); }, null, 7);
    if (mood === "wow") shape(ell(0, 166, 26, 36), INK, 0);
    else { const m = () => { c.moveTo(-82, 128); c.quadraticCurveTo(0, 150, 82, 128); c.quadraticCurveTo(66, 222, 0, 224); c.quadraticCurveTo(-66, 222, -82, 128); }; shape(m, INK, 8); clip(m, () => { shape(ell(0, 220, 46, 32), RED, 0); shape(() => c.rect(-90, 120, 180, 30), PAP, 5); }); }
    const H = [[-206, 40], [-268, -40], [-214, -60], [-312, -170], [-218, -166], [-290, -300], [-168, -244], [-176, -380], [-70, -284], [-10, -420], [44, -290], [150, -390], [150, -260], [280, -310], [212, -178], [318, -176], [214, -70], [262, -36], [206, 40], [184, -50], [150, -124], [120, -40], [78, -142], [30, -50], [-12, -146], [-70, -44], [-94, -136], [-146, -46], [-160, -124], [-188, -40]];
    shape(poly(H), INK, 9); c.fillStyle = PAP; for (const [a, b, r] of [[-120, -232, -.5], [-60, -250, -.2], [110, -240, .4], [160, -214, .6]]) at(a, b, r, 1, 1, () => { c.beginPath(); c.moveTo(0, -44); c.quadraticCurveTo(13, 0, 0, 44); c.quadraticCurveTo(-5, 0, 0, -44); c.fill(); });
  });
}
function car(x, y, s, t) {
  at(x, y + Math.sin(t * 25) * 3, 0, s, s, () => {
    for (const d of [-1, 1]) shape(rr(200 * d - 45, 110, 90, 110, 22), INK, 8);
    shape(() => { c.moveTo(-190, -30); c.lineTo(-140, -190); c.quadraticCurveTo(0, -220, 140, -190); c.lineTo(190, -30); c.closePath(); }, PAP, 12);
    shape(() => { c.moveTo(-160, -40); c.lineTo(-122, -166); c.quadraticCurveTo(0, -186, 122, -166); c.lineTo(160, -40); c.closePath(); }, tone(12, .25), 9);
    shape(rr(-270, -40, 540, 190, 60), PAP, 12); clip(rr(-270, -40, 540, 190, 60), () => { c.fillStyle = tone(13, .28); c.fillRect(-280, 95, 560, 70); });
    at(0, 35, 0, 1.2, 1.05, () => face(150, "happy", t)); for (const d of [-1, 1]) shape(ell(205 * d, 40, 36, 30), PAP, 10);
  });
}
function foam(t, y, n = 26, amp = 1) { for (let i = 0; i < n; i++) { const r = 26 + rnd(i) * 62, x = rnd(i * 3) * X, yy = y + (rnd(i * 7) - .5) * 170 * amp + Math.sin(t * 6 + i) * 9; shape(ell(x, yy, r), PAP, 7); shape(() => c.arc(x, yy, r * .62, 3.5, 4.5), null, 6); } }
function people(x, y, w, n, on, col) { const g = w / 20; for (let i = 0; i < 100; i++) { const a = x + (i % 20 + .5) * g, b = y + Math.floor(i / 20) * g * 1.75; c.fillStyle = i < on ? col : "#cfcfcf"; c.beginPath(); c.arc(a, b, g * .27, 0, TAU); c.fill(); c.beginPath(); c.roundRect(a - g * .36, b + g * .32, g * .72, g * .85, g * .3); c.fill(); } }

// ---- 場面 ----
const H1 = BEAT / 2, H2 = H1 + BEAT;                                 // 最初の「ポン！ポン！」
function sc0(t) {
  const [cx, cy, cr] = [520, 985, -.07], flash = t > H1 ? Math.exp(-(t - (t > H2 ? H2 : H1)) * 5) : 0;
  c.fillStyle = PAP; c.fillRect(0, 0, X, Y); grad(1300, 1930, 0, .42);
  focus(540, 960, 640 - flash * 130, t, { n: 120, w: 24 });
  card(cx, cy, 900, 660, 10, [seg(t, H1, .06), seg(t, H2, .06)], t, { rot: cr + (t > H1 ? Math.sin((t - H1) * 40) * flash * .02 : 0), mood: t < H1 ? "normal" : "wow", num: true });
  const p = i => toWorld(cx, cy, cr, slotAt(10, 900, 660, i)), [x1, y1] = p(0), [x2, y2] = p(1);
  let x, y, sq = 0, th; const mv = seg(t, H1 + .12, BEAT - .3), ex = seg(t, H2 + .12, .3);
  if (t < H1 + .12) { x = x1; th = H1; y = y1 + hop(t, H1, 330); }
  else if (t < H2 + .12) { x = lerp(x1, x2, mv); th = H2; y = y2 + hop(t, H2, 330) * (t < H2 - .2 ? eo(seg(t, H1 + .1, .1)) : 1); }
  else { x = lerp(x2, 870, eo(ex)); y = lerp(y2, 640, ex) - Math.sin(ex * Math.PI) * 260; }
  sq = th ? squash(t, th) : ex >= 1 ? .05 * beat(t) : 0;
  pon(x, y, th ? .78 : .74, t, { sq, legs: !th, mood: ex >= 1 ? "happy" : "grin", arms: th ? [[-.6, -.9], [.6, -.9]] : [[-.5, .5], [.5, -.9]], rot: th ? 0 : ex < 1 ? ex * TAU : 0 });
  for (const [h, a, b, q] of [[H1, 265, 1375, -.15], [H2, 730, 1365, .1]]) if (t >= h) { const k = back(seg(t, h, .14)), f = 1 - seg(t, H2 + .7, .12); ono("ポン!", a, b, 190, { rot: q, k: k * f, col: RED, edge: PAP, out: INK }); }
  const w = 1 + .04 * beat(Math.max(0, t));
  box(["新品なのに"], 300, 195, 74, 1, { bg: INK, fg: PAP, rot: -.04 }); big("なぜ、もう2個!?", 540, 370, 122, { k: w, col: RED, edge: PAP, out: INK });
}
function sc0b(t, t0) { // 影のポン
  const k = eo(seg(t, t0, .9)); c.fillStyle = INK; c.fillRect(0, 0, X, Y); focus(540, 800, 520, t, { col: "#fff", n: 90, w: 16 });
  pon(540, 1500 - 30 * k, 2.2 + .25 * k, t, { mood: "evil", dark: 1, legs: false, arms: [[.2, .3], [-.2, .3]] });
  ono("ニヤリ", 800, 300, 170, { rot: .1, k: back(seg(t, t0 + .45, .2)), col: PAP, edge: INK, out: RED });
}
const P1 = [[30, 130], [1050, 130], [1050, 790], [30, 890]], P2 = [[30, 925], [525, 877], [525, 1890], [30, 1890]], P3 = [[560, 873], [1050, 825], [1050, 1890], [560, 1890]];
const yami = (t, s) => { c.fillStyle = INK; c.fillRect(0, 0, X, Y); focus(540, 1300, 330, t, { col: "#fff", n: 90, w: 13 }); if (s) big(s, 540, 1160, 330, { col: RED, edge: PAP, k: 1 + .06 * beat(t) }); };
function sc1(t) { const a = S[1];
  yami(t, "");
  panel(P1, t, a - .15, [0, -900], () => { grad(130, 900, .4, .06); for (const x of [120, 960]) at(x, 480, 0, 1, 1, () => { for (let i = 0; i < 12; i++) shape(ell(Math.sin(t * 16 + i * 2) * 14, i * 62 - 340, 100, 40), i % 2 ? PAP : INK, 7); });
    car(540, 590, 1.15, t); foam(t, 830, 30, .5); foam(t + 3, 330, 9, 1.2); ono("ゴシゴシ", 330, 300, 130, { k: back(seg(t, a + .35, .2)) * (1 + .05 * beat(t)), rot: -.15 }); ono("ザバー", 830, 400, 120, { k: back(seg(t, a + .75, .2)), rot: .12, col: RED, out: INK }); });
  const h = 1.15;
  panel(P2, t, a + h, [-700, 0], () => { c.fillStyle = tone(18, .22); c.fillRect(0, 800, X, 1200); card(277, 1175 + 12 * beat(t), 370, 390, 8, [], t, { arms: [[-.25, -.8], [.25, .9]], mood: "normal" }); });
  panel(P3, t, a + h + BEAT, [700, 0], () => { focus(805, 1190, 300, t, { n: 80 }); card(805, 1175 + 12 * beat(t + BEAT / 2), 370, 390, 10, [1, 1], t, { arms: [[-.25, .9], [.25, -.8]], mood: "grin" }); });
  for (const [x, u, s] of [[190, a + h + .05, "A"], [720, a + h + BEAT + .05, "B"]]) big(s, x - 30, 960, 110, { k: back(seg(t, u, .2)), col: s === "B" ? RED : INK, out: INK });
}
const Q1 = [[30, 130], [1050, 130], [1050, 700], [30, 790]], Q2 = [[30, 825], [1050, 735], [1050, 1890], [30, 1890]];
function sc2(t) { const a = S[2], b = a + 1.95, p1 = a + 3.2, p2 = p1 + .32;
  yami(t, "？");
  panel(Q1, t, a - .15, [-1100, 0], () => { c.fillStyle = tone(18, .2); c.fillRect(0, 0, X, 900); card(660, 430, 690, 490, 8, [], t, { rot: .03, mood: "normal", sy: 1 + .02 * beat(t) }); big("A", 135, 260, 150, { out: INK }); big("8個", 158, 480, 112, { out: INK, k: back(seg(t, a + .75, .18)), rot: -.1 }); });
  panel(Q2, t, b - .1, [1100, 0], () => { focus(600, 1110, 420, t, { n: 110 }); const fl = t > p1 ? Math.exp(-(t - (t > p2 ? p2 : p1)) * 8) : 0;
    const X0 = 665, Y0 = 1110, W0 = 700, H0 = 520; card(X0, Y0 + fl * 16, W0, H0, 10, [seg(t, p1, .06), seg(t, p2, .06)], t, { rot: -.03, mood: t > p1 ? "grin" : "normal", sy: 1 + .02 * beat(t) });
    big("B", 125, 935, 150, { col: RED, out: INK }); big("10個", 163, 1170, 98, { col: RED, out: INK, k: back(seg(t, b + .1, .18)), rot: -.1 });
    if (t > p1 - .4) { const i = t < p1 + .13 ? 0 : 1, th = i ? p2 : p1, [x, y] = toWorld(X0, Y0, -.03, slotAt(10, W0, H0, i)); if (t < p2 + .5) pon(x, y + hop(t, th, 420) * (t > p2 + .1 ? 3 : 1), .62, t, { legs: false, sq: squash(t, th), arms: [[-.6, -.9], [.6, -.9]] }); }
    ono("ポン!", 330, 1375, 140, { k: back(seg(t, p1, .12)), rot: -.15, col: RED, out: INK }); ono("ポン!", 760, 1375, 140, { k: back(seg(t, p2, .12)), rot: .08, col: RED, out: INK }); });
}
function sc3(t) { const a = S[3], u = a + .55, st = .11, e = a + 1.95; // 8個を同時に数える
  c.fillStyle = PAP; c.fillRect(0, 0, X, Y); const f = i => seg(t, u + i * st, .07), same = seg(t, e, .15);
  panel([[30, 130], [525, 130], [525, 1890], [30, 1890]], t, a - .15, [0, -1500], () => { c.fillStyle = tone(18, .2); c.fillRect(0, 0, X, Y); card(277, 830, 440, 500, 8, [...Array(8)].map((_, i) => f(i)), t, { legs: true, arms: [[-.4, .6], [.3, .4]], mood: "grin" }); });
  panel([[555, 130], [1050, 130], [1050, 1890], [555, 1890]], t, a - .05, [0, 1500], () => { c.fillStyle = tone(18, .2); c.fillRect(0, 0, X, Y); card(802, 830, 440, 500, 10, [1, 1, ...[...Array(8)].map((_, i) => f(i))], t, { legs: true, arms: [[-.3, .4], [.4, .6]], mood: "grin" }); });
  const n = [...Array(8)].filter((_, i) => t >= u + i * st).length;
  for (const x of [277, 802]) { box(["あと"], x, 235, 64, back(seg(t, a, .2))); big("8個", x, 400, 145, { k: back(seg(t, a + .15, .2)), col: RED, out: INK }); if (n) big(n + "!", x + 150, 555, 105, { k: back(seg(t, u + (n - 1) * st, .08)), rot: .15, out: INK, col: PAP, edge: INK }); }
  if (same > 0) { shape(burst(540, 1250, 330, 18, .55, 3), INK, 0); shape(burst(540, 1250, 305, 18, .55, 3), RED, 0); big("条件は同じ!!", 540, 1250, 92, { k: back(same) * (1 + .04 * beat(t)), col: PAP, edge: INK }); }
}
const R1 = [[30, 130], [1050, 130], [1050, 660], [30, 760]], R2 = [[30, 795], [1050, 695], [1050, 1890], [30, 1890]];
function sc4(t) { const a = S[4], r = a + .55, na = a + 2.12, nb = a + 3.12, g = a + 4.4;
  if (t < r) { c.fillStyle = INK; c.fillRect(0, 0, X, Y); focus(540, 850, 420, t, { col: "#fff", w: 14 }); ono("ところが…", 540, 850, 178, { col: PAP, edge: INK, out: RED, k: .85 + .3 * seg(t, a - .1, .6), rot: -.06 }); return; }
  c.fillStyle = PAP; c.fillRect(0, 0, X, Y);
  if (t < g) {
    const down = seg(t, na - .1, .25), nA = t < na ? Math.min(4, Math.floor((t - r) * 3.2)) : 4, nB = 2 + clamp(Math.floor((t - r) * 3.1), 0, 8);
    panel(R1, t, r, [-1100, 0], () => { if (down < 1) speed(140, 740, t, { n: 26, v: 1700 }); else { c.fillStyle = tone(16, .33); c.fillRect(0, 0, X, 800); } card(lerp(330, 300, down), 385 + 75 * down, 380, 330, 8, Array(8).fill(0).fill(1, 0, nA), t, { legs: true, run: 1 - down > 0 ? 1 : 0, arms: [[-.4, .5], [.5, .3]], mood: down ? "tired" : "grin", rot: -down * .32, num: false });
      if (down) { ono("ガクッ", 300, 235, 110, { k: back(seg(t, na, .15)), rot: -.1 }); shape(() => { c.moveTo(500, 330); c.quadraticCurveTo(474, 378, 500, 384); c.quadraticCurveTo(526, 378, 500, 330); }, PAP, 7); } big("19%", 770, 400, 200, { k: back(seg(t, na, .16)), out: INK }); });
    const goal = seg(t, nb - .1, .2);
    panel(R2, t, r + .1, [1100, 0], () => { if (goal) focus(540, 1050, 430, t, { n: 120, col: RED, w: 22 }); else speed(720, 1500, t, { n: 46, v: 4200, w: 14 }); grad(1450, 1900, .05, .4);
      card(330 - 20 * Math.sin(t * 9), 1040 + (goal ? -Math.abs(Math.sin((t - nb) * 9)) * 70 : 0), 400, 350, 10, Array(10).fill(0).fill(1, 0, nB), t, { legs: true, run: goal ? 0 : 1, arms: goal ? [[-.5, -1.1], [.5, -1.1]] : [[-.4, .5], [.5, .3]], mood: goal ? "happy" : "fire", rot: goal ? 0 : .1, num: false });
      if (!goal) ono("ドドドド", 770, 900, 130, { k: 1 + .08 * beat(t * 2), rot: -.1 }); else { ono("ゴール!", 780, 850, 120, { k: back(goal), rot: -.08 }); } big("34%", 780, 1090, 190, { k: back(seg(t, nb, .16)) * (1 + .03 * beat(t)), col: RED, out: INK }); });
    big("A", 100, 215, 95, { out: INK }); big("B", 100, 875, 95, { col: RED, out: INK });
  } else { const k = eo(seg(t, g, .7));
    panel(R1, t, g, [0, -900], () => { c.fillStyle = PAP; c.fillRect(0, 0, X, 800); big("A", 110, 230, 100, { out: INK }); big(Math.round(19 * k) + "%", 850, 235, 150, { out: INK }); box(["100人いたら"], 440, 235, 54, 1); people(130, 338, 790, 100, 19 * k, INK); }, PAP);
    panel(R2, t, g + .08, [0, 1100], () => { focus(540, 1030, 640, t, { n: 90, col: RED, w: 16 }); shape(rr(50, 980, 980, 400, 20), PAP, 0); big("B", 110, 880, 100, { col: RED, out: INK }); big(Math.round(34 * k) + "%", 780, 860, 170, { col: RED, out: INK, k: 1 + .05 * beat(t) }); people(80, 1012, 920, 100, 34 * k, RED); }, PAP);
  }
}
function sc5(t) { const a = S[5], b = a + 1.34; c.fillStyle = PAP; c.fillRect(0, 0, X, Y);
  if (t < b) { panel([[30, 130], [1050, 130], [1050, 1890], [30, 1890]], t, a - .15, [0, 1700], () => { c.fillStyle = tone(18, .2); c.fillRect(0, 0, X, Y); focus(540, 1050, 560, t, { n: 90 }); hero(540, 1090, 1.45, t, { mood: "wow" }); });
    bubble(["もう", "始まってる!?"], 540, 330, 430, 175, 92, back(seg(t, a, .2)), { spiky: true }); return; }
  const z = eo(seg(t, b, 2.6)), kk = seg(t, a + 2.2, .2);
  focus(540, 900, 520, t, { n: 130, w: 30 });
  const sh = Math.sin(t * 60) * 4; hero(540 + sh, 960, 1.35 + .22 * z, t, { mood: "fire", rot: -.04 });
  for (let i = 0; i < 8; i++) flame(60 + i * 140, 1960, 105 + 40 * rnd(i), t * .8 + i * 2);
  card(880, 610 + 14 * beat(t), 330, 270, 10, Array(10).fill(0).fill(1, 0, 2 + clamp(Math.floor((t - b) * 4), 0, 8)), t, { rot: .16, mood: "fire", num: false, k: back(seg(t, b + .15, .2)) });
  ono("ゴールまで", 420, 250, 150, { k: back(kk), rot: -.08, col: RED, out: INK }); ono("行くぞ!!", 720, 400, 150, { k: back(seg(t, a + 2.5, .2)) * (1 + .06 * beat(t * 2)), rot: -.05, out: INK });
}
function sc6(t) { const a = S[6], b = a + 1.45, h = a + .5;
  if (t < b) { const inv = t < h; c.fillStyle = inv ? PAP : INK; c.fillRect(0, 0, X, Y); focus(540, 900, inv ? 560 : 500, t, { col: inv ? INK : "#fff", n: 120, w: 22 });
    if (inv) at(540, 960, 0, back(seg(t, a - .1, .2)), back(seg(t, a - .1, .2)), () => { shape(ell(0, 0, 230, 320), null, 190); shape(ell(0, 0, 230, 320), null, 160, RED); }); else for (let i = 0; i < 11; i++) { const q = eo(seg(t, h, .9)), g = i / 11 * TAU + .3; at(540 + Math.cos(g) * 420 * q, 960 + Math.sin(g) * 560 * q, q * (rnd(i) - .5) * 1.6, 1, 1, () => { c.beginPath(); c.ellipse(0, 0, 230, 320, 0, g - .26, g + .26); c.lineWidth = 150; c.lineCap = 'butt'; c.strokeStyle = RED; c.stroke(); }); }
    pon(540, 1090 + hop(t, h, 900) * (t > h ? .0 : 1), 1.35, t, { legs: false, sq: squash(t, h), mood: "fire", arms: [[-.7, -.9], [.7, -.9]] });
    if (!inv) { ono("ドンッ!!", 560, 1310, 200, { k: back(seg(t, h, .13)), col: RED, edge: PAP, out: INK }); }
    box(["ゼロから", "[始めさせない]"], 540, 310, 104, back(seg(t, a, .2))); return; }
  // ベルトのように流れてくるカードを、拍ごとにポン！ポン！
  c.fillStyle = PAP; c.fillRect(0, 0, X, Y); speed(480, 1350, t, { n: 24, v: 1500, w: 6 }); grad(1300, 1930, 0, .42);
  const per = BEAT * 1.5, e8 = BEAT / 2, tb = Math.ceil(b / e8) * e8 - .2 * per, q = (t - tb) / per, n = Math.floor(q), u = q - n, sl = eo(seg(u, .72, .28)), w = 640, h0 = 470, hit = [.2, .2 + 1 / 3];
  for (let i = -1; i < 3; i++) { const x = 540 + (i - sl) * 740, m = i < 0 ? [1, 1] : i ? [0, 0] : hit.map(v => seg(u, v, .06)); card(x, 960, w, h0, 10, m, t, { mood: m[1] ? "grin" : m[0] ? "wow" : "normal", legs: true, run: u > .72 ? 1 : 0 }); }
  c.fillStyle = INK; c.fillRect(0, 1318, X, 14);
  const i = u < .32 ? 0 : 1, th = hit[i], [x1, y1] = slotAt(10, w, h0, 0), [x2] = slotAt(10, w, h0, 1), T = u * per, TH = th * per;
  pon(540 + (u > .7 ? lerp(x2, x1, seg(u, .7, .28)) : i ? x2 : x1), 960 + y1 + hop(T, TH, u > .6 ? 330 : 200), .66, t, { legs: false, sq: squash(T, TH), arms: [[-.6, -.9], [.6, -.9]] });
  hit.forEach((v, j) => { if (u >= v && u < .86) ono("ポン!", [230, 800][j], [600, 560][j], 150, { k: back(seg(u, v, .1)), rot: [-.2, .1][j], col: RED, out: INK }); });
  box(["だから今日も…"], 540, 235, 84, back(seg(t, b, .2)), { bg: INK, fg: PAP, rot: -.03 });
}
// ---- 字幕 [文, 開始, 終了, 行] （文の中の秒） ----
const CAP = [[0, .98, 2.8, ["もう[2個]押してある", "スタンプカード"]], [0, 2.85, 4.5, ["あれ、[サービス]", "[じゃない]んです"]],
  [1, 0, 1.25, ["アメリカの[洗車場]で"]], [1, 1.25, 3.5, ["[2種類のカード]を", "配る実験がありました"]],
  [2, 0, 1.75, ["片方は、[8個]ためる"]], [2, 1.85, 3.0, ["もう片方は[10個]だけど"]], [2, 3.05, 4.85, ["[2個]は押してある"]],
  [3, 0, 1.85, ["どちらも、必要なのは", "[あと8個]"]], [3, 1.95, 3.8, ["条件は、[まったく同じ]"]],
  [4, .6, 2.05, ["最後までためた人は…"]], [4, 2.12, 4.35, ["[19%] と [34%]"]], [4, 4.4, 5.95, ["[大きな差]がつきました"]],
  [5, 0, 1.3, ["もう[始まっている]"]], [5, 1.34, 2.25, ["そう感じると、人は"]], [5, 2.25, 4.0, ["[ゴールまで]行きたくなる"]],
  [6, 2.25, 4.25, ["最初の[2個]が", "押されています"]]];
const HITS = [[H1, 26], [H2, 30], [S[0] + 2.93, 16], [S[1] + .02, 20], [S[1] + 1.3, 12], [S[1] + 1.8, 12], [S[2] + 3.2, 18], [S[2] + 3.52, 22], [S[3] + 1.97, 26], [S[4] + 2.12, 22], [S[4] + 3.12, 34], [S[4] + 4.45, 16], [S[5], 18], [S[5] + 1.36, 24], [S[6] + .5, 40]];
const LOOP = END - .28;                                        // 最後は1コマ目の構図へ戻る
function render(t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = PAP; c.fillRect(0, 0, X, Y); c.save();
  let sx = 0, sy = 0; for (const [h, a] of HITS) if (t >= h && t < h + .3) { const k = a * (1 - (t - h) / .3); sx += Math.sin((t - h) * 95) * k * .6; sy += Math.cos((t - h) * 80) * k; }
  c.translate(X / 2 + sx, Y / 2 + sy); c.scale(1.03, 1.03); c.translate(-X / 2, -Y / 2);
  const cut = S.map(s => s - .15), b0 = S[0] + 2.9;
  if (t >= LOOP) sc0(t - END); else if (t >= cut[6]) sc6(t); else if (t >= cut[5]) sc5(t); else if (t >= cut[4]) sc4(t); else if (t >= cut[3]) sc3(t); else if (t >= cut[2]) sc2(t); else if (t >= cut[1]) sc1(t); else if (t >= b0) sc0b(t, b0); else sc0(t);
  c.restore();
  if (t >= cut[1] && t < cut[5]) { c.font = "30px Rounded"; c.textAlign = "center"; c.textBaseline = "middle"; const s = "※米国の洗車場での実験（Nunes & Drèze, 2006）"; c.fillStyle = PAP; c.fillRect(120, 72, 840, 46); c.fillStyle = "#333"; c.fillText(s, 540, 96); }
  if (t < LOOP) for (const [i, a, b, l] of CAP) if (t >= S[i] + a && t < S[i] + b) box(l, 540, 1530, l.some(q => q.replace(/[\[\]]/g, "").length > 11) ? 68 : 80, .8 + .2 * back(seg(t, S[i] + a, .14)));
}
