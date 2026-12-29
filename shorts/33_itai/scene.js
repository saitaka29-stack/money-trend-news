// 遺体を買い続けた医師（漫画）。台本7文に合わせた7場面　差し色:#E8202A
const CY = 1480;
const CAP = [[ph(0, 0), CY, ['この箱の[中身]は']], [ph(0, 1), CY, ['[昨日まで]', '生きていた人です']],
  [ph(1, 0), CY, ['二百年前のイギリス']], [ph(1, 1), CY, ['[エディンバラ]']], [ph(1, 2), CY, ['医学の授業で使う', '[遺体]が']], [ph(1, 3), CY, ['[足りません]でした']],
  [ph(2, 0), CY, ['ある日']], [ph(2, 1), CY, ['[二人の男]が']], [ph(2, 2), CY, ['[病死した人]の', '遺体を売ります']], [ph(2, 3), CY, ['値段は']], [ph(2, 4), CY, ['[7ポンド10シリング]']],
  [ph(3, 0), CY, ['味をしめた二人は']], [ph(3, 1), CY, ['[待つのを]やめました']], [ph(3, 2), CY, ['自分たちで']], [ph(3, 3), CY, ['[作り始めた]んです']],
  [ph(4, 0), CY, ['犠牲者は']], [ph(4, 1), CY, ['[16人]']], [ph(4, 2), CY, ['それでも']], [ph(4, 3), CY, ['買い手の[医師]は']], [ph(4, 4), CY, ['[買い続けました]']],
  [ph(5, 0), CY, ['犯人の一人は']], [ph(5, 1), CY, ['[死刑]になり']], [ph(5, 2), CY, ['[解剖]されました']], [ph(5, 3), CY, ['骨は[今も]', '大学に残っています']],
  [ph(6, 0), CY, ['[出どころを聞かずに]', '買う人が']], [ph(6, 1), CY, ['[次の事件]を作る']], [ph(6, 2), CY, ['[仕入れ先]を', '確かめるのも']], [ph(6, 3), CY, ['[仕事]です']]];
const T_SH = ph(0, 1) + .1, T_BUY = ph(4, 2) - .12, T_BONE = ph(5, 3) - .12, T_Q = ph(6, 2) - .1;
const doc = o => hum({ hair: 'short', suit: K, bow: 1, beard: 0, ...o, mid: (o.mid || '') });
const thugA = o => hum({ hat: 'cap', suit: T2, tie: K, ...o }), thugB = o => hum({ hat: 'top', hatf: T3, suit: K, beard: K, ...o });
const room = () => wh(0, 0, 1080, 1920, W) + toneGrad(0, 0, 1080, 900, -1, 12) + P('M0,1290H1080V1920H0Z', K, 10, W);
// 箱と、壁にうつる人の影
function boxShadow(a, tag) {
  const q = a == null ? 0 : ease(pr(a, .28)), fl = 1 + .012 * Math.sin(NOW * 17);
  return room() + EL(540, 800, 500 * fl, 640 * fl, W, 0) + P('M-20,1290H1100V1940H-20Z', K, 10, W) + (q > 0 ? `<g transform="translate(540 1130) scale(${1.15 * fl} ${q * 1.15})">` + sil(0, 0, 1.95, {}) + '</g>' : '') + crate(540, 1140, 1.36, { lid: q > 0 ? -5 - Math.sin(NOW * 9) * 1.5 : 0, tag }) ;
}
function s0() {
  const on = NOW >= T_SH;
  return [mv(shake(T_SH), boxShadow(T_SH) + (on ? focus(540, 780, 560, 720, 60) : '')), on ? stamp(540, 250, '人間', 230, T_SH + .12, -7) : txt(540, 270, '中身は…[？]', 168, { out: '#fff', sw: 42, k: 1 + .03 * Math.sin(NOW * 6) })];
}
const city = () => black() + C(800, 210, 96, W, 0) + stars(22, 330) + P('M-20,560L120,470L190,400H230V330H262V356H290V330H322V300H352V330H384V300H414V330H446V400H500L620,500L1100,560V900H-20Z', T3, 9, W)
  + Array.from({ length: 8 }, (_, i) => { const x = i * 145 - 30, h = 150 + 90 * rnd(i + 3); return P(`M${x},900V${800 - h}L${x + 68},${730 - h}L${x + 136},${800 - h}V900Z`, K, 8, W) + [0, 1].map(k => wh(x + 32 + k * 50, 840 - h, 22, 34, rnd(i * 3 + k) > .4 ? W : K)).join(''); }).join('') + fog(560, 820, 6, .85);
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 2) - .1, no = ph(1, 3);
  const bot = wh(0, 780, 1080, 700) + toneGrad(0, 800, 1080, 500, -1, 9) + doc({ x: 800, y: 960, s: .72, e: NOW > no ? 'cry' : 'normal', brow: -1, m: NOW > no ? 'wavy' : 'open', aL: [[-190, 190], [-230, 90]], sweat: NOW > no })
    + P('M90,1185H650L700,1235H40Z', W, 11) + P('M110,1235V1330M630,1235V1330', 'none', 20) + (NOW > no ? sfx(370, 1075, 'からっぽ', 120, no, { f: R }) : txt(370, 1080, '？', 210, { f: K, st: W, k: pop(b + .3) })) + P('M0,1330H1080V1480H0Z', K, 10, W) + [90, 270, 450, 630, 810, 990].map((x, i) => G(x, 1380, 1, C(0, 0, 58, i % 2 ? T2 : K, 9, W) + P('M-88,150C-90,70 -50,52 0,52C50,52 90,70 88,150Z', K, 9, W))).join('');
  if (NOW < b) return [black() + G(540, 640, 1.62 + .05 * pr(a, 3), `<g transform="translate(-560 -520)">${city()}</g>`) + wh(0, 1250, 1080, 700, K), lab(540, 190, '約200年前', 100, a + .1, { bg: R })];
  return [black() + panel([[28, 28], [1052, 28], [1052, 720], [28, 770]], null, null, city()) + panel([[28, 810], [1052, 760], [1052, 1892], [28, 1892]], b, [0, 1100], bot + wh(0, 1400, 1080, 520, K)), lab(320, 130, 'エディンバラ', 64, 0, { bg: R }) + (NOW > b ? lab(300, 880, '医学の授業', 60, b + .2) : '')];
}
function s2() {
  const a = ph(2, 0) - .13, m = ph(2, 1) - .1, p = ph(2, 3) - .1, wk = Math.sin(NOW * 9) * 10;
  if (NOW < p) { const x = lerp(-700, 0, ease(pr(a + .1, .9)));
    return [black() + stars(26, 500) + lamp(930, 1330, 1.3, { dark: 1 }) + P('M0,1330H1080V1920H0Z', T3, 10, W) + G(x, wk * .5, 1, thugA({ x: 200, y: 770, s: 1, e: 'sly', m: 'sly', aL: [[-130, 270], [-40, 330]], aR: [[160, 280], [170, 330]] }) + thugB({ x: 800, y: 760, s: 1, e: 'sly', m: 'sly', aL: [[-160, 280], [-170, 340]], aR: [[130, 270], [40, 330]] }) + crate(500, 1130, 1.12, {})) + fog(1180, 1400, 4, .75), lab(540, 250, '病死した人の遺体', 78, ph(2, 2), { bg: R })]; }
  const t = ph(2, 4);
  return [toneGrad(0, 0, 1080, 1920, 1, 11) + focus(540, 800, 520, 640, 90) + crate(540, 1090, 1.15) + G(540, 770 + 14 * Math.sin(NOW * 3), pop(p), sack(0, 0, 1.7)) + (NOW > t ? Array.from({ length: 9 }, (_, i) => { const q = pr(t + i * .05, .5); return money(540 + (i - 4) * 105 * q, 720 - 330 * Math.sin(q * 2.2) + 210 * q + (i % 2) * 40, 44); }).join('') : ''), stamp(540, 270, '7ポンド10シリング', 92, t + .05, -5) + lab(540, 455, '買い取り', 84, p + .1)];
}
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 2) - .12, w = ph(3, 1), c = ph(3, 3);
  if (NOW < b) return [black() + focus(540, 760, 520, 640, 70, W) + thugA({ x: 300, y: 760, s: 1.35, shade: 2, m: 'grin', tilt: 6, aR: [[170, 250], [70, 320]] }) + thugB({ x: 790, y: 720, s: 1.35, shade: 2, m: 'grin', tilt: -6, aL: [[-170, 250], [-70, 320]] }) + wh(0, 1330, 1080, 600, K), txt(540, 265, '待つより…', 150, { k: pop(w), out: '#fff', sw: 36, f: W })];
  const q = ease(pr(b + .1, 1.5));   // 一人の人に、二つの影がのびていく
  return [wh(0, 0, 1080, 1920, K) + P('M540,150L1010,1290Q540,1430 70,1290Z', W, 0) + lamp(540, 560, .62, { dark: 1 }) + sil(540, 850, .95, { f: W, st: K, eye: 0 }) + EL(540, 856, 90, 18, K, 0)
    + [-1, 1].map(d => `<g transform="translate(${540 + d * 250} 1960) scale(${d} 1) skewX(-10)">` + sil(0, 0, lerp(1.2, 4.1, q)) + (q > .6 ? G(0, -248 * lerp(1.2, 4.1, q), 4.1, C(-20, 0, 9, R, 0) + C(20, 0, 9, R, 0)) : '') + '</g>').join(''), NOW > c ? txt(540, 290, '作り始めた', 180, { k: pop(c), f: R, st: W, sw: 40, out: K }) : ''];
}
function s4() {
  const a = ph(4, 0) - .13, st = (ph(4, 1, 1) - a - .25) / 16;
  if (NOW < T_BUY) { const n = clamp(Math.floor((NOW - a - .1) / st) + 1, 0, 16); let c = black();
    for (let i = 0; i < 16; i++) c += sil(165 + (i % 4) * 250, 690 + Math.floor(i / 4) * 215, .66, i < n ? { out: 1, oc: R } : { f: W, st: K });
    return [c, txt(540, 250, `${n}人`, 270, { f: n > 15 ? R : W, st: K, sw: 40, out: '#fff', k: 1 + .1 * Math.max(0, 1 - ((NOW - a - .1) % st) / .08) })]; }
  const t = T_BUY, k = Math.min(6, 1 + Math.floor((NOW - t) / .3)); let bx = '';
  for (let i = 0; i < k; i++) bx += crate(260 + (i % 2) * 24, 1190 - i * 158, .54 * pop(t + i * .3 - .05), { tag: '？' });
  return [toneGrad(0, 0, 1080, 1920, 1, 12) + P('M0,1280H1080V1920H0Z', K, 0) + bx + doc({ x: 760, y: 700, s: 1.02, glareless: 1, e: 'closed', m: 'line', aL: [[-200, 220], [-215, 120 + 16 * Math.sin(NOW * 10)]], front: money(-222, 62 + 16 * Math.sin(NOW * 10), 48) }), lab(760, 380, '買い手の医師', 62, ph(4, 3)) + (NOW > ph(4, 4) ? sfx(560, 230, 'また買う', 170, ph(4, 4), { f: R }) : '')];
}
function s5() {
  const a = ph(5, 0) - .13, t = ph(5, 1);
  if (NOW < T_BONE) { const z = 1 + .05 * pr(a, 2.5);
    const np = B(-400, -520, 800, 1080, W, 14) + txt(0, -430, '1829年の新聞', 84, { f: K, sw: 0 }) + P('M-360,-366H360M-360,-350H360', 'none', 6) + B(-340, -310, 680, 470, T3, 10) + thugA({ x: 0, y: -110, s: .82, noleg: 1, shade: 2, m: 'line', aL: [[-170, 230], [-60, 320]], aR: [[170, 230], [60, 320]] }).replace(/$/, '') + wh(-394, 166, 788, 380) + P('M-340,164H340', 'none', 10) + lines(230, 5, 660, 62);
    return [mv(shake(t), black() + focus(540, 760, 520, 660, 80, W) + G(540, 780, z, np, -3)), stamp(540, 690, '死刑', 260, t, -10) + stamp(600, 1130, '解剖', 190, ph(5, 2), 7)]; }
  return [toneGrad(0, 0, 1080, 1100, -1, 11) + P('M0,1240H1080V1920H0Z', T2, 12) + B(230, 290, 620, 1010, K, 16) + bones(540, 520, 1.08) + P('M280,330L420,330L280,620ZM470,330H520L280,860V750Z', W, 0, W, 'opacity=".28"') + B(190, 1200, 700, 120, W, 14) + txt(540, 1262, '大学の博物館', 72, { f: K, sw: 0 }) + [100, 980].map((x, i) => sil(x, 1390, 1, { f: K, st: W })).join(''), txt(540, 175, '今も[展示]', 140, { k: pop(T_BONE + .15), out: '#fff', sw: 34 })];
}
function s6() {
  const b = ph(6, 1) - .1;
  if (NOW < b) return [toneGrad(0, 0, 1080, 1920, -1, 12) + focus(540, 800, 540, 680, 60) + doc({ x: 540, y: 690, s: 1.35, e: 'sly', m: 'line', shade: 0, aL: [[-190, 250], [-150, 360]], aR: [[210, 250], [190, 130]], front: money(196, 70, 60) }) + wh(0, 1340, 1080, 600, K), say(300, 270, 250, 120, ['まあ、いいか'], 74, ph(6, 0) + .1, 470, 560)];
  if (NOW < T_Q) { const n = Math.floor((NOW - b) / .22); return [black() + [0, 1, 2, 3, 4].map(i => i <= n ? sil(140 + i * 200, 1230, 1.55 * pop(b + i * .22), { eye: 1, st: R }) : '').join('') + crate(540, 1170, .9), txt(540, 330, '次の事件', 200, { k: pop(b), f: R, st: W, sw: 44 })]; }
  const on = ph(6, 3); return [boxShadow(null, NOW > T_Q + .2 ? '？' : '') + focus(540, 900, 520, 640, 50), stamp(540, 330, '出どころは？', 138, T_Q + .15, -5) + (NOW > on ? lab(540, 610, '聞くのも、仕事', 92, on) : '')];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
