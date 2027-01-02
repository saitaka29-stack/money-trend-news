// ナイチンゲールの武器はグラフ（漫画）。台本7文に合わせた7場面　差し色:#E5307A
// 数字は1854年4月〜1856年3月の記録（HistData の Nightingale データ）。花びらの面積が死亡率
const CY = 1480;
const CAP = [[ph(0, 0), CY, ['[ナイチンゲール]の', '武器は']], [ph(0, 1), CY, ['[注射]ではなく']], [ph(0, 2), CY, ['1枚の[グラフ]でした']],
  [ph(1, 0), CY, ['[戦争]の病院で']], [ph(1, 1), CY, ['たくさんの兵士が']], [ph(1, 2), CY, ['亡くなっていました']],
  [ph(2, 0), CY, ['多くの人は']], [ph(2, 1), CY, ['[戦いの傷]が原因だと']], [ph(2, 2), CY, ['思うでしょう']],
  [ph(3, 0), CY, ['でも']], [ph(3, 1), CY, ['[記録]を数えると']], [ph(3, 2), CY, ['ずっと多かったのは']], [ph(3, 3), CY, ['[病気]だったんです']],
  [ph(4, 0), CY, ['ただ']], [ph(4, 1), CY, ['[数字の表]だけでは']], [ph(4, 2), CY, ['なかなか伝わらない']],
  [ph(5, 0), CY, ['そこで']], [ph(5, 1), CY, ['[花びら]のような', 'グラフに']], [ph(5, 2), CY, ['[ひと目]で']], [ph(5, 3), CY, ['[病気の多さ]が', 'わかります']],
  [ph(6, 0), CY, ['数字は']], [ph(6, 1), CY, ['[見せ方]で力が変わる']], [ph(6, 2), CY, ['彼女は、[グラフ]で']], [ph(6, 3, .45), CY, ['国に[訴えた]のです']]];
const DIS = [1.4, 6.2, 4.7, 150, 328.5, 312.2, 197, 340.6, 631.5, 1022.8, 822.8, 480.3], WND = [0, 0, 0, 0, .4, 32.1, 51.7, 115.8, 41.7, 30.7, 16.3, 12.8], OTH = [7, 4.6, 2.5, 9.6, 11.9, 27.7, 50.1, 42.8, 48, 120, 140.1, 68.6];
// 花びらのグラフ。原点=中心、q=咲きぐあい0〜1
const rose = (x, y, Rm, q = 1, r = 0) => { const pt = (i, v, f) => { const k = clamp(q * 1.9 - i * .075), R0 = Rm * Math.sqrt(v / 1022.8) * (1 + .18 * Math.sin(k * Math.PI)) * ease(k); if (R0 < 3) return ''; const a = (i * 30 - 180) * Math.PI / 180, b = a + Math.PI / 6; return P(`M0,0L${R0 * Math.cos(a)},${R0 * Math.sin(a)}A${R0},${R0} 0 0 1 ${R0 * Math.cos(b)},${R0 * Math.sin(b)}Z`, f, Math.max(4, Rm * .016)); };
  return G(x, y, 1, DIS.map((v, i) => pt(i, v, R) + (OTH[i] > WND[i] ? pt(i, OTH[i], K) + pt(i, WND[i], W) : pt(i, WND[i], W) + pt(i, OTH[i], K))).join(''), r); };
const FL = 1330, floor = (f = K) => wh(0, FL, 1080, 620, f) + P(`M0,${FL}H1080`, 'none', 12, f == K ? W : K);
const nur = o => hum({ hair: 'bun', hf: T2, suit: T2, skirt: 1, ...o, mid: P('M-62,176H62L74,300L112,548H-112L-74,300Z', W, 9) + P('M-62,176L-46,140M62,176L46,140M-78,304H78', 'none', 9) + (o.mid || '') });
// 白いレースの帽子を頭の上に足す
const flo = o => nur(o) + G(o.x, o.y + Math.sin(NOW * 4 + o.x) * 3 * (o.s || 1), o.s || 1, P('M-122,-96C-116,-196 116,-196 122,-96Q100,-116 78,-98Q52,-118 26,-100Q0,-120 -26,-100Q-52,-118 -78,-98Q-100,-116 -122,-96Z', W, 9), o.tilt || 0);
const gent = (i, o) => hum({ hair: ['old', 'short', 'old'][i], hf: T3, suit: [K, T3, K][i], beard: [W, null, T1][i], bow: 1, ...o });
const syr = (x, y, s, r = 0) => G(x, y, s, P('M0,-130V-250', 'none', 9) + B(-44, -130, 88, 250, W, 11, 10) + B(-32, 0, 64, 108, R, 0) + P('M-44,-70H-10M-44,-20H-10M-44,30H-10M-44,80H-10', 'none', 7) + P('M0,120V200M-54,206H54M-66,120H66', 'none', 15), r);
const sheet = (x, y, s, r, inner) => G(x, y, s, B(-310, -310, 620, 620, W, 14) + inner, r);
const T_G = ph(0, 2) - .08;
function s0() {
  const x0 = ph(0, 1) - .05;
  if (NOW < T_G) return [black() + focus(540, 760, 480, 620, 90, R) + flo({ x: 540, y: 820, s: 1.24, e: NOW > x0 ? 'closed' : 'normal', m: 'line', brow: 1, aL: [[-210, 240], [-120, 330]], aR: [[240, 220], [250, 60]], front: NOW < x0 ? '' : syr(268, -30, .95, 14 + 6 * Math.sin(NOW * 9)) }) + floor(),
    txt(540, 200, '最強の[武器]は？', 132, { out: '#fff', sw: 40, k: .96 + .04 * Math.sin(NOW * 9) }) + (NOW > x0 ? stamp(540, 400, 'ちがう', 120, x0 + .3, -5) : txt(850, 800, '？', 260, { f: W, out: '#fff', sw: 50, k: pop(.2) }))];
  const k = pop(T_G, .3);
  return [black() + mv(shake(T_G, .4, 24), black() + focus(540, 800, 440, 560, 100, W) + flo({ x: 540, y: 560, s: 1.1, e: 'normal', m: 'open', brow: 1.5, aL: [[-260, 180], [-250, 290]], aR: [[260, 180], [250, 290]] }) + sheet(540, 1010, lerp(.3, 1.1, k), -4, rose(50, -92, 365, 1)) + [196, 884].map(v => C(v, 930, 36, W, 10)).join('')) + wh(0, 1385, 1080, 540, K), sfx(540, 190, 'ドンッ！', 180, T_G, { f: R })];
}
const bed = (x, y, s, o = {}) => G(x, y, s, P('M-210,-180V60M210,-90V60', 'none', 16, W) + B(-210, -60, 420, 66, W, 10) + B(-190, -104, 110, 48, W, 8, 16) + (o.gone ? P('M-70,-60C-60,-130 150,-120 196,-60Z', 'none', 7, W, 'stroke-dasharray="14 14"') : C(-122, -116, 38, W, 9) + P('M-140,-118h12M-118,-118h12', 'none', 6) + P('M-160,-136Q-122,-160 -86,-136', 'none', 14) + P('M-74,-60C-60,-140 150,-128 200,-60Z', T1, 10)));
const lantern = (x, y) => C(x, y + 20, 130 + 8 * Math.sin(NOW * 9), 'rgba(229,48,122,.35)', 0) + G(x, y, 1, P('M-30,-40Q0,-84 30,-40', 'none', 9, W) + B(-34, -40, 68, 100, W, 9, 8) + P('M0,44C-18,20 -4,8 0,-16C10,6 18,22 0,44Z', R, 5) + B(-42, 56, 84, 18, K, 7));
const ORD = [3, 7, 1, 5, 0, 8, 2, 6, 4];
function s1() {
  const a = ph(1, 0) - .13, g = ph(1, 2) - .05, x = lerp(330, 640, clamp((NOW - a) / 3.2)); let c = '';
  for (let r = 0; r < 3; r++) for (let i = 0; i < 3; i++) { const k = r * 3 + i; c += bed(190 + i * 350, 610 + r * 190, .74, { gone: NOW > g + ORD[k] * .07 && k % 4 != 1 }); }
  return [black() + P('M0,420H1080', 'none', 8, W) + [180, 540, 900].map(q => P(`M${q - 70},360V200Q${q},110 ${q + 70},200V360Z`, K, 10, W) + P(`M${q},150V360M${q - 70},270H${q + 70}`, 'none', 7, W)).join('') + c + flo({ x, y: 900, s: .74, e: NOW > g ? 'cry' : 'normal', m: NOW > g ? 'wavy' : 'line', brow: -1.4, aR: [[210, 240], [230, 210]], front: lantern(232, 260) }) + wh(0, 1350, 1080, 600, K), lab(540, 90, '約170年前 クリミア戦争', 64, a + .1, { bg: R })];
}
const sword = (x, y, s, r = 0) => G(x, y, s, P('M-18,40V-240L0,-280L18,-240V40Z', W, 10) + P('M0,-230V30', 'none', 5) + B(-76, 40, 152, 30, K, 8, 8) + B(-16, 70, 32, 90, T2, 9) + C(0, 172, 24, K, 7), r);
// ばい菌のキャラ（病気）
const germ = (x, y, s, o = {}) => { const t = NOW * 5 + x; return G(x, y, s, Array.from({ length: 11 }, (_, i) => { const a = i / 11 * 6.283 + Math.sin(t * .4) * .1, l = 176 + 10 * Math.sin(t + i); return P(`M${120 * Math.cos(a)},${120 * Math.sin(a)}L${l * Math.cos(a)},${l * Math.sin(a)}`, 'none', 17, R) + C(l * Math.cos(a), l * Math.sin(a), 20, R, 8, R); }).join('') + C(0, 0, 138, R, 12) + P('M-76,-36L-22,-14Q-28,18 -52,18Q-74,12 -76,-36ZM76,-36L22,-14Q28,18 52,18Q74,12 76,-36Z', W, 8) + C(-44, -2, 9, K, 0) + C(44, -2, 9, K, 0) + P('M-66,46Q0,70 66,46Q50,104 0,104Q-50,104 -66,46Z', W, 8) + P('M-28,60V98M0,64V104M28,60V98', 'none', 6), o.r || 0); };
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .05;
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1200, -1, 9) + [0, 1, 2].map(i => gent(i, { x: 200 + i * 340, y: 880 + (i == 1 ? 40 : 0), s: .82, e: NOW > b ? 'normal' : 'closed', m: NOW > b ? 'open' : 'line', look: 6 - i * 6, aR: [[190, 250], [96, 176]] })).join('') + floor(),
    G(540, 420, pop(a + .1), burst(0, 0, 480, 280, 20, W, 11) + (NOW > b ? G(-210, 30, .8 * pop(b), sword(0, 20, 1, 24) + sword(0, 20, 1, -24)) + txt(130, -50, '原因は', 84, { f: K, sw: 0 }) + txt(130, 70, '傷だ！', 140, { f: R, sw: 0 }) : txt(0, 0, '原因は…', 130, { f: K, sw: 0 })))];
}
const fmt = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, ',');
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .1, c = ph(3, 2) - .05, d = ph(3, 3) - .06;
  if (NOW < c) { const q = Math.sin(NOW * 18) * 16; return [wh(0, 0, 1080, 1920) + focus(540, 760, 480, 620, 70) + flo({ x: 540, y: 690, s: 1.16, e: 'normal', look: 0, m: 'line', brow: 1.2, aL: [[-230, 260], [-150, 420]], aR: [[230, 260], [120 + q, 380]] }) + B(140, 1090, 800, 200, W, 13) + P('M540,1090V1290', 'none', 10) + [0, 1, 2].map(r => [0, 1, 2, 3].map(i => { const s = i + r * 4, on = NOW > a + .2 + s * .1; return on ? P(Array.from({ length: 4 }, (_, j) => `M${180 + i * 186 + j * 26},${1112 + r * 58}v40`).join('') + `M${170 + i * 186},${1150 + r * 58}l104,-36`, 'none', 7, r == 1 ? K : R) : ''; }).join('')).join('') + G(660 + q, 1120, 1, P('M0,0L70,-150', 'none', 20) + P('M0,0L70,-150', 'none', 7, W)) + B(-20, 1290, 1120, 60, T2, 12) + wh(0, 1345, 1080, 600, K), sfx(540, 210, 'カリカリ…', 150, b, { f: W })]; }
  const on = NOW > d, k = on ? pop(d, .3) : 0, n = on ? 14476 * ease(pr(d, .6)) : 0;
  return [black() + mv(shake(d, .4, 24), black() + focus(380, 760, 420, 520, 90, W) + (on ? germ(380, 800, 1.95 * k) : txt(380, 790, '？', 420, { f: R, out: '#fff', sw: 60 })) + sword(880, 980, .72, 16)) + floor(),
    (on ? sfx(380, 250, '病気！', 190, d, { f: R }) + lab(340, 1230, fmt(n) + '人', 72, d, { bg: R }) : '') + lab(880, 700, '傷', 72, c) + lab(865, 1230, '1,758人', 54, c) + txt(540, 90, '1854〜56年 イギリス軍の記録', 50, { out: '#fff', sw: 16 }) + (on ? txt(800, 420, '約[8倍]', 130, { out: '#fff', sw: 38, k: pop(d + .45) }) : '')];
}
const COL = [-255, -95, 85, 235];
const TB = (x, y, s, r) => G(x, y, s, B(-330, -400, 660, 800, W, 13) + B(-330, -400, 660, 90, K, 8) + ['月', '病気', '傷', '他'].map((h, j) => txt(COL[j], -353, h, 54, { sw: 0 })).join('') + Array.from({ length: 11 }, (_, i) => [(i + 4) % 12 + 1, DIS[i + 1], WND[i + 1], OTH[i + 1]].map((v, j) => txt(COL[j], -268 + i * 62, String(v), 42, { f: K, sw: 0 })).join('') + P(`M-300,${-236 + i * 62}H300`, 'none', 3)).join(''), r);
function s4() {
  const a = ph(4, 0) - .13, c = ph(4, 2) - .1;
  if (NOW < c) { const z = 1 + .06 * pr(a, 1.6); return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1920, 1, 9) + TB(540, 800, 1.25 * z, -2) + wh(0, 1385, 1080, 540, K), (NOW > ph(4, 1) ? sfx(540, 170, 'ビッシリ', 168, ph(4, 1), { f: W }) : '')]; }
  const zz = [0, 1, 2].map(i => [0, 1].map(j => { const t = (NOW * .6 + j / 2 + i * .2) % 1; return txt(260 + i * 340 + t * 60, 560 - t * 240, 'Z', 70 + 60 * t, { f: W, sw: 20 }); }).join('')).join('');
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1200, -1, 12) + [0, 1, 2].map(i => gent(i, { x: 200 + i * 340, y: 800 + Math.sin(NOW * 2.4 + i) * 12, s: .86, tilt: [-14, 12, -10][i], e: 'closed', m: 'tea' })).join('') + B(-20, 1130, 1120, 220, W, 13) + [200, 540, 880].map((x, i) => G(x, 1180, .2, B(-330, -200, 660, 400, W, 30) + P('M-260,-100H260M-260,0H260M-260,100H260', 'none', 26), [-8, 5, -4][i])).join('') + wh(0, 1345, 1080, 600, K), zz + txt(540, 200, 'ねむい…', 170, { out: '#fff', sw: 46, k: pop(c + .05) })];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .1, e = ph(5, 2) - .05, q = clamp((NOW - b) / 1.5), fly = clamp((NOW - a) / .9);
  const digits = NOW < b + .5 ? Array.from({ length: 34 }, (_, i) => { const t = clamp(fly * 1.5 - rnd(i) * .5), th = rnd(i + 20) * 6.283 + t * 3, r = 760 * (1 - ease(t)); return t < 1 ? txt(620 + r * Math.cos(th), 720 + r * Math.sin(th), String(DIS[i % 12]), 64, { f: K, st: W, sw: 16 }) : ''; }).join('') : '';
  const z = NOW > e ? 1 + .05 * pop(e) : 1;
  return [wh(0, 0, 1080, 1920) + (NOW > e ? focus(560, 840, 600, 640, 90, K) : toneGrad(0, 0, 1080, 1300, 1, 5)) + G(620, 720, z, rose(0, 0, 570, q, 0)) + wh(0, 1385, 1080, 540, K),
    digits + (NOW > e ? sfx(540, 150, 'ひと目でわかる！', 118, e, { f: R, r: -4 }) + lab(520, 1040, '病気', 100, e + .15, { bg: W, f: R, r: -6 }) + lab(250, 1190, '白＝傷', 66, e + .4, { bg: W, f: K }) + lab(250, 1300, '黒＝その他', 50, e + .55) : txt(540, 130, '数字が[花]になる', 104, { out: '#fff', sw: 32, k: pop(a + .1) }))];
}
function s6() {
  const a = ph(6, 0) - .13, b = ph(6, 1) - .05, c = ph(6, 2) - .1, d = ph(6, 3, .45);
  if (NOW < c) return [black() + panel([[28, 28], [1052, 28], [1052, 640], [28, 700]], null, null, wh(0, 0, 1080, 720) + toneGrad(0, 0, 1080, 720, -1, 9) + TB(268, 380, .68, -4) + gent(0, { x: 700, y: 420, s: .84, e: 'closed', m: 'tea', tilt: 12 }))
    + panel([[28, 750], [1052, 690], [1052, 1892], [28, 1892]], b, [0, 1100], focus(700, 1040, 330, 320, 80) + rose(330, 1070, 290, 1) + gent(0, { x: 780, y: 1040, s: .92, e: 'shock', m: 'shock', aL: [[-210, 200], [-130, 50]], aR: [[210, 200], [130, 50]] }) + wh(0, 1385, 1080, 540, K)), lab(560, 110, '表', 90, a + .05) + (NOW > b ? lab(250, 800, 'グラフ', 76, b + .1, { bg: R }) + sfx(800, 800, 'ハッ！', 120, b + .2, { f: R }) : '')];
  const on = NOW > d;
  return [black() + mv(shake(d, .4, 20), black() + focus(540, 700, 460, 520, 100, R) + flo({ x: 540, y: 560, s: 1.1, e: on ? 'normal' : 'closed', m: on ? 'open' : 'line', brow: 1.5, aL: [[-260, 180], [-250, 290]], aR: [[260, 180], [250, 290]] }) + sheet(540, 1000, 1.02, -4, rose(50, -92, 365, 1)) + [220, 860].map(x => C(x, 930, 36, W, 10)).join('') + [110, 970].map(x => sil(x, 1390, 1.1, { f: K, st: W, eye: 1 })).join('')) + wh(0, 1385, 1080, 540, K), (on ? sfx(540, 190, '国を動かせ！', 148, d, { f: W, r: -4 }) : '')];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
