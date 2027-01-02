// 漫画ショートの部品集（SVG文字列を返す）。色は白黒＋お金の黄色だけ。
const K = '#111', W = '#fff', Y = '#FFD91A', R = '#E8202A';
let NOW = 0;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const pr = (a, d = .25) => clamp((NOW - a) / d);                       // aからd秒で0→1
const pop = (a, d = .22) => { const x = (NOW - a) / d; return x < 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
const rnd = s => { const x = Math.sin(s * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
const G = (x, y, s, c, r = 0, sx = 1) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s * sx} ${s})">${c}</g>`;
const P = (d, f = 'none', w = 8, st = K, ex = '') => `<path d="${d}" fill="${f}" stroke="${st}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${ex}/>`;
const C = (x, y, r, f = W, w = 8, st = K) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${st}" stroke-width="${w}"/>`;
const EL = (x, y, a, b, f = W, w = 8) => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" stroke="${K}" stroke-width="${w}"/>`;
const B = (x, y, w, h, f = W, s = 8, r = 0) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${K}" stroke-width="${s}"/>`;
const T1 = 'url(#t1)', T2 = 'url(#t2)', T3 = 'url(#t3)', CK = 'url(#ck)';
const DEFS = `<defs>
<pattern id="t1" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#fff"/><circle cx="7" cy="7" r="2.6" fill="#111"/></pattern>
<pattern id="t2" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="13" height="13" fill="#fff"/><circle cx="6.5" cy="6.5" r="4.1" fill="#111"/></pattern>
<pattern id="t3" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="13" height="13" fill="#111"/><circle cx="6.5" cy="6.5" r="3.6" fill="#fff"/></pattern>
<pattern id="ck" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#fff"/><path d="M0 10H40M10 0V40" stroke="#111" stroke-width="7" opacity=".85"/></pattern>
<filter id="ink" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="SEED"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter></defs>`;
const _m = {};
// 網点のグラデーション dir: 1=下が濃い, -1=上が濃い
function toneGrad(x, y, w, h, dir = 1, max = 11, col = K) {
  const k = [x, y, w, h, dir, max].join(); if (!_m[k]) { let d = ''; const p = 20;
    for (let j = 0; j * p / 2 < h; j++) for (let i = 0; i * p < w; i++) { const yy = j * p / 2, q = dir > 0 ? yy / h : 1 - yy / h, r = max * q; if (r < 1) continue;
      const cx = x + i * p + (j % 2) * p / 2, cy = y + yy; d += `M${cx - r},${cy}a${r},${r} 0 1,0 ${2 * r},0a${r},${r} 0 1,0 ${-2 * r},0`; } _m[k] = d; }
  return `<path d="${_m[k]}" fill="${col}"/>`; }
// 集中線
function focus(cx, cy, a, b, n = 90, col = K, live = true) { let d = '', q = live ? Math.floor(NOW * 10) : 1;
  for (let i = 0; i < n; i++) { const th = (i + rnd(i + q * 7) * .9) / n * 6.283, k = 1 + rnd(i * 3 + q) * .45, w = .006 + rnd(i * 5 + q) * .02;
    d += `M${cx + a * k * Math.cos(th)},${cy + b * k * Math.sin(th)}L${cx + 2200 * Math.cos(th - w)},${cy + 2200 * Math.sin(th - w)}L${cx + 2200 * Math.cos(th + w)},${cy + 2200 * Math.sin(th + w)}Z`; }
  return `<path d="${d}" fill="${col}"/>`; }
// 横の流線
function speed(y0, y1, n = 26, col = K) { let d = ''; const q = Math.floor(NOW * 12);
  for (let i = 0; i < n; i++) { const y = lerp(y0, y1, rnd(i + q)), x = rnd(i * 2 + q) * 1200 - 200, l = 250 + rnd(i * 9 + q) * 600, h = 2 + rnd(i + 5) * 7; d += `M${x},${y}L${x + l},${y - h / 2}L${x + l},${y + h / 2}Z`; } return `<path d="${d}" fill="${col}"/>`; }
// ギザギザの爆発型
function burst(cx, cy, a, b, n = 22, f = W, w = 10) { let d = ''; const q = Math.floor(NOW * 8);
  for (let i = 0; i < n * 2; i++) { const th = i / n / 2 * 6.283, k = i % 2 ? .78 : 1 + rnd(i + q) * .16; d += (i ? 'L' : 'M') + (cx + a * k * Math.cos(th)) + ',' + (cy + b * k * Math.sin(th)); } return P(d + 'Z', f, w); }
// 文字。[ ]の中は黄色
function txt(x, y, s, size, o = {}) { const { f = W, st = K, sw = size * .3, k = 1, r = 0, font = 'MP', out = 0, hi = Y } = o; if (k <= 0) return '';
  const body = s.replace(/\[/g, `<tspan fill="${hi}">`).replace(/\]/g, '</tspan>'), a = (e) => `<text text-anchor="middle" dominant-baseline="central" font-family="${font}" font-size="${size}" ${e}>${body}</text>`;
  return G(x, y, k, (out ? a(`fill="${out}" stroke="${out}" stroke-width="${sw + size * .22}" stroke-linejoin="round" class="u"`) : '') + a(`fill="${f}" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke"`), r); }
// 描き文字
function sfx(x, y, s, size, a, o = {}) { const { f = W, st = K, r = -8, dy = .06, sh = 3, gap = .92, till = 1e9 } = o; if (NOW < a || NOW > till) return ''; const q = Math.floor(NOW * 12); let c = '';
  [...s].forEach((ch, i, l) => { const px = (i - (l.length - 1) / 2) * size * gap, k = pop(a + i * dy, .16); if (k > 0) c += G(px + (rnd(i + q) - .5) * sh * 2, (i % 2 ? 1 : -1) * size * .06 + (rnd(i * 3 + q) - .5) * sh * 2, k,
      `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="${size}" fill="${f}" stroke="${W}" stroke-width="${size * .34}" stroke-linejoin="round" class="u">${ch}</text><text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="${size}" fill="${f}" stroke="${st}" stroke-width="${size * .17}" stroke-linejoin="round" paint-order="stroke">${ch}</text>`, (rnd(i + 2) - .5) * 16); });
  return G(x, y, 1, c, r); }
// 吹き出し tx,ty=しっぽの先
function say(x, y, w, h, lines, size, a, tx, ty, o = {}) { const k = pop(a, .2); if (k <= 0 || NOW > (o.till ?? 1e9)) return ''; const th = Math.atan2((ty - y) / h, (tx - x) / w), ex = .12, e = t => [w * Math.cos(t), h * Math.sin(t)];
  const p = e(th - .2), q = e(th + .2), shape = o.shout ? burst(0, 0, w * 1.12, h * 1.2, 18) : EL(0, 0, w, h, W, 9);
  const tail = o.shout ? '' : P(`M${p}L${tx - x},${ty - y}L${q}`, W, 9) + `<path d="M${p[0] * .93},${p[1] * .93}L${(tx - x) * .9},${(ty - y) * .9}L${q[0] * .93},${q[1] * .93}Z" fill="#fff"/>`;
  return G(x, y, k, shape + tail + lines.map((l, i) => txt(0, (i - (lines.length - 1) / 2) * size * 1.18, l, size, { f: K, st: W, sw: 0, hi: R })).join('')); }
let _c = 0;
// コマ。pts=多角形, a=入る時刻, from=入ってくる方向[x,y]
function panel(pts, a, from, content, o = {}) { const k = a == null ? 1 : pop(a, .26); if (a != null && NOW < a) return ''; const id = 'c' + (_c++), d = 'M' + pts.map(p => p.join()).join('L') + 'Z';
  const cx = pts.reduce((s, p) => s + p[0], 0) / pts.length, cy = pts.reduce((s, p) => s + p[1], 0) / pts.length, z = o.zoom ?? 1;
  return `<g transform="translate(${from ? from[0] * (1 - k) : 0} ${from ? from[1] * (1 - k) : 0})"><clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#fff" stroke="#fff" stroke-width="34"/><g clip-path="url(#${id})"><rect width="1080" height="1920" x="0" y="0" fill="${o.bg || W}"/><g transform="translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})">${content}</g></g>${P(d, 'none', 13)}</g>`; }
const FULL = [[28, 28], [1052, 28], [1052, 1892], [28, 1892]];
const limb = (d, w, f) => P(d, 'none', w + 15) + P(d, 'none', w, f);
const HY = 60;
// 目
function eyes(k, o) { const bl = (NOW * .37 + (o.seed || 0)) % 1 < .035 && 'normal,calm'.includes(k); if (bl) k = 'closed'; const E = (fn) => fn(-56) + fn(56);
  if (k == 'normal') return E(x => EL(x, 14, 30, 38, W, 0) + EL(x + (o.look || 0), 18, 20, 29, K, 0) + C(x + (o.look || 0) - 6, 6, 9, W, 0) + C(x + (o.look || 0) + 7, 30, 4.5, W, 0) + P(`M${x - 34},-6Q${x},-42 ${x + 34},-6`, 'none', 12));
  if (k == 'calm') return E(x => EL(x, 20, 17, 20, K, 0) + C(x - 5, 13, 6, W, 0) + P(`M${x - 32},6Q${x},-6 ${x + 32},6`, 'none', 11));
  if (k == 'closed') return E(x => P(`M${x - 30},14Q${x},34 ${x + 30},14`, 'none', 11));
  if (k == 'happy') return E(x => P(`M${x - 32},26Q${x},-26 ${x + 32},26`, 'none', 13));
  if (k == 'sly') return P('M-90,4L-26,14Q-34,38 -58,38 Q-82,34 -90,4Z', W, 9) + P('M90,4L26,14Q34,38 58,38 Q82,34 90,4Z', W, 9) + C(-50, 23, 10, K, 0) + C(62, 23, 10, K, 0);
  if (k == 'shock') return E(x => C(x, 12, 40, W, 9) + C(x, 12, 7, K, 0));
  if (k == 'cry') return E(x => P(`M${x - 32},${x < 0 ? -6 : 22}L${x + 20 * (x < 0 ? 1 : -1) + (x < 0 ? 8 : -8)},10L${x + 32 * (x < 0 ? -1 : 1)},${26}`, 'none', 11) + P(`M${x - 18},34 C${x - 22},80 ${x - 26},100 ${x - 20},${150 + 8 * Math.sin(NOW * 20)} L${x + 20},${150 + 8 * Math.cos(NOW * 20)} C${x + 26},100 ${x + 22},80 ${x + 18},34Z`, W, 6));
  if (k == 'star') return E(x => C(x, 12, 40, K, 0) + P(`M${x},-18L${x + 9},3L${x + 31},5L${x + 14},19L${x + 20},41L${x},29L${x - 20},41L${x - 14},19L${x - 31},5L${x - 9},3Z`, W, 0));
  return ''; }
function mouth(k) { const v = .75 + .25 * Math.sin(NOW * 22);
  return { smile: P('M-34,88Q0,116 34,88', 'none', 9), line: P('M-26,96L26,96', 'none', 9), sly: P('M-44,88Q10,118 58,78', 'none', 10) + P('M54,68Q66,78 62,92', 'none', 7),
    grin: P('M-66,76Q0,90 66,76Q54,136 0,138Q-54,136 -66,76Z', W, 9) + P('M-58,102Q0,114 58,102M-30,83V130M0,86V136M30,83V130', 'none', 5),
    open: P(`M-46,78Q0,88 46,78Q44,${84 + 58 * v} 0,${86 + 58 * v}Q-44,${84 + 58 * v} -46,78Z`, K, 8) + EL(0, 84 + 42 * v, 22, 11 * v, W, 0),
    shock: P(`M-34,${124 + 6 * v}Q-34,72 0,72Q34,72 34,${124 + 6 * v}Q0,136 -34,${124 + 6 * v}Z`, K, 8), wavy: P('M-44,100Q-30,84 -15,100T15,100T44,100', 'none', 9), tea: C(0, 98, 9, K, 0) }[k] || ''; }
const glass = (g, sq) => { const s = x => sq ? B(x - 48, -26, 96, 76, g ? W : 'rgba(255,255,255,.25)', 10, 14) : C(x, 14, 50, g ? W : 'rgba(255,255,255,.25)', 10); return s(-58) + s(58) + P('M-9,8Q0,0 9,8', 'none', 9) + (g ? P('M-88,34L-52,-16M-66,42L-38,4M30,34L66,-16M52,42L80,4', 'none', 8) : ''); };
// 人物。原点=頭の中心。足元は y≈570
function man(o) { const { x, y, s = 1, kind, e = 'normal', m = 'smile', tilt = 0, flip = 1, aL = [[-150, 260], [-140, 350]], aR = [[150, 260], [140, 350]], brow = 0, sweat, glare, back = '', front = '', bob = 1 } = o;
  const br = bob * Math.sin(NOW * 5 + x) * 4, dark = { student: K, manager: K }[kind], sl = { keeper: CK, student: K, manager: W, girl: W, guy: T1, kid: W, lady: T2, stylist: W }[kind], bd = { keeper: CK, student: K, manager: K, girl: W, guy: T1, kid: T1, lady: T2, stylist: W }[kind];
  const sd = sl == K, L = (a, sx) => { const d = `M${sx},190Q${a[0]} ${a[1]}`; return (sd ? P(d, 'none', 62, W) + P(d, 'none', 52) : limb(d, 46, sl)) + C(a[1][0], a[1][1], 31, W, 8); };
  let body = [-48, 48].map(q => limb(`M${q},370L${q * 1.1},540`, 50, kind == 'girl' ? T2 : kind == 'guy' ? W : K) + P(`M${q * 1.1 - 34},572Q${q * 1.1 - 36},532 ${q * 1.1},532Q${q * 1.1 + 40},534 ${q * 1.1 + 42},572Z`, W, 9)).join('');
  body += P('M-62,140C-128,160 -128,230 -132,400L132,400C128,230 128,160 62,140Z', bd, 10);
  if (kind == 'keeper') body += P('M-62,190L62,190L74,262L118,270L122,432L-122,432L-118,270L-74,262Z', K, 6) + P('M-62,190L-74,140M62,190L74,140', 'none', 16) + P('M-52,320H52V382H-52Z', 'none', 5, W);
  if (kind == 'student') body += P('M0,160V398', 'none', 5, W) + [210, 270, 330].map(v => C(14, v, 8, Y, 3)).join('') + P('M-46,146L0,176L46,146', W, 6);
  if (kind == 'manager') body += P('M-46,142L0,290L46,142Z', W, 6) + P('M0,178L-36,158V200ZM0,178L36,158V200Z', K, 6) + B(48, 262, 62, 34, W, 5, 5) + P('M56,280H100', 'none', 5);
  if (kind == 'girl') body += P('M-64,146Q0,214 64,146', 'none', 10) + P('M-20,186V240M20,186V240', 'none', 7) + P('M-72,322H72L92,392H-92Z', W, 7);
  if (kind == 'guy') body += P('M-50,146L0,220L50,146', W, 8) + P('M0,220V398', 'none', 7);
  if (kind == 'lady') body += P('M-50,146L0,200L50,146', W, 8);
  if (kind == 'stylist') body += P('M-62,190L62,190L74,262L118,270L122,432L-122,432L-118,270L-74,262Z', K, 6) + P('M-62,190L-60,142M62,190L60,142', 'none', 14) + P('M-56,318H56V386H-56Z', 'none', 5, W) + G(14, 312, .36, scissors(0, 0, 1, .3), 200);
  if (kind == 'kid') body += P('M-130,260H130M-131,320H131', 'none', 16);
  let hb = '', hf = '';
  const face = P('M-128,-30C-134,70 -84,146 0,152C84,146 134,70 128,-30C128,-150 -128,-150 -128,-30Z', W, 11) + (kind != 'girl' ? '' : '');
  const ear = P('M-126,-4C-164,-22 -164,58 -120,48', W, 10) + P('M126,-4C164,-22 164,58 120,48', W, 10);
  if (kind == 'keeper') { hb = P('M-120,-40C-190,-70 -200,-10 -168,8C-200,30 -176,66 -124,54Z', W, 9) + P('M120,-40C190,-70 200,-10 168,8C200,30 176,66 124,54Z', W, 9); hf = P('M-24,-116Q0,-150 20,-112M6,-116Q34,-146 44,-106', 'none', 6) + P('M-46,-92Q0,-104 46,-92M-38,-74Q0,-84 38,-74', 'none', 5); }
  if (kind == 'student') hf = P('M-138,16C-160,-90 -120,-150 -60,-168L-50,-196L-10,-172L30,-200L44,-166C130,-150 158,-80 138,16L112,-40L92,-24L72,-70L38,-34L10,-78L-28,-34L-56,-74L-86,-24L-108,-44Z', K, 8) + P('M-60,-134Q0,-160 60,-132', 'none', 9, W);
  if (kind == 'manager') hf = P('M-136,10C-150,-90 -110,-164 0,-168C116,-166 152,-90 136,10L118,-44C80,-52 0,-60 -48,-104C-60,-70 -96,-52 -118,-44Z', K, 8) + P('M-20,-146Q50,-150 96,-104M-4,-124Q50,-126 84,-92', 'none', 7, W);
  if (kind == 'girl') { const hl = o.hair ?? 166; hb = P(`M-140,-20C-180,60 -${170 + hl * .04},${hl * .8} -150,${hl}L-90,${hl - 14}L-40,${hl + 6}L20,${hl - 12}L80,${hl + 6}L150,${hl}C${170 + hl * .04},${hl * .8} 180,60 140,-20Z`, K, 9); hf = P('M-140,60C-170,-90 -110,-172 0,-172C110,-172 170,-90 140,60L116,20L108,-34L60,-22L46,-58L10,-24L-10,-60L-46,-22L-64,-54L-104,-26L-116,20Z', K, 8) + P('M-96,-86Q-30,-140 70,-112', 'none', 13, W) + C(118, -98, 20, Y, 7); }
  if (kind == 'stylist') { hb = C(0, -196, 62, T2, 9) + P('M-36,-214Q0,-240 34,-214', 'none', 7, W); hf = P('M-138,30C-160,-90 -110,-170 0,-170C110,-170 160,-90 138,30C128,-20 110,-60 60,-100C0,-50 -90,-50 -110,-40C-122,-20 -128,0 -138,30Z', T2, 9) + P('M-70,-124Q0,-160 80,-124', 'none', 9, W); }
  if (kind == 'guy') hf = P('M-136,20L-160,-20L-140,-50L-166,-90L-122,-108L-124,-154L-72,-146L-46,-188L-8,-156L36,-190L58,-150L112,-156L116,-108L160,-92L140,-50L160,-16L134,20L112,-34L76,-20L60,-60L18,-28L-10,-66L-46,-26L-78,-58L-108,-26Z', T2, 9);
  if (kind == 'kid') hf = P('M-150,-44C-150,-190 150,-190 150,-44Z', Y == 0 ? W : W, 10) + P('M-60,-152Q0,-60 60,-152M-150,-44H190', 'none', 12);
  if (kind == 'lady') { hb = P('M-136,-30C-210,80 -190,200 -160,240L-90,190L90,190L160,240C190,200 210,80 136,-30Z', T3, 9); hf = P('M-138,40C-160,-90 -110,-168 0,-168C110,-168 160,-90 138,40C120,-20 90,-60 20,-104C-20,-50 -90,-40 -138,40Z', T3, 9); }
  let f = '';
  if (kind == 'keeper' || kind == 'manager') f += glare ? '' : eyes(e, o); else f += eyes(e, o);
  if (kind == 'keeper') f += glass(glare); if (kind == 'manager') f += glass(glare, 1);
  f += mouth(m); if (kind == 'keeper') f += P('M0,58C-20,48 -70,54 -84,88C-50,80 -20,84 0,72C20,84 50,80 84,88C70,54 20,48 0,58Z', W, 8);
  if (kind == 'keeper') f += EL(0, 48, 15, 12, W, 7); else f += P('M-4,46L6,54L-4,58', 'none', 6);
  if (kind == 'guy') f += P('M-30,128l4,6M-10,134l2,7M12,134l-1,7M32,128l-3,6', 'none', 4);
  const by = kind == 'keeper' ? -52 : -46, bw = kind == 'keeper' ? 15 : 10; f += P(`M-88,${by - brow * 14 + (brow < 0 ? 0 : 0)}Q-58,${by - 14} -28,${by + brow * 16}`, 'none', bw) + P(`M88,${by - brow * 14}Q58,${by - 14} 28,${by + brow * 16}`, 'none', bw);
  if (e == 'happy' || e == 'star' || kind == 'girl') f += P('M-104,58l-10,18M-88,60l-10,18M88,60l10,18M104,58l10,18', 'none', 5);
  if (e == 'shock') f += P('M-60,-100V-66M-40,-104V-60M-20,-106V-70M100,-60V-20M84,-80V-36', 'none', 5);
  if (sweat) { const q = (NOW * 1.3) % 1; f += P(`M150,${-60 + q * 60}q-24,40 0,46q24,-6 0,-46Z`, W, 7) + P(`M-156,${-20 + q * 40}q-20,34 0,40q20,-6 0,-40Z`, W, 7); }
  return G(x, y, s, back + G(0, 0, 1, hb, tilt) + body + (o.armsUnder ? L(aL, -100) + L(aR, 100) : '') + `<g transform="translate(0 ${br}) rotate(${tilt} 0 120)">${ear}${face}${f}${hf}</g>` + (o.mid || '') + (o.armsUnder ? '' : L(aL, -100) + L(aR, 100)) + front, 0, flip); }
// もの
const coin = (x, y, r, k = 1) => G(x, y, k, C(0, 6, r, K, 6) + C(0, 0, r, Y, r * .13) + C(0, 0, r * .74, 'none', r * .07) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="${r * 1.05}" fill="${K}">¥</text>`);
const box = (x, y, s, r = 0) => G(x, y, s, B(-90, -65, 180, 130, W, 10) + B(-20, -65, 40, 130, T1, 6) + `<text text-anchor="middle" font-family="MP" font-size="44" x="-54" y="48" fill="${K}">紙</text>`, r);
const pigeon = (x, y, s, o = {}) => { const h = Math.abs(Math.sin(NOW * 6)) * 14; return G(x, y, s, P('M-14,60V104M-30,106H4M26,60V104M10,106H44', 'none', 8) + P('M-150,10L-96,-6C-60,-60 20,-50 56,-20C84,20 60,66 0,68C-60,70 -90,50 -96,20Z', T1, 9) + P('M-84,8C-50,-30 10,-20 24,8C0,44 -50,46 -84,8Z', T2, 7) + `<g transform="translate(${h} 0)">` + P('M20,-10C24,-60 24,-104 62,-108C104,-108 108,-60 94,-34C84,0 60,30 40,24Z', T3, 9) + P('M102,-84L134,-70L102,-62Z', W, 7) + C(72, -80, 13, W, 6) + C(74, -80, 5, K, 0) + '</g>', 0, o.flip || 1); };
const bear = (x, y, s, r = 0, sad) => G(x, y, s, EL(-58, -92, 32, 32, T1) + EL(58, -92, 32, 32, T1) + EL(0, 80, 84, 86, T1, 9) + EL(0, 92, 46, 50, W, 6) + EL(-86, 52, 26, 40, T1) + EL(86, 52, 26, 40, T1) + EL(-46, 150, 36, 26, W) + EL(46, 150, 36, 26, W) + EL(0, -30, 98, 84, T1, 9) + EL(0, -2, 42, 32, W, 6) + EL(0, -16, 14, 10, K, 0) + P(sad ? 'M-14,14Q0,2 14,14' : 'M-16,4Q0,22 16,4', 'none', 6) + C(-40, -42, 10, K, 0) + C(40, -42, 10, K, 0) + C(-43, -46, 3.5, W, 0) + C(37, -46, 3.5, W, 0) + P('M0,46L-38,26V66ZM0,46L38,26V66Z', W, 7), r);
function van(x, y, s, o = {}) { const w = NOW * 9 * (o.run ? 1 : 0), wh = q => G(q, 150, 1, C(0, 0, 58, K, 8) + C(0, 0, 30, W, 6) + P(`M-24,0H24M0,-24V24`, 'none', 7), w * 57), j = o.run ? Math.sin(NOW * 40) * 4 : 0;
  return G(x, y + j, s, (o.open ? P('M-330,-150L-470,-190L-476,-160L-330,-110Z', W, 9) : '') + P('M-330,140V-130Q-330,-160 -300,-160H150Q190,-160 214,-120L262,-20L320,4Q340,14 340,40V140Z', W, 12) + P('M96,-124H150Q172,-124 188,-98L224,-20H96Z', T2, 9) + B(-290, -124, 170, 104, o.open ? K : T2, 9, 10) + B(-96, -124, 164, 104, T2, 9, 10) + P('M80,-150V136M-108,-10V136M-326,60H334', 'none', 7) + P('M100,24H136', 'none', 11) + EL(318, 46, 16, 24, Y, 7) + wh(-196) + wh(206), 0, o.flip || 1); }
function shop(o = {}) { // 店の正面 横1024 x28..1052
  const st = o.shut; let s = B(28, 28, 1024, 700, T1, 0) + toneGrad(28, 28, 1024, 420, -1, 9) + B(100, 420, 880, 960, W, 12) + P('M60,430L130,300H950L1020,430Z', T3, 12) + B(120, 460, 840, 170, W, 12);
  s += [...'文房具店'].map((c, i) => `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="118" x="${270 + i * 180}" y="${548 + (i == 2 ? 10 : 0)}" fill="${K}" transform="rotate(${[-2, 1, 7, -1][i]} ${270 + i * 180} 548)">${c}</text>`).join('');
  s += P(Array.from({ length: 9 }, (_, i) => `M${100 + i * 98},650H${198 + i * 98}V716Q${149 + i * 98},756 ${100 + i * 98},716Z`).join(''), W, 9) + Array.from({ length: 5 }, (_, i) => P(`M${100 + i * 196},650H${198 + i * 196}V716Q${149 + i * 196},756 ${100 + i * 196},716Z`, K, 6)).join('');
  if (st) { s += B(150, 750, 780, 620, W, 10) + P(Array.from({ length: 15 }, (_, i) => `M150,${790 + i * 40}H930`).join(''), 'none', 6); }
  else { s += B(150, 760, 250, 600, W, 10) + B(680, 760, 250, 600, W, 10) + B(400, 760, 280, 610, T2, 10); for (const x of [150, 680]) { for (let j = 0; j < 3; j++) { s += P(`M${x},${930 + j * 170}h250`, 'none', 10); for (let i = 0; i < 4 - (j + (x > 300)) % 3; i++) s += B(x + 22 + i * 54, 850 + j * 170, 38, 75, [W, T2, T1][(i + j) % 3], 6); } s += P(`M${x + 170},770Q${x + 200},830 ${x + 245},840M${x + 210},765Q${x + 220},800 ${x + 245},805M${x + 245},762L${x + 180},830`, 'none', 4) + P(`M${x + 20},1300L${x + 90},1200M${x + 50},1310L${x + 110},1220`, 'none', 5); }
    s += B(415, 780, 122, 585, 'rgba(255,255,255,.7)', 8) + B(543, 780, 122, 585, 'rgba(255,255,255,.7)', 8) + B(440, 940, 200, 74, W, 8) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="46" x="540" y="978" fill="${K}">営業中</text>`; }
  return s + B(28, 1380, 1024, 520, W, 0) + P('M28,1380H1052', 'none', 12) + toneGrad(28, 1390, 1024, 510, 1, 9); }
function shelves(x, y, w, h, n = 4) { let s = B(x, y, w, h, W, 10); for (let j = 0; j < n; j++) { const yy = y + (j + 1) * h / n; for (let i = 0; i * 46 < w - 60; i++) { if (rnd(i * 7 + j * 31 + x) < .38) continue; const hh = h / n * (.45 + .35 * rnd(i + j * 5)); s += B(x + 16 + i * 46, yy - hh, 36, hh, [W, T1, T2, K][Math.floor(rnd(i * 3 + j * 17) * 4)], 5); } s += P(`M${x},${yy}h${w}`, 'none', 11); } return s; }
const web = (x, y, s, f = 1) => G(x, y, s, P('M0,0L150,20M0,0L120,95M0,0L30,150M60,8Q66,30 48,38Q36,52 12,60M110,15Q112,50 88,70Q60,96 22,110', 'none', 4), 0, f);
function claw(x, y, s, open) { const a = open * 26; return P(`M${x},-60V${y}`, 'none', 14) + G(x, y, s, B(-46, -10, 92, 62, W, 9, 12) + C(0, 22, 14, Y, 6) + G(-34, 50, 1, P('M0,0L-46,56L-14,116', 'none', 20) + P('M0,0L-46,56L-14,116', 'none', 8, W), a) + G(34, 50, 1, P('M0,0L46,56L14,116', 'none', 20) + P('M0,0L46,56L14,116', 'none', 8, W), -a)); }
// クレーン機 幅640 原点=左上
function crane(x, y, s, o = {}) { const id = 'g' + (_c++), { cx = 320, cy = 160, op = 1, hold = '', pile = 1 } = o; let p = ''; if (pile) [[110, 660, -12], [300, 690, 6], [500, 660, 14], [210, 600, 8]].forEach(b => p += bear(b[0], b[1], .82, b[2]));
  return G(x, y, s, B(-20, -120, 680, 130, K, 12, 20) + txt(320, -54, 'CATCH!', 82, { f: Y, sw: 0, font: 'DG' }) + B(0, 0, 640, 820, W, 14) + `<clipPath id="${id}"><rect x="8" y="8" width="624" height="804"/></clipPath><g clip-path="url(#${id})">${toneGrad(0, 0, 640, 400, -1, 7)}${p}${hold}${claw(cx, cy, 1.15, op)}${P('M500,40L380,300M580,40L420,390', 'none', 12, W)}</g>` + B(-20, 820, 680, 170, W, 12, 10) + B(-20, 990, 680, 420, K, 12) + B(60, 1040, 240, 200, W, 10, 10) + P('M110,910L110,860', 'none', 16) + C(110, 850, 26, K, 6) + C(250, 905, 34, W, 9) + C(350, 905, 34, Y, 9) + B(480, 860, 120, 90, W, 8, 8) + P('M540,876V934', 'none', 12) + B(400, 1060, 200, 90, W, 8) + `<text text-anchor="middle" font-family="MP" font-size="48" x="500" y="1122">1回100円</text>`.replace('48', '40')); }

// はさみ。原点=支点、刃は上向き。a=開き 0〜1
const scissors = (x, y, s, a, r = 0) => { const h = f => G(0, 0, 1, P('M-10,20L-2,-190Q14,-150 16,20Z', W, 8) + P('M4,10L-34,90', 'none', 26) + P('M4,10L-34,90', 'none', 10, W) + EL(-48, 130, 36, 48, 'none', 26) + `<ellipse cx="-48" cy="130" rx="36" ry="48" fill="none" stroke="#fff" stroke-width="10"/>`, a * 24 * f, f); return G(x, y, s, h(1) + h(-1) + C(0, 0, 11, Y, 6), r); };
// 小さな店。原点=足元の中央、幅約300
const salon = (x, y, s, o = {}) => G(x, y, s, B(-140, -300, 280, 300, W, 11) + P('M-160,-296L-140,-350H140L160,-296Z', o.dark ? K : T3, 10) + B(-126, -288, 252, 82, K, 7, 8) + `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="66" x="0" y="-246" fill="#fff">美容室</text>` + (o.shut != null ? B(-120, -192, 240, 192, T1, 8) + `<g>${B(-120, -192, 240, 192 * o.shut, W, 8)}${Array.from({ length: Math.floor(7 * o.shut) }, (_, i) => P(`M-120,${-166 + i * 27}H120`, 'none', 5)).join('')}</g>` : B(-120, -186, 130, 130, T1, 8) + EL(-55, -124, 34, 46, W, 7) + P('M-70,-100L-44,-146', 'none', 5) + B(30, -186, 90, 186, T2, 8) + C(46, -90, 7, Y, 4)));
const konbini = (x, y, s) => G(x, y, s, B(-190, -260, 380, 260, W, 11) + B(-206, -290, 412, 90, W, 10) + B(-206, -224, 412, 24, K, 4) + `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="54" x="0" y="-256" fill="${K}">コンビニ</text>` + B(-170, -180, 120, 180, T1, 8) + B(50, -180, 120, 180, T1, 8) + B(-40, -180, 40, 180, W, 7) + B(0, -180, 40, 180, W, 7));
