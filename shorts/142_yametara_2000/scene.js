// 辞めたらお金をくれる会社（漫画）。台本7文に合わせた7場面　差し色:#2FD27A
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['今辞めたら', '[2000ドルあげます]、と']], [ph(0, 1), CY, ['新人に言う[会社]が', 'ありました']],
  [ph(1, 0), CY, ['アメリカの', '[靴の通販会社]']], [ph(1, 1), CY, ['[ザッポス]です']],
  [ph(2, 0), CY, ['仕事の[研修中]に']], [ph(2, 1), CY, ['[本当に]この提案を', 'していました']],
  [ph(3, 0), CY, ['でも']], [ph(3, 1), CY, ['お金をもらって', '[辞めた人]は']], [ph(3, 2), CY, ['[ほんの数パーセント]', 'だったそうです']],
  [ph(4, 0), CY, ['[狙い]は']], [ph(4, 1), CY, ['会社に[合わない人]を']], [ph(4, 1, .52), CY, ['[早く見つける]', 'ことでした']],
  [ph(5, 0), CY, ['[合わないまま]', '長く働けば']], [ph(5, 1), CY, ['会社も本人も']], [ph(5, 2), CY, ['もっと[損]をします']],
  [ph(6, 0), CY, ['早めに払う', '[2000ドル]は']], [ph(6, 1), CY, ['[大きな損を防ぐ]', 'お金だったのです']]];
const T_END = ph(6, 1) - .08;
const boss = o => hum({ hair: 'short', suit: K, tie: R, e: 'happy', m: 'grin', ...o });
const nb = o => hum({ hair: 'bun', hf: K, suit: T1, tie: R, skirt: 1, ...o });      // 新人
const gy = o => hum({ hair: 'short', hf: T2, suit: W, tie: K, ...o });
const bill = (x, y, s, r = 0) => G(x, y, s, B(-110, -52, 220, 104, R, 9, 6) + B(-94, -36, 188, 72, 'none', 5) + C(0, 0, 30, W, 6) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="48" fill="${K}">$</text>`, r);
const fan = (x, y, s, r = 0) => G(x, y, s, [-44, -22, 0, 22, 44].map(a => `<g transform="rotate(${a} 0 150)">${G(0, -20, 1, bill(0, 0, 1, 90))}</g>`).join(''), r);
const floor = (y = 1350) => wh(0, y, 1080, 600, K);
const shoe = (x, y, s, f = R, r = 0) => G(x, y, s, P('M-150,-90C-130,-60 -90,-66 -60,-96L10,-40C60,-10 150,-14 160,40V62H-156C-170,10 -166,-50 -150,-90Z', f, 12) + P('M-160,50H164V84H-160Z', W, 11) + P('M-40,-76L-10,-104M-14,-56L16,-82M12,-36L40,-60', 'none', 11) + P('M60,-8Q90,20 84,48', 'none', 7), r);
const sbox = (x, y, s, f = W) => G(x, y, s, B(-130, -70, 260, 140, f, 11) + B(-142, -92, 284, 50, W, 11) + G(20, 22, .4, shoe(0, 0, 1, f == R ? W : R)));
const stampF = (...a) => stamp(...a).replace('fill="#fff" fill-opacity=".82"', `fill="${R}"`).replaceAll(`stroke="${R}"`, `stroke="${K}"`).replace(/fill="#\w+">(?=[^<])/, `fill="${K}">`);
const office = () => toneGrad(0, 0, 1080, 900, -1, 9) + [110, 720].map(x => B(x, 420, 250, 330, W, 11) + P(`M${x + 125},420V750M${x},585H${x + 250}`, 'none', 8)).join('');
function offer(on, z = 1) { return mv(shake(0, .3, 18), G(540, 900, z, `<g transform="translate(-540 -900)">${wh(-60, -60, 1200, 2060)}${focus(540, 860, 520, 600, 80)}${nb({ x: 810, y: 850, s: 1.12, e: on ? 'shock' : 'normal', m: on ? 'shock' : 'line', look: -9, sweat: 1, aL: [[-190, 230], [-130, 130]], aR: [[190, 230], [130, 130]] })}${boss({ x: 255, y: 850, s: 1.12, aR: [[210, 290], [248, 245]] })}${fan(545, 1035 + 10 * Math.sin(NOW * 5), .84, 6)}${wh(-60, 1370, 1200, 700, K)}</g>`)); }
function s0() {
  return [offer(NOW > .9, 1.02 + .03 * pr(0, 4)), txt(540, 112, '今[辞めたら]', 136, { k: pop(-.3), out: '#fff', sw: 42 }) + txt(540, 335, '[2000ドル]!?', 180, { k: 1 + (NOW > .9 ? .05 * Math.sin(NOW * 8) : 0), out: '#fff', sw: 48 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .05; let c = wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 900, -1, 9);
  for (let j = 0; j < 4; j++) { c += P(`M-20,${640 + j * 210}H1100`, 'none', 20); for (let i = 0; i < 5; i++) c += sbox(100 + i * 225 + (j % 2) * 30 - 20, 560 + j * 210, .78 * pop(a + .05 * (i + j)), [W, R, T1][(i + j * 2) % 3]); }
  return [mv(shake(b, .3, 18), c + floor() + (NOW > b ? focus(540, 900, 470, 420, 80) + C(540, 900, 380, W, 12) + shoe(540, 920, 1.9 * pop(b), R, -10 + 4 * Math.sin(NOW * 5)) : '')), NOW < b ? txt(540, 230, '靴の通販会社', 150, { k: pop(a + .1), out: '#fff', sw: 42 }) : txt(540, 220, '[ザッポス]', 220, { k: pop(b), out: '#fff', sw: 50 }) + lab(540, 420, '実話です', 80, b + .2)];
}
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .05, on = NOW > b;
  const back = [150, 540, 930].map((x, i) => G(x, 1330 - (on ? Math.abs(Math.sin(NOW * 12 + i)) * 20 : 0), 1, P('M-150,120C-150,-60 -90,-80 -50,-90H50C90,-80 150,-60 150,120Z', [T1, W, T2][i], 12) + C(0, -190, 116, W, 12) + P('M-120,-170C-130,-330 130,-330 120,-170C130,-90 70,-60 0,-60C-70,-60 -130,-90 -120,-170Z', [K, T2, K][i], 9) + (i == 1 ? '' : C(0, -330, 46, K, 9)))).join('');
  const board = B(70, 90, 940, 560, W, 16, 10) + (on ? txt(540, 260, '辞めたら', 130, { f: K, sw: 0 }) + txt(540, 450, '2000ドル', 200, { k: pop(b), out: '#fff', sw: 44, f: R }) : txt(540, 290, '新人研修', 180, { f: K, sw: 0 }) + P('M200,470H880M200,550H700', 'none', 12));
  return [mv(shake(b, .3, 22), wh(-40, -40, 1160, 2000) + toneGrad(0, 0, 1080, 1100, 1, 7) + board + boss({ x: 540, y: 830, s: .78, noleg: 1, aR: on ? [[220, 120], [190, -40]] : [[210, 200], [200, 80]], aL: on ? [[-220, 120], [-190, -40]] : [[-160, 250], [-150, 360]] }) + back + floor(1410)), on ? sfx(540, 730, 'えっ!?', 110, b + .35, { f: R, r: -6 }).replace(/^<g transform="translate\(540 730\)/, '<g transform="translate(880 800)') + stampF(210, 810, '本気', 110, b + .7, -10) : ''];
}
const mini = (x, y, s, dv) => G(x, y + Math.sin(NOW * 7 + (dv ? 1 : 0)) * 12, s, (dv ? P('M-60,40C-170,-40 -200,20 -210,70C-170,50 -150,80 -130,100C-110,70 -80,80 -60,90ZM60,40C170,-40 200,20 210,70C170,50 150,80 130,100C110,70 80,80 60,90Z', K, 9, W) + P('M-60,-110L-90,-190L-20,-140ZM60,-110L90,-190L20,-140Z', R, 9) : P('M-60,50C-190,-50 -220,10 -200,60C-190,110 -110,120 -60,90ZM60,50C190,-50 220,10 200,60C190,110 110,120 60,90Z', W, 9) + `<ellipse cx="0" cy="-186" rx="80" ry="22" fill="none" stroke="${K}" stroke-width="30"/><ellipse cx="0" cy="-186" rx="80" ry="22" fill="none" stroke="${R}" stroke-width="14"/>`) + P('M-60,40L-90,190H90L60,40Z', dv ? K : W, 10, dv ? W : K) + C(0, -40, 110, W, 11) + G(0, -50, .9, eyes(dv ? 'sly' : 'happy', {}) + mouth(dv ? 'grin' : 'open')));
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .05, g = ph(3, 2) - .1;
  if (NOW < g) return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1100, -1, 11) + nb({ x: 540, y: 900, s: 1.1, e: 'cry', m: 'wavy', brow: -1.4, sweat: 1, tilt: Math.sin(NOW * 7) * 9, aL: [[-210, 200], [-120, 70]], aR: [[210, 200], [120, 70]] }) + mini(190, 820, .85 * pop(a + .1), 1) + mini(890, 820, .85 * pop(a + .25), 0) + floor(1390), say(270, 430, 240, 140, ['もらって', '辞めよう'], 84, b, 200, 690) + say(810, 430, 240, 140, ['ここで', '働きたい！'], 84, b + .45, 880, 640) + txt(540, 170, 'どうする…？', 150, { k: pop(a), out: '#fff', sw: 42 })];
  // 100人のうち3人だけが差し色になって抜ける（割合は資料により幅がある）
  const go = { 23: 1, 57: 1, 74: 1 }, t = NOW - g; let c = black();
  for (let i = 0; i < 100; i++) { const x = 105 + (i % 10) * 97, y = 560 + Math.floor(i / 10) * 86, q = go[i] && t > .7; c += sil(x, y - (q ? 16 * Math.abs(Math.sin(NOW * 9)) : 0), q ? .36 : .27, { f: q ? R : W, st: K }); }
  return [c, txt(540, 190, t > .7 ? 'ほんの[数％]' : '100人いたら…', t > .7 ? 190 : 140, { k: t > .7 ? pop(g + .7) : pop(g), out: '#fff', sw: 48 }) + txt(540, 385, '※イメージ。割合は時期や資料で差があります', 42, { sw: 0 })];
}
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .05, f = ph(4, 1, .52) - .05;
  if (NOW < b) return [black() + focus(540, 800, 380, 480, 90, W) + C(540, 800, 430, W, 0) + boss({ x: 540, y: 760, s: 1.5, e: 'sly', m: 'sly', noleg: 1 }) + floor(1350), txt(540, 190, '本当の[狙い]', 180, { k: pop(a + .1), out: '#fff', sw: 46 })];
  const q = ease(pr(b + .1, 1.2)), lx = lerp(200, 545, q), ly = lerp(500, 790, q), on = NOW > f; let c = wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1350, 1, 6);
  for (let j = 0; j < 4; j++) for (let i = 0; i < 5; i++) c += gy({ x: 130 + i * 205, y: 470 + j * 250, s: .42, noleg: 1, e: 'happy', m: 'smile', suit: [W, T1, W][(i + j) % 3] });
  const id = 'lz', inner = `<clipPath id="${id}"><circle r="214"/></clipPath>`;
  return [c + floor(1370) + G(lx, ly, 1, P('M150,170L300,400', 'none', 80) + P('M150,170L300,400', 'none', 50, R) + C(0, 0, 232, W, 36) + inner + `<g clip-path="url(#${id})">${q > .75 ? nb({ x: 0, y: -20, s: .98, noleg: 1, e: on ? 'cry' : 'normal', m: 'wavy', brow: -1 }) : gy({ x: lerp(-60, 60, (q * 4) % 1), y: -20, s: .95, noleg: 1, e: 'happy', m: 'smile' })}</g>`), txt(540, 210, on ? '[早く]見つける！' : '合わない人は…？', 122, { k: pop(on ? f : b), out: '#fff', sw: 40 }) + (on ? stampF(300, 1130, '合わない', 96, f + .15, -8) : '')];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .05, l = ph(5, 2) - .05;
  if (NOW < b) { const yr = Math.min(5, 1 + Math.floor((NOW - a) / .36)); return [wh(0, 0, 1080, 1920) + office() + nb({ x: 540, y: 880, s: 1.15, e: 'closed', m: 'wavy', brow: -1.4, sweat: 1, tilt: 8 + 3 * Math.sin(NOW * 3) }) + P('M60,1180H1020V1260H60Z', W, 13) + [0, 1, 2, 3, 4, 5, 6].map(i => B(90 + (i % 2) * 12, 1150 - i * 34, 230, 34, i % 3 == 1 ? T1 : W, 8)).join('') + [0, 1, 2, 3, 4, 5, 6, 7].map(i => B(770 - (i % 2) * 12, 1150 - i * 34, 230, 34, i % 3 == 1 ? T1 : W, 8)).join('') + floor(1260), txt(540, 220, `[${yr}年]後…`, 210, { k: 1 + .12 * Math.max(0, 1 - ((NOW - a) % .36) / .1), out: '#fff', sw: 50 })]; }
  const q = ease(pr(b + .2, 1.2)), bar = (x, h, f) => P(`M${x - 130},420H${x + 130}V${420 + h}H${x + 190}L${x},${560 + h}L${x - 190},${420 + h}H${x - 130}Z`, f, 13);
  return [mv(shake(l, .45, 34), wh(-40, -40, 1160, 2000) + toneGrad(0, 0, 1080, 1300, 1, 9) + bar(270, 60 + 250 * q, K) + bar(810, 60 + 250 * q, K) + boss({ x: 270, y: 1010, s: .8, e: 'cry', m: 'wavy', brow: -1.4, aL: [[-210, 200], [-120, 60]], aR: [[210, 200], [120, 60]], noleg: 1 }) + nb({ x: 810, y: 1010, s: .8, e: 'cry', m: 'wavy', brow: -1.4, aL: [[-210, 200], [-120, 60]], aR: [[210, 200], [120, 60]], noleg: 1 }) + floor(1310)), lab(270, 330, '会社', 90, b) + lab(810, 330, '本人', 90, b + .15, { bg: R, f: K }) + (NOW > l ? txt(270, 560, '損', 190, { k: pop(l), sw: 50, out: '#fff' }) + txt(810, 560, '損', 190, { k: pop(l + .12), sw: 50, out: '#fff' }) : '') + txt(540, 160, 'どっちも…', 140, { k: pop(b), out: '#fff', sw: 40 })];
}
function s6() {
  const a = ph(6, 0) - .13;
  if (NOW < T_END) { const t = 8 * Math.sin(NOW * 3); return [wh(0, 0, 1080, 1920) + focus(540, 800, 520, 560, 70) + P('M540,760L380,1330H700Z', T2, 14) + G(540, 760, 1, P('M-420,0H420', 'none', 50) + P('M-420,0H420', 'none', 22, W) + G(-330, 0, 1, bill(-4, -60, 1.25) + txt(40, -200, '2000ドル', 88, { f: R, sw: 30, out: '#fff' }), -18) + G(290, 0, 1, C(0, -225, 205, K, 16) + txt(0, -225, '大損', 160, { f: W, sw: 0, font: 'DG' }), -18), 18 + t * .2) + floor(1350), txt(540, 170, 'どっちが[安い]？', 150, { k: pop(a + .1), out: '#fff', sw: 42 })]; }
  return [mv(shake(T_END, .3, 18), wh(-60, -60, 1200, 2060) + focus(540, 860, 520, 600, 80) + nb({ x: 810, y: 850, s: 1.12, e: 'happy', m: 'open', aL: [[-190, 200], [-210, 70]] }) + boss({ x: 255, y: 850, s: 1.12, aR: [[210, 290], [248, 245]] }) + fan(545, 1035 + 10 * Math.sin(NOW * 5), .84, 6) + wh(-60, 1370, 1200, 700, K)), txt(540, 112, '早く払って', 130, { k: pop(T_END), out: '#fff', sw: 40 }) + txt(540, 335, '[大損を防ぐ]！', 170, { k: pop(T_END + .12), out: '#fff', sw: 48 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
