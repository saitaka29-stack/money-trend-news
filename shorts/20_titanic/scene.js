// タイタニックの楽団員（漫画）。台本7文に合わせた7場面
const CAP = [[ph(0, 0), 1560, ['沈む[タイタニック]で']], [ph(0, 1), 1560, ['[最後まで演奏]した', '楽団がいました']],
  [ph(1, 0), 1560, ['[8人全員]が']], [ph(1, 1), 1560, ['帰ってきませんでした']],
  [ph(2, 0), 960, ['およそ[2週間後]']], [ph(2, 1), 960, ['[21歳]の', 'バイオリン奏者の父に']], [ph(2, 2), 960, ['[手紙]が届きます']],
  [ph(3, 0), 1560, ['中身は…']], [ph(3, 1), 1560, ['[お悔やみ]ではなく']], [ph(3, 2), 1560, ['息子の[制服代]の', '請求書']],
  [ph(4, 0), 1560, ['送ったのは']], [ph(4, 1), 1560, ['楽団員を[船に紹介]', 'していた会社']],
  [ph(5, 0), 1560, ['遺族が[補償]を', '求めても']], [ph(5, 1), 1560, ['[船会社]は']], [ph(5, 2), 1560, ['「うちの社員では', '[ない]」']],
  [ph(6, 0), 1560, ['[責任の持ち主]は']], [ph(6, 1), 1560, ['[事故の前]に', '決めておくもの']]];
const T_BILL = ph(0, 1) + .15, T_SEI = ph(3, 2) + .2, T_NO = ph(5, 2);
const night = (h = 1920) => black() + stars(44, 800);
function s0() {
  const on = NOW >= T_BILL, z = 1.02 + .04 * pr(0, 3);
  const c = night() + liner(560, 640, .92, 13 + NOW * .8) + sea(960 - NOW * 8, { n: 2, gap: 150 }) + P('M-40,1330L1120,1200V1930H-40Z', T1, 14) + P('M-40,1420L1120,1290M-40,1540L1120,1410M-40,1680L1120,1560', 'none', 7)
    + player({ x: 500, y: 940, s: 1.12, hair: 'short', rot: -6 });
  return [mv(shake(T_BILL), G(540, 960, z, `<g transform="translate(-540 -960)">${c}</g>`)), on ? stamp(540, 330, '請求書', 210, T_BILL, -7) + txt(540, 150, '遺族に届いたのは', 84, { out: '#fff', sw: 26 }) : txt(540, 250, '命がけの[演奏]', 132, { out: '#fff', sw: 34 })];
}
function s1() {
  const a = ph(1, 0), st = (PH[1][1][1] - .35) / 8; let c = night() + P('M-40,700L1120,560V1930H-40Z', T1, 12) + P('M-40,560L1120,420M-40,560V700M250,524V664M540,490V630M830,455V595M1100,425V560', 'none', 12, W);
  for (let i = 0; i < 8; i++) { const r = i < 4 ? 0 : 1, x = 150 + (i % 4) * 255, y = (r ? 1010 : 660) - (i % 4) * 26, t = a + .15 + [6, 1, 4, 3, 0, 7, 2, 5][i] * st, f = [player, cellist][[0, 1, 0, 1, 1, 0, 1, 0][i]]({ x, y, s: .62, hf: [K, T2, K, T3, T2, K, K, T3][i], seed: i, beard: i == 1 || i == 6 ? K : 0 }); c += NOW > t ? ghost(f, K, W) : f; }
  const n = Math.max(0, 8 - Array.from({ length: 8 }, (_, i) => a + .15 + i * st).filter(t => NOW > t).length);
  return [c + sea(1430 - 90 * pr(a, 2.2), { n: 4, gap: 110 }), txt(540, 230, `${n}人`, 260, { f: n ? W : R, out: '#fff', sw: 40, k: 1 + .12 * Math.max(0, 1 - ((NOW - a - .15 + 9 * st) % st) / .12) })];
}
const father = o => hum({ hair: 'old', beard: T1, suit: T2, ...o });
function s2() {
  const a = ph(2, 0) - .15, b = ph(2, 1) - .1, c = ph(2, 2) - .05;
  const top = black() + stars(20, 300) + C(800, 230, 100, W, 0) + sea(480, { n: 4, gap: 90, h: 16 }) + violin(400, 560 + 10 * Math.sin(NOW * 2), .95, 72);
  const pa = o => father({ x: 360, y: 1300, s: 1.05, e: NOW > c ? 'normal' : 'calm', brow: -1, look: 10, aR: [[200, 250], [NOW > c ? 210 : 150, NOW > c ? 200 : 360]] }), bot = NOW < b + .1 ? P('M0,1000H1080V1920H0Z', T2, 0) + ghost(pa(), K, K) : toneGrad(0, 1050, 1080, 900, -1, 9) + B(600, 1090, 420, 900, T2, 14) + B(650, 1140, 140, 230, W, 9) + B(830, 1140, 140, 230, W, 9) + P('M0,1860H1080', 'none', 12) + father({ x: 360, y: 1300, s: 1.05, e: NOW > c ? 'normal' : 'calm', brow: -1, look: 10, aR: [[200, 250], [NOW > c ? 210 : 150, NOW > c ? 200 : 360]] }) + (NOW > c - .1 ? envl(lerp(1200, 640, ease(pr(c - .1, .35))), 1470, .95, -8) : '');
  return [black() + panel([[28, 28], [1052, 28], [1052, 810], [28, 770]], a, [0, -900], top) + panel([[28, 1100], [1052, 1140], [1052, 1892], [28, 1892]], a + .2, [0, 900], bot), ''];
}
function s3() {
  const a = ph(3, 0) - .1, b = ph(3, 1) - .05, on = NOW > T_SEI;
  if (!on) { const q = ease(pr(a, .4)); return [toneGrad(0, 0, 1080, 1920, 1, 10) + focus(540, 860, 480, 620, 60) + G(540, 1100 - 220 * q, 1.12, paper(0, 0, 1, -3, (NOW > b ? txt(0, -230, 'お悔やみ', 110, { f: K, sw: 0, k: pop(b) }) : '') + (NOW > b ? lines(-90, 6) : '') + (NOW > b + .45 ? P(`M-250,-150L${lerp(-250, 250, pr(b + .45, .15))},${lerp(-150, -310, pr(b + .45, .15))}`, 'none', 26, R) : ''))) + envl(540, 1330, 2.4)]; }
  const c = black() + focus(540, 760, 500, 620, 100, W) + G(540, 700, 1.06, paper(0, 0, 1, 3, txt(0, -290, '請求書', 150, { f: R, sw: 0, font: 'DG' }) + P('M-250,-190H250', 'none', 12) + txt(0, -100, '制服代', 120, { f: K, sw: 0 }) + lines(10, 3) + P('M-250,190H250V330H-250Z', 'none', 10) + txt(0, 262, 'お支払いください', 56, { f: K, sw: 0 })));
  return [mv(shake(T_SEI), c), G(880, 1190, .64 * pop(T_SEI + .35), C(0, 20, 230, W, 14) + father({ x: 0, y: 0, s: .95, e: 'shock', m: 'shock', noleg: 1, suit: W }).replace(/$/, ''))];
}
const fig = (x, y, s, f) => G(x, y, s, C(0, -70, 40, f, 9) + P('M-58,70C-60,-10 -40,-24 0,-24C40,-24 60,-10 58,70Z', f, 9));
function s4() {
  const a = ph(4, 0) - .1, b = ph(4, 1) - .05;
  if (NOW < b) return [black() + focus(540, 760, 420, 560, 70, W) + hum({ x: 540, y: 740, s: 1.5, shade: 2, m: 'line', hair: 'short', suit: T1 }), sfx(540, 260, 'ゴゴゴ', 210, a, { f: R, sh: 5 })];
  const k = pr(b + .75, .3), k2 = pr(b + 1.05, .3), ar = (x, y0, y1, q) => q <= 0 ? '' : P(`M${x},${y0}V${lerp(y0, y1, q)}`, 'none', 26, R) + P(`M${x - 50},${lerp(y0, y1, q) - 44 * Math.sign(y1 - y0)}L${x},${lerp(y0, y1, q)}L${x + 50},${lerp(y0, y1, q) - 44 * Math.sign(y1 - y0)}`, 'none', 26, R);
  return [toneGrad(0, 0, 1080, 1920, 1, 9) + G(540, 330, pop(b), B(-250, -150, 500, 300, W, 13) + P('M-290,-150L-230,-240H230L290,-150Z', K, 10) + txt(0, 0, '紹介会社', 104, { f: K, sw: 0 }))
    + G(540, 790, pop(b + .3), [-330, -110, 110, 330].map(q => fig(q, 0, 1, W) + violin(q + 46, 34, .3, 24)).join('')) + ar(540, 500, 660, k) + ar(540, 880, 985, k2) + (NOW > b + .9 ? G(540, 1230, .68 * pop(b + .9), liner(0, 0, 1)) + lab(540, 1385, '船会社', 64, b + 1.1) : ''), lab(870, 615, '楽団員', 56, b + .45, { bg: R })];
}
function s5() {
  const a = ph(5, 0) - .1, b = ph(5, 1) - .05;
  if (NOW < b) return [toneGrad(0, 0, 1080, 1920, -1, 11) + focus(540, 760, 520, 640, 50) + father({ x: 730, y: 640, s: 1.25, e: 'cry', brow: -1.4, m: 'wavy', suit: T2 }) + hum({ x: 360, y: 760, s: 1.25, hair: 'bun', skirt: 1, suit: K, e: 'cry', brow: -1.4, m: 'wavy', aL: [[-170, 240], [-60, 250]], aR: [[170, 240], [60, 250]] })];
  const no = NOW > T_NO, c = (no ? focus(540, 900, 470, 700, 110) : toneGrad(0, 0, 1080, 1920, 1, 10)) + hum({ x: 540, y: 830, s: 1.6, hat: 'top', hair: 'short', beard: K, suit: K, bow: 1, brow: 1, e: no ? 'sly' : 'closed', m: 'line', armsUnder: 0, aL: [[-190, 250], [60, 300]], aR: [[190, 250], [-60, 330]] });
  return [mv(shake(T_NO), c) , no ? say(540, 300, 440, 170, ['うちの社員では[ない]'], 74, T_NO, 560, 580, { shout: 1 }) : lab(540, 200, '船会社', 90, b)];
}
function s6() {
  const a = ph(6, 0) - .1, b = ph(6, 1), z = 1 + .04 * pr(a, 3), blink = .35 + .65 * Math.abs(Math.sin((NOW - b) * 5));
  if (NOW < b) return [black() + focus(540, 800, 460, 600, 70, W) + G(540, 780, 1.25 * z, paper(0, 0, 1, -2, txt(0, -290, '契約書', 120, { f: K, sw: 0 }) + lines(-190, 4) + txt(-120, 110, '責任者', 84, { f: K, sw: 0 }) + `<g opacity="${blink}">` + P('M-250,170H250V320H-250Z', 'none', 14, R) + '</g>' + txt(0, 250, NOW > a + .5 ? '？' : '', 130, { f: R, sw: 0, k: pop(a + .5) })))];
  const t = NOW - b; return [night() + C(540, 470, 190, W, 0) + sea(780, { n: 5, gap: 150, h: 18 }) + G(540, 960 + 14 * Math.sin(t * 2), 1, violin(0, 0, 2.1, 64 + 3 * Math.sin(t * 1.6), T1)) + sea(1130, { n: 4, gap: 140, h: 20 }), txt(540, 215, '最後の[演奏]', 130, { k: pop(b + .9), out: '#fff', sw: 32 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
