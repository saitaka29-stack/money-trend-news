// 漫画を描く部品（Canvas 2D）。座標は 1080x1920。各動画の scene.js が window.draw(t) を定義する
const X = 1080, Y = 1920, K = '#15131a', W_ = '#ffffff';
let C, T = 0, B = 0, A = '#E8232B', EN = false, S, D, END;
const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = x => { x = clamp(x); return 1 - (1 - x) ** 3; };
const prog = (a, d = .25) => clamp((T - a) / d);
const pop = (a, d = .22) => { const x = (T - a) / d; return x < 0 ? 0 : x >= 1 ? 1 : 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2; };
const at = (i, f) => S[i] + D[i] * f;
const L = (ja, en) => EN ? en : ja;
function g(x, y, s, r, fn) { C.save(); C.translate(x, y); if (r) C.rotate(r); if (Array.isArray(s)) C.scale(s[0], s[1]); else C.scale(s, s); fn(); C.restore(); }

// ---- 線と面 ----
const _t = {};
function tone(sp = 14, r = 3.2, col = K) {
  const k = sp + '_' + r + col; if (_t[k]) return _t[k];
  const q = 3, c = document.createElement('canvas'); c.width = c.height = sp * 2 * q; const x = c.getContext('2d'); x.scale(q, q); x.fillStyle = col;
  for (const [a, b] of [[.5, .5], [1.5, 1.5]]) { x.beginPath(); x.arc(a * sp, b * sp, r, 0, 7); x.fill(); }
  const p = C.createPattern(c, 'repeat'); p.setTransform(new DOMMatrix().scale(1 / q)); return _t[k] = p;
}
function path(p, closed, smooth) {
  C.beginPath(); const n = p.length;
  if (!smooth) { p.forEach((a, i) => i ? C.lineTo(a[0], a[1]) : C.moveTo(a[0], a[1])); if (closed) C.closePath(); return; }
  C.moveTo(p[0][0], p[0][1]); const q = i => closed ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  for (let i = 0; i < (closed ? n : n - 1); i++) { const a = q(i - 1), b = q(i), c = q(i + 1), d = q(i + 2); C.bezierCurveTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1]); }
  if (closed) C.closePath();
}
// ペン線：少しゆれる＋片側が太い
function ink(p, o = {}) {
  const { w = 7, fill, tn, closed = true, smooth = true, seed = 1, j = 1.3, col = K } = o;
  p = p.map((a, i) => [a[0] + (rnd(seed + i * 3.1 + B * 7.7) - .5) * 2 * j, a[1] + (rnd(seed + i * 5.3 + B * 3.9) - .5) * 2 * j]);
  path(p, closed, smooth);
  if (fill) { C.fillStyle = fill; C.fill(); } if (tn) { C.fillStyle = tn; C.fill(); }
  if (w) { C.lineJoin = C.lineCap = 'round'; C.strokeStyle = col; C.lineWidth = w; C.stroke(); C.save(); C.translate(w * .22, w * .3); C.lineWidth = w * .75; C.stroke(); C.restore(); }
}
const circ = (x, y, rx, ry = rx, n = 10) => Array.from({ length: n }, (_, i) => [x + rx * Math.cos(i / n * 6.2832), y + ry * Math.sin(i / n * 6.2832)]);
const ell = (x, y, rx, ry, o) => ink(circ(x, y, rx, ry), o);
const box = (x, y, w, h, o) => ink([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], { smooth: false, ...o });
const ln = (p, w = 7, o = {}) => ink(p, { closed: false, w, ...o });
function dot(x, y, rx, ry = rx, col = K) { C.fillStyle = col; C.beginPath(); C.ellipse(x, y, rx, ry, 0, 0, 7); C.fill(); }
function limb(p, w, col = W_) { C.lineJoin = C.lineCap = 'round'; path(p, false, true); C.strokeStyle = K; C.lineWidth = w + 13; C.stroke(); C.strokeStyle = col; C.lineWidth = w; C.stroke(); }
function rect(x, y, w, h, f) { C.fillStyle = f; C.fillRect(x, y, w, h); }

// ---- 漫画の効果 ----
function focus(cx, cy, r, o = {}) { // 集中線
  const { n = 90, col = K, w = .018, ry = r } = o; C.fillStyle = col;
  for (let i = 0; i < n; i++) { const a = i / n * 6.2832 + rnd(i + B * 13) * .06, k = 1 + rnd(i * 2.3 + B * 5) * .5, h = w * (.4 + rnd(i * 7.1 + B)); C.beginPath(); C.moveTo(cx + Math.cos(a) * r * k, cy + Math.sin(a) * ry * k); C.lineTo(cx + Math.cos(a - h) * 2400, cy + Math.sin(a - h) * 2400); C.lineTo(cx + Math.cos(a + h) * 2400, cy + Math.sin(a + h) * 2400); C.fill(); }
}
function speed(x, y, w, h, o = {}) { // 流線
  const { n = 26, col = K, th = 7 } = o; C.fillStyle = col;
  for (let i = 0; i < n; i++) { const q = i + B * 31, yy = y + rnd(q) * h, l = w * (.25 + rnd(q * 1.7) * .7), a = x + rnd(q * 2.9) * (w - l * .5), t = th * (.3 + rnd(q * 4.1)); C.beginPath(); C.moveTo(a, yy); C.lineTo(a + l, yy - t / 2); C.lineTo(a + l, yy + t / 2); C.fill(); }
}
function half(x, y, w, h, f, st = 22, col = K) { // 網点グラデーション f(u,v)=0..1
  C.fillStyle = col; let r = 0;
  for (let b = y; b < y + h + st; b += st / 2, r++) for (let a = x + (r % 2) * st / 2; a < x + w + st; a += st) { const k = f((a - x) / w, (b - y) / h); if (k > .04) { C.beginPath(); C.arc(a, b, st * .68 * Math.sqrt(clamp(k)), 0, 7); C.fill(); } }
}
const FJ = () => EN ? 'Bangers' : 'Dela', FC = () => EN ? 'Bangers' : 'Round';
function seg(s) { return s.split(/(\[[^\]]*\])/).filter(Boolean).map(q => q[0] == '[' ? [q.slice(1, -1), 1] : [q, 0]); }
function txt(s, x, y, size, o = {}) {
  const { font = FC(), fill = K, st, sw = .16, st2, sw2 = .3, rot = 0, skew = 0, max, hi = A, al = 'c', k = 1 } = o; if (k <= 0) return;
  C.save(); C.translate(x, y); C.rotate(rot); C.transform(1, 0, skew, 1, 0, 0); C.scale(k, k); C.font = `${size}px ${font}`; C.textBaseline = 'middle'; C.textAlign = 'left';
  const P = seg(s), w = P.map(p => C.measureText(p[0]).width), tot = w.reduce((a, b) => a + b, 0); if (max && tot > max) C.scale(max / tot, max / tot);
  C.lineJoin = 'round'; const pass = f => { let q = al == 'c' ? -tot / 2 : al == 'r' ? -tot : 0; P.forEach((p, i) => { f(p, q, w[i]); q += w[i]; }); };
  if (st2) pass((p, q) => { C.strokeStyle = st2; C.lineWidth = size * sw2; C.strokeText(p[0], q, 0); });
  if (st) pass((p, q) => { C.strokeStyle = st; C.lineWidth = size * sw; C.strokeText(p[0], q, 0); });
  pass((p, q) => { C.fillStyle = p[1] ? hi : fill; C.fillText(p[0], q, 0); }); C.restore();
}
// 描き文字
const sfx = (s, x, y, size, rot, t0 = -9, o = {}) => txt(s, x + (rnd(B + size) - .5) * 5, y + (rnd(B * 3 + size) - .5) * 5, size, { font: FJ(), fill: K, st: W_, sw: .22, st2: K, sw2: .34, skew: -.18, rot, k: pop(t0, .16), ...o });
// ふきだし
function bubble(x, y, rx, ry, lines, size, o = {}) {
  const { tail, spiky, t0 = -9, fill = W_, col = K } = o, k = pop(t0); if (k <= 0) return;
  g(x, y, k, 0, () => {
    let p; if (spiky) { const n = 44; p = Array.from({ length: n }, (_, i) => { const a = i / n * 6.2832, q = i % 2 ? 1 : 1.18 + rnd(i * 3) * .16; return [Math.cos(a) * rx * q, Math.sin(a) * ry * q]; }); } else p = circ(0, 0, rx, ry, 14);
    if (tail) { const a = Math.atan2(tail[1] / ry, tail[0] / rx), e = .16, q = d => [Math.cos(d) * rx * .97, Math.sin(d) * ry * .97]; ink([q(a - e), tail, q(a + e)], { smooth: false, fill, w: 8 }); }
    ink(p, { fill, w: 8, smooth: !spiky }); if (tail) { const a = Math.atan2(tail[1] / ry, tail[0] / rx), q = (d, m) => [Math.cos(d) * rx * m, Math.sin(d) * ry * m]; path([q(a - .13, .85), q(a - .13, 1.0), q(a, 1.12), q(a + .13, 1.0), q(a + .13, .85)], true); C.fillStyle = fill; C.fill(); }
    lines.forEach((l, i) => txt(l, 0, (i - (lines.length - 1) / 2) * size * 1.12, size, { fill: col, max: rx * 1.65 }));
  });
}
// コマ：t0 に from 方向から入る
function panel(p, fn, o = {}) {
  const { t0 = -9, from = [0, 0], bg = W_, shake = 0 } = o; if (T < t0) return; const k = 1 - ease(prog(t0, .2)), q = T - t0 < .4 && t0 > -5 ? (1 - (T - t0) / .4) * 14 : 0;
  C.save(); C.translate(from[0] * k + (rnd(Math.floor(T * 24)) - .5) * (q + shake), from[1] * k + (rnd(Math.floor(T * 24) * 1.7) - .5) * (q + shake));
  C.save(); path(p, true, false); C.clip(); rect(-200, -200, X + 400, Y + 400, bg); fn(); C.restore();
  path(p, true, false); C.lineJoin = 'miter'; C.strokeStyle = K; C.lineWidth = 12; C.stroke(); C.restore();
}
const R4 = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
// 下が開いたコマが k=0→1 で上に縮む（結論の場面用）
const fold = (p, k) => p.map((a, i) => i < 2 ? a : [a[0], lerp(1890, a[1], ease(k))]);
// 字幕（ナレーション枠）
function cap(i, a, b, lines, y = 1545) {
  const s = at(i, a), e = b >= 1 ? (i < 6 ? S[i + 1] - .04 : END - .32) : at(i, b); if (T < s || T >= e) return;
  const size = EN ? 94 : 80, lh = size * 1.24, h = lines.length * lh + 44; C.font = `${size}px ${FC()}`; const w = Math.min(1000, Math.max(...lines.map(l => C.measureText(l.replace(/[\[\]]/g, '')).width)) + 80), k = .85 + .15 * pop(s, .13);
  g(540, y, k, 0, () => { rect(-w / 2 + 10, -h / 2 + 12, w, h, K); rect(-w / 2, -h / 2, w, h, W_); C.strokeStyle = K; C.lineWidth = 9; C.strokeRect(-w / 2, -h / 2, w, h); lines.forEach((l, j) => txt(l, 0, (j - (lines.length - 1) / 2) * lh + (EN ? 4 : 0), size, { max: 940, ...CAPST })); });
}
let CAPST = {};
function note(s, y = 1722) { const q = s.split('|'), h = q.length * 42 + 14; C.font = '33px Round'; const w = Math.min(1000, Math.max(...q.map(l => C.measureText(l).width)) + 36); y += (q.length - 1) * 21; rect(540 - w / 2, y - h / 2, w, h, W_); q.forEach((l, i) => txt(l, 540, y + (i - (q.length - 1) / 2) * 42, 33, { font: 'Round', max: 970 })); } // 注記（|で改行）

// ---- 顔（物キャラ共通） ----
function face(x, y, s, e = 'normal', o = {}) {
  const { lx = 0, ly = 0, gap = 48 } = o, bl = (T * .37 + x * .01) % 1 < .04;
  g(x, y, s, 0, () => {
    const eye = m => { const q = m * gap;
      if (e == 'happy') ln([[q - 22, 6], [q, -18], [q + 22, 6]], 10);
      else if (e == 'shut') ln([[q - m * 20, -16], [q + m * 14, 0], [q - m * 20, 16]], 10, { smooth: false });
      else if (e == 'shock') { ell(q, -4, 27, 32, { fill: W_, w: 7 }); dot(q, -2, 5); }
      else if (e == 'smug') { ink([[q - 26, -4], [q + 26, -4], [q + 18, 16], [q - 18, 16]], { fill: W_, w: 6 }); dot(q + 6 + lx, 5, 9); ln([[q - 28, -8 - m * 5], [q + 28, -8 + m * 5]], 11); }
      else if (e == 'dead') { ln([[q - 15, -15], [q + 15, 15]], 9); ln([[q + 15, -15], [q - 15, 15]], 9); }
      else if (bl) ln([[q - 20, 2], [q + 20, 2]], 9);
      else { dot(q + lx, ly, 19, 27); dot(q + lx - 6, ly - 10, 8, 10, W_); dot(q + lx + 7, ly + 10, 4, 5, W_); }
      if (e == 'angry') ln([[q - m * 30 * -1, -50], [q - m * 22, -32]], 11);
      if (e == 'worry') ln([[q + m * 26, -34], [q - m * 18, -50]], 9);
    }; eye(-1); eye(1);
    if (e == 'shock') { ink([[-20, 40], [0, 34], [20, 40], [16, 74], [-16, 74]], { fill: K, w: 5 }); for (let i = 0; i < 5; i++) ln([[-86 + i * 15, -92], [-86 + i * 15, -58 + (i % 2) * 14]], 4); }
    else if (e == 'happy') { ink([[-26, 28], [26, 28], [16, 60], [-16, 60]], { fill: K, w: 6 }); dot(0, 54, 11, 7, A); }
    else if (e == 'shut' || e == 'yell') { ink([[-28, 34], [28, 34], [22, 70], [-22, 70]], { fill: K, w: 6 }); dot(0, 62, 15, 8, A); }
    else if (e == 'smug') ln([[-18, 40], [4, 46], [28, 30]], 8);
    else if (e == 'angry') ln([[-20, 48], [0, 38], [20, 48]], 9);
    else if (e == 'worry' || e == 'dead') ln([[-24, 44], [-12, 36], [0, 44], [12, 36], [24, 44]], 7);
    else ln([[-14, 34], [0, 42], [14, 34]], 8);
    if (e == 'happy' || e == 'normal' || e == 'smug') for (const m of [-1, 1]) for (let i = 0; i < 3; i++) ln([[m * (gap + 26) + i * 9 - 9, 34], [m * (gap + 26) + i * 9 - 15, 48]], 4);
    if (e == 'worry' || e == 'shock' || e == 'shut' || e == 'yell') ink([[gap + 46, -66], [gap + 58, -36], [gap + 46, -24], [gap + 34, -36]], { fill: W_, w: 5 });
  });
}
// 手足：run>0 で走る
function legs(y, w, run, ph = 0) {
  for (const m of [-1, 1]) { const a = run ? Math.sin(T * 17 + ph + (m > 0 ? 3.14 : 0)) : 0, fx = m * w + a * 62, fy = y + 82 - Math.abs(a) * (a > 0 ? 34 : 8); ln([[m * w, y], [m * w + a * 20, y + 40], [fx, fy]], 13); ell(fx + (run ? 13 : m * 9), fy + 6, 27, 15, { fill: K, w: 4 }); }
}
function arms(y, w, pose, ph = 0) {
  for (const m of [-1, 1]) { let p; const q = Math.sin(T * 17 + ph + (m > 0 ? 0 : 3.14));
    if (pose == 'up') p = [[m * w, y], [m * (w + 46), y - 40], [m * (w + 58), y - 104 + Math.sin(T * 12 + m) * 8]];
    else if (pose == 'run') p = [[m * w, y], [m * (w + 34), y + 30], [m * (w + 26) + q * 46, y - 6 - q * 22]];
    else if (pose == 'hip') p = [[m * w, y], [m * (w + 52), y + 18], [m * (w + 4), y + 54]];
    else if (pose == 'cheek') p = [[m * w, y], [m * (w + 28), y + 14], [m * (w - 22), y - 20]];
    else p = [[m * w, y], [m * (w + 30), y + 30], [m * (w + 40), y + 66]];
    ln(p, 13); ell(p[2][0], p[2][1], 17, 17, { fill: W_, w: 7 }); }
}
// 値札
function ptag(s, x, y, w, o = {}) {
  const { rot = 0, col = K, fill = W_, size = w * .27, k = 1, off } = o; if (k <= 0) return;
  g(x, y, k, rot, () => { const h = w * .46; ink([[-w / 2, -h / 2], [w * .36, -h / 2], [w / 2, 0], [w * .36, h / 2], [-w / 2, h / 2]], { smooth: false, fill, w: 8 }); ell(w * .37, 0, 9, 9, { fill: W_, w: 5 }); txt(s, -w * .07, 3, size, { fill: col, max: w * .74 }); if (off) ln([[-w * .44, 6], [w * .3, -6]], 10, { col: A }); });
}
function bread(x, y, s, o = {}) {
  const { e = 'normal', run = 0, arm = 'down', rot = 0, ph = 0, tag, tagc, tk = 1, lx = 0, sq = 0, glasses } = o, b = run ? Math.abs(Math.sin(T * 17 + ph)) * 20 : Math.sin(T * 5 + ph) * 3;
  g(x, y - b * s, [s * (1 + sq), s * (1 - sq)], rot, () => {
    legs(130, 52, run, ph);
    const sh = k => [[-118 * k, 138 * k], [-122 * k, 20 * k], [-150 * k, -30 * k], [-146 * k, -98 * k], [-84 * k, -142 * k], [0, -148 * k], [84 * k, -142 * k], [146 * k, -98 * k], [150 * k, -30 * k], [122 * k, 20 * k], [118 * k, 138 * k], [0, 143 * k]];
    g(26, -8, 1, 0, () => ink(sh(1), { fill: K, w: 8 })); ink(sh(1), { fill: W_, tn: tone(11, 3.6), w: 10 }); ink(sh(.86), { fill: W_, w: 4 });
    arms(34, 124, arm, ph); face(0, -28, 1.12, e, { lx });
    if (glasses) { for (const m of [-1, 1]) ink([[m * 54 - 42, -52], [m * 54 + 42, -52], [m * 54 + 32, -4], [m * 54 - 32, -4]], { fill: K, w: 6 }); ln([[-20, -44], [20, -44]], 9); for (const m of [-1, 1]) ln([[m * 54 - 16, -40], [m * 54 - 26, -18]], 6, { col: W_ }); }
    if (tag) ptag(tag, 0, 92, 220, { rot: -.05, col: tagc || K, k: tk, size: 62 });
  });
}
// その他の食品キャラ
function food(kind, x, y, s, o = {}) {
  const { e = 'normal', arm = 'down', ph = 0, run = 0 } = o, b = run ? Math.abs(Math.sin(T * 15 + ph)) * 26 : 0;
  g(x, y - b * s, s, 0, () => {
    legs(118, 40, run, ph);
    if (kind == 'can') { ink([[-92, -110], [92, -110], [92, 124], [-92, 124]], { smooth: false, fill: W_, w: 10 }); box(-92, -62, 184, 138, { fill: W_, tn: tone(12, 2.6), w: 6 }); ell(0, -112, 92, 24, { fill: W_, w: 9 }); ell(0, -114, 30, 8, { w: 5 }); }
    else if (kind == 'cheese') { ink([[-140, 118], [-140, -10], [130, -110], [140, 118]], { smooth: false, fill: W_, w: 10 }); ln([[-140, -10], [138, -10]], 7); for (const [a, c, r] of [[-96, 76, 18], [96, 66, 22], [92, -48, 14]]) ell(a, c, r, r, { fill: K, w: 3 }); }
    else if (kind == 'bottle') { ink([[-36, -186], [36, -186], [36, -128], [86, -70], [86, 124], [-86, 124], [-86, -70], [-36, -128]], { smooth: false, fill: W_, w: 10 }); box(-42, -212, 84, 32, { fill: A, w: 8 }); box(-86, 70, 172, 40, { fill: K, w: 4 }); }
    else if (kind == 'cup') { ink([[-112, -110], [112, -110], [84, 124], [-84, 124]], { smooth: false, fill: W_, w: 10 }); ink([[-107, -70], [107, -70], [102, -40], [-102, -40]], { smooth: false, fill: A, w: 6 }); ell(0, -112, 118, 22, { fill: W_, w: 9 }); }
    else { ink([[-96, -118], [96, -118], [106, 124], [-106, 124]], { smooth: false, fill: W_, tn: tone(12, 2), w: 10 }); ln(Array.from({ length: 9 }, (_, i) => [-96 + i * 24, -118 + (i % 2) * 14]), 8, { smooth: false }); }
    arms(34, 94, arm, ph); face(0, 10, .9, e, { gap: 40 });
  });
}
// 値札くん
function tagkun(x, y, s, o = {}) {
  const { e = 'normal', arm = 'down', price = '$3.99', col = K, rot = 0, coat, hat, run = 0, sq = 0, nolegs } = o;
  g(x, y + Math.sin(T * 5) * 3, [s * (1 + sq), s * (1 - sq)], rot, () => {
    if (!nolegs) legs(170, 50, run);
    ln([[0, -190], [-20, -240], [24, -270], [44, -230], [4, -188]], 7);
    const p = [[-70, -200], [70, -200], [134, -126], [134, 172], [-134, 172], [-134, -126]]; g(18, 8, 1, 0, () => ink(p, { smooth: false, fill: K, w: 8 })); ink(p, { smooth: false, fill: W_, w: 11 }); ell(0, -164, 17, 17, { fill: K, w: 6 });
    if (coat) { ink([[-134, 60], [-20, 60], [-44, 172], [-134, 172]], { smooth: false, fill: W_, tn: tone(12, 2.2), w: 8 }); ink([[134, 60], [20, 60], [44, 172], [134, 172]], { smooth: false, fill: W_, tn: tone(12, 2.2), w: 8 }); }
    arms(40, 134, arm); face(0, -52, 1.25, e); box(-112, 66, 224, 88, { fill: W_, w: 7 }); txt(price, 0, 114, 74, { fill: col, max: 205, font: 'Bangers' });
    if (hat == 'pro') { ink([[-120, -196], [0, -250], [120, -196], [0, -150]], { smooth: false, fill: K, w: 6 }); ln([[90, -196], [100, -140]], 7); }
    if (hat == 'cap') { ink([[-92, -186], [-70, -258], [60, -262], [92, -190]], { fill: A, w: 9 }); ln([[88, -190], [160, -178]], 18); }
    if (hat == 'top') { box(-66, -300, 132, 104, { fill: K, w: 6 }); box(-66, -228, 132, 22, { fill: A, w: 3 }); ln([[-104, -194], [104, -194]], 20); }
  });
}
// ---- 人 ----  hair: long / spiky / bun / short
function person(x, y, s, o = {}) {
  const { e = 'normal', hair = 'long', dark = 1, tn, arm = 'down', rot = 0, look = 0, glasses, cloth = 'plain', hold, ph = 0 } = o, HF = dark ? K : W_, HT = dark ? null : (tn || tone(12, 3.4));
  g(x, y + Math.sin(T * 4 + ph) * 3, s, rot, () => {
    if (hair == 'long') ink([[-128, -30], [-104, -132], [0, -168], [104, -132], [128, -30], [142, 92], [118, 190], [40, 160], [-40, 160], [-118, 190], [-142, 92]], { fill: HF, tn: HT, w: 8 });
    if (hair == 'bun') { ell(0, -172, 54, 48, { fill: HF, tn: HT, w: 8 }); }
    // 体
    ink([[-34, 100], [34, 100], [36, 160], [-36, 160]], { smooth: false, fill: W_, tn: tone(11, 2.2), w: 7 });
    const body = [[-40, 142], [-120, 168], [-160, 230], [-172, 900], [172, 900], [160, 230], [120, 168], [40, 142], [0, 176]];
    ink(body, { fill: W_, tn: cloth == 'tone' ? tone(13, 3) : null, w: 10 }); if (cloth == 'suit') { ink([[-40, 142], [-150, 200], [-172, 900], [-10, 900], [0, 300]], { fill: K, w: 6 }); ink([[40, 142], [150, 200], [172, 900], [10, 900], [0, 300]], { fill: K, w: 6 }); ink([[-12, 178], [12, 178], [18, 270], [0, 300], [-18, 270]], { smooth: false, fill: A, w: 5 }); }
    if (cloth == 'apron') { ink([[-84, 210], [84, 210], [120, 900], [-120, 900]], { smooth: false, fill: A, w: 8 }); ln([[-84, 210], [-60, 150]], 9); ln([[84, 210], [60, 150]], 9); }
    if (cloth == 'hood') { ln([[-46, 150], [0, 196], [46, 150]], 9); ln([[-20, 186], [-22, 250]], 6); ln([[20, 186], [22, 250]], 6); }
    // 頭
    for (const m of [-1, 1]) ell(m * 108, 6, 17, 25, { fill: W_, w: 7 });
    ink([[-106, -40], [-103, 28], [-72, 86], [-22, 120], [22, 120], [72, 86], [103, 28], [106, -40], [70, -118], [-70, -118]], { fill: W_, w: 9 });
    const l = look * 12;
    for (const m of [-1, 1]) { const q = m * 48 + l * .8;
      if (e == 'happy') ln([[q - 28, 18], [q, -14], [q + 28, 18]], 11);
      else if (e == 'shock') { ell(q, 6, 34, 38, { fill: W_, w: 8 }); dot(q + l * .3, 8, 6); ln([[q - 26, -52], [q, -64], [q + 26, -54]], 8); }
      else if (glasses) { ell(q, 8, 36, 32, { fill: W_, w: 9 }); if (glasses == 'shine') { ink([[q - 20, 26], [q + 6, -18], [q + 20, -14], [q - 4, 30]], { smooth: false, fill: W_, tn: tone(8, 2), w: 0 }); } else dot(q + l, 10, 9, 13); ln([[q - 28 * m * -1, -46], [q - m * 24, -34]], 10); }
      else { ln([[q - 30, -4], [q - 14, -26], [q + 14, -28], [q + 30, -6]], 12); ell(q + l, 10, 20, 29, { fill: K, w: 3 }); dot(q + l - 7, 0, 8, 10, W_); dot(q + l + 7, 20, 5, 6, W_); ln([[q - 14, 42], [q + 14, 42]], 4);
        if (e == 'angry') ln([[q + m * 32, -58], [q - m * 22, -36]], 13); else if (e == 'worry') ln([[q + m * 28, -40], [q - m * 20, -60]], 9); else ln([[q - 26, -48], [q, -58], [q + 26, -50]], 8); }
    }
    if (glasses) ln([[-12 + l, 4], [12 + l, 4]], 8); ln([[l * 1.5 + 2, 44], [l * 1.5 - 7, 56], [l * 1.5 + 2, 58]], 5);
    const mx = l;
    if (e == 'happy') { ink([[mx - 34, 70], [mx + 34, 70], [mx + 20, 104], [mx - 20, 104]], { fill: K, w: 6 }); dot(mx, 98, 16, 8, A); }
    else if (e == 'shock') { ell(mx, 88, 17, 22, { fill: K, w: 5 }); for (let i = 0; i < 6; i++) ln([[-92 + i * 13, -58], [-92 + i * 13, -16 + (i % 2) * 16]], 4); }
    else if (e == 'angry') { ink([[mx - 15, 68], [mx + 15, 68], [mx + 34, 102], [mx, 95], [mx - 34, 102]], { smooth: false, fill: K, w: 6 }); g(74, -84, 1, 0, () => { for (const a of [0, 1.57, 3.14, 4.71]) g(0, 0, 1, a, () => ln([[7, 24], [9, 9], [24, 7]], 8, { col: A })); }); }
    else if (e == 'smug') ln([[mx - 22, 82], [mx + 6, 88], [mx + 34, 70]], 8); else if (e == 'worry') ln([[mx - 18, 88], [mx, 78], [mx + 18, 88]], 8); else ln([[mx - 18, 80], [mx, 88], [mx + 18, 80]], 8);
    if (e == 'happy') for (const m of [-1, 1]) for (let i = 0; i < 3; i++) ln([[m * 78 + i * 10 - 10, 46], [m * 78 + i * 10 - 17, 62]], 4);
    // 前髪
    if (hair == 'spiky') ink([[-118, 6], [-136, -56], [-168, -78], [-126, -104], [-140, -156], [-84, -148], [-66, -204], [-18, -168], [28, -214], [54, -160], [114, -176], [108, -124], [158, -112], [128, -64], [120, 6], [98, -34], [84, -62], [60, -30], [36, -70], [4, -26], [-22, -72], [-52, -30], [-76, -64], [-98, -32]], { smooth: false, fill: HF, tn: HT, w: 8 });
    else if (hair == 'short') ink([[-114, 20], [-126, -60], [-92, -138], [0, -164], [92, -138], [126, -60], [114, 20], [100, -40], [60, -78], [-10, -84], [-70, -62], [-100, -30]], { fill: HF, tn: HT, w: 8 });
    else ink([[-118, 44], [-130, -50], [-92, -136], [0, -164], [92, -136], [130, -50], [118, 44], [100, -8], [92, -52], [66, -20], [44, -66], [10, -22], [-16, -70], [-46, -22], [-70, -60], [-96, -10]], { smooth: false, fill: HF, tn: HT, w: 8 });
    if (dark) ln([[-74, -112], [-30, -130], [20, -130]], 9, { col: W_ });
    if (e == 'worry' || e == 'shock') ink([[116, -70], [132, -34], [116, -18], [100, -34]], { fill: W_, w: 6 });
    // 腕
    const cw = cloth == 'suit' ? K : W_; const hand = (a, b) => ell(a, b, 32, 30, { fill: W_, w: 9 });
    if (arm == 'up') for (const m of [-1, 1]) { const w = Math.sin(T * 13 + m) * 12; limb([[m * 140, 230], [m * 214, 150], [m * 218 + w, 0]], 56, cw); hand(m * 218 + w, -34); for (let i = -1; i < 2; i++) ln([[m * 218 + w + i * 16, -44], [m * 218 + w + i * 24, -84]], 13); }
    if (arm == 'head') for (const m of [-1, 1]) { limb([[m * 140, 240], [m * 210, 180], [m * 128, 78]], 56, cw); hand(m * 112, 58); }
    if (arm == 'phone') { limb([[140, 250], [196, 330], [110, 340]], 56, cw); if (hold) hold(); hand(104, 330); }
    if (arm == 'point') { limb([[140, 240], [230, 220], [300, 150]], 56, cw); hand(312, 130); ln([[318, 116], [348, 66]], 20); }
    if (arm == 'cross') { limb([[-140, 250], [-120, 350], [90, 330]], 56, cw); limb([[140, 250], [120, 370], [-90, 350]], 56, cw); }
  });
}
