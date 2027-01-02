// 越後屋のタダの傘（漫画）。台本7文に合わせた7場面　差し色:#FF5A3C
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['江戸時代']], [ph(0, 1), CY, ['[雨]が降ると']], [ph(0, 2), CY, ['傘を[タダで貸す店]が', 'ありました']],
  [ph(1, 0), CY, ['今の[三越]につながる', '呉服店']], [ph(1, 1), CY, ['[越後屋]です']],
  [ph(2, 0), CY, ['[急な雨]に困った', 'お客さんへ']], [ph(2, 1), CY, ['[店の傘]を', '貸し出します']],
  [ph(3, 0), CY, ['でも']], [ph(3, 1), CY, ['その傘には']], [ph(3, 2), CY, ['大きく[店の印]が', '入っていました']],
  [ph(4, 0), CY, ['借りた人が[歩く]たび']], [ph(4, 1), CY, ['[店の名前]が', '町に広がります']],
  [ph(5, 0), CY, ['雨の日の江戸は']], [ph(5, 1), CY, ['[越後屋の傘だらけ]に']], [ph(5, 1, .55), CY, ['なったと', '言われています']],
  [ph(6, 0), CY, ['[人を助ける物]は']], [ph(6, 1), CY, ['いちばん自然な', '[広告]になるのです']]];
const T_KASA = ph(0, 2) - .05, T_OPEN = ph(3, 2) - .05, T_END = ph(6, 1) - .08;
// 雨。k=強さ
const rain = (k = 1, c = K, n = 60) => { let d = ''; for (let i = 0; i < n * k; i++) { const v = 2400 + 900 * rnd(i), y = (rnd(i + 30) * 2100 + NOW * v) % 2100 - 160, x = rnd(i + 7) * 1250 - y * .12, l = 90 + 130 * rnd(i + 3); d += `M${x},${y}l${-l * .12},${l}`; } return P(d, 'none', 13, c == K ? W : K) + P(d, 'none', 6, c); };
const splash = y => Array.from({ length: 12 }, (_, i) => { const q = (NOW * 2.6 + rnd(i)) % 1, x = (rnd(i + Math.floor(NOW * 2.6 + rnd(i)) * 5) * 1100); return P(`M${x - 24 * q},${y + rnd(i + 2) * 40 - 20 * q}q-8,-18 -22,-22M${x + 24 * q},${y + rnd(i + 2) * 40 - 20 * q}q8,-18 22,-22`, 'none', 7, W); }).join('');
const gnd = (y = 1350) => P(`M-20,${y}H1100V1940H-20Z`, K, 12, W);
// 番傘（横から）。原点=持ち手。name=店の名
const kasa = (x, y, s, o = {}) => { const rb = [-300, -200, -100, 0, 100, 200, 300], ed = rb.slice(1).map((q, i) => `Q${q - 50},${-300 + 14} ${q},-310`).join(''); const f = o.f || R;
  return G(x, y, s, P('M0,60V-470', 'none', 34, W) + P('M0,60V-470', 'none', 20) + P(`M-300,-310Q-210,-500 0,-540Q210,-500 300,-310` + [200, 100, 0, -100, -200, -300].map(q => `Q${q + 50},-340 ${q},-310`).join('') + 'Z', f, 12)
    + P([-200, -100, 0, 100, 200].map(q => `M0,-536Q${q * .8},-450 ${q},-312`).join(''), 'none', 6) + P('M-24,-536L-12,-578H12L24,-536Z', K, 8) + (o.name ? P('M-196,-462H196L236,-352H-236Z', W, 8) + txt(0, -404, o.name === 1 ? '越後屋' : o.name, 104, { f: K, sw: 0, font: 'DG' }) : ''), o.r || 0); };
// 番傘（上から）
const kasaUp = (x, y, r, o = {}) => G(x, y, r / 100, C(0, 6, 100, K, 0) + C(0, 0, 100, o.f || R, 7) + P(Array.from({ length: 12 }, (_, i) => { const t = i / 12 * 6.283; return `M0,0L${100 * Math.cos(t)},${100 * Math.sin(t)}`; }).join(''), 'none', 3) + (o.f ? '' : B(-82, -30, 164, 60, W, 6, 6) + txt(0, 2, '越後屋', 50, { f: K, sw: 0, font: 'DG' })) + (o.f ? C(0, 0, 12, K, 0) : ''), o.r || 0);
// 江戸の人。mage=ちょんまげ、女性は onna:1
const edo = o => { const on = o.onna, f = o.cl || T1; return hum({ hair: on ? 'bun' : 'none', suit: f, skirt: 1, ...o,
  mid: P('M-62,138C-136,156 -134,240 -132,400L-122,548H122L132,400C134,240 136,156 62,138Z', f, 10) + P('M-52,138L6,262L52,138L30,126H-30Z', W, 8) + P('M-52,138L40,330M52,138L4,262', 'none', 12) + P('M-134,330H134V392H-134Z', o.obi || K, 10) + P('M40,392L64,548', 'none', 8) + [-46, 46].map(q => P(`M${q - 38},566H${q + 38}V582H${q - 38}Z`, W, 8)).join('') + (o.mid || ''),
  front: (on ? P('M-70,-150L-150,-200M60,-160L140,-210', 'none', 14, R) + C(-150, -200, 16, R, 6) : G(0, 0, 1, P('M-130,-4C-150,-70 -134,-116 -96,-138C-100,-90 -106,-40 -130,-4ZM130,-4C150,-70 134,-116 96,-138C100,-90 106,-40 130,-4Z', K, 7) + P('M-30,-146Q0,-196 40,-200Q66,-196 58,-172Q30,-150 26,-136Z', K, 8), o.tilt || 0)) + (o.front || '') }); };
const clerk = o => edo({ cl: K, obi: R, e: 'happy', m: 'open', ...o, mid: P('M-94,404H94V500H-94Z', R, 9) + txt(0, 452, '店', 66, { f: W, sw: 20 }) });
// 町屋の並び
const roof = (x, y, w, h, f = W) => B(x + 20, y, w - 40, h, f, 11) + P(`M${x - 20},${y + 16}L${x + 30},${y - 74}H${x + w - 30}L${x + w + 20},${y + 16}Z`, T3, 11) + P(Array.from({ length: Math.floor((w - 80) / 42) }, (_, i) => `M${x + 48 + i * 42},${y + 50}V${y + h - 14}`).join(''), 'none', 9);
const street = (y = 1350) => roof(-60, y - 480, 330, 480) + roof(820, y - 510, 340, 510) + roof(290, y - 400, 250, 400) + roof(560, y - 430, 250, 430);
const noren = (x, y, w, n, t) => P(`M${x - 30},${y}H${x + w + 30}`, 'none', 24) + Array.from({ length: n }, (_, i) => { const q = w / n, d = Math.sin(NOW * 2.4 + i * .7) * 9; return P(`M${x + i * q + 4},${y}H${x + (i + 1) * q - 4}L${x + (i + 1) * q - 4 + d},${y + 240}H${x + i * q + 4 + d}Z`, R, 10) + (t[i] ? txt(x + (i + .5) * q + d * .5, y + 124, t[i], q * .72, { f: W, font: 'DG', sw: 26 }) : ''); }).join('');
function s0() {
  const on = NOW >= T_KASA, w = NOW * 9, run = (x, s, o) => edo({ x, y: 850 - Math.abs(Math.sin(w + x)) * 30, s, e: 'cry', m: 'wavy', brow: -1, aL: [[-210, 90], [-90, -150]], aR: [[210, 90], [90, -150]], ...o });
  return [mv(shake(T_KASA, .3, 18), wh(-40, -40, 1160, 2000) + toneGrad(0, 0, 1080, 1100, -1, 11) + street() + (on
    ? focus(540, 860, 500, 560, 70) + gnd() + clerk({ x: 250, y: 870, s: .95, aR: [[200, 220], [240, 90]] }) + edo({ x: 830, y: 880, s: .92, onna: 1, e: 'star', m: 'open', aL: [[-210, 230], [-250, 150]] }) + kasa(510, 1000, .78 * (.7 + .3 * pop(T_KASA)), { r: 6 })
    : gnd() + run(260, .9, {}) + run(790, .9, { onna: 1, cl: W }))) + rain(1, K) + splash(1400),
    txt(540, 170, '傘が[タダ]!?', 200, { k: on ? 1 + .06 * Math.sin(NOW * 8) : 1, out: '#fff', sw: 50 }) + (on ? '' : sfx(540, 400, 'ザーッ', 170, 0, { f: W }))];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .05, z = 1 + .05 * pr(a, 3);
  const shop = P('M-40,420L90,230H990L1120,420Z', T3, 13) + B(20, 420, 1040, 930, W, 13) + B(70, 700, 940, 650, K, 12) + [0, 1, 2].map(j => P(`M90,${880 + j * 150}H990`, 'none', 14, W) + Array.from({ length: 9 }, (_, i) => B(110 + i * 98, 800 + j * 150, 74, 74, [R, W, T1, T2][Math.floor(rnd(i + j * 11) * 4)], 8, 20) + C(147 + i * 98, 837 + j * 150, 14, W, 6)).join('')).join('') + noren(90, 440, 900, 5, ['', '越', '後', '屋', '']);
  return [mv(shake(b, .3, 20), G(540, 900, z, `<g transform="translate(-540 -900)">${wh(-60, -60, 1200, 2000) + toneGrad(0, 0, 1080, 400, -1, 9) + shop + gnd() + clerk({ x: 290, y: 900, s: .88, e: 'happy', m: 'smile' }) + edo({ x: 800, y: 900, s: .88, onna: 1, cl: T1, obi: R })}</g>`)),
    NOW < b ? lab(540, 170, '江戸の人気店', 92, a + .1, { bg: R }) : txt(540, 170, '[越後屋]', 240, { k: pop(b), out: '#fff', sw: 54, font: 'DG' })];
}
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .08, on = NOW > b;
  const eave = P('M-40,-20H1120V250L-40,330Z', T3, 13) + P(Array.from({ length: 12 }, (_, i) => `M${i * 96},${328 - i * 6.6}V${250 - i * 6}`).join(''), 'none', 10, W);
  return [mv(shake(b, .3, 16), wh(-40, -40, 1160, 2000) + toneGrad(0, 300, 1080, 1000, -1, 10) + gnd() + (on ? focus(540, 820, 520, 560, 70, R) : '') + edo({ x: on ? 790 : 540, y: 830, s: on ? 1.05 : 1.25, onna: 1, e: on ? 'star' : 'cry', m: on ? 'open' : 'wavy', brow: on ? 0 : -1.4, aL: on ? [[-200, 240], [-230, 170]] : [[-210, 200], [-110, 80]], aR: on ? [[200, 250], [150, 350]] : [[210, 200], [110, 80]] }) + (on ? clerk({ x: lerp(-250, 250, ease(pr(b, .25))), y: 840, s: 1.05, aR: [[200, 230], [240, 170]] }) + kasa(530, 1030, .7 * pop(b + .1), {}) : '')) + (on ? '' : eave) + rain(on ? .6 : 1) + splash(1400),
    on ? say(330, 250, 290, 150, ['[どうぞ！]'], 130, b + .12, 260, 660) + lab(810, 230, '0円', 130, b + .5, { bg: R }) : txt(540, 480, '帰れない…', 170, { k: pop(a + .1), out: '#fff', sw: 46 })];
}
function s3() {
  const a = ph(3, 0) - .13, on = NOW > T_OPEN, q = pop(T_OPEN, .2);
  if (!on) return [black() + focus(540, 800, 330, 480, 80, W) + C(540, 800, 400, W, 0) + G(540, 830, 1.5, P('M0,240V-330', 'none', 24) + P('M0,-300C-60,-180 -56,40 -30,110H30C56,40 60,-180 0,-300Z', R, 12) + P('M0,-290L-14,106M0,-290L14,106', 'none', 6), 14 + 3 * Math.sin(NOW * 20)), txt(540, 230, 'でも…', 210, { k: pop(a), out: '#fff', sw: 50 })];
  return [mv(shake(T_OPEN, .4, 36), wh(-60, -60, 1200, 2040) + focus(540, 800, 560, 480, 100) + kasa(540, 1420, 1.62 * q, { name: 1, r: 2 * Math.sin(NOW * 3) }) + rain(.4)), sfx(540, 240, 'バッ！', 260, T_OPEN, { f: R }) + (NOW > T_OPEN + .7 ? lab(540, 1180, '店の名前がデカい！', 84, T_OPEN + .7, { bg: K }) : '')];
}
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .05, x = lerp(160, 560, pr(a, 3.4)), st = Math.sin(NOW * 9);
  const bub = (x, y, i, tx, ty) => say(x, y, 190, 100, ['越後屋！'], 78, b + i * .3, tx, ty);
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 900, -1, 10) + G(0, 0, 1, `<g transform="translate(${-(NOW - a) * 50} 0)">${street()}${roof(1180, 860, 300, 490)}</g>`) + gnd() + [[950, 3], [760, 4], [90, 5]].map(([q, i]) => NOW > b - .2 + (i - 3) * .3 || i == 3 ? edo({ x: q, y: 1020, s: .6, e: NOW > b ? 'shock' : 'normal', m: NOW > b ? 'shock' : 'line', cl: [T2, W, T1][i - 3], look: -8, onna: i == 4 }) : '').join('') + edo({ x, y: 900 - Math.abs(st) * 20, s: .92, onna: 1, e: 'happy', m: 'smile', tilt: st * 3, aR: [[200, 260], [130, 190]], aL: [[-180, 260], [-150 - st * 20, 350]] }) + kasa(x + 118, 1080 - Math.abs(st) * 20, 1.0, { name: 1, r: 4 + st * 2 }) + rain(.7) + splash(1400),
    bub(905, 440, 0, 1010, 890) + bub(230, 330, 1, 100, 900) + bub(700, 190, 2, 660, 500) + (NOW < b ? lab(540, 190, 'スタスタスタ', 90, a + .1, { bg: R }) : '')];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .05, t = NOW - a, n = Math.floor(3 + 42 * ease(pr(a + .5, 1.9)));
  let c = black() + P('M330,0H750V1920H330Z', T1, 0) + P('M0,560H1080V960H0Z', T1, 0) + P('M330,0V560H0M750,0V560H1080M330,1920V960H0M750,1920V960H1080', 'none', 12, W);
  const rf = (x, y, w, h) => B(x, y, w, h, T3, 11) + P(`M${x},${y + h / 2}H${x + w}`, 'none', 22, W) + P(`M${x},${y + h / 2}H${x + w}`, 'none', 10);
  c += rf(-40, 40, 330, 210) + rf(-40, 290, 330, 210) + rf(800, 30, 330, 230) + rf(800, 300, 330, 200) + rf(-40, 1010, 330, 240) + rf(800, 1000, 330, 250);
  for (let i = 0; i < n; i++) { const v = (i % 2 ? 1 : -1) * (26 + 30 * rnd(i)), h = i % 2, u = 90 + 24 * rnd(i + 4);
    const x = h ? ((rnd(i + 9) * 1300 + t * v * 2 + 2600) % 1300) - 110 : 390 + rnd(i + 20) * 300, y = h ? 620 + rnd(i + 12) * 280 : ((rnd(i + 15) * 1500 + t * v * 2 + 3000) % 1500) - 80; c += kasaUp(x, y, u * pop(a + .5 + i * .04), { r: (rnd(i) - .5) * 50, f: i % 9 == 4 ? T2 : 0 }); }
  return [c + rain(.7) + wh(0, 1370, 1080, 560, K), (NOW > b ? txt(540, 190, '町じゅうが[広告]！', 130, { k: pop(b), out: '#fff', sw: 38 }) : txt(540, 190, '上から見ると…', 130, { k: pop(a + .1), out: '#fff', sw: 38 })) + (NOW > ph(5, 1, .5) ? txt(540, 1720, '※当時の川柳などから伝わる話です', 46, { sw: 14 }) : '')];
}
function s6() {
  const a = ph(6, 0) - .13;
  if (NOW < T_END) return [wh(0, 0, 1080, 1920) + focus(540, 820, 520, 580, 80, R) + gnd() + clerk({ x: 250, y: 850, s: 1.05, aR: [[200, 220], [240, 120]] }) + edo({ x: 830, y: 850, s: 1.05, onna: 1, e: 'happy', m: 'open', aL: [[-200, 220], [-240, 120]] }) + kasa(540, 1010, .82, { name: 1 }) + rain(.5), txt(540, 200, 'ありがとう！', 170, { k: pop(a + .1), out: '#fff', sw: 46 })];
  return [mv(shake(T_END, .3, 18), wh(-40, -40, 1160, 2000) + toneGrad(0, 0, 1080, 1100, -1, 11) + street() + focus(540, 860, 500, 560, 70) + gnd() + edo({ x: 200, y: 930, s: .8, e: 'happy', m: 'open', cl: T2, aR: [[170, 260], [130, 190]] }) + edo({ x: 880, y: 930, s: .8, onna: 1, e: 'happy', m: 'open', aL: [[-170, 260], [-130, 190]] }) + clerk({ x: 540, y: 890, s: .95, aR: [[200, 260], [120, 200]], aL: [[-210, 180], [-220, 40]] }) + kasa(304, 1090, .62, { name: 1, r: -4 }) + kasa(776, 1090, .62, { name: 1, r: 4 }) + rain(.8) + splash(1400)), txt(540, 108, '親切は', 115, { k: pop(T_END), out: '#fff', sw: 34 }) + txt(540, 312, '[最強の広告]！', 160, { k: pop(T_END + .12), out: '#fff', sw: 46 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
