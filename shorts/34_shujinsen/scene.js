// 4人に1人が死んだ囚人船（漫画）。台本7文に合わせた7場面　差し色:#FFB800
const CY = 1480, RED = '#FFB800';
const CAP = [[ph(0, 0), CY, ['この船では']], [ph(0, 1), CY, ['乗った人の']], [ph(0, 2), CY, ['[4人に1人]が', '死にました']],
  [ph(1, 0), CY, ['[1790年]']], [ph(1, 1), CY, ['イギリスから']], [ph(1, 2), CY, ['オーストラリアへ', '[囚人]を運ぶ船です']],
  [ph(2, 0), CY, ['船会社がもらうお金は']], [ph(2, 1), CY, ['1人およそ[17ポンド]']], [ph(2, 2), CY, ['ただし']], [ph(2, 3), CY, ['[乗せた人数]分']],
  [ph(3, 0), CY, ['途中で[死んでも]']], [ph(3, 1), CY, ['金額は[同じ]']], [ph(3, 2), CY, ['千人あまりのうち']], [ph(3, 3), CY, ['[273人]が']], [ph(3, 4), CY, ['海で亡くなりました']],
  [ph(4, 0), CY, ['そこで国は']], [ph(4, 1), CY, ['[払い方]を変えます']], [ph(4, 2), CY, ['[生きて着いた]', '人の分だけ']], [ph(4, 3), CY, ['お金を[上乗せ]']],
  [ph(5, 0), CY, ['これも[後押し]になり']], [ph(5, 1), CY, ['亡くなる人は', '[減って]いきました']],
  [ph(6, 0), CY, ['人は']], [ph(6, 1), CY, ['[お金が出る方]へ動く']], [ph(6, 2), CY, ['[何に払うか]が']], [ph(6, 3), CY, ['[命]を分けるんです']]];
const T_D = ph(0, 2) + .15, T_GRID = ph(3, 2) - .12, T_NEW = ph(4, 1), T_FOUR = ph(6, 2) - .12;
const wave = y => sea(y, { n: 5, gap: 110, h: 24 });
// 船底。4人のうち1人が輪郭だけになる
function hold(dead, a = 0) {
  let c = black() + P('M540,90L1080,1290H0Z', T3, 0) + Array.from({ length: 6 }, (_, i) => P(`M0,${150 + i * 190}H1080`, 'none', 9, '#555')).join('') + P('M90,0V1300M990,0V1300', 'none', 40, W) + P('M90,0V1300M990,0V1300', 'none', 24) + G(540, 150 + 8 * Math.sin(NOW * 2), 1, P('M0,-170V-20', 'none', 9, W) + B(-50, -20, 100, 116, W, 10) + P('M0,78C-30,50 0,20 0,0C24,24 32,54 0,78Z', R, 5), 6 * Math.sin(NOW * 1.6));
  [0, 1, 2, 3].forEach(i => { const x = 165 + i * 250, d = dead && i == 2; c += sil(x, 1240, 2.15, d ? { out: 1 } : { f: K, st: W, eye: 1 }) ; });
  c += Array.from({ length: 24 }, (_, i) => `<ellipse cx="${i * 48}" cy="${1130 + 26 * Math.abs(Math.sin((i * 48 + 85) / 250 * Math.PI))}" rx="${i % 2 ? 28 : 24}" ry="${i % 2 ? 7 : 15}" fill="none" stroke="#fff" stroke-width="10"/>`).join('');   // 全員をつなぐ鎖
  return c + P('M0,1240H1080V1920H0Z', K, 12, W);
}
const boss = o => hum({ hat: 'top', suit: K, beard: K, bow: 1, ...o });
function s0() {
  const on = NOW >= T_D;
  return [mv(shake(T_D), hold(on)), on ? txt(540, 360, '4人に[1人]', 210, { k: pop(T_D), out: '#fff', sw: 44 }) : txt(540, 360, 'なぜ[消える]？', 150, { out: '#fff', sw: 36 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .12, q = ease(pr(b + .5, 2));
  const top = black() + stars(30, 380) + C(850, 170, 80, W, 0) + galleon(540, 640, .72, 3 * Math.sin(NOW * 1.5)) + sea(650, { n: 4, gap: 60, h: 16 });
  const pt = u => { const m = 1 - u; return [m * m * m * 235 + 3 * m * m * u * 190 + 3 * m * u * u * 420 + u * u * u * 850, m * m * m * 960 + 3 * m * m * u * 1300 + 3 * m * u * u * 1390 + u * u * u * 1260]; };
  let d = ''; for (let i = 0; i <= 40 * q; i++) d += (i ? 'L' : 'M') + pt(i / 40);
  const e = pt(q), bot = wh(0, 780, 1080, 1140) + Array.from({ length: 12 }, (_, i) => P(`M${rnd(i) * 1000},${860 + rnd(i + 9) * 520}q22,-16 44,0t44,0`, 'none', 5)).join('')
    + P('M190,880L230,840L262,880L248,920L290,980L262,1010L196,1006L214,960L186,930Z', K, 6) + P('M330,1000L420,960L470,1010L440,1080L520,1130L540,1240L480,1330L430,1240L360,1190L320,1090Z', T1, 8) + P('M590,900L760,880L900,930L860,1030L760,1050L720,1130L680,1040L600,1010Z', T1, 8) + P('M730,1230L800,1180L850,1200L890,1170L960,1250L950,1330L870,1360L800,1320L740,1330Z', K, 6)
    + P(d, 'none', 26, W) + P(d, 'none', 14, R, 'stroke-dasharray="30 24"') + (NOW > b + .4 ? galleon(e[0], e[1] + 10, .17) : '');
  if (NOW < b) return [black() + stars(44, 700) + C(850, 420, 100, W, 0) + galleon(500, 1060, 1.02, 3 * Math.sin(NOW * 1.5)) + sea(1080, { n: 5, gap: 100 }), lab(540, 190, '1790年', 120, a + .1, { bg: R, f: K })];
  return [black() + panel([[28, 28], [1052, 28], [1052, 730], [28, 770]], null, null, top) + panel([[28, 810], [1052, 770], [1052, 1892], [28, 1892]], b, [0, 1100], bot + wh(0, 1400, 1080, 520, K)), lab(290, 125, '1790年', 78, 0, { bg: R, f: K }) + (NOW > b ? lab(430, 860, 'イギリス', 46, b + .2) + lab(790, 1120, 'オーストラリア', 46, ph(1, 2)) : '')];
}
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .1, c = ph(2, 2) - .1;
  if (NOW < b) return [toneGrad(0, 0, 1080, 1920, 1, 11) + focus(540, 760, 540, 680, 70) + boss({ x: 540, y: 740, s: 1.4, e: 'sly', m: 'grin', aL: [[-200, 220], [-170, 130]], aR: [[200, 220], [170, 130]], front: money(-176, 80, 58) + money(176, 80, 58) }) + wh(0, 1370, 1080, 560, K), lab(540, 170, '船会社', 96, a + .1)];
  // 船に乗るたびに、お金が増える
  const n = Math.floor(clamp((NOW - b) / .36, 0, 12)); let ppl = '';
  for (let i = 0; i < 9; i++) { const u = (NOW - b) * 230 - i * 170; if (u > -260 && u < 760) ppl += sil(u + 40, 1240 - Math.max(0, u - 160) * .38, .8, { f: K, st: W, eye: 1 }); }
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 800, -1, 9) + sea(1190, { n: 3, gap: 90 }) + P('M0,1250H270L820,1040V1080L300,1290V1920H0Z', W, 12) + ppl + P('M640,860H1100V1420H760C700,1300 650,1060 640,860Z', K, 14, W) + P('M664,930H1100', 'none', 8, W) + [760, 900, 1040].map(x => wh(x - 24, 1000, 48, 46)).join('') + P('M880,860V380M700,470H1060', 'none', 20),
    txt(540, 220, `${(n + 1) * 17}ポンド`, 170, { f: R, st: K, sw: 40, out: '#fff', k: 1 + .1 * Math.max(0, 1 - ((NOW - b) % .36) / .1) }) + (NOW > b ? lab(330, 430, '1人 約17ポンド', 60, b + .1) : '') + (NOW > c ? stamp(520, 690, '乗せた人数分', 116, ph(2, 3), -6).replaceAll(RED + '"/>', K + '"/>').replaceAll(`fill="${RED}">`, `fill="${K}">`) : '')];
}
function s3() {
  const a = ph(3, 0) - .13, d = ph(3, 0) + .4, same = ph(3, 1);
  if (NOW < T_GRID) { const on = NOW > d; return [black() + panel([[28, 28], [522, 28], [492, 1892], [28, 1892]], a, [-700, 0], toneGrad(0, 0, 560, 1920, 1, 9) + focus(260, 900, 220, 420, 40) + sil(260, 1210, 1.75, { eye: 1 }) + wh(0, 1300, 560, 620, K)) + panel([[568, 28], [1052, 28], [1052, 1892], [538, 1892]], a + .12, [700, 0], black() + (on ? sil(800, 1210, 1.75, { out: 1 }) : sil(800, 1210, 1.75, { f: K, st: W, eye: 1 })) + sea(1150 + 60 * Math.sin(NOW), { n: 4, gap: 100 })),
      lab(262, 180, '生きて到着', 62, a + .1) + lab(800, 180, '途中で死亡', 62, d, { bg: W, f: K }) + [262, 800].map((x, i) => NOW > same - .1 + i * .12 ? G(x, 420, pop(same - .1 + i * .12), money(0, 0, 96) + txt(0, 160, '17ポンド', 88, { f: R, st: K, sw: 28, out: '#fff' })) : '').join('') + (NOW > same + .25 ? txt(532, 415, '＝', 190, { k: pop(same + .25), out: '#fff', sw: 40 }) : '')]; }
  // 1038人のうち273人：104個の影のうち27個が消える（1つ＝約10人）
  const t = ph(3, 3) - .1, q = clamp((NOW - t) / .95), n = Math.round(273 * q); let c = black(); const ord = Array.from({ length: 104 }, (_, i) => i).sort((p, r) => rnd(p + 2) - rnd(r + 2)), dead = new Set(ord.slice(0, Math.round(27 * q)));
  for (let i = 0; i < 104; i++) c += sil(80 + (i % 13) * 77, 560 + Math.floor(i / 13) * 112, .33, dead.has(i) ? { out: 1, oc: R } : { f: W, st: K });
  return [c, txt(540, 235, q > 0 ? `${n}人` : '1038人', 230, { f: q > 0 ? R : W, st: K, sw: 44, out: '#fff', k: q > 0 && q < 1 ? 1.04 : 1 }) + txt(850, 400, '※影1つ＝約10人', 42, { sw: 0 })];
}
const contract = (on, n2) => paper(0, 0, 1, -2, txt(0, -300, '契約書', 118, { f: K, sw: 0 }) + P('M-250,-220H250', 'none', 11) + txt(0, -120, '乗せた人数', 92, { f: K, sw: 0 }) + (on > 0 ? txt(0, -6, '＋', 130, { f: R, st: K, sw: 26, k: on }) + G(0, 130, on, B(-276, -80, 552, 160, R, 12) + txt(0, 4, n2 ? '生きて着いた人数' : '？', n2 ? 66 : 110, { f: K, sw: 0 })) : '') + lines(250, 2));
function s4() {
  const a = ph(4, 0) - .13, l = ph(4, 2) - .1, u = ph(4, 3) - .05;
  if (NOW < l) return [black() + focus(540, 780, 500, 640, 90, W) + G(540, 800, 1.3 * pop(a, .3), contract(pop(T_NEW + .15), 0)), lab(540, 170, '国の契約', 100, a + .15, { bg: R, f: K })];
  return [toneGrad(0, 0, 1080, 1920, 1, 10) + focus(540, 720, 520, 640, 60) + G(540, 640, 1.1, contract(1, 1)) + [0, 1, 2].map(i => sil(230 + i * 310, 1370, 1.05 * pop(l + .3 + i * .12), { f: K, st: W, eye: 1 }) + (NOW > u ? money(230 + i * 310, 985 + 40 * (1 - pop(u + i * .1)), 54 * pop(u + i * .1)) + txt(306 + i * 310, 930, '＋', 90, { f: R, st: K, sw: 24, k: pop(u + i * .1) }) : '')).join('') + wh(0, 1380, 1080, 540, K)];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1);
  return [wh(0, 0, 1080, 1920) + C(840, 260, 120, R, 12) + Array.from({ length: 14 }, (_, i) => { const t = i / 14 * 6.283 + NOW * .4; return P(`M${840 + 150 * Math.cos(t)},${260 + 150 * Math.sin(t)}L${840 + 200 * Math.cos(t)},${260 + 200 * Math.sin(t)}`, 'none', 12); }).join('') + galleon(lerp(330, 520, ease(pr(a, 3))), 1090, 1.12, 2.5 * Math.sin(NOW * 1.7)) + [0, 1, 2, 3, 4].map(i => sil(lerp(330, 520, ease(pr(a, 3))) - 210 + i * 105, 975, .42, { f: W, st: K })).join('') + sea(1120, { n: 5, gap: 100 }), NOW > b ? lab(330, 190, '死者が減少', 82, b, { bg: K }) + arrow(330, 290, 330, 480, pr(b + .25, .35), 34) : ''];
}
function s6() {
  const b = ph(6, 1) - .1;
  if (NOW < T_FOUR) { const t = Math.max(0, NOW - b), x = 800 + 60 * Math.sin(NOW * 2); return [toneGrad(0, 0, 1080, 1920, -1, 10) + speed(200, 1300, 22) + money(x, 660, 190 * pop(ph(6) - .1)) + [0, 1, 2, 3].map(i => sil(-120 + i * 150 + Math.min(250, t * 260), 1240 - Math.abs(Math.sin(NOW * 9 + i)) * 26, 1.35, { eye: 1, st: W, r: 10 })).join('') + wh(0, 1260, 1080, 660, K)]; }
  const live = NOW >= ph(6, 3) - .05; return [hold(!live), txt(540, 360, live ? '4人とも[無事]' : '何に[払う]？', live ? 150 : 170, { k: pop(live ? ph(6, 3) - .05 : T_FOUR + .1), out: '#fff', sw: 42 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
