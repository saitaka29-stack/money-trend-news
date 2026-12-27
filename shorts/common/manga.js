// 漫画エンジン：ペン線・スクリーントーン・集中線・吹き出し・縦書き・コマ割りを Canvas で描く。
// 物語は NN/story.js に書く（PAGES と SFX を定義）。render.js が render(t) を1コマずつ呼ぶ。
const X = 1080, Y = 1920, INK = '#17131c', PAPER = '#fffdf5', WH = '#ffffff';
let c, now = 0, boil = 0, sid = 0, S, D, END;
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const noise = x => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return (hash(i) * (1 - u) + hash(i + 1) * u) * 2 - 1; };
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
const pr = (t, a, d = .3) => cl((t - a) / d), eo = x => 1 - (1 - x) ** 3, eio = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2;
const pop = (t, a, d = .28) => { const x = pr(t, a, d); return x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
const at = (x, y, o, f) => { c.save(); c.translate(x, y); if (o.r) c.rotate(o.r); c.scale((o.s ?? 1) * (o.sx ?? 1), (o.s ?? 1) * (o.sy ?? 1)); if (o.a != null) c.globalAlpha *= o.a; if ((o.s ?? 1) > .01) f(); c.restore(); };
const shake = (t, a, amp = 18, d = .35) => { const k = t < a ? 0 : cl(1 - (t - a) / d) ** 2 * amp; return [k * Math.sin(t * 91), k * Math.cos(t * 77)]; };

// ---- 形（点の列）
const ell = (x, y, rx, ry = rx, n = 36, a0 = 0, a1 = Math.PI * 2) => Array.from({ length: n + (a1 - a0 < 6.28 ? 1 : 0) }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [x + rx * Math.cos(a), y + ry * Math.sin(a)]; });
const seg = (p, closed = true, step = 26) => { const r = []; for (let i = 0; i < p.length - (closed ? 0 : 1); i++) { const a = p[i], b = p[(i + 1) % p.length], n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / step)); for (let k = 0; k < n; k++) r.push([lerp(a[0], b[0], k / n), lerp(a[1], b[1], k / n)]); } if (!closed) r.push(p[p.length - 1]); return r; };
const rr = (x, y, w, h, r = 20) => { const q = Math.PI / 2, k = (cx, cy, a) => ell(cx, cy, r, r, 5, a, a + q); return seg([...k(x + w - r, y + r, -q), ...k(x + w - r, y + h - r, 0), ...k(x + r, y + h - r, q), ...k(x + r, y + r, 2 * q)]); };
const bez = (a, b, d, e, n = 14) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [0, 1].map(k => u ** 3 * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * d[k] + t ** 3 * e[k]); });
const smooth = p => { const r = [], n = p.length, g = i => p[(i + n) % n]; for (let i = 0; i < n; i++) for (let k = 0; k < 6; k++) { const t = k / 6, [a, b, d, e] = [g(i - 1), g(i), g(i + 1), g(i + 2)]; r.push([0, 1].map(j => .5 * (2 * b[j] + (d[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * t * t + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * t ** 3))); } return r; };
const path = (p, closed = true) => { const q = new Path2D(); p.forEach((v, i) => i ? q.lineTo(...v) : q.moveTo(...v)); if (closed) q.closePath(); return q; };

// ---- ペン線：少し揺れて、太さに強弱がつく
function ink(p, o = {}) {
  const id = o.id ?? ++sid * 7.3, lw = o.lw ?? 8, w = o.wob ?? 1.8, cls = o.closed ?? !!o.fill, n = p.length;
  const q = p.map((v, i) => { const e = cls ? Math.sin(Math.PI * i / n) : 1; return [v[0] + noise(id + i * .33 + boil * 17) * w * e, v[1] + noise(id + 50 + i * .33 + boil * 17) * w * e]; });
  if (o.fill || o.tone) { const P = path(q); if (o.fill) { c.fillStyle = o.fill; c.fill(P); } if (o.tone) tone(P, ...o.tone); if (o.shade) { c.save(); c.clip(P); c.translate(...o.shade); const z = new Path2D(); z.rect(-3e3, -3e3, 6e3, 6e3); z.addPath(P); tone(z, o.stone ?? 'rgba(23,19,28,.5)', 12, 3.4, 'evenodd'); c.restore(); } }
  if (!lw) return; c.strokeStyle = o.col ?? INK; c.lineCap = c.lineJoin = 'round';
  if (o.flat) { c.lineWidth = lw; c.stroke(path(q, cls)); return; }
  for (let i = 0; i < n - (cls ? 0 : 1); i++) { const a = q[i], b = q[(i + 1) % n]; c.lineWidth = lw * (.95 + .42 * noise(id + i * .16)) * (cls || o.even ? 1 : .55 + .6 * Math.sin(Math.PI * (i + .5) / n)); c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.stroke(); }
}
const line = (a, b, lw = 8, o = {}) => ink(seg([a, b], false), { lw, ...o });
// ---- スクリーントーン
const _pt = {};
function dots(col, sp, r) { const k = col + sp + '_' + r; if (_pt[k]) return _pt[k]; const m = document.createElement('canvas'), z = 4; m.width = m.height = sp * z; const g = m.getContext('2d'); g.fillStyle = col; for (const [x, y] of [[0, 0], [sp, 0], [0, sp], [sp, sp], [sp / 2, sp / 2]]) { g.beginPath(); g.arc(x * z, y * z, r * z, 0, 7); g.fill(); } const p = c.createPattern(m, 'repeat'); p.setTransform(new DOMMatrix().scale(1 / z)); return _pt[k] = p; }
function tone(P, col = 'rgba(23,19,28,.55)', sp = 14, r = 3.4, rule = 'nonzero') { c.fillStyle = dots(col, sp, r); c.fill(P, rule); }
function grad(y0, y1, col = INK, sp = 22, max = .62) { // 上下にだんだん濃くなる点
  c.fillStyle = col; const n = Math.ceil(Math.abs(y1 - y0) / sp) * 2, dir = Math.sign(y1 - y0); c.beginPath();
  for (let j = 0; j <= n; j++) { const y = y0 + dir * j * sp / 2, r = sp * max * j / n; for (let x = (j % 2) * sp / 2; x < X + sp; x += sp) { c.moveTo(x + r, y); c.arc(x, y, r, 0, 7); } } c.fill(); }
const flood = col => { c.fillStyle = col; c.fillRect(-300, -300, X + 600, Y + 600); };
// ---- 集中線・流線
function focus(cx, cy, r0, o = {}) { const n = o.n ?? 90, sd = (o.seed ?? 3) + (o.still ? 0 : Math.floor(now * 12) % 4 * 100); c.fillStyle = o.col ?? INK; c.beginPath();
  for (let i = 0; i < n; i++) { const a = (i + hash(sd + i) * .9) / n * 6.283, w = (.004 + hash(sd + i * 3) ** 2 * .03) * (o.w ?? 1), r = r0 * (1 + hash(sd + i * 7) * .55), e = o.ey ?? 1.25; c.moveTo(cx + r * Math.cos(a), cy + r * e * Math.sin(a)); c.lineTo(cx + 2200 * Math.cos(a - w), cy + 2200 * Math.sin(a - w)); c.lineTo(cx + 2200 * Math.cos(a + w), cy + 2200 * Math.sin(a + w)); } c.fill(); }
function rays(cx, cy, a, b, n = 18, spin = .15) { flood(a); c.fillStyle = b; c.beginPath(); for (let i = 0; i < n; i++) { const t = i / n * 6.283 + now * spin, w = 3.1416 / n; c.moveTo(cx, cy); c.lineTo(cx + 2400 * Math.cos(t), cy + 2400 * Math.sin(t)); c.lineTo(cx + 2400 * Math.cos(t + w), cy + 2400 * Math.sin(t + w)); } c.fill(); }
function speed(y0, y1, o = {}) { const n = o.n ?? 40, sd = Math.floor(now * 14) % 6 * 50; c.fillStyle = o.col ?? INK; c.beginPath(); for (let i = 0; i < n; i++) { const y = lerp(y0, y1, hash(i + sd)), x = hash(i * 3 + sd) * X * 1.2 - 200, l = 200 + hash(i * 5 + sd) * 700, h = 2 + hash(i * 9 + sd) * (o.h ?? 7); c.moveTo(x, y); c.lineTo(x + l, y - h / 2); c.lineTo(x + l, y + h / 2); } c.fill(); }
// ---- 文字
const F = { b: 'MP', s: 'DG', r: 'RG' };
const wid = (s, z, f = 'b') => { c.font = `${z}px ${F[f]}`; return c.measureText(s).width; };
function txt(s, x, y, z, o = {}) { c.font = `${z}px ${F[o.f ?? 'b']}`; c.textAlign = o.al ?? 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const L = s.split('\n'), lh = z * (o.lh ?? 1.2);
  L.forEach((l, i) => { const yy = y + (i - (L.length - 1) / 2) * lh; if (o.out) { c.strokeStyle = o.out; c.lineWidth = o.ow ?? z * .22; c.strokeText(l, x, yy); } c.fillStyle = o.col ?? INK; c.fillText(l, x, yy); }); }
function vtxt(s, x, y, z, o = {}) { const L = s.split('\n'), lw = z * 1.28, m = Math.max(...L.map(l => [...l].length)); c.font = `${z}px ${F[o.f ?? 'b']}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = o.col ?? INK;
  L.forEach((l, i) => { const cx = x + ((L.length - 1) / 2 - i) * lw; let yy = y - m * z * 1.06 / 2 + z * .53; for (const ch of [...l]) { c.save(); c.translate(cx, yy); if ('ー〜…（）「」'.includes(ch)) { c.rotate(Math.PI / 2); if (ch === 'ー' || ch === '〜') c.scale(1, -1); } else if ('、。'.includes(ch)) c.translate(z * .55, -z * .5); else if ('ゃゅょっャュョッ'.includes(ch)) c.translate(z * .1, -z * .08); c.fillText(ch, 0, 0); c.restore(); yy += z * 1.06; } }); }
// 描き文字（ドンッ など）
function sfx(s, x, y, z, k, o = {}) { if (k <= 0) return; let w = wid(s, z, o.f ?? 's') + z * .45; if (w > 960) { z *= 960 / w; w = 960; } x = cl(x, 58 + w / 2, 1022 - w / 2); at(x, y, { s: k, r: o.r ?? -.1 }, () => { c.transform(1, o.sk ?? -.08, -.12, 1, 0, 0); const f = o.f ?? 's'; txt(s, z * .06, z * .08, z, { f, col: INK, out: INK, ow: z * .34 }); txt(s, 0, 0, z, { f, col: INK, out: o.edge ?? WH, ow: z * .3 }); txt(s, 0, 0, z, { f, col: o.col ?? '#ff3b30', out: INK, ow: z * .1 }); txt(s, 0, 0, z, { f, col: o.col ?? '#ff3b30' }); }); }
// 吹き出し。type: round / burst / think
function bubble(x, y, w, h, s, k, o = {}) { if (k <= 0) return; const z = o.z ?? 60; at(x, y, { s: k }, () => { let p; const ty = o.type ?? 'round';
  if (ty === 'burst') { p = []; const n = 26; for (let i = 0; i < n * 2; i++) { const a = i / n / 2 * 6.283, r = i % 2 ? .84 : 1.1 + hash(i + 5) * .2; p.push([w / 2 * r * Math.cos(a), h / 2 * r * Math.sin(a)]); } }
  else { p = ell(0, 0, w / 2, h / 2, 60).map(([a, b]) => { const e = 2.5, A = Math.atan2(b / h, a / w), C = Math.cos(A), N = Math.sin(A); return [Math.sign(C) * Math.abs(C) ** (2 / e) * w / 2, Math.sign(N) * Math.abs(N) ** (2 / e) * h / 2]; });
    if (o.tail && ty === 'round') { const a = Math.atan2(o.tail[1] / h, o.tail[0] / w); let b = 0, m = 9; p.forEach((v, i) => { let d = Math.abs(Math.atan2(v[1] / h, v[0] / w) - a); d = Math.min(d, 6.283 - d); if (d < m) { m = d; b = i; } }); p[b] = o.tail; const q = []; p.forEach((v, i) => q.push(v)); p = seg(q, true, 30); } }
  ink(p, { fill: o.fill ?? WH, lw: 8, closed: true, wob: 1, id: x + y });
  if (ty === 'think' && o.tail) for (const [k, r] of [[.72, 24], [1, 13]]) ink(ell(o.tail[0] * k, o.tail[1] * k, r), { fill: WH, lw: 7 });
  (o.h ? txt : vtxt)(s, 0, 0, z, { f: o.f, col: o.col }); }); }
// 札（白フチつきラベル）
function tag(s, x, y, z, k = 1, o = {}) { if (k <= 0) return; at(x, y, { s: k, r: o.r ?? 0 }, () => { const w = wid(s, z, o.f) + z * .8, h = z * 1.5; ink(rr(-w / 2 + 7, -h / 2 + 9, w, h, 10), { fill: INK, lw: 0 }); ink(rr(-w / 2, -h / 2, w, h, 10), { fill: o.bg ?? WH, lw: 7, wob: 1 }); txt(s, 0, z * .03, z, { col: o.col ?? INK, f: o.f }); }); }
const spark = (x, y, r, col = WH) => ink([[0, -1], [.18, -.18], [1, 0], [.18, .18], [0, 1], [-.18, .18], [-1, 0], [-.18, -.18]].map(([a, b]) => [x + a * r, y + b * r]), { fill: col, lw: 5, wob: 0 });
const drop = (x, y, r, a = 0) => at(x, y, { r: a, s: r }, () => ink(smooth([[0, -1.3], [.45, -.2], [.62, .5], [0, 1], [-.62, .5], [-.45, -.2]]), { fill: '#bfe9ff', lw: 5 / r, wob: 0 }));
const heart = (x, y, r, col) => at(x, y, { s: r }, () => ink([...bez([0, .9], [-1.5, -.1], [-.9, -1.3], [0, -.45]), ...bez([0, -.45], [.9, -1.3], [1.5, -.1], [0, .9])], { fill: col, lw: 7 / r, wob: 0 }));

// ---- 顔と手足
function face(x, y, s, eye = 'dot', mouth = 'smile', o = {}) { at(x, y, { s }, () => { const lx = (o.lx ?? 0) * 8, ly = (o.ly ?? 0) * 8, bl = eye === 'dot' && (now + (o.b ?? 0)) % 2.9 < .11;
  for (const m of [-1, 1]) at(m * 46, 0, { sx: m }, () => { const e = bl ? 'close' : eye;
    if (e === 'dot' || e === 'star' || e === 'heart') { if (e === 'heart') heart(0, 0, 27, '#ff3b6b'); else { ink(ell(0, 0, 19, 28), { fill: INK, lw: 2, wob: 0 }); c.fillStyle = WH; if (e === 'star') { c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * .6283 - 1.571, r = i % 2 ? 7 : 17; c.lineTo(r * Math.cos(a), r * Math.sin(a) - 2); } c.fill(); } else { c.beginPath(); c.arc((lx - 5) * m, -10 + ly, 8.5, 0, 7); c.arc((lx + 6) * m, 10 + ly, 4, 0, 7); c.fill(); } } }
    if (e === 'happy') ink(ell(0, 12, 24, 26, 10, Math.PI, 6.283), { lw: 11, even: 1 });
    if (e === 'close') line([-20, 2], [20, 2], 10, { even: 1 });
    if (e === 'tight') ink([[20, -20], [-14, 2], [20, 22]].reverse(), { lw: 11, even: 1 });
    if (e === 'shock') { ink(ell(0, 0, 35, 40), { fill: WH, lw: 8 }); ink(ell(m * lx, ly, 7), { fill: INK, lw: 0 }); }
    if (e === 'white') { ink(ell(0, 0, 33, 36), { fill: WH, lw: 8 }); }
    if (e === 'smirk') { ink(ell(0, 6, 21, 21, 14, 0, Math.PI), { fill: INK, lw: 2, wob: 0 }); line([-28, 4], [28, 4], 9, { even: 1 }); c.fillStyle = WH; c.beginPath(); c.arc(-6 * m, 13, 5, 0, 7); c.fill(); }
    if (e === 'cry') { ink(ell(0, -6, 22, 18, 10, 0, Math.PI), { lw: 10, even: 1 }); ink(rr(-11, 14, 22, 62, 9), { fill: '#bfe9ff', lw: 5 }); }
    const b = o.brow; if (b === 'up') line([-20, -52], [18, -60], 10); if (b === 'angry') line([-24, -36], [22, -56], 12); if (b === 'sad') line([-24, -62], [20, -44], 10);
    if (o.blush) { c.fillStyle = 'rgba(255,90,110,.45)'; c.beginPath(); c.ellipse(36, 38, 22, 12, 0, 0, 7); c.fill(); for (const k of [24, 36, 48]) line([k + 4, 32], [k - 4, 44], 4); } });
  const M = (p, f) => ink(p, { fill: f, lw: 8, closed: true });
  if (mouth === 'smile') ink(ell(0, 26, 22, 18, 10, .25, 2.9), { lw: 9, even: 1 });
  if (mouth === 'open' || mouth === 'talk') { const h = mouth === 'talk' ? 10 + 22 * Math.abs(Math.sin(now * 13)) : 34; M([...ell(0, 28, 29, h, 14, 0, Math.PI)], '#d8304a'); if (h > 24) ink(ell(0, 28 + h * .72, 14, h * .22), { fill: '#ff8f9c', lw: 0 }); }
  if (mouth === 'scream') { M(ell(0, 84, 38, 44), '#d8304a'); ink(ell(0, 108, 22, 14), { fill: '#ff8f9c', lw: 0 }); }
  if (mouth === 'wavy') ink(Array.from({ length: 21 }, (_, i) => [-34 + i * 3.4, 42 + 7 * Math.sin(i * .95)]), { lw: 9, even: 1 });
  if (mouth === 'o') M(ell(0, 42, 13, 16), '#d8304a'); if (mouth === 'flat') line([-20, 42], [20, 42], 9, { even: 1 });
  if (mouth === 'grin') { M([...ell(0, 24, 40, 32, 14, 0, Math.PI)], WH); line([-32, 38], [32, 38], 4); for (const k of [-14, 14]) line([k, 24], [k, 50], 4); }
  if (mouth === 'smirk') ink(bez([-24, 40], [-5, 52], [14, 46], [30, 26]), { lw: 10, even: 1 });
}); }
const limb = (a, b, bend = 30, lw = 17) => { const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, n = [-(b[1] - a[1]) / l * bend, (b[0] - a[0]) / l * bend]; ink(bez(a, [mx + n[0], my + n[1]], [mx + n[0], my + n[1]], b), { lw, even: 1, wob: 1 }); };
function hand(x, y, r = 25, k = '') { at(x, y, { s: r / 25 }, () => { if (k === 'thumb') ink(rr(-9, -48, 19, 42, 9), { fill: WH, lw: 7 }); if (k === 'open') for (const a of [-.9, -.3, .3, .9]) at(0, 0, { r: a }, () => ink(rr(-8, -46, 16, 34, 7), { fill: WH, lw: 6 })); if (k === 'point') ink(rr(16, -10, 46, 18, 9), { fill: WH, lw: 6 }); ink(ell(0, 0, 25), { fill: WH, lw: 7 }); }); }
function legs(x, y, g, h, run = 0) { for (const m of [-1, 1]) { const q = run ? Math.sin(now * 22) * m : 0, fx = x + m * g + q * 42, fy = y + h - Math.max(0, q) * 24; limb([x + m * g, y], [fx, fy], run ? 12 * m : 0, 17); ink(ell(fx + 9, fy + 6, 32, 17), { fill: INK, lw: 4 }); } }
const arms = (L, R, kl = '', kr = '', r = 25) => { limb(L[0], L[1], L[2] ?? 30); limb(R[0], R[1], R[2] ?? -30); hand(...L[1], r, kl); hand(...R[1], r, kr); };

// ---- 人（二頭身）。o: hair boy/bob/man, col 服, eye, mouth, al/ar 手の位置
function person(x, y, s, o = {}) { at(x, y, { s, sx: o.flip ? -1 : 1, r: o.r ?? 0 }, () => { const sk = '#ffe9d6', col = o.col ?? '#ffd21f', hc = o.hc ?? INK;
  if (!o.noleg) legs(0, 330, 42, 110, o.run); ink(smooth([[-70, 120], [70, 120], [104, 345], [0, 356], [-104, 345]]), { fill: col, shade: [-26, -8] });
  const L = o.al ?? [-150, 290], R = o.ar ?? [150, 290]; for (const [m, p, k] of [[-1, L, o.kl], [1, R, o.kr]]) { limb([m * 76, 170], p, m * (o.bend ?? 26), 40); ink(bez([m * 76, 170], [m * 76, 170], p, p), { lw: 0 }); const mid = [(m * 76 + p[0]) / 2, (170 + p[1]) / 2]; hand(...p, 30, k); }
  if (o.hair === 'bob') ink(smooth([[0, -165], [118, -120], [158, 0], [150, 120], [90, 136], [-90, 136], [-150, 120], [-158, 0], [-118, -120]]), { fill: hc });
  ink(smooth([[0, -128], [100, -92], [132, 10], [92, 104], [0, 130], [-92, 104], [-132, 10], [-100, -92]]), { fill: sk, shade: [-20, -10], stone: 'rgba(224,120,80,.55)' });
  if (o.hair !== 'bob') for (const m of [-1, 1]) ink(ell(m * 134, 24, 20, 28), { fill: sk, lw: 7 });
  if (o.gloom) { for (let i = 0; i < 9; i++) line([-90 + i * 22, -70], [-90 + i * 22, -20 + hash(i) * 30], 5, { col: '#5a5f8c' }); }
  face(0, 26, 1.02, o.eye, o.mouth, { lx: o.lx, ly: o.ly, brow: o.brow, blush: o.blush, b: x });
  const H = { boy: [[-138, 10], [-150, -80], [-196, -100], [-130, -140], [-140, -200], [-60, -172], [-20, -232], [30, -176], [104, -204], [106, -140], [178, -120], [144, -70], [138, 10], [104, -50], [70, -20], [40, -66], [4, -22], [-34, -66], [-68, -18], [-104, -52]], bob: [[-140, 30], [-140, -80], [-80, -152], [0, -168], [80, -152], [140, -80], [140, 30], [112, -40], [60, -42], [20, -80], [-20, -36], [-70, -46], [-112, -30]], man: [[-136, 20], [-146, -70], [-100, -150], [10, -172], [110, -146], [148, -70], [136, 20], [118, -40], [90, -76], [-30, -60], [-60, -92], [-104, -40]] }[o.hair ?? 'boy'];
  ink(seg(H, true, 30), { fill: hc, lw: 7 }); if (hc === INK) { ink(bez([-70, -120], [-20, -146], [30, -146], [76, -118]), { col: 'rgba(255,255,255,.75)', lw: 10 }); }
  if (o.sweat) { drop(120, -60 + (now * 90) % 30, 24, .3); drop(-128, -40 + (now * 80) % 26, 20, -.3); }
}); }

// ---- コマ。pts: 四隅。from: 入ってくる向き
function panel(p, t, a, f, o = {}) { if (t < a) return; const k = o.now ? 1 : eo(pr(t, a, .2)), d = o.from ?? [0, 0], z = o.zoom ? lerp(1.25, 1, k) : 1; const cx = (p[0][0] + p[2][0]) / 2, cy = (p[0][1] + p[2][1]) / 2;
  c.save(); c.translate(d[0] * (1 - k) + cx, d[1] * (1 - k) + cy); c.scale(z, z); c.translate(-cx, -cy); if (o.shake != null) c.translate(...shake(t, o.shake));
  const P = path(p); c.save(); c.fillStyle = WH; c.fill(P); c.clip(P); f(t - a); c.restore(); ink(seg(p, true, 60), { lw: 13, closed: true, wob: 1, id: a * 31 + cx }); c.restore();
  if (o.flash !== false && !o.now && t - a < .07 && o.zoom) { c.fillStyle = 'rgba(255,255,255,.6)'; c.fillRect(0, 0, X, Y); } }
const box = (x0, y0, x1, y1, a = 0, b = 0) => [[x0, y0 + a], [x1, y0 - a], [x1, y1 - b], [x0, y1 + b]]; // a,b: 上辺・下辺の傾き
// 上のコマが全面で始まり、時刻 m に下のコマが割り込む
function duo(t, s, m, y, sl, f1, f2, o = {}) { const k = eo(pr(t, m, .2)); panel(box(30, 30, 1050, lerp(1890, y, k), 0, sl * k), t, s - 9, u => { c.translate(0, lerp(o.dy ?? 330, 0, k)); f1(u); }); panel(box(30, y + 36, 1050, 1890, sl, 0), t, m, f2, { from: o.from ?? [0, 1100], shake: o.shake ?? m + .16 }); }
const FULL = box(30, 30, X - 30, Y - 30);
// ナレーション枠。[ ] は強調
function cap(lines, y, k) { const z = 74, lh = 98, W = lines.map(l => wid(l.replace(/[\[\]]/g, ''), z)), w = Math.max(...W) + 76, h = lines.length * lh + 34; at(540, y, { s: .9 + .1 * k }, () => { ink(rr(-w / 2 + 9, -h / 2 + 11, w, h, 6), { fill: INK, lw: 0 }); ink(rr(-w / 2, -h / 2, w, h, 6), { fill: WH, lw: 9, wob: 1, id: 4 });
  lines.forEach((l, i) => { let x = -W[i] / 2, on = false; const yy = (i - (lines.length - 1) / 2) * lh; for (const q of l.split(/([\[\]])/)) { if (q === '[' || q === ']') { on = q === '['; continue; } if (!q) continue; const n = wid(q, z); if (on) { c.fillStyle = ACC2; c.fillRect(x - 4, yy + 8, n + 8, 34); } txt(q, x, yy + 3, z, { al: 'left', col: INK }); x += n; } }); }); }
const note = (s, y = 1668) => txt(s, 540, y, Math.min(32, 32 * 940 / wid(s, 32)), { out: WH, ow: 12 });

function render(t) { now = t; boil = Math.floor(t * 7) % 3; sid = 0; c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = PAPER; c.fillRect(0, 0, X, Y);
  let i = 0; while (i < 6 && t >= S[i + 1] - .14) i++; const a = i ? S[i] - .14 : -9, k = eo(pr(t, a, .26));
  if (k < 1 && i) { c.save(); c.translate(-X * k, 0); PAGES[i - 1](t, S[i - 1], D[i - 1]); c.restore(); c.save(); c.translate(X * (1 - k), 0); c.fillStyle = PAPER; c.fillRect(0, 0, X, Y); PAGES[i](t, S[i], D[i]); c.restore(); }
  else PAGES[i](t, S[i], D[i]);
  for (const [n, u, v, L, y] of CAP) { const s = S[n] + D[n] * u, e = S[n] + D[n] * v; if (t >= s && t < e) cap(L, y ?? 1510, pop(t, s, .15)); } }
