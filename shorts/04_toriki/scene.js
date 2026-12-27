A = '#FF4B1F'; AL = '#FFD8C8';
const TOP = box(40, 70, 1040, 760, 0, -60), BOT = box(40, 790, 1040, 1410, -60, 0);
const CAP = [[0, .0, .5, ['クリスマスに', '[1人で焼き鳥]']], [0, .5, 1.05, ['予約が、想定の', '[13倍]も入りました']],
  [1, 0, .58, ['鳥貴族の', '[食べ飲み放題]は']], [1, .58, 1.1, ['ふだんは[4人から]']],
  [2, 0, .56, ['「[1人でも]', 'やってみたい」']], [2, .56, 1.1, ['という声が', '届いていた']],
  [3, 0, .42, ['そこで[2日間だけ]']], [3, .42, 1.1, ['[1人でも]予約', 'できるように']],
  [4, 0, .45, ['[1000件]の見込みに']], [4, .45, 1.07, ['[1万3000件]を', '超える予約！']],
  [5, 0, .46, ['行きたい人は', '[もともといた]']], [5, .46, 1.08, ['[人数の壁]で', '入れなかっただけ']],
  [6, 0, .4, ['売上を伸ばすヒントは']], [6, .4, 1.4, ['お客さんが[入れない]', '[理由]の中にあります']]];
const HERO = { hair: 'messy', glasses: 1, scarf: 1, cloth: W_, coat: 1 };
function skewer(x, y, s, e = 'normal', m = 'smile', o = {}) {
  const ch = (cy, w, h) => P(`M${-w},${cy}C${-w - 10},${cy - h} ${-w * .3},${cy - h * 1.15} 0,${cy - h}C${w * .5},${cy - h * 1.2} ${w + 14},${cy - h * .8} ${w},${cy}C${w + 12},${cy + h} ${w * .4},${cy + h * 1.1} 0,${cy + h}C${-w * .6},${cy + h * 1.15} ${-w - 14},${cy + h * .8} ${-w},${cy}Z`, AL, 7) + P(`M${-w * .75},${cy - h * .35}Q${-w * .6},${cy - h * .75} ${-w * .15},${cy - h * .78}`, 'none', 8, W_);
  let q = R(-8, -260, 16, 560, W_, 5, 8) + ch(-172, 78, 40) + R(-70, -134, 140, 44, W_, 6, 14) + P('M-40,-130L-40,-94M-10,-130L-10,-94M20,-130L20,-94', 'none', 4) + ch(8, 122, 94) + P('M-112,-40C-90,-92 90,-98 116,-40Q100,-22 82,-44Q60,-14 34,-44Q8,-60 -20,-40Q-46,-16 -66,-42Q-92,-20 -112,-40Z', A, 5) + ch(152, 82, 44) + g(0, -14, .95, face(e, m, { w: 46, ...o }));
  if (o.arms) q = limb([[-112, 20], [-165, o.arms == 1 ? -40 : 40], [-190, o.arms == 1 ? -100 : 0]], 14, AL) + limb([[112, 20], [165, o.arms == 1 ? -40 : 40], [190, o.arms == 1 ? -100 : 0]], 14, AL) + q;
  return g(x, y, s, q, o.r || 0);
}
const stick = r => g(100, 60, .34, R(-8, -260, 16, 560, W_, 8, 8) + [-170, -60, 50].map(c => P(`M-80,${c}Q-80,-50 0,${c - 50}Q80,${c - 50} 80,${c}Q80,${c + 50} 0,${c + 50}Q-80,${c + 50} -80,${c}Z`, A, 14)).join(''), r);
const tree = (x, y, s, t) => g(x, y, s, R(-16, 150, 32, 60, K) + P('M0,-190L70,-80L40,-84L105,30L62,24L130,160L-130,160L-62,24L-105,30L-40,-84L-70,-80Z', tone(3), 7) + star(0, -196, 40, A, 6) + [[-20, -70], [30, -20], [-45, 40], [40, 80], [-70, 130], [10, 135], [90, 135]].map(([a, b], i) => C(a, b, 13, (i + Math.floor(t * 3)) % 2 ? A : W_, 5)).join(''));
const lights = (y, t) => P(`M0,${y}Q270,${y + 90} 540,${y}T1080,${y}`, 'none', 5) + [...Array(12)].map((_, i) => C(45 + i * 90, y + (i < 6 ? 1 : -1) * Math.sin((45 + i * 90) / 540 * Math.PI % Math.PI) * 45 + 14, 13, (i + Math.floor(t * 3)) % 2 ? A : W_, 5)).join('');
function hook(t, hit) {
  const k = hit ? 1 + .22 * Math.exp(-(t - hit) * 7) : 1, sh = hit && t - hit < .35 ? Math.sin(t * 90) * 10 : 0, wow = !hit || t < hit + 9;
  return R(0, 0, 1080, 1500, W_, 0) + beams(540, 900, 22, AL, t * .05) + rays(540, 900, 520, 90, 3) + tree(185, 1030, .95, t) + tree(925, 1040, .8, t + .2)
    + person(540, 900 + Math.sin(t * 5) * 5, 1.62, { ...HERO, eyes: 'sparkle', mouth: 'open', armL: [[-140, 190], [-128, 96]], armR: [[142, 200], [142, 110]], extra: g(142, 60, 1, g(-100, -60, 1, stick(14))) })
    + P('M0,1290L1080,1290L1080,1500L0,1500Z', tone('l'), 8) + R(0, 1268, 1080, 34, W_, 7)
    + g(250, 1255, 1, C(0, 0, 105, W_, 7, 26) + P('M-70,-8L60,-26M-60,4L70,-10', 'none', 12, A))
    + `<g transform="translate(${sh} ${-sh / 2})">` + label(540, 150, 'クリスマスに1人で焼き鳥', 62) + T(540, 250, 'なぜ予約が想定の', 82, { sw: 22 }) + scaleAt(540, 458, k, BIG(540, 458, '13倍!?', 240, { r: -4 })) + '</g>' + kiras(t, [[130, 700, 55], [950, 690, 45], [905, 560, 30], [170, 560, 34]]);
}
const sign = (x, y, s, n, hl, sy = 1) => g(x, y, s, P('M-70,-150L0,-215L70,-150', 'none', 7) + C(0, -215, 9, K, 0) + `<g transform="scale(1 ${sy})">` + R(-210, -150, 420, 230, hl ? A : W_, 10, 16) + T(0, -80, 'ご予約は', 50, { f: 'mp', c: hl ? W_ : K }) + T(0, 12, n + '人から', 104, { c: hl ? W_ : K }) + '</g>');
function shop(x, y, s, open) {                              // 店の入口。(0,0)=床の中央
  const d = open * 150; let q = R(-330, -640, 660, 640, tone('l'), 9) + R(-270, -520, 540, 520, open ? AL : K, 8);
  if (open) q += beams(0, -200, 14, W_).replace('<path', '<path clip-path="url(#dr)" opacity=".8"');
  for (const sd of [-1, 1]) { const x0 = sd < 0 ? -266 - d : 4 + d; q += R(x0, -520, 262, 520, W_, 8); for (let i = 1; i < 4; i++) q += P(`M${x0 + i * 65},-510L${x0 + i * 65},-90`, 'none', 6); q += P(`M${x0},-300L${x0 + 262},-300M${x0},-90L${x0 + 262},-90`, 'none', 6); }
  q += [0, 1, 2, 3].map(i => P(`M${-300 + i * 150},-560L${-154 + i * 150},-560L${-158 + i * 150},-400L${-296 + i * 150},-400Z`, A, 7) + T(-227 + i * 150, -480, 'やきとり'[i], 92, { f: 'mp', c: W_ })).join('') + R(-350, -590, 700, 34, W_, 8, 8);
  return g(x, y, s, `<clipPath id="dr"><rect x="-266" y="-516" width="532" height="512"/></clipPath>` + q);
}
const guest = (i, x, y, s, o = {}) => person(x, y, s, { hair: ['bob', 'short', 'bun', 'messy', 'pony'][i % 5], hc: [K, W_, tone(2), K, tone(1)][(i * 3 + 1) % 5], cloth: [tone(1), W_, A, tone('l'), K][(i * 2) % 5], glasses: i % 4 == 1, hat: i % 6 == 4, ...o });
function scenes(i, t) {
  let s = ''; const h = (n) => Math.sin(t * 7 + n) * 6;
  if (i == 0) return panel(FULL, t, -9, hook(t, t > at(0, .62) ? at(0, .62) : 0), 'none', .004);
  if (i == 1) {
    s += panel(TOP, t, S[1] - .1, R(0, 0, 1080, 800, tone('b'), 0) + beams(540, 480, 18, W_) + [0, 1, 2, 3].map(n => guest([0, 1, 4, 2][n], 180 + n * 240, 400 + h(n), .92, { hat: n % 2, eyes: n % 2 ? 'happy' : 'normal', mouth: 'open', armR: [[116, 170], [108, 66]], extra: g(8, -40, 1, stick(6)) })).join('')
      + R(0, 615, 1080, 200, W_, 8) + [200, 540, 870].map(x => C(x, 660, 100, tone(1), 6, 24)).join('') + label(540, 150, '食べ飲み放題', 76, pop(t, at(1, .25)), A));
    s += panel(BOT, t, at(1, .5), R(0, 700, 1080, 800, tone(2), 0) + shop(360, 1400, .88, 0) + sign(360, 1190, .92, '4', 0) + person(850, 1060, 1.02, { ...HERO, eyes: 'sad', mouth: 'sad', sweat: 1 }) + BIG(885, 850, 'ガーン', 84, { r: 8, c: K }), 'left');
  }
  if (i == 2) {
    s += panel(TOP, t, S[2] - .1, R(0, 0, 1080, 800, tone(1), 0) + rays(300, 480, 380, 60, 8) + person(275, 465, 1.12, { ...HERO, eyes: 'normal', mouth: 'open', brow: 1, armR: [[120, 170], [104, 70]] }) + scaleAt(715, 330, pop(t, at(2, .12)), bubble(725, 330, 245, 175, ['1人でも', 'やってみたい！'], 66, { tail: [430, 440], shout: 1 })), 'right');
    s += panel(BOT, t, at(2, .48), R(0, 700, 1080, 800, AL, 0) + [0, 1, 2].map(n => guest([1, 0, 4][n], 130 + n * 215, 1215 + h(n), .78, { eyes: 'happy', mouth: 'open', hat: 0 })).join('')
      + [['わたしも', 235, 985], ['ぼくも！', 500, 935]].map(([w, x, y], n) => scaleAt(x, y, pop(t, at(2, .55 + n * .1)), bubble(x, y, 138, 66, [w], 52, { tail: [x - 60 + n * 60, y + 125] }))).join('')
      + skewer(850, 1130, .95, 'shock', 'o', { r: Math.sin(t * 8) * 4, arms: 1 }) + BIG(985, 905, '!!', 120, { r: 10 }), 'left');
  }
  if (i == 3) {
    const f = at(3, .5), k = io(t, f - .22, .4), n = k < .5 ? '4' : '1', sy = Math.max(.03, Math.abs(1 - 2 * k)), op = out(t, f + .2, .5), sh = t > f && t < f + .35 ? Math.sin(t * 95) * 9 : 0;
    s += panel(FULL, t, S[3] - .1, `<g transform="translate(${sh} 0)">` + R(0, 0, 1080, 1500, t > f ? AL : tone(1), 0) + (t > f ? beams(540, 800, 24, W_, t * .1) : '') + rays(540, 800, 640, 80, 5) + shop(540, 1420, 1.22, op) + scaleAt(540, 640, 1 + .15 * Math.exp(-Math.max(0, t - f - .18) * 8) * (t > f + .18), sign(540, 690, 1.45, n, n == '1', sy))
      + scaleAt(540, 215, pop(t, at(3, .14)), burst(540, 215, 430, 128, 20, W_, 8, .86) + T(540, 185, '12月24日・25日', 62, { f: 'mp' }) + T(540, 254, '2日間だけ！', 72, { c: A }))
      + (op > 0 ? scaleAt(540, 1190, pop(t, f + .3), person(540, 1130, .98, { ...HERO, eyes: 'sparkle', mouth: 'open', armL: [[-140, 150], [-150, 40]], armR: [[140, 150], [150, 40]] })) + scaleAt(850, 960, pop(t, f + .35), BIG(850, 960, 'ガラッ', 110, { r: 10 })) : '') + '</g>', 'down');
  }
  if (i == 4) {
    const a = at(4, .5), v = Math.round(mix(1000, 13000, out(t, a, 1.1)) / 100) * 100, num = v >= 13000 ? '1万3000件超!' : v.toLocaleString('en') + '件';
    s += panel(box(40, 70, 1040, 520, 0, -50), t, S[4] - .1, R(0, 0, 1080, 600, W_, 0) + skewer(190, 330, .66, 'normal', 'smile', { arms: 2 }) + T(660, 175, '見込みは…', 62, { f: 'mp' }) + T(660, 300, '約1000件', 124) + guest(0, 420, 480, .0001), 'right');
    const c = []; for (let r = 0; r < 6; r++) for (let q = 0; q < 5 + (5 - r); q++) { const sc = .34 + r * .085, x = 540 + (q - (4 + 5 - r) / 2) * (122 + r * 30), y = 800 + r * 98, n = r * 11 + q * 7; c.push(scaleAt(x, y, pop(t, a + (5 - r) * .13 + rnd(n) * .2), guest(n, x, y + Math.sin(t * 9 + n) * 7, sc, { eyes: ['happy', 'normal', 'sparkle'][n % 3], mouth: 'open' }))); }
    s += panel(box(40, 550, 1040, 1410, -50, 0), t, at(4, .4), R(0, 400, 1080, 1100, AL, 0) + beams(540, 700, 26, W_, t * .1) + rays(540, 900, 560, 80, 6) + c.join('') + scaleAt(540, 655, 1 + .2 * Math.exp(-Math.max(0, t - a - 1) * 8) * (t > a + 1), BIG(540, 655, num, v >= 13000 ? 116 : 130, { r: -3 })) + note('※予約の件数。会社の見込みとの比較（報道より）'), 'up');
  }
  if (i == 5) {
    const w = at(5, .47), br = at(5, .84), L = []; const go = out(t, br + .1, .8);
    for (let n = 0; n < 9; n++) { const r = Math.floor(n / 3), q = n % 3, x = 120 + q * 185 + r * 34 + go * 420, y = 760 + r * 190; L.push(guest(n * 2 + 1, x, y + (go > 0 ? Math.abs(Math.sin(t * 14 + n)) * -26 : h(n)), .74 + r * .1, { eyes: t < w ? 'normal' : go > 0 ? 'happy' : 'sad', mouth: t < w ? 'smile' : go > 0 ? 'open' : 'sad' })); }
    const B_ = []; for (let r = 0; r < 7; r++) for (let q = 0; q < 2; q++) { const n = r * 2 + q, f = Math.max(0, t - br), x = 650 + q * 116 + (r % 2) * 20, y = 1350 - r * 125 - (1 - pop(t, w + r * .05)) * 900; B_.push(g(x + f * (300 + 500 * rnd(n)), y - f * 900 * rnd(n + 3) + f * f * 2200, 1, R(-58, -60, 116, 120, n % 3 ? W_ : tone(2), 8) + P('M-34,-30L-6,-34', 'none', 5), f * 300 * (rnd(n + 9) - .3))); }
    s += panel(FULL, t, S[5] - .1, R(0, 0, 1080, 1500, W_, 0) + R(610, 0, 480, 1500, tone('b'), 0) + (go > 0 ? beams(540, 900, 22, AL, 0) + rays(540, 900, 560, 80, 4) : '') + g(930, 1000, 1, skewer(0, 0, .72, go > 0 ? 'sparkle' : 'sad', go > 0 ? 'open' : 'sad', { arms: go > 0 ? 1 : 2 })) + L.join('') + (t > w ? B_.join('') : '')
      + (t < w ? scaleAt(400, 330, pop(t, at(5, .08)), bubble(400, 330, 330, 165, ['ずっと', '行きたかった！'], 78, { tail: [330, 620], shout: 1 })) : t < br ? scaleAt(540, 300, pop(t, w + .3), BIG(540, 290, '人数の壁', 185, { r: -3, c: K })) : scaleAt(540, 320, pop(t, br), BIG(540, 320, 'ドカーン', 220, { r: -6 }))), 'left');
  }
  if (i == 6) {
    const b = at(6, .79); if (t >= b) return panel(FULL, t, b, hook(t, 0), 'up', .004);
    s += panel(FULL, t, S[6] - .1, R(0, 0, 1080, 1500, tone('b'), 0) + beams(540, 600, 20, W_, t * .06) + R(110, 180, 860, 640, K, 12, 16) + R(135, 205, 810, 590, '#24302b', 0, 6) + T(540, 290, '売上アップのヒント', 74, { f: 'mp', c: W_ })
      + scaleAt(540, 440, pop(t, at(6, .4)), T(540, 440, '入れない理由', 122, { c: W_ })) + scaleAt(540, 560, pop(t, at(6, .52)), P('M540,520L540,580M510,556L540,590L570,556', 'none', 14, W_)) + scaleAt(540, 690, pop(t, at(6, .58)), T(540, 690, 'はずす！', 150, { c: A, sw: 14 }))
      + skewer(800, 1090, 1.02, 'happy', 'open', { arms: 1, r: Math.sin(t * 6) * 4 }) + person(330, 1080, 1.15, { ...HERO, eyes: 'sparkle', mouth: 'open', armL: [[-140, 190], [-120, 100]] }), 'right');
  }
  return s;
}
