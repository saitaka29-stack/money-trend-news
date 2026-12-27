// 漫画ショートの部品。scene.js が scenes(i,t) と CAP と TITLE色を用意し、render(t) が1コマを描く。
const K = '#141216', W_ = '#fff';
let A = '#FF5A1F', AL = '#FFD9C9', S = [], D = [], END = 0;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lin = (t, a, d) => cl((t - a) / d);
const io = (t, a, d) => { const x = lin(t, a, d); return x * x * (3 - 2 * x); };
const out = (t, a, d) => 1 - (1 - lin(t, a, d)) ** 3;
const pop = (t, a, d = .26) => { const x = (t - a) / d; return x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
const mix = (a, b, k) => a + (b - a) * k;
const rnd = s => { const x = Math.sin(s * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
const at = (i, f) => S[i] + D[i] * f;                       // i文目の f(0〜1) の時刻
const g = (x, y, s, inner, r = 0, sx = 1) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s * sx} ${s})">${inner}</g>`;
const P = (d, f = 'none', w = 6, c = K, e = '') => `<path d="${d}" fill="${f}" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${e}/>`;
const C = (x, y, r, f = W_, w = 6, ry = r, c = K) => `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry}" fill="${f}" stroke="${c}" stroke-width="${w}"/>`;
const R = (x, y, w, h, f = W_, sw = 6, r = 0, c = K) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${c}" stroke-width="${sw}"/>`;
const pts = a => 'M' + a.map(p => p.join(',')).join('L') + 'Z';
const T = (x, y, s, z, o = {}) => `<text x="${x}" y="${y}" font-size="${z}" font-family="${o.f || 'dela'}" text-anchor="${o.a || 'middle'}" dominant-baseline="central" fill="${o.c || K}" ${o.sw ? `stroke="${o.st || W_}" stroke-width="${o.sw}" paint-order="stroke" stroke-linejoin="round"` : ''} ${o.r ? `transform="rotate(${o.r} ${x} ${y})"` : ''}>${s}</text>`;
const BIG = (x, y, s, z, o = {}) => T(x, y, s, z, { ...o, c: 'none', st: o.st2 || K, sw: z * .3 }) + T(x, y, s, z, { ...o, sw: z * .13, st: W_, c: o.c || A });   // 描き文字
const tone = n => `url(#t${n})`;                             // 1薄い 2中 3濃い a色 l斜線

const DEFS = () => {
  const p = (id, sz, r, c, bg = 'none') => `<pattern id="t${id}" width="${sz}" height="${sz}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="${sz}" height="${sz}" fill="${bg}"/><circle cx="${sz / 2}" cy="${sz / 2}" r="${r}" fill="${c}"/></pattern>`;
  return p(1, 13, 2.3, K, W_) + p(2, 13, 3.9, K, W_) + p(3, 13, 5.6, K, W_) + p('s', 11, 2.8, K) + p('a', 15, 5, A, W_) + p('b', 15, 3.4, A, AL)
    + `<pattern id="tl" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="13" height="13" fill="#fff"/><rect width="4" height="13" fill="${K}"/></pattern>`;
};
// ---------- 効果 ----------
function rays(cx, cy, r0, n, seed, f = K, w = 1, r1 = 1700) {
  let d = ''; for (let i = 0; i < n; i++) {
    const a = (i + rnd(seed + i) * .8) / n * Math.PI * 2, r = r0 * (1 + rnd(seed + i * 3) * .45), k = (.004 + .013 * rnd(seed + i * 7)) * w;
    d += `M${cx + Math.cos(a) * r},${cy + Math.sin(a) * r}L${cx + Math.cos(a - k) * r1},${cy + Math.sin(a - k) * r1}L${cx + Math.cos(a + k) * r1},${cy + Math.sin(a + k) * r1}Z`;
  } return `<path d="${d}" fill="${f}"/>`;
}
function beams(cx, cy, n, f, rot = 0) { let d = ''; for (let i = 0; i < n; i++) { const a = i / n * 6.2832 + rot, b = a + 3.1416 / n; d += `M${cx},${cy}L${cx + 1900 * Math.cos(a)},${cy + 1900 * Math.sin(a)}L${cx + 1900 * Math.cos(b)},${cy + 1900 * Math.sin(b)}Z`; } return `<path d="${d}" fill="${f}"/>`; }
function burst(x, y, rx, ry, n = 16, f = W_, w = 7, dep = .74, seed = 1) { const a = []; for (let i = 0; i < n * 2; i++) { const q = i / n * Math.PI, k = i % 2 ? dep : 1 + rnd(seed + i) * .14; a.push([x + Math.cos(q) * rx * k, y + Math.sin(q) * ry * k]); } return P(pts(a), f, w); }
const star = (x, y, r, f = W_, w = 4, rot = 0) => { const a = []; for (let i = 0; i < 10; i++) { const q = i * .6283 - 1.571, k = i % 2 ? r * .47 : r; a.push([Math.cos(q) * k, Math.sin(q) * k]); } return g(x, y, 1, P(pts(a), f, w), rot); };
const kira = (x, y, r, f = W_) => P(`M${x},${y - r}Q${x + r * .12},${y - r * .12} ${x + r * .7},${y}Q${x + r * .12},${y + r * .12} ${x},${y + r}Q${x - r * .12},${y + r * .12} ${x - r * .7},${y}Q${x - r * .12},${y - r * .12} ${x},${y - r}Z`, f, 4);
const kiras = (t, a) => a.map(([x, y, r], i) => { const k = .55 + .45 * Math.sin(t * 7 + i * 2); return kira(x, y, r * k); }).join('');
function bubble(x, y, rx, ry, lines, z, o = {}) {           // 吹き出し。tail: 先端の座標
  let s = ''; const [tx, ty] = o.tail || [x, y], a = Math.atan2(ty - y, tx - x), px = -Math.sin(a) * 26, py = Math.cos(a) * 26, bx = x + Math.cos(a) * rx * .8, by = y + Math.sin(a) * ry * .8;
  if (o.think) { s = [.35, .65, .9].map((k, i) => C(mix(x + Math.cos(a) * rx, tx, k), mix(y + Math.sin(a) * ry, ty, k), 20 - i * 5, W_, 5)).join(''); let d = ''; const n = 11; for (let i = 0; i <= n; i++) { const q = i / n * 6.2832, X = x + Math.cos(q) * rx, Y = y + Math.sin(q) * ry; d += i ? `A${rx * .3},${ry * .34} 0 0 1 ${X},${Y}` : `M${X},${Y}`; } s += P(d + 'Z', W_, 6); }
  else if (o.shout) s = (o.tail ? P(`M${bx + px},${by + py}L${tx},${ty}L${bx - px},${by - py}Z`, W_, 7) : '') + burst(x, y, rx * 1.16, ry * 1.2, 15, W_, 7, .82, 5) + (o.tail ? P(`M${bx + px * .8},${by + py * .8}L${mix(bx, tx, .6)},${mix(by, ty, .6)}L${bx - px * .8},${by - py * .8}Z`, W_, 0) : '');
  else { s = C(x, y, rx, W_, 6, ry); if (o.tail) s += P(`M${bx + px},${by + py}L${tx},${ty}L${bx - px},${by - py}`, W_, 6) + C(x, y, rx - 3, W_, 0, ry - 3); }
  return s + lines.map((l, i) => T(x, y + (i - (lines.length - 1) / 2) * z * 1.22, l, z, { f: 'mp', c: o.c })).join('');
}
const scaleAt = (x, y, k, s, r = 0) => k <= 0 ? '' : `<g transform="translate(${x} ${y}) rotate(${r}) scale(${k}) translate(${-x} ${-y})">${s}</g>`;
// ---------- 顔と人 ----------
function eye(x, y, ty, sd) {
  if (ty == 'happy') return P(`M${x - 20},${y + 8}Q${x},${y - 24} ${x + 20},${y + 8}`, 'none', 8);
  if (ty == 'closed') return P(`M${x - 20},${y}Q${x},${y + 18} ${x + 20},${y}`, 'none', 8);
  if (ty == 'shock') return C(x, y, 27, W_, 6, 30) + C(x, y, 6, K, 0);
  if (ty == 'x') return P(`M${x - 17},${y - 15}L${x + 17 * 1},${y + 15}M${x + 17},${y - 15}L${x - 17},${y + 15}`, 'none', 8);
  const b = ty == 'sparkle' ? 1.3 : 1;
  let s = C(x, y, 17 * b, K, 0, 25 * b) + C(x, y + 11 * b, 11 * b, A, 0, 11 * b);
  s += b > 1 ? star(x - 5, y - 10, 13, W_, 0) + C(x + 9, y + 13, 5, W_, 0) : C(x - 6, y - 10, 7, W_, 0) + C(x + 6, y + 9, 3.5, W_, 0);
  return s + P(`M${x - 23 * b},${y - 12 * b}Q${x},${y - 38 * b} ${x + 23 * b},${y - 12 * b}`, 'none', 7);
}
function mouth(y, m) {
  if (m == 'smile') return P(`M-20,${y}Q0,${y + 20} 20,${y}`, 'none', 6);
  if (m == 'open') return P(`M-28,${y - 6}Q0,${y + 4} 28,${y - 6}Q24,${y + 38} 0,${y + 38}Q-24,${y + 38} -28,${y - 6}Z`, K, 5) + C(0, y + 25, 14, A, 0, 9);
  if (m == 'o') return C(0, y + 8, 12, K, 0, 16);
  if (m == 'gape') return P(`M-24,${y - 6}L24,${y - 6}L30,${y + 42}L-30,${y + 42}Z`, K, 6) + C(0, y + 34, 18, A, 0, 9);
  if (m == 'wavy') return P(`M-26,${y + 6}Q-18,${y - 8} -9,${y + 5}T9,${y + 5}T26,${y + 4}`, 'none', 6);
  if (m == 'sad') return P(`M-18,${y + 14}Q0,${y - 4} 18,${y + 14}`, 'none', 6);
  return P(`M-14,${y + 6}L14,${y + 6}`, 'none', 6);
}
function face(e = 'normal', m = 'smile', o = {}) {          // 原点=顔の中心。人にも物にも使う
  const w = o.w || 42, bl = o.blink ? 'closed' : e == 'sad' ? 'normal' : e;
  let s = eye(-w, 12, bl, -1) + eye(w, 12, bl, 1) + mouth(56, m);
  if (o.blush !== 0) s += C(-w - 26, 44, 17, tone('a'), 0, 10) + C(w + 26, 44, 17, tone('a'), 0, 10);
  if (e == 'sad') s += P(`M${-w - 22},-24L${-w + 16},-38M${w + 22},-24L${w - 16},-38`, 'none', 6);
  if (o.brow) s += P(`M${-w - 20},-34L${-w + 18},-22M${w + 20},-34L${w - 18},-22`, 'none', 7);
  if (o.sweat) s += P('M88,-62Q66,-26 88,-20Q110,-26 88,-62Z', W_, 5);
  if (o.tear) s += P(`M${w + 6},42Q${w - 8},70 ${w + 6},74Q${w + 20},70 ${w + 6},42Z`, W_, 5);
  return s;
}
const limb = (a, w, f) => { const d = 'M' + a.map(p => p.join(',')).join('L'); return P(d, 'none', w + 11, K) + P(d, 'none', w, f); };
const HAIR = {
  messy: [null, 'M-106,14C-128,-60 -102,-122 -46,-130L-60,-162L-8,-137L14,-168L36,-134C98,-124 126,-60 106,14L90,-14L82,-46L56,-18L46,-56L14,-14L-6,-56L-30,-14L-46,-52L-72,-10L-84,-42Z'],
  bob: ['M-112,84C-142,-60 -92,-138 0,-138C92,-138 142,-60 112,84Q80,104 60,70L-60,70Q-80,104 -112,84Z', 'M-101,8C-112,-88 -62,-131 0,-131C62,-131 112,-88 101,8C94,-24 82,-42 62,-52C20,-28 -34,-28 -62,-56C-82,-42 -94,-24 -101,8Z'],
  bun: ['M-60,-110A52,48 0 1 1 60,-110Z', 'M-101,20C-114,-88 -62,-131 0,-131C62,-131 114,-88 101,20C92,-20 60,-62 -20,-74C-60,-60 -90,-30 -101,20Z'],
  short: [null, 'M-101,4C-114,-86 -62,-128 0,-128C62,-128 114,-86 101,4L86,-38C50,-50 30,-70 -10,-58C-40,-48 -70,-52 -86,-38Z'],
  pony: ['M60,-100C160,-130 190,-20 140,70C130,20 110,-20 70,-40Z', 'M-101,10C-114,-88 -62,-131 0,-131C62,-131 114,-88 101,10L84,-36L40,-60L10,-22L-20,-62L-50,-20L-84,-44Z'],
};
function person(x, y, s, o = {}) {                          // 原点=頭の中心、腰は y=300 あたり
  const [hb, hf] = HAIR[o.hair || 'messy'], hc = o.hc || K, cf = o.cloth || W_;
  let q = hb ? P(hb, hc, 6) : '';
  if (o.legs) q += limb([[-32, 280], [-36 - (o.step || 0), 390]], 30, o.pants || K) + limb([[32, 280], [36 + (o.step || 0), 390]], 30, o.pants || K);
  const aL = o.armL || [[-100, 210], [-84, 280]], aR = o.armR || [[100, 210], [84, 280]];
  const arm = (sh, a) => limb([sh, ...a], 34, cf) + C(a[a.length - 1][0], a[a.length - 1][1], 22, W_, 6);
  const front = arm([-66, 140], aL) + arm([66, 140], aR);
  if (o.back) q += front;
  q += P('M-50,106C-86,112 -92,140 -92,180L-84,306L84,306L92,180C92,140 86,112 50,106Z', cf, 6);
  if (o.apron) q += P('M-48,150L48,150L62,306L-62,306Z', A, 6);
  if (o.coat) q += P('M0,120L0,304M-34,112L0,160L34,112', 'none', 5) + C(12, 200, 5, K, 0) + C(12, 245, 5, K, 0);
  q += C(-96, 14, 16, W_, 6, 21) + C(96, 14, 16, W_, 6, 21) + P('M-98,-14C-100,62 -54,104 0,110C54,104 100,62 98,-14C96,-88 54,-118 0,-118C-54,-118 -96,-88 -98,-14Z', W_, 6);
  q += face(o.eyes, o.mouth, o);
  if (o.glasses) q += C(-44, 14, 36, 'none', 5) + C(44, 14, 36, 'none', 5) + P('M-8,12L8,12', 'none', 5);
  q += P(hf, hc, 6); if (hc == K) q += P('M-66,-84Q-20,-112 34,-102L20,-92Q-24,-98 -60,-70Z', W_, 0);
  if (o.scarf) q += P('M-74,92Q0,138 74,92L80,124Q0,176 -80,124Z', A, 6) + P('M34,136L70,130L78,228L40,232Z', A, 6) + P('M44,200L76,196', 'none', 5);
  if (o.hat) q += P('M-98,-66Q-60,-196 40,-206Q110,-190 122,-110L84,-134Q92,-96 98,-66Z', A, 6) + R(-110, -86, 220, 38, W_, 6, 19) + C(120, -104, 21, W_, 6);
  if (!o.back) q += front;
  return g(x, y, s, q + (o.extra || ''), o.r || 0, o.flip ? -1 : 1);
}
// ---------- コマ・字幕 ----------
let cid = 0;
const wait = (a, t) => { const x = a.reduce((s, p) => s + p[0], 0) / 4, y = a.reduce((s, p) => s + p[1], 0) / 4; return P(pts(a), K, 10) + [-1, 0, 1].map(n => C(x + n * 90, y - 14 * Math.max(0, Math.sin(t * 9 - n * .9)), 20, n + 1 == Math.floor(t * 5) % 3 ? A : W_, 0)).join(''); };   // まだ出ていないコマ
function panel(a, t, t0, inner, dir = 'up', zoom = .012, dir2 = 1) {
  if (t < t0) return dir2 ? wait(a, t) : ''; const k = 1 - out(t, t0, .26), id = 'c' + (cid++), m = [a.reduce((s, p) => s + p[0], 0) / a.length, a.reduce((s, p) => s + p[1], 0) / a.length];
  const [dx, dy] = { up: [0, 1500], down: [0, -1500], left: [1100, 0], right: [-1100, 0], none: [0, 0] }[dir], z = 1 + zoom * Math.min(4, Math.max(0, t - t0)), d = pts(a);
  return (k > 0 && dir != 'none' ? P(d, K, 10) : '') + `<g transform="translate(${dx * k} ${dy * k})"><clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#fff"/><g clip-path="url(#${id})">${scaleAt(m[0], m[1], z, inner)}</g>${P(d, 'none', 10)}</g>`;
}
const box = (x0, y0, x1, y1, sl = 0, sr = 0) => [[x0, y0], [x1, y0 + sl], [x1, y1 + sr], [x0, y1]];   // sl: 上辺の傾き sr: 下辺の傾き
const FULL = box(40, 70, 1040, 1410);
const label = (x, y, s, z, k = 1, f = K, c = W_) => { const w = s.length * z * 1.02 + z * .9; return scaleAt(x, y, k, R(x - w / 2, y - z * .82, w, z * 1.64, f, 6, 10) + T(x, y, s, z, { f: 'mp', c })); };
const note = (s, y = 1362, c = K) => T(1016, y, s, 27, { f: 'mp', a: 'end', c, sw: 9 });
function caption(t) {
  for (const [i, a, b, lines] of CAP) {
    const s = at(i, a), e = at(i, b); if (t < s || t >= e) continue;
    const z = 78, n = lines.length, len = l => { let w = 0; for (const ch of l.replace(/[\[\]]/g, '')) w += /[0-9.%]/.test(ch) ? .62 : 1; return w; };
    const w = Math.min(1010, Math.max(...lines.map(len)) * z + 90), h = n * 100 + 46, y = 1565;
    return scaleAt(540, y, .9 + .1 * pop(t, s, .14), R(540 - w / 2 + 10, y - h / 2 + 12, w, h, K, 0, 6) + R(540 - w / 2, y - h / 2, w, h, W_, 8, 6) + lines.map((l, j) => {
      const q = l.split(/[\[\]]/).map((p, u) => `<tspan fill="${u % 2 ? A : K}">${p}</tspan>`).join(''), over = len(l) * z > w - 40 ? ` textLength="${w - 50}" lengthAdjust="spacingAndGlyphs"` : '';
      return `<text x="540" y="${y + (j - (n - 1) / 2) * 100 + 2}" font-family="mp" font-size="${z}" text-anchor="middle" dominant-baseline="central"${over}>${q}</text>`;
    }).join(''));
  } return '';
}
const PAPER = () => { let s = `<rect width="1080" height="1920" fill="${AL}"/>`; for (let r = 0; r < 24; r++) for (let c = 0; c < 28; c++) { const k = r / 24; s += `<circle cx="${c * 40 + (r % 2) * 20}" cy="${1000 + r * 40}" r="${2 + 15 * k}" fill="${A}"/>`; } return s; };
let paper;
function render(t) {
  cid = 0; let i = 0; while (i < 6 && t >= S[i + 1] - .1) i++;
  document.getElementById('v').innerHTML = `<defs>${DEFS()}</defs>${paper ||= PAPER()}${scenes(i, t)}${caption(t)}`;
}
