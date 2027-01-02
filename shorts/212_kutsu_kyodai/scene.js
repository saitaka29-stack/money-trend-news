// 兄弟げんかで町が真っ二つ（漫画）。台本7文に合わせた7場面　差し色:#1F7BFF
// 青＝弟の会社、赤＝兄の会社。靴の模様は架空（本物のロゴや線は描かない）
const BL = '#1F7BFF', RD = '#F0302B', CY = 1510;
const CAP = [[ph(0, 0), CY, ['この町の人は']], [ph(0, 1), CY, ['会うとまず']], [ph(0, 2), CY, ['相手の[靴]を', '見ました']],
  [ph(1, 0), CY, ['原因は']], [ph(1, 1), CY, ['ある兄弟の', '[大げんか]です']],
  [ph(2, 0), CY, ['2人は[一緒]に']], [ph(2, 0, .45), CY, ['靴の会社をして', 'いましたが']], [ph(2, 1), CY, ['[1948年]に分裂']],
  [ph(3, 0), CY, ['弟が作ったのが', '[アディダス]']], [ph(3, 1), CY, ['兄が作ったのが', '<r>プーマ</r>です']],
  [ph(4, 0), CY, ['川をはさんで', '[工場]が建ち']], [ph(4, 1), CY, ['町の人まで', '[2つ]に分かれました']],
  [ph(5, 0), CY, ['両社の社員が一緒に', '[サッカー]をしたのは']], [ph(5, 1), CY, ['[約60年後]のこと', 'でした']],
  [ph(6, 0), CY, ['[ライバル]が', 'いるから']], [ph(6, 1), CY, ['[自分の色]が', 'はっきりする']]]
  .map(([t, y, l]) => [t, y, l.map(x => x.replace('<r>', `<tspan fill="${RD}">`).replace('</r>', '</tspan>'))]);
const full = f => wh(-60, -60, 1200, 2040, f), floor = (f = K) => wh(-60, 1385, 1200, 560, f);
const T_SPL = ph(2, 1) + .62, T_SEE = ph(0, 2) - .08, T_LAST = ph(6, 1) - .08, T_KICK = ph(5, 0) + .7;
// 靴（右向き）原点=中央 420x220  c=色 mk=0丸 1三角
const shoe = (x, y, s, o = {}) => { const c = o.c || W; return G(x, y, s, P('M-190,-90Q-150,-66 -92,-104C-40,-60 10,-24 90,-10C170,4 206,30 204,70H-196Z', c, 14) + P('M-190,-90Q-202,0 -196,70H-120Q-112,-30 -150,-84Z', T2, 9) + P('M204,70C212,30 170,4 120,-4Q112,40 140,70Z', W, 9) + B(-206, 66, 418, 40, W, 13, 18) + P('M-180,88H190', 'none', 5) + [0, 1, 2].map(i => P(`M${-56 + i * 36},${-76 + i * 22}L${-84 + i * 36},${-42 + i * 22}`, 'none', 17, K) + P(`M${-56 + i * 36},${-76 + i * 22}L${-84 + i * 36},${-42 + i * 22}`, 'none', 7, W)).join('')
  + (o.mk == null ? '' : o.mk ? P('M-62,46L-26,-14L10,46Z', W, 8) : C(-28, 20, 30, W, 8)) + (o.e ? G(96, 30, .42, eyes(o.e, { look: o.look }) + (o.m ? mouth(o.m) : '')) : ''), o.r || 0, o.flip || 1); };
// 弟＝青・短い髪、兄＝赤・年上らしい髪
const adi = o => hum({ hair: 'short', suit: BL, tie: K, ...o }), rudi = o => hum({ hair: 'old', suit: RD, tie: K, ...o });
const bigfeet = (x, c, mk, f) => shoe(x, 1322, .5, { c, mk, flip: f });
const bolt = (x, y, s, r = 0, f = W) => G(x, y, s * (1 + .12 * Math.sin(NOW * 40)), P('M20,-170L-70,20H-6L-40,170L74,-36H8L60,-170Z', f, 11), r);
// 最初と最後で同じ構図。col=色がついている
function hold(o = {}) { const c = o.col, cb = c ? BL : W, cr = c ? RD : T1;
  return full(W) + (c ? `<g><clipPath id="hl"><rect x="-60" y="-60" width="600" height="2040"/></clipPath><clipPath id="hr"><rect x="540" y="-60" width="600" height="2040"/></clipPath><g clip-path="url(#hl)">${focus(540, 860, 520, 500, 90, BL)}</g><g clip-path="url(#hr)">${focus(540, 860, 520, 500, 90, RD)}</g></g>` : focus(540, 1000, 520, 560, 70)) + floor()
    + hum({ hair: 'short', suit: cb, tie: K, x: 250, y: 790, s: .98, e: c ? 'star' : 'sly', m: c ? 'grin' : 'line', tilt: c ? 0 : 13, brow: c ? 0 : .6, ...o.l }) + hum({ hair: 'old', suit: cr, tie: K, x: 830, y: 790, s: .98, e: c ? 'star' : 'sly', m: c ? 'grin' : 'line', tilt: c ? 0 : -13, brow: c ? 0 : .6, ...o.r })
    + shoe(262, 1290, .78, { c: cb, mk: 0, e: c ? 'happy' : 'normal', look: 10 }) + shoe(818, 1290, .78, { c: cr, mk: 1, flip: -1, e: c ? 'happy' : 'normal', look: 10 }); }
function s0() {
  const w = NOW > ph(0, 1) - .08;
  if (NOW < T_SEE) return [mv(shake(0, .3, 14), hold() + (w ? [[330, 950, 690, 1230], [750, 950, 400, 1230]].map(([a, b, c, d]) => P(`M${a},${b}L${c},${d}`, 'none', 20, W) + P(`M${a},${b}L${c},${d}`, 'none', 10, K, 'stroke-dasharray="22 20"')).join('') : '')), txt(540, 130, 'この町、まず', 145, { out: '#fff', sw: 44 }) + txt(540, 325, '[靴]を見る', 215, { out: '#fff', sw: 58, k: 1 + .04 * Math.sin(NOW * 14) })];
  return [mv(shake(T_SEE, .3, 20), full(W) + panel([[28, 28], [1052, 28], [1052, 560], [28, 660]], null, null, focus(540, 340, 420, 170, 70) + G(540, 330, 2.5 + .2 * pr(T_SEE, 1), eyes('sly', {}) + P('M-96,-30L-24,-8M96,-30L24,-8', 'none', 15))) + panel([[28, 710], [1052, 610], [1052, 1400], [28, 1400]], null, null, toneGrad(0, 600, 1080, 800, 1, 10) + shoe(290, 1060, 1.08, { c: W, mk: 0, e: 'shock' }) + shoe(790, 1060, 1.08, { c: T1, mk: 1, flip: -1, e: 'shock' })) + floor()), sfx(540, 690, 'ジーッ！', 190, T_SEE + .05, { f: Y })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .08, sh = [(rnd(Math.floor(NOW * 24)) - .5) * 18, (rnd(Math.floor(NOW * 24) + 5) - .5) * 18];
  if (NOW < b) return [full(K) + focus(540, 760, 420, 420, 90, W) + txt(540, 760, '原因は…', 220, { k: pop(a), sw: 50, out: '#fff' }), ''];
  const q = ease(pr(b, .22));
  return [mv(sh, `<clipPath id="sl"><path d="M-60,-60H620L460,2000H-60Z"/></clipPath>` + full(RD) + `<g clip-path="url(#sl)">${full(BL)}</g>` + focus(540, 800, 430, 500, 120, K) + adi({ x: lerp(-200, 285, q), y: 860, s: 1.3, e: 'normal', m: 'grin', brow: 2, look: 14, noleg: 1, tilt: 6, suit: W, tie: BL }) + rudi({ x: lerp(1280, 795, q), y: 860, s: 1.3, e: 'normal', m: 'grin', brow: 2, look: -14, noleg: 1, tilt: -6, suit: W, tie: RD }) + bolt(540, 760, 1.15, 8, '#FFE04A')) + floor(), sfx(540, 220, 'バチバチ！', 190, b + .1, { f: W }) + lab(230, 490, '弟', 120, b + .3, { bg: BL, r: -5 }) + lab(850, 490, '兄', 120, b + .3, { bg: RD, r: 5 })];
}
const factory = (x, y, s, c, o = {}) => G(x, y, s, [[-120], [-40]].map(([v], i) => B(v - 26, -520, 52, 200, c, 11) + [0, 1, 2].map(k => { const u = (NOW * .6 + k / 3 + i * .2) % 1; return `<g opacity="${1 - u}">` + C(v + 70 * u, -540 - 150 * u, 22 + 40 * u, W, 8) + '</g>'; }).join('')).join('') + P('M-210,0V-330L-110,-400V-330L-10,-400V-330L90,-400V-330L210,-400V0Z', c, 14) + B(-176, -250, 352, 96, W, 10, 8) + txt(0, -200, o.t || '工場', o.sz || 74, { f: K, sw: 0 }) + [-130, 0, 130].map(v => B(v - 38, -126, 76, 126, v ? T1 : K, 9)).join(''));
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .08, on = NOW > T_SPL;
  const scene = full(W) + toneGrad(0, 0, 1080, 1390, -1, 10) + B(90, 330, 900, 190, K, 14, 12) + txt(540, 428, '兄弟の靴会社', 128, { sw: 0 }) + floor() + adi({ x: 270, y: 800, s: .98, e: NOW > b ? 'shock' : 'happy', m: NOW > b ? 'shock' : 'open', suit: T1, aR: [[170, 250], [190, 300]] }) + rudi({ x: 810, y: 800, s: .98, e: NOW > b ? 'shock' : 'happy', m: NOW > b ? 'shock' : 'open', suit: T1, aL: [[-170, 250], [-190, 300]] }) + shoe(540, 1130, .9, { e: NOW > b ? 'shock' : 'happy', c: W });
  const zig = [[540, -80], [610, 180], [470, 420], [620, 680], [460, 960], [610, 1220], [500, 1500], [540, 2000]], zd = zig.map(p => p.join()).join('L');
  if (!on) return [NOW > b ? mv([(rnd(Math.floor(NOW * 24)) - .5) * 14, 0], scene + (() => { const n = pr(b, T_SPL - b); return P('M' + zig.slice(0, 1 + Math.ceil(n * 7)).map(p => p.join()).join('L'), 'none', 24, W) + P('M' + zig.slice(0, 1 + Math.ceil(n * 7)).map(p => p.join()).join('L'), 'none', 13); })()) : scene, NOW < b ? txt(540, 180, 'もとは[仲間]', 170, { k: pop(a), out: '#fff', sw: 48 }) : txt(540, 180, '[1948年]', 220, { k: pop(b), out: '#fff', sw: 56 })];
  const d = 105 * pop(T_SPL, .25);
  return [mv(shake(T_SPL, .45, 44), full(K) + focus(540, 900, 90, 900, 70, '#FFE04A') + `<clipPath id="za"><path d="M-300,-80L${zd}L-300,2000Z"/></clipPath><clipPath id="zb"><path d="M1400,-80L${zd}L1400,2000Z"/></clipPath><g transform="translate(${-d} 0) rotate(-2 540 1900)"><g clip-path="url(#za)">${scene}</g>${P('M' + zd, 'none', 14)}</g><g transform="translate(${d} 0) rotate(2 540 1900)"><g clip-path="url(#zb)">${scene}</g>${P('M' + zd, 'none', 14)}</g>` + floor()), sfx(540, 210, 'バキッ！！', 190, T_SPL, { f: '#FFE04A', sh: 6 })];
}
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .1;
  return [full(K) + panel([[28, 28], [1052, 28], [1052, 620], [28, 760]], a, [-900, 0], full(BL) + focus(300, 380, 260, 230, 80, K) + adi({ x: 250, y: 380, s: .98, e: 'star', m: 'grin', noleg: 1, suit: W, tie: BL }) + shoe(740, 520, 1.0, { c: BL, mk: 0, e: 'star', m: 'open', r: -6 }))
    + panel([[28, 800], [1052, 660], [1052, 1400], [28, 1400]], b, [900, 0], full(RD) + focus(800, 1040, 260, 230, 80, K) + rudi({ x: 830, y: 1030, s: .98, e: 'star', m: 'grin', noleg: 1, suit: W, tie: RD }) + shoe(320, 1230, 1.0, { c: RD, mk: 1, e: 'star', m: 'open', r: -6 })),
    txt(710, 220, 'アディダス', 122, { k: pop(a + .25), out: '#fff', sw: 36, f: W }) + lab(450, 90, '弟', 74, a + .15, { bg: W, f: BL }) + (NOW > b ? txt(330, 1010, 'プーマ', 160, { k: pop(b + .25), out: '#fff', sw: 44 }) + lab(590, 880, '兄', 74, b + .15, { bg: W, f: RD }) : '')];
}
const river = () => P('M470,500C380,760 620,960 400,1400H690C820,960 540,760 590,500Z', W, 14) + Array.from({ length: 9 }, (_, i) => { const q = (NOW * .35 + i / 9) % 1, y = lerp(520, 1380, q), x = 530 + Math.sin(q * 6.2) * 26 + (rnd(i) - .5) * 90; return P(`M${x - 34},${y}q17,-16 34,0t34,0`, 'none', 8, '#555'); }).join('');
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .1;
  if (NOW < b) { const f1 = a + .25, f2 = a + .55; return [mv(shake(f2, .3, 24), full(W) + toneGrad(0, 0, 1080, 520, -1, 11) + P('M-60,500H1140', 'none', 12) + wh(-60, 506, 1200, 900, T1) + river() + (NOW > f1 ? G(235, 1230, pop(f1, .2), factory(0, 0, .96, BL, { t: '弟' })) : '') + (NOW > f2 ? G(850, 1230, pop(f2, .2), factory(0, 0, .96, RD, { t: '兄' })) : '') + floor()), txt(540, 190, '川の[あっち]と<tspan fill="' + RD + '">こっち</tspan>', 105, { k: pop(a), out: '#fff', sw: 34 }) + sfx(235, 420, 'ドン！', 120, f1, { f: Y }) + sfx(850, 420, 'ドン！', 120, f2, { f: RD })]; }
  const C2 = (x0, c, hf, e0, fl) => [0, 1, 2].map(i => hum({ x: x0 + [0, 170, 30][i] * fl, y: [640, 760, 930][i], s: [.62, .7, .8][i], hair: ['short', 'bun', 'old'][(i + (fl < 0)) % 3], suit: c, tie: K, e: 'normal', m: 'grin', brow: 2, look: 14 * fl, noleg: 1, tilt: 4 * fl, seed: i })).join('');
  const j = Math.sin(NOW * 22) * 8;
  return [full(BL) + `<clipPath id="tr"><path d="M590,-60H1140V2000H490Z"/></clipPath><g clip-path="url(#tr)">${full(RD)}</g>` + focus(540, 800, 520, 560, 90, K) + mv([j, 0], C2(130, W, K, 0, 1)) + mv([-j, 0], C2(950, W, K, 0, -1)) + P('M590,-60L490,2000', 'none', 44, W) + P('M590,-60L490,2000', 'none', 12) + shoe(200, 1290, .8, { c: BL, mk: 0 }) + shoe(880, 1290, .8, { c: RD, mk: 1, flip: -1 }) + floor(), txt(540, 190, '町も真っ二つ', 160, { k: pop(b), out: '#fff', sw: 46 }) + bolt(540, 620, .85, 6, '#FFE04A')];
}
const ball = (x, y, s, r) => G(x, y, s, C(0, 0, 90, W, 12) + P('M0,-36L34,-11L21,29H-21L-34,-11Z', K, 6) + P('M0,-36V-88M34,-11L84,-28M21,29L52,72M-21,29L-52,72M-34,-11L-84,-28', 'none', 9), r);
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .08, k = NOW > T_KICK, u = pr(T_KICK, .55);
  if (NOW < b) return [mv(shake(T_KICK, .3, 24), full(W) + (k ? speed(80, 1250, 40) : toneGrad(0, 0, 1080, 1390, -1, 9)) + P('M610,500H1060V1385M610,500V1385M610,500L690,600H1060', 'none', 20) + P(Array.from({ length: 7 }, (_, i) => `M${690 + i * 62},600V1385M690,${650 + i * 110}H1060`).join(''), 'none', 5) + floor()
    + hum({ x: 200, y: 800, s: .98, hair: 'short', suit: BL, tie: W, e: 'happy', m: 'open', tilt: -8 }) + hum({ x: 470, y: 840, s: .9, hair: 'short', hf: T3, suit: RD, tie: W, e: 'happy', m: 'open', tilt: 8, aL: [[-180, 200], [-160, 90]], aR: [[190, 180], [180, 20]] }) + ball(lerp(420, 870, ease(u)), lerp(1290, 790, Math.sin(Math.min(1, u) * 1.57)), .95, NOW * 700 * (u < 1 ? 1 : 0))), k ? sfx(540, 220, 'ドカッ！', 220, T_KICK, { f: Y }) : txt(540, 210, '[いっしょ]に', 200, { k: pop(a), out: '#fff', sw: 54 })];
  return [full(W) + focus(540, 800, 540, 560, 90, '#FFE04A') + [0, 1, 2, 3, 4, 5].map(i => hum({ x: 110 + i * 172, y: (i % 2 ? 960 : 860) - Math.abs(Math.sin(NOW * 8 + i)) * 40, s: .74, hair: ['short', 'bun', 'old'][i % 3], hf: i % 3 == 1 ? T3 : K, suit: i % 2 ? RD : BL, tie: W, noleg: 1, e: 'happy', m: 'open', aL: [[-200, 180], [-170, 10]], aR: [[200, 180], [170, 10]] })).join('') + ball(540, 560 - Math.abs(Math.sin(NOW * 5)) * 90, .8, NOW * 200) + floor(), txt(540, 190, '[2009年]', 230, { k: pop(b), out: '#fff', sw: 56 }) + txt(540, 345, '約60年ごしの一歩', 82, { k: pop(b + .2), out: '#fff', sw: 28 })];
}
function s6() {
  const a = ph(6) - .13;
  if (NOW < T_LAST) return [full(W) + toneGrad(0, 0, 1080, 1390, 1, 11) + shoe(300, 830, 1.1, { c: W, mk: 0, e: 'sly' }) + shoe(780, 830, 1.1, { c: W, mk: 1, flip: -1, e: 'sly' }) + bolt(540, 560, 1.0, 6, '#FFE04A') + floor(), txt(540, 210, 'ライバル', 220, { k: pop(a), out: '#fff', sw: 56 })];
  return [mv(shake(T_LAST, .4, 32), hold({ col: 1, l: { aL: [[-210, 220], [-200, 20]] }, r: { aR: [[210, 220], [200, 20]] } })), txt(540, 130, '[自分の]<tspan fill="' + RD + '">色</tspan>が', 165, { k: pop(T_LAST), out: '#fff', sw: 48 }) + txt(540, 325, 'はっきり！', 190, { k: pop(T_LAST + .14) * (1 + .04 * Math.sin(NOW * 14)), out: '#fff', sw: 54 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
