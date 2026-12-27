// 漫画ショート用の描画部品。画面は 1080x1920。すべて時刻 t だけで絵が決まる（同じ t なら同じ絵）。
const X = 1080, Y = 1920, INK = '#14110F', PAPER = '#FFFDF6';
let c, t = 0, boil = 0, SPOT = '#FFC800';
const TAU = Math.PI * 2, sin = Math.sin, cos = Math.cos, PI = Math.PI;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
const rnd = n => { const s = sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const prog = (a, d) => clamp((t - a) / d);
const ease = x => 1 - (1 - x) ** 3, io = x => x * x * (3 - 2 * x);
const pop = (a, d = .25) => { const x = clamp((t - a) / d); return x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
const shake = (a, amp = 24, d = .4) => { const k = t < a || t > a + d ? 0 : amp * (1 - (t - a) / d); const n = Math.floor(t * 24); return [(rnd(n) - .5) * 2 * k, (rnd(n + 99) - .5) * 2 * k]; };
function at(x, y, s, r, f) { c.save(); c.translate(x, y); if (r) c.rotate(r); if (Array.isArray(s)) c.scale(s[0], s[1]); else if (s !== 1) c.scale(s, s); f(); c.restore(); }

// ---- 線と塗り ----
function curve(p, closed, n = 10) {
  const o = [], L = p.length, g = i => closed ? p[(i + L) % L] : p[clamp(i, 0, L - 1)];
  for (let i = 0; i < (closed ? L : L - 1); i++) { const [a, b, d, e] = [g(i - 1), g(i), g(i + 1), g(i + 2)];
    for (let k = 0; k < n; k++) { const u = k / n, u2 = u * u, u3 = u2 * u; o.push([0, 1].map(j => .5 * (2 * b[j] + (d[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * u2 + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * u3))); } }
  if (!closed) o.push(p[L - 1]); return o;
}
const wob = (p, k = 1.6) => p.map(([x, y], i) => [x + (rnd(i * 3.3 + boil * 17 + x * .01) - .5) * 2 * k, y + (rnd(i * 5.7 + boil * 13 + y * .01) - .5) * 2 * k]);
function path(q, closed) { c.beginPath(); q.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); if (closed) c.closePath(); }
const _tone = {};
function tone(d = .3, col = INK, g = 15) { const k = d + col + g; if (!_tone[k]) { const m = document.createElement('canvas'); m.width = m.height = g * 2; const q = m.getContext('2d'), r = g * Math.sqrt(d * 2 / PI) * 1; q.fillStyle = col;
    for (const [x, y] of [[0, 0], [2 * g, 0], [0, 2 * g], [2 * g, 2 * g], [g, g]]) { q.beginPath(); q.arc(x, y, r, 0, TAU); q.fill(); } _tone[k] = c.createPattern(m, 'repeat'); } return _tone[k]; }
// Gペン風：入り抜きのある線
function ink(p, w = 9, o = {}) {
  const q = o.straight ? p : curve(wob(p, o.wob ?? 1.2), false, 8), n = q.length; c.strokeStyle = o.col || INK; c.lineCap = 'round';
  for (let i = 0; i < n - 1; i++) { const u = (i + .5) / (n - 1); c.lineWidth = Math.max(1.2, w * (o.flat ? 1 : .25 + .75 * sin(PI * clamp(u * .92 + .04)) ** .6)); c.beginPath(); c.moveTo(...q[i]); c.lineTo(...q[i + 1]); c.stroke(); }
}
// 閉じた形：塗り＋太さの変わる輪郭
function shape(p, o = {}) {
  const q = o.straight ? (o.wob ? wob(p, o.wob) : p) : curve(wob(p, o.wob ?? 1.6), true, 8), w = o.w ?? 9;
  if (o.fill !== null) { path(q, true); c.fillStyle = o.fill || '#fff'; c.fill(); }
  if (o.tone) { path(q, true); c.fillStyle = o.tone; c.fill(); }
  if (o.in) { c.save(); path(q, true); c.clip(); o.in(); c.restore(); }
  if (w) { c.strokeStyle = o.col || INK; c.lineCap = c.lineJoin = 'round'; const n = q.length;
    if (o.straight) { path(q, true); c.lineWidth = w; c.stroke(); }
    else for (let i = 0; i < n; i++) { const a = q[i], b = q[(i + 1) % n], h = Math.atan2(b[1] - a[1], b[0] - a[0]); c.lineWidth = w * (1 + .35 * sin(h * 1 + 2.4)); c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.stroke(); } }
}
const oval = (x, y, a, b = a, n = 12, r = 0) => Array.from({ length: n }, (_, i) => { const h = i / n * TAU; const u = cos(h) * a, v = sin(h) * b; return [x + u * cos(r) - v * sin(r), y + u * sin(r) + v * cos(r)]; });
const box = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
const dot = (x, y, r, col = INK) => { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = col; c.fill(); };
function limb(p, w, fill = '#fff', o = 7) { const q = curve(p, false, 8); c.lineCap = c.lineJoin = 'round'; path(q); c.strokeStyle = INK; c.lineWidth = w + o * 2; c.stroke(); path(q); c.strokeStyle = fill; c.lineWidth = w; c.stroke(); }
function rr(x, y, w, h, r, fill, lw = 9) { c.beginPath(); c.roundRect(x, y, w, h, r); if (fill) { c.fillStyle = fill; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = INK; c.stroke(); } }
function bg(col, tn) { c.fillStyle = col; c.fillRect(-200, -200, X + 400, Y + 400); if (tn) { c.fillStyle = tn; c.fillRect(-200, -200, X + 400, Y + 400); } }

// ---- 漫画の効果 ----
function focus(cx, cy, r0, o = {}) { const n = o.n || 110; c.fillStyle = o.col || INK;
  for (let i = 0; i < n; i++) { const s = i + boil * 200, h = (i + rnd(s)) / n * TAU, w = (.004 + .016 * rnd(s + .5)) * (o.w || 1), r = r0 * (1 + .6 * rnd(s + .7)); c.beginPath(); c.moveTo(cx + cos(h) * r * (o.sx || 1), cy + sin(h) * r); c.lineTo(cx + cos(h - w) * 2300, cy + sin(h - w) * 2300); c.lineTo(cx + cos(h + w) * 2300, cy + sin(h + w) * 2300); c.fill(); } }
function speed(o = {}) { const n = o.n || 60; c.fillStyle = o.col || INK; for (let i = 0; i < n; i++) { const s = i * 7.7 + boil * 91, y = lerp(o.y0 ?? 0, o.y1 ?? Y, rnd(s)), l = 300 + 900 * rnd(s + 1), x = -300 + rnd(s + 2) * (X + 400), h = 2 + 9 * rnd(s + 3); c.beginPath(); c.moveTo(x, y); c.lineTo(x + l, y - h / 2); c.lineTo(x + l, y + h / 2); c.fill(); } }
function burst(x, y, r, o = {}) { const n = o.n || 26, p = []; for (let i = 0; i < n * 2; i++) { const h = i / n * PI, q = i % 2 ? r * (o.k || .72) : r * (.95 + .3 * rnd(i * 3 + boil * 5)); p.push([x + cos(h) * q * (o.sx || 1), y + sin(h) * q]); } shape(p, { straight: 1, fill: o.fill || '#fff', w: o.w ?? 9, tone: o.tone }); }
function rays(x, y, col, n = 14, rot = 0) { c.fillStyle = col; for (let i = 0; i < n; i++) { const h = i / n * TAU + rot; c.beginPath(); c.moveTo(x, y); c.lineTo(x + cos(h) * 2500, y + sin(h) * 2500); c.lineTo(x + cos(h + PI / n) * 2500, y + sin(h + PI / n) * 2500); c.fill(); } }
function sparkle(x, y, r, col = '#fff') { const p = []; for (let i = 0; i < 8; i++) { const q = i % 2 ? r * .2 : r; p.push([x + cos(i * PI / 4 - PI / 2) * q * (i % 4 == 0 ? 1.25 : .85), y + sin(i * PI / 4 - PI / 2) * q * (i % 4 == 0 ? 1.25 : .85)]); } shape(p, { straight: 1, fill: col, w: 6 }); }
// コマ：多角形で切り抜いて太枠
function panel(p, f, o = {}) { const k = o.in === undefined ? 1 : ease(prog(o.in, .22)); if (k <= 0) return; c.save(); c.translate((o.dx || 0) * (1 - k), (o.dy || 0) * (1 - k)); c.save(); path(p, true); c.clip(); f(); c.restore(); path(p, true); c.lineJoin = 'miter'; c.lineWidth = 13; c.strokeStyle = INK; c.stroke(); c.restore(); }

// ---- 文字 ----
const F1 = 'Dela', F2 = 'Reggae', F3 = 'Rounded', F4 = 'Potta';
// 描き文字
function sfx(s, x, y, size, o = {}) { const k = o.at === undefined ? 1 : pop(o.at, .2); if (k <= 0) return; if (o.till && t > o.till) return;
  c.save(); c.translate(x, y); c.rotate(o.rot ?? -.12); c.transform(1, 0, o.skew ?? -.15, 1, 0, 0); c.scale(k * (o.at === undefined ? 1 : 1 + .5 * (1 - prog(o.at, .16))), k * (o.at === undefined ? 1 : 1 + .5 * (1 - prog(o.at, .16))));
  c.textBaseline = 'middle'; c.textAlign = 'center'; c.lineJoin = 'round'; const ch = [...s], sz = ch.map((_, i) => size * (1 + (o.v ?? .22) * (rnd(i * 9 + s.length) - .4))); let w = 0; const adv = ch.map((q, i) => { c.font = `${sz[i]}px ${o.font || F2}`; return c.measureText(q).width * (o.sp || .92); }); w = adv.reduce((a, b) => a + b, 0);
  for (const pass of [0, 1, 2]) { let u = o.vert ? 0 : -w / 2; ch.forEach((q, i) => { c.save(); if (o.vert) c.translate(0, (i - (ch.length - 1) / 2) * size * .95); else c.translate(u + adv[i] / 2, (rnd(i * 5 + 1) - .5) * size * (o.jy ?? .16)); u += adv[i]; c.rotate((rnd(i * 7 + boil * .37) - .5) * .14); c.font = `${sz[i]}px ${o.font || F2}`;
      if (pass == 0) { c.strokeStyle = o.out2 || INK; c.lineWidth = size * .27; c.strokeText(q, 0, 0); } else if (pass == 1) { c.strokeStyle = o.out || '#fff'; c.lineWidth = size * .14; c.strokeText(q, 0, 0); } else { c.fillStyle = o.col || INK; c.fillText(q, 0, 0); } c.restore(); }); } c.restore(); }
// 1行の文字。[ ] の中は差し色
function line(s, x, y, size, o = {}) { c.font = `${size}px ${o.font || F3}`; c.textBaseline = 'middle'; c.textAlign = 'left'; c.lineJoin = 'round'; const parts = s.split(/[\[\]]/).map((q, i) => [q, i % 2]); const w = parts.reduce((a, [q]) => a + c.measureText(q).width, 0); let u = o.align == 'l' ? x : x - w / 2;
  for (const [q, h] of parts) { if (!q) continue; const m = c.measureText(q).width; if (o.marker && h) { c.fillStyle = o.marker; c.fillRect(u - 4, y + size * .02, m + 8, size * .52); } if (o.out) { c.strokeStyle = o.out; c.lineWidth = o.ow || size * .28; c.strokeText(q, u, y); } u += m; } u = o.align == 'l' ? x : x - w / 2;
  for (const [q, h] of parts) { if (!q) continue; c.fillStyle = h && !o.marker ? (o.hi || SPOT) : (o.col || INK); c.fillText(q, u, y); u += c.measureText(q).width; } return w; }
// ナレーションの四角い枠（字幕）
function caption(lines, a, y = 1420) { const k = .9 + .1 * pop(a, .14), size = 66, lh = 92; c.font = `${size}px ${F3}`; const w = Math.max(...lines.map(l => c.measureText(l.replace(/[\[\]]/g, '')).width)) + 72, h = lines.length * lh + 34;
  at(520, y, k, 0, () => { c.fillStyle = INK; c.fillRect(-w / 2 + 10, -h / 2 + 12, w, h); c.fillStyle = '#fff'; c.fillRect(-w / 2, -h / 2, w, h); c.lineWidth = 8; c.strokeStyle = INK; c.strokeRect(-w / 2, -h / 2, w, h); lines.forEach((l, i) => line(l, 0, (i - (lines.length - 1) / 2) * lh + 3, size, { marker: SPOT + (o_spotAlpha || '') })); }); }
let o_spotAlpha = '';
// 大見出し
function title(lines, y, size, a = -9, o = {}) { lines.forEach((l, i) => { const k = pop(a + i * .08, .2); if (k > 0) at(540, y + i * size * 1.22, k, o.rot ?? -.03, () => line(l, 0, 0, size, { font: F1, col: o.col || '#fff', hi: o.hi || SPOT, out: o.out || INK, ow: size * .3 })); }); }
// 吹き出し
function bubble(x, y, w, h, lines, o = {}) { const k = o.at === undefined ? 1 : pop(o.at, .2); if (k <= 0 || (o.till && t > o.till)) return; const size = o.size || 54;
  at(x, y, k, 0, () => { const [tx, ty] = o.tail || [0, h * .9];
    if (o.shout) burst(0, 0, h, { sx: w / h, n: 16, k: .74 });
    else { if (o.think) { shape(oval(tx * .75, ty * .75, 24, 20, 8), { w: 7 }); shape(oval(tx, ty, 13, 11, 8), { w: 6 }); } else { const n = Math.atan2(ty, tx) + PI / 2; shape([[cos(n) * 30 + tx * .35, sin(n) * 30 + ty * .35], [tx, ty], [-cos(n) * 30 + tx * .35, -sin(n) * 30 + ty * .35]], { straight: 1, w: 9 }); }
      if (o.think) { const p = []; for (let i = 0; i < 44; i++) { const u = i / 44 * TAU, b = 1 + .07 * Math.abs(sin(u * 5.5)); p.push([cos(u) * w * b, sin(u) * h * b]); } shape(p, { w: 8 }); } else { shape(oval(0, 0, w, h, 14), { w: 9 }); if (!o.think) { const n = Math.atan2(ty, tx) + PI / 2; path([[cos(n) * 25 + tx * .3, sin(n) * 25 + ty * .3], [tx * .82, ty * .82], [-cos(n) * 25 + tx * .3, -sin(n) * 25 + ty * .3]], true); c.fillStyle = '#fff'; c.fill(); } } }
    lines.forEach((l, i) => line(l, 0, (i - (lines.length - 1) / 2) * size * 1.25, size, { font: o.font || F3, hi: o.hi })); }); }
function label(s, x, y, size = 50, o = {}) { const k = o.at === undefined ? 1 : pop(o.at, .2); if (k <= 0) return; at(x, y, k, o.rot || 0, () => { c.font = `${size}px ${F3}`; const w = c.measureText(s).width + size * .9; rr(-w / 2, -size * .78, w, size * 1.56, o.r ?? 10, o.bg || INK, o.lw ?? 0); line(s, 0, 2, size, { col: o.col || '#fff' }); }); }
function note(s, y = 1815, col = INK) { line(s, 520, y, 34, { col, out: col == INK ? '#fff' : INK, ow: 10 }); }

// ---- 人物（正面・胸から上）。頭の半径が約120 ----
function eye(x, y, k, m, look = [0, 0]) {      // m: normal shock closed happy sparkle tired sharp
  if (m == 'closed') return ink([[x - 30, y], [x, y + 13], [x + 30, y]], 9);
  if (m == 'happy') return ink([[x - 30, y + 10], [x, y - 16], [x + 30, y + 10]], 10);
  if (m == 'shock') { shape(oval(x, y, 31, 38), { w: 7 }); return dot(x + look[0] * .5, y + look[1] * .5, 7); }
  if (m == 'tired') { ink([[x - 30, y - 6], [x, y - 8], [x + 30, y - 4]], 10); dot(x + look[0], y + 6, 11); return ink([[x - 20, y + 25], [x, y + 29], [x + 20, y + 25]], 4); }
  if (m == 'sharp') { const s = k; shape([[x - 36, y - 6 + 8 * -s], [x, y - 16], [x + 36, y - 6 + 8 * s], [x + 10, y + 16], [x - 16, y + 15]], { w: 6 }); dot(x + look[0], y - 1, 13); dot(x + look[0] + 4, y - 6, 4, '#fff'); return ink([[x - 40, y - 3 - 9 * s], [x, y - 18], [x + 40, y - 3 + 9 * s]], 13); }
  shape(oval(x, y, 25, 35), { w: 5 }); c.save(); path(curve(oval(x, y, 24, 34), true), true); c.clip(); shape(oval(x + look[0], y + 4 + look[1], 20, 28), { fill: INK, w: 0 }); dot(x + look[0] + 7, y - 9 + look[1], 9, '#fff'); dot(x + look[0] - 7, y + 14 + look[1], 5, '#fff'); if (m == 'sparkle') sparkle(x + look[0], y + 2, 15); c.restore(); ink([[x - 31, y - 23], [x - 4, y - 39], [x + 31, y - 23]], 13);
}
function mouth(x, y, m) {
  if (m == 'smile') return ink([[x - 34, y - 6], [x, y + 16], [x + 34, y - 6]], 8);
  if (m == 'flat') return ink([[x - 24, y], [x, y - 2], [x + 24, y + 2]], 8);
  if (m == 'sad') return ink([[x - 28, y + 9], [x, y - 8], [x + 28, y + 9]], 8);
  if (m == 'wavy') return ink([[x - 36, y], [x - 18, y - 9], [x, y + 3], [x + 18, y - 9], [x + 36, y]], 8);
  if (m == 'chew') { const k = sin(t * 22) * 7; shape(oval(x, y, 24 - k, 12 + k), { fill: INK, w: 6 }); return; }
  const [a, b] = m == 'shout' ? [48, 42] : m == 'bite' ? [40, 34] : [38, 26];
  shape([[x - a, y - b * .5], [x, y - b * .62], [x + a, y - b * .5], [x + a * .6, y + b * .8], [x, y + b], [x - a * .6, y + b * .8]], { fill: '#3A1512', w: 8, in: () => { shape(oval(x, y + b * .95, a * .6, b * .5), { fill: '#fff', w: 0, tone: tone(.25) }); c.fillStyle = '#fff'; c.fillRect(x - a, y - b, a * 2, b * .62); } });
}
function person(x, y, s, o = {}) { at(x, y, s, o.rot || 0, () => {
  const hair = o.hair || 'short', hc = o.hairCol || INK, ex = o.eyes || 'normal', L = o.look || [0, 0];
  if (hair == 'long') shape([[-128, -40], [-150, 120], [-140, 250], [-60, 260], [60, 260], [140, 250], [150, 120], [128, -40]], { fill: hc });
  if (!o.headOnly) { // 体
    shape([[-46, 95], [46, 95], [50, 175], [-50, 175]], { w: 8, fill: o.skin || '#fff' }); c.fillStyle = tone(.35); c.fillRect(-42, 112, 84, 34);
    shape([[-60, 158], [-150, 185], [-225, 235], [-250, 420], [-250, 700], [250, 700], [250, 420], [225, 235], [150, 185], [60, 158], [0, 205]], { fill: o.cloth || '#fff', tone: o.clothTone, w: 10 });
    if (o.coat) { ink([[-60, 165], [-30, 300], [-8, 420]], 9); ink([[60, 165], [30, 300], [8, 420]], 9); shape([[-22, 205], [22, 205], [30, 340], [0, 380], [-30, 340]], { fill: INK, w: 5 }); }
    if (o.apron) shape([[-95, 250], [95, 250], [140, 700], [-140, 700]], { fill: SPOT, w: 8 });
    if (o.suit) { shape([[-52, 165], [0, 330], [52, 165], [0, 208]], { fill: '#fff', w: 7 }); shape([[-13, 212], [13, 212], [22, 310], [0, 345], [-22, 310]], { fill: SPOT, w: 6 }); }
  }
  shape(oval(-122, 12, 22, 32), { w: 8 }); shape(oval(122, 12, 22, 32), { w: 8 });
  shape([[-118, -50], [-60, -120], [0, -132], [60, -120], [118, -50], [116, 20], [92, 78], [40, 122], [0, 132], [-40, 122], [-92, 78], [-116, 20]], { w: 10, fill: o.skin || '#fff' });
  if (o.blush) for (const q of [-76, 76]) { shape(oval(q, 48, 28, 15), { w: 0, fill: null, tone: tone(.3, o.blush === true ? SPOT : o.blush, 9) }); }
  if (o.pale) { c.save(); path(curve(oval(0, 0, 112, 126), true), true); c.clip(); for (let i = -9; i < 10; i++) ink([[i * 12, -130], [i * 12, -60 + 30 * rnd(i + 20)]], 5); c.restore(); }
  eye(-50, 14, -1 * (o.mad ? -1 : 1), ex, L); eye(50, 14, 1 * (o.mad ? -1 : 1), ex, L);
  const by = o.brow ?? 0; if (o.mad) { ink([[-84, -52], [-20, -28]], 14); ink([[84, -52], [20, -28]], 14); } else { ink([[-80, -38 - by], [-52, -52 - by * 1.6], [-24, -44 - by]], 10); ink([[80, -38 - by], [52, -52 - by * 1.6], [24, -44 - by]], 10); }
  ink([[4, 40], [-7, 54], [4, 57]], 6); mouth(0, 88, o.mouth || 'smile');
  // 髪
  if (hair == 'short' || hair == 'bun') shape([[-134, 8], [-140, -70], [-95, -150], [0, -178], [95, -150], [140, -70], [134, 8], [112, -34], [88, -66], [62, -40], [30, -78], [-4, -44], [-38, -80], [-66, -42], [-92, -68], [-112, -34]], { fill: hc, w: 7, wob: 1 });
  if (hair == 'spiky') shape([[-134, 10], [-176, -58], [-134, -72], [-160, -146], [-92, -134], [-84, -206], [-24, -160], [24, -218], [58, -152], [124, -178], [122, -108], [172, -92], [136, 10], [110, -40], [78, -62], [48, -26], [18, -72], [-20, -30], [-54, -72], [-90, -34], [-112, -40]], { fill: hc, w: 7, straight: 1, wob: 1 });
  if (hair == 'bob' || hair == 'long') shape([[-128, 110], [-156, 20], [-140, -90], [-80, -160], [0, -178], [80, -160], [140, -90], [156, 20], [128, 110], [104, 60], [106, -28], [60, -52], [0, -46], [-60, -52], [-106, -28], [-104, 60]], { fill: hc, w: 7 });
  if (hair == 'bald') { ink([[-20, -142], [-6, -168], [10, -144]], 6); for (const q of [-1, 1]) shape([[q * 118, -40], [q * 142, -10], [q * 134, 40], [q * 112, 10]], { fill: hc, w: 5 }); }
  if (hair == 'bun') shape(oval(0, -196, 50, 44), { fill: hc, w: 7 });
  if (hair != 'bald') ink([[-74, -126], [-30, -148], [20, -146]], 9, { col: '#fff' });
  if (o.glasses) { c.lineWidth = 9; c.strokeStyle = INK; for (const q of [-50, 50]) { c.beginPath(); c.arc(q, 16, 44, 0, TAU); if (o.glasses == 'shine') { c.fillStyle = '#fff'; c.fill(); } c.stroke(); if (o.glasses == 'shine') ink([[q - 22, 32], [q + 10, -12]], 9); } ink([[-8, 12], [8, 12]], 8); }
  if (o.phones) { c.strokeStyle = INK; c.lineWidth = 32; c.beginPath(); c.arc(0, -10, 158, PI * 1.02, PI * 1.98); c.stroke(); c.strokeStyle = SPOT; c.lineWidth = 16; c.stroke(); for (const q of [-1, 1]) { rr(q * 150 - 36, -52, 72, 124, 30, SPOT, 10); rr(q * 128 - 15, -40, 30, 100, 14, INK, 0); } }
  if (o.cap) { shape([[-140, -60], [-130, -150], [0, -200], [130, -150], [140, -60], [0, -84]], { fill: INK }); shape([[-120, -66], [0, -92], [120, -66], [100, -34], [0, -56], [-100, -34]], { fill: INK, w: 6, col: '#fff' }); shape(oval(0, -138, 20, 20), { fill: SPOT, w: 5 }); }
  if (o.sweat) for (const [a, b, r] of [[-150, -100, 1], [162, -70, .8], [150, 60, .7]]) shape([[a, b - 26 * r], [a + 15 * r, b + 8 * r], [a, b + 22 * r], [a - 15 * r, b + 8 * r]], { fill: '#fff', w: 6 });
}); }
// ---- 走る・歩く人（横向き、右向き。足もとが原点） ----
function runner(x, y, s, ph, o = {}) { at(x, y, s, 0, () => { if (o.flip) c.scale(-1, 1); const run = o.walk ? 0 : 1, A = run ? .95 : .42, lean = run ? .22 : .03, hop = Math.abs(sin(ph)) * (run ? 26 : 6), cl = o.cloth || INK, hipY = -190 - hop, hx = 0, sx = hx + sin(lean) * 190, sy = hipY - 180;
  const leg = p => { const a = sin(p) * A, kb = run ? .35 + .75 * Math.max(0, cos(p)) : .15 + .35 * Math.max(0, cos(p)); const kx = hx + sin(a) * 100, ky = hipY + cos(a) * 100, fx = kx + sin(a - kb) * 100, fy = ky + cos(a - kb) * 100; limb([[hx, hipY], [kx, ky], [fx, fy]], 42, o.pants || '#fff', 7); shape([[fx - 22, fy - 16], [fx + 14, fy - 22], [fx + 54, fy + 4], [fx + 52, fy + 18], [fx - 24, fy + 18]], { fill: INK, w: 4 }); };
  const arm = p => { const a = sin(p) * (run ? 1.05 : .45), b = run ? 1.5 : .3; const ex = sx + sin(a) * 78, ey = sy + 24 + cos(a) * 78; limb([[sx, sy + 24], [ex, ey], [ex + sin(a + b) * 74, ey + cos(a + b) * 74]], 34, cl == INK ? '#fff' : cl, 7); shape(oval(ex + sin(a + b) * 86, ey + cos(a + b) * 86, 22), { w: 7 }); };
  if (!o.still) { arm(ph); leg(ph + PI); } else leg(.25);
  limb([[hx, hipY + 6], [sx, sy + 20]], 92, cl, 7); leg(o.still ? -.25 : ph); if (o.bag) { const bx = sx - 40, by2 = sy + 130; ink([[sx + 20, sy], [bx, by2]], 9); rr(bx - 60, by2, 104, 78, 10, SPOT, 8); }
  if (o.still) limb([[sx, sy + 24], [sx + 40, sy + 100], [sx + 95, sy + 70]], 34, cl == INK ? '#fff' : cl, 7); else arm(ph + PI);
  at(sx + 34, sy - 92, .82, lean * .6, () => { shape([[-90, -30], [-60, -95], [10, -108], [76, -80], [92, -16], [104, 14], [92, 26], [86, 66], [30, 98], [-30, 88], [-78, 40]], { w: 10 });
    const m = o.face || 'run'; if (m == 'run') { shape(oval(44, -10, 18, 26), { w: 6 }); dot(50, -8, 7); ink([[14, -58], [66, -36]], 13); shape([[40, 34], [84, 26], [80, 60], [46, 66]], { fill: INK, w: 5 }); } else if (m == 'calm') { ink([[30, -6], [46, 6], [64, -6]], 9); ink([[48, 46], [66, 52], [84, 40]], 8); } else { shape(oval(48, -8, 13, 22), { fill: INK, w: 3 }); ink([[52, 46], [70, 50], [84, 42]], 7); }
    ink([[-18, 0], [-32, -12], [-36, 12], [-20, 20]], 7);
    if (o.hair == 'long') { const f = run ? -40 : 0; shape([[60, -96], [0, -132], [-80, -110], [-118, -30], [-130 + f, 70], [-90 + f, 100], [-52, 30], [-34, -40], [20, -62], [74, -74]], { fill: INK, w: 6 }); } else if (o.hair == 'bald') ink([[-80, -20], [-94, 10], [-80, 36]], 20); else shape([[84, -62], [60, -120], [0, -140], [-70, -124], [-112, -60], [-96, 30], [-62, 10], [-50, -34], [0, -56], [50, -58]], { fill: INK, w: 6, straight: run, wob: 1 });
    if (run) for (const [a, b] of [[-130, -70], [-150, 0]]) shape([[a - 22, b], [a, b - 12], [a + 12, b], [a, b + 12]], { fill: '#fff', w: 6 }); });
}); }

// ---- 音符のキャラ・スピーカー ----
function noteChar(x, y, s, o = {}) { at(x, y, s, o.rot || 0, () => { const col = o.col || SPOT; ink([[62, 0], [64, -230]], 26, { flat: 1, straight: 1 }); shape([[58, -238], [140, -190], [156, -96], [120, -140], [58, -160]], { fill: INK, w: 6 }); if (o.arms !== 0) { const k = sin(t * 14 + x) * 24; ink([[-78, -4], [-124, -40 + k]], 13); ink([[70, 14], [120, -26 - k]], 13); } shape(oval(0, 0, 88, 68, 12, -.25), { fill: col, w: 11 });
  if (o.face == 'sleep') { ink([[-44, -4], [-28, 6], [-12, -4]], 8); ink([[16, -8], [32, 2], [48, -8]], 8); } else { for (const q of [-28, 30]) { shape(oval(q, -8, 13, 19), { fill: INK, w: 2 }); dot(q + 4, -15, 5, '#fff'); } if (o.face == 'evil') { ink([[-52, -40], [-14, -26]], 10); ink([[54, -44], [16, -28]], 10); } } shape([[-18, 18], [18, 16], [0, 40]], { fill: INK, w: 4 }); }); }
function speaker(x, y, s, o = {}) { at(x, y, s, o.rot || 0, () => { const k = 1 + .05 * (o.beat || 0); rr(-120, -170, 240, 340, 26, o.col || '#fff', 12); c.fillStyle = tone(.18); c.fillRect(-114, -164, 228, 328); shape(oval(0, 62, 84 * k, 84 * k), { fill: INK, w: 6 }); shape(oval(0, 62, 34 * k, 34 * k), { fill: SPOT, w: 6 }); for (const q of [-44, 44]) { if (o.wink && q > 0) ink([[q - 24, -80], [q, -96], [q + 24, -80]], 10); else { shape(oval(q, -84, 22, 30), { w: 7 }); dot(q + 4, -80, 11); } } }); }
function mini(x, y, s, col = INK, two) { at(x, y, s, sin(t * 6 + x) * .15, () => { shape(oval(0, 0, 26, 19, 10, -.3), { fill: col, w: 5 }); ink([[23, -4], [23, -90]], 9, { straight: 1, flat: 1 }); if (two) { shape(oval(74, -8, 26, 19, 10, -.3), { fill: col, w: 5 }); ink([[97, -12], [97, -98]], 9, { straight: 1, flat: 1 }); ink([[23, -88], [97, -98]], 18, { straight: 1, flat: 1 }); } else ink([[23, -88], [52, -62], [48, -36]], 10); }); }

// ---- 実行 ----
let V = null; const video = v => V = v;
async function setup(canvas, T) { c = canvas.getContext('2d'); window.T = T; await Promise.all([F1, F2, F3, F4].map(f => document.fonts.load(`40px ${f}`, 'あア漢'))); SPOT = V.spot; }
function render(time) { t = time; boil = Math.floor(t * 8); const S = T.start, D = T.dur; c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, X, Y); bg(PAPER);
  c.save(); V.draw(S, D, T.end); c.restore();
  V.caps.forEach((L, i) => { let u = 0; const tot = L.reduce((a, l) => a + l.join('').length, 0); L.forEach((l, j) => { const sp = V.split && V.split[i]; const a = S[i] + D[i] * (sp && j ? sp : u / tot); u += l.join('').length; const last = j == L.length - 1, b = last ? S[i] + D[i] + .12 : S[i] + D[i] * (sp || u / tot); if (t >= a && t < b) caption(l, a, V.capY || 1420); }); }); }
