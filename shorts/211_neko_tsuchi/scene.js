// 猫のトイレを変えた「売れない土」（漫画）。台本7文に合わせた7場面　差し色:#FFB21A
const CY = 1510;
const CAP = [[ph(0, 0), CY, ['この[土]']], [ph(0, 1), CY, ['[ニワトリ用]では', '売れませんでした']],
  [ph(1, 0), CY, ['ところが[1947年]']], [ph(1, 1), CY, ['[近所の人]が', '店に来ます']],
  [ph(2, 0), CY, ['「[猫のトイレ]に', '使う砂をください」']],
  [ph(3, 0), CY, ['それまで使っていた', '[灰]で']], [ph(3, 1), CY, ['家じゅう[足あと]', 'だらけだったんです']],
  [ph(4, 0), CY, ['相談された', '[エド・ロウ]は']], [ph(4, 1), CY, ['砂の代わりに']], [ph(4, 2), CY, ['[水を吸う土]を', '渡しました']],
  [ph(5, 0), CY, ['これが[大評判]！']], [ph(5, 1), CY, ['1990年には']], [ph(5, 2), CY, ['年に約[1億6500万]', '[ドル]を売る']], [ph(5, 2, .68), CY, ['会社になっていました']],
  [ph(6, 0), CY, ['売れないなら']], [ph(6, 1), CY, ['[売る相手]を', '変えればいい']]];
const full = f => wh(-60, -60, 1200, 2040, f), floor = (f = K) => wh(-60, 1385, 1200, 560, f);
const T_NO = ph(0, 1) + .35, T_SUCK = ph(4, 2) + .55, T_BIG = ph(5, 2) - .06, T_LAST = ph(6, 1) - .08;
// すわった猫。原点=頭の中心、足元 y≈400  f=体の色
function cat(x, y, s, o = {}) { const { f = W, e = 'normal', m = 'cat', flip = 1 } = o, lk = f == K, ln = lk ? W : K, tl = Math.sin(NOW * 5 + x) * 26, b = Math.sin(NOW * 6 + x) * 3, pw = o.paw || W;
  const tail = `M110,360C230,380 ${250 + tl},270 ${212 + tl},170`;
  let c = P(tail, 'none', 66, lk ? W : K) + P(tail, 'none', 48, f == W ? W : f) + P('M-92,120C-150,210 -140,390 -96,396H100C146,390 150,210 92,120Z', f, 12, lk ? W : K) + P('M-44,392V290M44,392V290', 'none', 8, ln)
    + [-62, 62].map(q => EL(q, 384, 50, 28, pw, 10) + P(`M${q - 14},376v18M${q + 14},376v18`, 'none', 5, pw == K ? W : K)).join('');
  let h = P('M-136,-20L-128,-168L-52,-112Q0,-128 52,-112L128,-168L136,-20C160,70 84,132 0,132C-84,132 -160,70 -136,-20Z', f, 12, lk ? W : K) + P('M-108,-96L-104,-128L-76,-106ZM108,-96L104,-128L76,-106Z', Y, 5, ln);
  if (o.patch) h += `<clipPath id="ch${_c}"><path d="M-130,-20L-122,-160L-52,-106Q0,-122 52,-106L122,-160L130,-20C154,66 82,126 0,126C-82,126 -154,66 -130,-20Z"/></clipPath><g clip-path="url(#ch${_c++})">` + P('M10,-180H170V30Q80,20 10,-60Z', o.patch, 0) + '</g>' + P('M-136,-20L-128,-168L-52,-112Q0,-128 52,-112L128,-168L136,-20C160,70 84,132 0,132C-84,132 -160,70 -136,-20Z', 'none', 12);
  if (lk) h += [-56, 56].map(q => EL(q, 14, 40, 44, W, 0)).join('');
  h += eyes(e, { look: o.look, seed: x * .013 }) + P('M-15,52H15L0,68Z', lk ? W : K, 5, ln) + (m == 'cat' ? P('M-34,74Q-28,96 0,70Q28,96 34,74', 'none', 9, ln) : m == 'o' ? P(`M-28,78Q0,70 28,78Q24,${118 + 6 * Math.sin(NOW * 20)} 0,118Q-24,118 -28,78Z`, Y, 8, ln) : P('M-26,90Q0,70 26,90', 'none', 9, ln)) + P('M-104,46L-176,34M-104,64L-178,72M104,46L176,34M104,64L178,72', 'none', 7, lk ? W : K) + (e == 'happy' || e == 'star' ? '' : '');
  return G(x, y + b, s, c + G(0, 0, 1, h, o.tilt || 0), 0, flip); }
// 土の袋 原点=中央
const bag = (x, y, s, o = {}) => G(x, y, s, P('M-150,-170Q0,-196 150,-170L168,150Q0,196 -168,150Z', o.f || W, 13) + P('M-150,-170L-120,-214H120L150,-170Q0,-196 -150,-170Z', T2, 11) + txt(0, -10, o.t || '土', o.sz || 190, { f: K, sw: 0, font: 'DG' }) + P('M-130,132Q0,168 130,132', 'none', 7) + (o.face ? G(0, 86, .6, eyes(o.e || 'normal', {})) : ''), o.r || 0);
const ed = o => hum({ hair: 'short', suit: T1, tie: Y, ...o });
const kay = o => hum({ hair: 'bun', hf: T3, suit: Y, skirt: 1, ...o });
const paw = (x, y, s, r, a = 0, f = K) => { const k = pop(a, .12); return k <= 0 ? '' : G(x, y, s * k, EL(0, 18, 34, 28, f, 0) + EL(-38, -20, 14, 19, f, 0) + EL(-13, -40, 14, 20, f, 0) + EL(14, -40, 14, 20, f, 0) + EL(39, -20, 14, 19, f, 0), r); };
function hold(o = {}) { const w = o.win; return full(W) + (w ? focus(600, 880, 500, 580, 90, Y) : focus(600, 860, 480, 560, 70)) + floor() + ed({ x: 330, y: 800, s: 1.02, e: w ? 'star' : 'normal', m: w ? 'open' : 'line', look: 12, aL: [[-180, 260], [-60, 330]], aR: [[180, 260], [80, 330]], mid: bag(6, 320, .82), ...o.p }) + cat(830, 985, 1.02, { e: 'star', m: w ? 'o' : 'cat', patch: T2, flip: 1, ...o.c }); }
function s0() {
  const a = ph(0, 1) - .08;
  if (NOW < a) return [mv(shake(0, .3, 14), hold()), txt(540, 135, 'この[土]、', 165, { out: '#fff', sw: 48 }) + txt(540, 335, '売れます', 205, { out: '#fff', sw: 56, k: 1 + .04 * Math.sin(NOW * 14) })];
  const on = NOW > T_NO, k = ease(pr(T_NO, .14));
  return [mv(shake(T_NO, .25, 16), full(W) + toneGrad(0, 0, 1080, 1390, -1, 12) + floor() + ed({ x: 250, y: 790, s: 1.02, e: on ? 'shock' : 'happy', m: on ? 'wavy' : 'open', look: 12, aL: [[-180, 260], [-30, 330]], aR: [[180, 260], [150, 330]], mid: bag(60, 320, .8) })
    + hen(790, 980, 1.3, { flip: on ? 1 : -1 }) + hen(960, 1190, .7, { flip: on ? 1 : -1 }) + hen(620, 1210, .66, { flip: on ? 1 : -1 })), on ? sfx(740, 250, 'プイッ！', 180, T_NO, { f: Y, r: 6 }) + stamp(540, 1275, '売れない', 110, T_NO + .45, -6) : txt(540, 190, 'ニワトリさん♪', 125, { k: pop(a), out: '#fff', sw: 38 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .1, q = ease(pr(b, .45));
  if (NOW < b) return [full(W) + toneGrad(0, 0, 1080, 1390, -1, 10) + shopx(540, 1385, 1.9) + bag(150, 1290, .62) + bag(930, 1290, .62) + floor(), txt(540, 190, '[1947年]', 235, { k: pop(a), out: '#fff', sw: 58 })];
  return [full(W) + toneGrad(0, 0, 1080, 1390, 1, 9) + B(600, 330, 420, 1060, K, 16) + B(630, 360, 360, 1030, Y, 0) + G(630, 0, 1, B(0, 360, 360, 1030, T1, 14) + C(310, 900, 20, K, 0), 0, lerp(1, .18, q)) + P('M620,330V200', 'none', 10) + G(620, 210, 1, P('M-54,60Q-50,-30 0,-34Q50,-30 54,60Z', Y, 11) + C(0, 74, 16, K, 0), Math.sin(NOW * 30) * 22 * (1 - pr(b + .5, .6))) + floor() + kay({ x: lerp(1000, 800, q), y: 800, s: 1.02, e: 'cry', m: 'wavy', brow: -1, look: -10 }) + ed({ x: 240, y: 800, s: 1.02, e: 'normal', m: 'smile', look: 12, aR: [[210, 200], [190, 80]] }), sfx(360, 240, 'カランッ', 170, b, { f: Y, r: -6 })];
}
const shopx = (x, y, s) => G(x, y, s, B(-230, -420, 460, 420, W, 9) + P('M-260,-416L-210,-500H210L260,-416Z', T3, 9) + B(-206, -396, 412, 100, K, 6, 6) + txt(0, -344, '土と砂の店', 64, { sw: 0 }) + B(-196, -240, 150, 140, T1, 7) + B(20, -250, 160, 250, T2, 8) + C(44, -120, 7, Y, 4));
function s2() {
  const a = ph(2) - .13, c = ph(2, 0, .42);
  return [full(W) + focus(540, 900, 520, 520, 80, NOW > c ? Y : K) + floor() + kay({ x: 300, y: 900, s: 1.1, e: 'cry', m: 'open', brow: -1, noleg: 1, aR: [[220, 230], [180, 110]], aL: [[-220, 230], [-180, 110]] }) + cat(790, 990, 1.0, { e: 'closed', m: 'x', patch: T2, tilt: Math.sin(NOW * 8) * 5 }), say(540, 340, 440, 215, ['[猫のトイレ]の', '砂をください！'], 104, a + .02, 330, 700, { shout: 1 })];
}
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .1;
  if (NOW < b) return [full(W) + toneGrad(0, 0, 1080, 1390, -1, 12) + floor() + B(190, 1120, 700, 240, W, 15, 20) + P('M215,1130Q300,1030 430,1090Q540,1010 660,1086Q800,1030 865,1130Z', K, 8) + cat(540, 760, 1.25, { e: 'closed', m: 'x', paw: K, patch: T2, tilt: 5 * Math.sin(NOW * 14) }) + B(190, 1180, 700, 190, W, 15, 20) + txt(540, 1275, '灰', 150, { f: K, sw: 0, font: 'DG' }) + Array.from({ length: 9 }, (_, i) => { const q = (NOW * .9 + rnd(i)) % 1; return `<g opacity="${1 - q}">` + C(200 + rnd(i + 5) * 680, 1080 - q * 330, 22 + 34 * q, T2, 5) + '</g>'; }).join(''), sfx(540, 230, 'モクモク', 185, a + .05, { f: W })];
  let p = ''; for (let i = 0; i < 46; i++) { const u = (i % 8) / 7, r = Math.floor(i / 8), x = r % 2 ? lerp(1000, 80, u) : lerp(80, 1000, u), y = 480 + r * 160 + (i % 2) * 54; p += paw(x, y, .95, r % 2 ? -80 : 80, b + .03 + i * .028); }
  const u = ((NOW - b) * .8) % 1;
  return [mv(shake(b + 1.0, .4, 18), full(W) + P('M-60,420H1140M180,420L-60,1385M420,420L330,1385M660,420L750,1385M900,420L1140,1385', 'none', 5, '#999') + p + cat(lerp(150, 860, ease(pr(b, 1.2))), 560, .78, { e: 'happy', paw: K, patch: T2 }) + kay({ x: 300, y: 1000, s: 1.12, e: 'shock', m: 'shock', noleg: 1, aL: [[-210, 200], [-140, 60]], aR: [[210, 200], [140, 60]] }) + floor()), sfx(540, 205, 'ペタペタ！', 185, b, { f: Y })];
}
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .08, c = ph(4, 2) - .08;
  if (NOW < b) return [full(W) + focus(540, 760, 460, 560, 90) + ed({ x: 540, y: 820, s: 1.35, e: NOW > a + .6 ? 'star' : 'calm', m: NOW > a + .6 ? 'open' : 'line', noleg: 1, tilt: NOW > a + .6 ? 0 : 7, aR: NOW > a + .6 ? [[230, 220], [215, -10]] : [[200, 300], [60, 170]] }) + floor(), NOW > a + .6 ? sfx(540, 230, 'それなら！', 165, a + .6, { f: Y }) : txt(540, 230, 'う〜ん…', 170, { k: pop(a), out: '#fff', sw: 46 })];
  if (NOW < c) return [full(W) + toneGrad(0, 0, 1080, 1390, 1, 11) + bag(540, 830, 1.9, { t: '砂', f: W }) + floor(), txt(540, 220, '砂じゃない', 180, { k: pop(b), out: '#fff', sw: 50 }) + (NOW > b + .35 ? G(540, 830, pop(b + .35, .18), P('M-270,-270L270,270M270,-270L-270,270', 'none', 100, W) + P('M-270,-270L270,270M270,-270L-270,270', 'none', 70, K)) : '')];
  const on = NOW > T_SUCK, q = ease(pr(T_SUCK, .5)), dy = lerp(300, 800, pr(c + .15, T_SUCK - c - .15) ** 2);
  return [mv(shake(T_SUCK, .3, 20), full(W) + (on ? focus(540, 900, 480, 420, 90, Y) : toneGrad(0, 0, 1080, 1390, -1, 9)) + P('M130,1385Q190,1010 400,940Q540,870 690,945Q890,1010 950,1385Z', T2, 15) + Array.from({ length: 26 }, (_, i) => C(i % 2 ? 205 + rnd(i) * 165 : 720 + rnd(i) * 165, 1120 + rnd(i + 8) * 240, 12 + 12 * rnd(i + 2), i % 4 ? W : Y, 7)).join('') + (on ? EL(540, 985, 210 * (1 - q), 50 * (1 - q), K, 0) : G(540, dy, 1.7, P('M0,-110C50,-40 74,0 74,36C74,82 40,106 0,106C-40,106 -74,82 -74,36C-74,0 -50,-40 0,-110Z', W, 9) + G(0, 30, .5, eyes('shock', {})) + P('M-46,46Q-40,76 -14,84', 'none', 6))) + G(540, 1160, 1.5, eyes(on ? 'happy' : 'normal', {}) + mouth(on ? 'open' : 'smile')) + floor()), on ? sfx(540, 260, 'ギュッ！！', 210, T_SUCK, { f: Y }) + lab(540, 560, '水を吸う土', 110, T_SUCK + .25, { r: -4 }) : ''];
}
const conf = (n = 40) => Array.from({ length: n }, (_, i) => G(rnd(i) * 1080, (rnd(i + 20) * 1500 + NOW * (260 + 200 * rnd(i + 3))) % 1450, 1, B(-13, -8, 26, 16, i % 3 ? (i % 2 ? Y : W) : K, 5), NOW * 300 * (rnd(i) - .5) + i * 40)).join('');
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .08, d = T_BIG;
  const row = (y, s, n, sd) => Array.from({ length: n }, (_, i) => cat((i + .5) * 1080 / n, y - Math.abs(Math.sin(NOW * 9 + i * 1.3 + sd)) * 44, s * pop(a + .04 * (i + sd), .18), { f: [W, K, T1][(i + sd) % 3], patch: (i + sd) % 3 == 0 ? T2 : 0, e: ['star', 'happy', 'happy'][(i + sd) % 3], m: 'o' })).join('');
  if (NOW < b) return [full(W) + focus(540, 700, 520, 420, 90, Y) + bag(540, 560, 1.15, { t: '土' }) + row(860, .62, 4, 1) + row(1110, .78, 3, 2) + floor(), txt(540, 190, '猫に[大人気！]', 150, { k: pop(a), out: '#fff', sw: 44 })];
  if (NOW < d) return [full(K) + focus(540, 760, 380, 260, 100, Y), txt(540, 760, '1990年', 260, { k: pop(b, .15), sw: 60, out: '#fff' }) + txt(540, 980, '43年後…', 130, { k: pop(b + .3, .15), sw: 30 })];
  const q = clamp((NOW - d) / 1.5), v = Math.floor(16500 * q ** 1.6 / 100) * 100, done = q >= 1, n = v >= 10000 ? `1億${v - 10000 ? v - 10000 + '万' : ''}` : v + '万', t1 = d + 1.5;
  return [mv(shake(t1, .45, 40), full(W) + focus(540, 560, 560, 340, 110, done ? Y : K) + bag(540, 1210 - 60 * q, 1.1 + .3 * q, { t: '土' }) + cat(190, 1010, .9, { e: done ? 'star' : 'shock', m: 'o', patch: T2 }) + cat(890, 1010, .9, { f: K, e: done ? 'star' : 'shock', m: 'o' }) + (done ? conf(50) : '') + floor()), txt(540, 180, '1年の売上 約', 110, { out: '#fff', sw: 34, k: pop(d) }) + txt(540, 410, `[${n}]`, 178, { out: '#fff', sw: 54, k: 1 + .18 * (1 - pr(t1, .2)) * done }) + txt(540, 620, 'ドル', 190, { out: '#fff', sw: 52 })];
}
function s6() {
  const a = ph(6) - .13;
  if (NOW < T_LAST) return [full(W) + toneGrad(0, 0, 1080, 1390, -1, 12) + floor() + hen(560, 860, 2.0, {}) + P('M200,560L880,1240M880,560L200,1240', 'none', 92, W) + P('M200,560L880,1240M880,560L200,1240', 'none', 64, K), txt(540, 210, '売れない…', 185, { k: pop(a), out: '#fff', sw: 50 })];
  return [mv(shake(T_LAST, .35, 24), hold({ win: 1 }) + notes2()), txt(540, 130, '[相手]を変えれば', 140, { k: pop(T_LAST), out: '#fff', sw: 42 }) + txt(540, 325, '売れる！', 215, { k: pop(T_LAST + .14) * (1 + .04 * Math.sin(NOW * 14)), out: '#fff', sw: 56 })];
}
const notes2 = () => Array.from({ length: 8 }, (_, i) => { const q = (NOW * .7 + rnd(i)) % 1; return G(640 + rnd(i + 3) * 400, 960 - q * 420, (.5 + .5 * rnd(i)) * Math.min(1, q * 5, (1 - q) * 4), P('M0,40C-70,-10 -44,-62 0,-28C44,-62 70,-10 0,40Z', Y, 9)); }).join('');
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
