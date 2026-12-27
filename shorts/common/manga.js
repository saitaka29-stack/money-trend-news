// 漫画ショート用の作画部品（canvas）。1080x1920。すべて時刻 t から決まるので、どのコマも単独で描ける。
const X = 1080, Y = 1920, INK = "#111", PAP = "#fff", RED = "#E4202B", TAU = Math.PI * 2;
const cv = document.createElement("canvas"); cv.width = X; cv.height = Y; document.body.append(cv);
const c = cv.getContext("2d");
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const seg = (t, a, d) => clamp((t - a) / d);
const lerp = (a, b, k) => a + (b - a) * k;
const eo = k => 1 - (1 - k) ** 3, ei = k => k ** 3;
const back = k => k <= 0 ? 0 : k >= 1 ? 1 : 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2;   // 行きすぎて戻る
const rnd = n => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
function at(x, y, r, sx, sy, f) { c.save(); c.translate(x, y); c.rotate(r); c.scale(sx, sy); f(); c.restore(); }
function shape(f, fill = PAP, lw = 11, col = INK) { c.beginPath(); f(); if (fill) { c.fillStyle = fill; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = col; c.lineJoin = c.lineCap = "round"; c.stroke(); } }
const ell = (x, y, a, b = a, r = 0) => () => c.ellipse(x, y, a, b, r, 0, TAU);
const poly = p => () => { p.forEach((q, i) => i ? c.lineTo(...q) : c.moveTo(...q)); c.closePath(); };
const rr = (x, y, w, h, r) => () => c.roundRect(x, y, w, h, r);
function clip(f, g) { c.save(); c.beginPath(); f(); c.clip(); g(); c.restore(); }
// スクリーントーン（網点）
const tones = {};
function tone(sz = 14, r = .3, col = INK) {
  const k = sz + "_" + r + col; if (tones[k]) return tones[k];
  const o = document.createElement("canvas"); o.width = o.height = sz * 2; const q = o.getContext("2d"); q.fillStyle = col;
  for (const [a, b] of [[.5, .5], [1.5, 1.5]]) { q.beginPath(); q.arc(a * sz, b * sz, sz * r * 1.25, 0, TAU); q.fill(); }
  return tones[k] = c.createPattern(o, "repeat");
}
function grad(y0, y1, r0, r1, col = INK, step = 26) { // 下に行くほど濃くなる網点
  c.fillStyle = col;
  for (let j = 0, y = y0; y <= y1; y += step / 2, j++) { const r = lerp(r0, r1, (y - y0) / (y1 - y0)) * step; if (r < .8) continue;
    for (let x = (j % 2) * step / 2; x < X + step; x += step) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); } }
}
// 集中線。セリフの拍ではなくコマ落ちで震わせる
function focus(x, y, r, t, { n = 110, col = INK, w = 26, fps = 12, vary = .35 } = {}) {
  const s = Math.floor(t * fps) % 6; c.fillStyle = col;
  for (let i = 0; i < n; i++) { const a = (i + rnd(i + s * 97) * .9) / n * TAU, q = r * (1 + rnd(i * 3 + s * 31) * vary), h = w * (.25 + rnd(i * 7 + s)) / 1000;
    c.beginPath(); c.moveTo(x + Math.cos(a) * q, y + Math.sin(a) * q); c.lineTo(x + Math.cos(a - h) * 2400, y + Math.sin(a - h) * 2400); c.lineTo(x + Math.cos(a + h) * 2400, y + Math.sin(a + h) * 2400); c.fill(); }
}
function speed(y0, y1, t, { n = 34, v = 3200, col = INK, w = 9 } = {}) { // 横に流れる線
  c.fillStyle = col;
  for (let i = 0; i < n; i++) { const y = lerp(y0, y1, rnd(i * 5)), l = 260 + rnd(i) * 620, h = w * (.3 + rnd(i * 9)), x = 1500 - (rnd(i * 3) * 2700 + t * v * (.7 + rnd(i * 11) * .6)) % 2700;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + l, y - h / 2); c.lineTo(x + l, y + h / 2); c.fill(); }
}
function burst(x, y, r, n, sq = 1, seed = 0) { return () => { for (let i = 0; i < n * 2; i++) { const a = i / n / 2 * TAU, q = i % 2 ? r * .74 : r * (1 + rnd(i + seed) * .28); c[i ? "lineTo" : "moveTo"](x + Math.cos(a) * q, y + Math.sin(a) * q * sq); } c.closePath(); }; }
// 描き文字
function ono(s, x, y, size, { rot = -.12, k = 1, col = INK, edge = PAP, out = null, font = "Reggae", gap = .92, dy = .08 } = {}) {
  if (k <= 0) return; c.font = `${size}px ${font}`; c.textAlign = "center"; c.textBaseline = "middle"; c.lineJoin = "round";
  const ch = [...s], ws = ch.map(q => c.measureText(q).width * gap), W = ws.reduce((a, b) => a + b, 0);
  at(x, y, rot, k, k, () => { for (const pass of [0, 1, 2]) { let p = -W / 2; if (!pass && !out) continue;
    ch.forEach((q, i) => { at(p + ws[i] / 2, (i % 2 ? 1 : -1) * size * dy, (rnd(i + s.length) - .5) * .25 * (dy ? 1 : 0), 1, 1, () => {
      if (pass === 2) { c.fillStyle = col; c.fillText(q, 0, 0); } else { c.lineWidth = size * (pass ? .2 : .34); c.strokeStyle = pass ? edge : out; c.strokeText(q, 0, 0); } }); p += ws[i]; }); } });
}
const big = (s, x, y, size, o = {}) => ono(s, x, y, size, { rot: 0, dy: 0, font: "Dela", gap: 1, ...o });
// 四角いナレーション枠。[ ] の中は赤
function box(lines, x, y, size, k = 1, { bg = PAP, fg = INK, hi = RED, rot = 0 } = {}) {
  if (k <= 0) return; c.font = `${size}px Dela`; c.textBaseline = "middle"; c.textAlign = "left";
  const parts = lines.map(l => l.split(/([\[\]])/)), w = Math.max(...lines.map(l => c.measureText(l.replace(/[\[\]]/g, "")).width)) / 2 + size * .5, lh = size * 1.34, h = lines.length * lh / 2 + size * .24;
  at(x, y, rot, k, k, () => { c.fillStyle = fg; c.fillRect(-w + 12, -h + 12, w * 2, h * 2); shape(() => c.rect(-w, -h, w * 2, h * 2), bg, 8, fg);
    parts.forEach((p, i) => { let on = 0, q = -c.measureText(lines[i].replace(/[\[\]]/g, "")).width / 2; for (const s of p) { if (s === "[") on = 1; else if (s === "]") on = 0; else { c.fillStyle = on ? hi : fg; c.fillText(s, q, (i - (lines.length - 1) / 2) * lh + size * .03); q += c.measureText(s).width; } } }); });
}
function bubble(lines, x, y, a, b, size, k = 1, { spiky = false, tail = null } = {}) {
  if (k <= 0) return; at(x, y, 0, k, k, () => { if (tail) shape(poly([[tail[0] * .25 - 36, b * .6], [tail[0] * .25 + 40, b * .6], tail]), PAP, 9);
    shape(spiky ? burst(0, 0, a, 17, b / a, 4) : ell(0, 0, a, b), PAP, 9);
    if (tail) shape(poly([[tail[0] * .25 - 30, b * .55], [tail[0] * .25 + 34, b * .55], [tail[0] * .5, lerp(b, tail[1], .3)]]), PAP, 0);
    c.font = `${size}px Dela`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = INK; lines.forEach((l, i) => c.fillText(l, 0, (i - (lines.length - 1) / 2) * size * 1.25)); });
}
// コマ：dx,dy の方向から叩きつけるように入る
function panel(p, t, t0, [dx, dy], f, bg = PAP) {
  const k = back(seg(t, t0, .22)); if (t < t0) return;
  c.save(); c.translate(dx * (1 - k), dy * (1 - k)); shape(poly(p), bg, 0); clip(poly(p), f); shape(poly(p), null, 13); c.restore();
}
function limb(pts, w = 30) { for (const [lw, col] of [[w, INK], [w - 18, PAP]]) { c.beginPath(); c.moveTo(...pts[0]); pts.length > 2 ? c.quadraticCurveTo(...pts[1], ...pts[2]) : c.lineTo(...pts[1]); c.lineWidth = lw; c.strokeStyle = col; c.lineCap = "round"; c.stroke(); } }
const hand = (x, y, r = 25) => shape(ell(x, y, r), PAP, 9);
const shoe = (x, y, d = 1) => shape(() => { c.ellipse(x + 12 * d, y, 34, 20, 0, 0, TAU); }, INK, 6);
// 顔。mood: normal / wow / grin / fire / tired / happy / evil
function face(w, mood, t, { blink = true } = {}) {
  const e = w * .36, s = w / 130, shut = blink && t > .5 && (t + 1.3) % 2.7 < .1;
  const brow = (l, r, y = -56) => { for (const d of [-1, 1]) { c.fillStyle = INK; c.beginPath(); c.moveTo((e - 34) * d * 1, (y + l) * s); c.lineTo((e + 32) * d, (y + r) * s); c.lineTo((e + 28) * d, (y + r + 15) * s); c.lineTo((e - 32) * d, (y + l + 11) * s); c.fill(); } };
  for (const d of [-1, 1]) { const x = e * d;
    if (mood === "happy" || shut) shape(() => c.arc(x, 8 * s, 22 * s, Math.PI * 1.1, Math.PI * 1.9), null, 10 * s);
    else if (mood === "tired") { shape(() => { c.moveTo(x - 20 * s, -14 * s); c.lineTo(x + 18 * s * 1, 0); c.moveTo(x - 20 * s, 14 * s); c.lineTo(x + 18 * s, 0); }, null, 9 * s); }
    else if (mood === "wow") { shape(ell(x, 0, 29 * s, 36 * s), PAP, 8 * s); shape(ell(x, 0, 9 * s, 11 * s), INK, 0); }
    else if (mood === "evil") shape(poly([[x - 30 * s, (d < 0 ? -20 : 8) * s], [x + 30 * s, (d < 0 ? 8 : -20) * s], [x + 12 * s, 20 * s], [x - 14 * s, 20 * s]]), RED, 0);
    else { shape(ell(x, 0, 21 * s, 31 * s), INK, 0); if (mood === "fire") flame(x, 14 * s, 17 * s, t + d); else { shape(ell(x - 6 * s, -12 * s, 8 * s, 11 * s), PAP, 0); shape(ell(x + 7 * s, 13 * s, 4 * s), PAP, 0); } } }
  if (mood === "fire" || mood === "grin") brow(10, -12, -58); if (mood === "wow") brow(-14, -4, -62); if (mood === "tired") brow(-14, 6, -44);
  const m = 44 * s;
  if (mood === "wow") shape(ell(0, m + 14 * s, 15 * s, 22 * s), INK, 0);
  else if (mood === "tired") shape(() => { c.moveTo(-26 * s, m + 6 * s); for (let i = 1; i < 6; i++) c.lineTo((-26 + i * 10.5) * s, m + (i % 2 ? -4 : 12) * s); }, null, 8 * s);
  else if (mood === "evil") { shape(() => { c.moveTo(-56 * s, m - 8 * s); c.quadraticCurveTo(0, m + 26 * s, 56 * s, m - 8 * s); c.quadraticCurveTo(0, m + 78 * s, -56 * s, m - 8 * s); }, PAP, 7 * s); for (let i = -3; i < 4; i++) shape(() => { c.moveTo(i * 13 * s, m + 4 * s); c.lineTo(i * 12 * s, m + 36 * s); }, null, 3 * s); }
  else if (mood === "normal") shape(() => c.arc(0, m - 12 * s, 20 * s, .3, Math.PI - .3), null, 8 * s);
  else { const q = 30 * s; c.save(); shape(() => { c.moveTo(-q, m - 8 * s); c.lineTo(q, m - 8 * s); c.quadraticCurveTo(q, m + 38 * s, 0, m + 38 * s); c.quadraticCurveTo(-q, m + 38 * s, -q, m - 8 * s); }, INK, 7 * s); c.clip(); shape(ell(0, m + 38 * s, 20 * s, 15 * s), RED, 0); c.restore(); }
}
function flame(x, y, r, t, col = RED) {
  const f = (k, q) => shape(() => { const a = Math.sin(t * 17) * .3 * k, b = Math.cos(t * 13) * .25 * k; c.moveTo(x - k, y); c.bezierCurveTo(x - k * 1.5, y - k * 1.2, x - k * .3 + a * .5, y - k * 1.3, x + b, y - k * 3 - a * .5); c.bezierCurveTo(x + k * .4, y - k * 1.7, x + k * 1.6 + a * .5, y - k * 1.2, x + k, y); c.quadraticCurveTo(x, y + k * .9, x - k, y); }, q, 0);
  f(r, col); f(r * .5, "#fff");
}
// ---- 人物（胸から上）。kind 0=ツンツン髪 1=長い髪 2=会社員 / mood: angry wow cool bored happy / hand: 髪を直す手
const BLU = "#0C9BE0";
const star = (x, y, r, col = PAP, lw = 6, a = 0) => at(x, y, a, 1, 1, () => shape(() => { for (let i = 0; i < 4; i++) { const p = i * TAU / 4, q = p + TAU / 8; c[i ? "lineTo" : "moveTo"](Math.cos(p) * r, Math.sin(p) * r); c.quadraticCurveTo(Math.cos(q) * r * .16, Math.sin(q) * r * .16, Math.cos(p + TAU / 4) * r, Math.sin(p + TAU / 4) * r); } c.closePath(); }, col, lw));
function person(x, y, s, t, { kind = 0, mood = "angry", rot = 0, hand = 0 } = {}) {
  at(x, y, rot, s, s, () => {
    if (kind === 1) shape(() => { c.moveTo(-190, -210); c.quadraticCurveTo(-290, 60, -236, 400); c.lineTo(236, 400); c.quadraticCurveTo(290, 60, 190, -210); c.closePath(); }, INK, 12);
    const neck = () => { c.moveTo(-76, 170); c.lineTo(-92, 300); c.lineTo(0, 390); c.lineTo(92, 300); c.lineTo(76, 170); c.closePath(); };
    shape(() => { c.moveTo(-330, 1500); c.lineTo(-310, 480); c.quadraticCurveTo(-290, 330, -90, 290); c.lineTo(90, 290); c.quadraticCurveTo(290, 330, 310, 480); c.lineTo(330, 1500); c.closePath(); }, kind === 1 ? PAP : kind ? tone(12, .36) : INK, 12);
    shape(neck, PAP, 11); clip(neck, () => { c.fillStyle = tone(12, .34); c.fillRect(-100, 170, 200, 105); });
    if (kind === 2) { for (const d of [-1, 1]) shape(poly([[0, 385], [96 * d, 290], [130 * d, 360], [44 * d, 440]]), PAP, 9); shape(poly([[-26, 392], [26, 392], [16, 430], [44, 600], [0, 640], [-44, 600], [-16, 430]]), INK, 8); }
    for (const d of [-1, 1]) if (kind !== 1) shape(ell(194 * d, 10, 32, 50, .12 * d), PAP, 11);
    const f = () => { c.moveTo(-188, -130); c.quadraticCurveTo(-204, 60, -156, 140); c.quadraticCurveTo(-90, kind === 1 ? 232 : 240, 0, 254); c.quadraticCurveTo(90, kind === 1 ? 232 : 240, 156, 140); c.quadraticCurveTo(204, 60, 188, -130); c.closePath(); };
    shape(f, PAP, 12); clip(f, () => { c.fillStyle = tone(12, .25); c.beginPath(); c.moveTo(200, -100); c.lineTo(140, 20); c.lineTo(150, 120); c.lineTo(66, 260); c.lineTo(260, 260); c.fill(); c.fillRect(-220, -140, 440, 70);
      if (mood === "cool" || mood === "happy") for (const d of [-1, 1]) for (let i = 0; i < 3; i++) shape(() => { c.moveTo(118 * d + i * 15 - 14, 92); c.lineTo(118 * d + i * 15 - 26, 114); }, null, 5, RED); });
    const shut = mood === "happy" || (mood !== "wow" && (t + kind * .9 + .8) % 2.9 < .09 && t > .5);
    for (const d of [-1, 1]) at(86 * d, 6, 0, 1, 1, () => {
      if (shut) shape(() => c.arc(0, mood === "happy" ? 26 : -4, 44, mood === "happy" ? 3.5 : .4, mood === "happy" ? 5.9 : 2.75), null, 13);
      else { const wow = mood === "wow", half = mood === "cool" || mood === "bored", top = wow ? -76 : half ? -24 : -44, e = () => { c.moveTo(-56, -6); c.quadraticCurveTo(-4, top, 56, -10); c.quadraticCurveTo(56, 42, 8, wow ? 56 : 44); c.quadraticCurveTo(-46, 42, -56, -6); };
        shape(e, PAP, 7); clip(e, () => { const px = mood === "bored" ? 20 : 0; if (wow || mood === "angry") shape(ell(d * (wow ? 0 : -8), 2, 13, 17), INK, 0); else { shape(ell(px, 6, 30, 36), INK, 0); if (mood === "cool") { star(px - 8, -2, 19, PAP, 0); shape(ell(px + 12, 20, 6), PAP, 0); } else shape(ell(px - 8, -4, 8), PAP, 0); } });
        shape(() => { c.moveTo(-62, -8); c.quadraticCurveTo(-4, top - 6, 62, -14); }, null, 15); if (kind === 1) for (const k of [0, 1]) shape(() => { c.moveTo(56 * d - k * 14 * d, -14 - k * 8); c.lineTo(80 * d - k * 14 * d, -34 - k * 10); }, null, 8); }
      const [a, b] = { angry: [-34, -84], wow: [-96, -92], cool: [-66, -78], bored: [-52, -50], happy: [-70, -78] }[mood];   // 眉：内側a 外側b
      shape(poly([[-58 * d, a - 14], [62 * d, b - 8], [66 * d, b + 6], [-54 * d, a + 14]]), INK, 4); });
    if (kind === 2) { for (const d of [-1, 1]) shape(rr(86 * d - 74, -52, 148, 112, 26), null, 10); shape(() => { c.moveTo(-14, -4); c.lineTo(14, -4); }, null, 10); }
    shape(() => { c.moveTo(6, 74); c.lineTo(-10, 100); c.lineTo(8, 104); }, null, 7);
    if (mood === "wow") shape(ell(0, 168, 26, 36), INK, 0);
    else if (mood === "angry") { const m = () => { c.moveTo(-70, 200); c.quadraticCurveTo(-60, 136, 0, 134); c.quadraticCurveTo(60, 136, 70, 200); c.closePath(); }; shape(m, PAP, 9); clip(m, () => { for (let i = -3; i < 4; i++) shape(() => { c.moveTo(i * 20, 130); c.lineTo(i * 20, 204); }, null, 4); shape(() => { c.moveTo(-80, 170); c.lineTo(80, 170); }, null, 5); }); }
    else if (mood === "cool") shape(() => { c.moveTo(-40, 160); c.quadraticCurveTo(14, 182, 60, 142); }, null, 10);
    else if (mood === "bored") { const o = .5 + .5 * Math.sin(t * 5); shape(ell(0, 168, 26 + 8 * o, 10 + 30 * o), INK, 0); }
    else { const m = () => { c.moveTo(-70, 134); c.quadraticCurveTo(0, 152, 70, 134); c.quadraticCurveTo(56, 214, 0, 216); c.quadraticCurveTo(-56, 214, -70, 134); }; shape(m, INK, 8); clip(m, () => shape(ell(0, 212, 40, 28), RED, 0)); }
    if (kind === 0) shape(poly([[-206, 40], [-268, -40], [-214, -60], [-312, -170], [-218, -166], [-290, -300], [-168, -244], [-176, -380], [-70, -284], [-10, -420], [44, -290], [150, -390], [150, -260], [280, -310], [212, -178], [318, -176], [214, -70], [262, -36], [206, 40], [184, -50], [150, -124], [120, -40], [78, -142], [30, -50], [-12, -146], [-70, -44], [-94, -136], [-146, -46], [-160, -124], [-188, -40]]), INK, 9);
    if (kind === 1) shape(() => { c.moveTo(-214, 120); c.quadraticCurveTo(-270, -330, 0, -336); c.quadraticCurveTo(270, -330, 214, 120); c.quadraticCurveTo(196, -40, 150, -120); c.lineTo(120, -58); c.lineTo(86, -124); c.lineTo(40, -56); c.lineTo(4, -128); c.lineTo(-44, -56); c.lineTo(-80, -124); c.lineTo(-124, -58); c.lineTo(-152, -118); c.quadraticCurveTo(-196, -40, -214, 120); }, INK, 9);
    if (kind === 2) shape(() => { c.moveTo(-200, 20); c.quadraticCurveTo(-240, -200, -130, -270); c.quadraticCurveTo(60, -350, 190, -230); c.quadraticCurveTo(236, -140, 200, 20); c.lineTo(182, -60); c.quadraticCurveTo(170, -130, 100, -150); c.quadraticCurveTo(-30, -130, -80, -190); c.quadraticCurveTo(-110, -120, -170, -110); c.lineTo(-186, -40); c.closePath(); }, INK, 9);
    c.fillStyle = PAP; for (const [a, b, r] of [[-120, -232, -.6], [-60, -262, -.25], [110, -246, .45]]) at(a, b, r, 1, 1, () => { c.beginPath(); c.moveTo(0, -36); c.quadraticCurveTo(13, 0, 0, 36); c.quadraticCurveTo(-5, 0, 0, -36); c.fill(); });
    if (mood === "angry") at(138, -200, .2, 1 + .12 * Math.sin(t * 20), 1 + .12 * Math.sin(t * 20), () => { for (let i = 0; i < 4; i++) at(0, 0, i * TAU / 4, 1, 1, () => { for (const [w, q] of [[30, PAP], [15, RED]]) shape(() => { c.moveTo(14, 58); c.quadraticCurveTo(14, 14, 58, 14); }, null, w, q); }); });
    if (hand > 0) { const w = Math.sin(t * 15) * 26, hx = lerp(330, 176 + w, hand), hy = lerp(700, -226 + Math.abs(w) * .7, hand);
      for (const [lw, q] of [[116, PAP], [94, INK]]) { c.beginPath(); c.moveTo(250, 1100); c.quadraticCurveTo(500, 260, hx + 34, hy + 60); c.lineWidth = lw; c.strokeStyle = q; c.lineCap = "round"; c.stroke(); }
      for (let i = 0; i < 4; i++) shape(ell(hx - 54 + i * 9, hy - 36 + i * 24, 40, 15, -.35 + i * .12), PAP, 8); shape(ell(hx + 14, hy + 8, 50, 54), PAP, 9); shape(ell(hx + 14, hy + 8, 38, 42), PAP, 0); }
  });
}
// 揺れ・注釈・字幕。HITS=[[秒,強さ]], CAP=[[文,開始,終了,行,強調色]]
function stage(t, HITS, draw) { c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = PAP; c.fillRect(0, 0, X, Y); c.save(); let sx = 0, sy = 0;
  for (const [h, a] of HITS) if (t >= h && t < h + .3) { const k = a * (1 - (t - h) / .3); sx += Math.sin((t - h) * 95) * k * .6; sy += Math.cos((t - h) * 80) * k; }
  c.translate(X / 2 + sx, Y / 2 + sy); c.scale(1.03, 1.03); c.translate(-X / 2, -Y / 2); draw(); c.restore(); }
function note(s) { c.font = "30px Rounded"; c.textAlign = "center"; c.textBaseline = "middle"; const w = c.measureText(s).width + 50; c.fillStyle = PAP; c.fillRect(540 - w / 2, 72, w, 46); c.fillStyle = "#333"; c.fillText(s, 540, 96); }
function captions(t, S, CAP, y = 1530) { for (const [i, a, b, l, hi] of CAP) if (t >= S[i] + a && t < S[i] + b) box(l, 540, y, l.some(q => q.replace(/[\[\]]/g, "").length > 11) ? 68 : 80, .8 + .2 * back(seg(t, S[i] + a, .14)), { hi: hi || RED }); }
