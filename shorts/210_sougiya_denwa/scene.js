// 電話が鳴らない葬儀屋（漫画）。台本7文に合わせた7場面。色は白黒＋赤（標準）
const CY = 1510;
const CAP = [[ph(0, 0), CY, ['この[葬儀屋]']], [ph(0, 1), CY, ['なぜか[電話]が', '鳴りません']],
  [ph(1, 0), CY, ['昔の電話は']], [ph(1, 1), CY, ['[交換手]が手で', '線をつないでいました']],
  [ph(2, 0), CY, ['ところが']], [ph(2, 1), CY, ['その交換手が']], [ph(2, 2), CY, ['客を[ライバル店]に', '回していた']], [ph(2, 3), CY, ['と言われています']],
  [ph(3, 0), CY, ['怒った店主', '[ストロージャー]は']], [ph(3, 1), CY, ['[とんでもないこと]を', '考えます']],
  [ph(4, 0), CY, ['なら']], [ph(4, 1), CY, ['[交換手がいらない]', '電話を作ろう！']],
  [ph(5, 0), CY, ['[1891年]に', '特許を取り']], [ph(5, 1), CY, ['翌年']], [ph(5, 2), CY, ['[自動]でつながる', '電話局が']], [ph(5, 3), CY, ['本当に[開業]しました']],
  [ph(6, 0), CY, ['人を責めるより']], [ph(6, 1), CY, ['[仕組み]を変えた人が', '勝つ']]];
const full = f => wh(-60, -60, 1200, 2040, f), floor = (f = K) => wh(-60, 1385, 1200, 560, f);
const T_ANG = ph(3, 1) - .05, T_INV = ph(4, 1) - .1, T_OPEN = ph(5, 2) - .08, T_LAST = ph(6, 1) - .1;
// 壁かけ電話。原点=箱の中央。ring=鳴っている dust=ほこりとクモの巣
function tel(x, y, s, o = {}) { const q = o.ring ? Math.sin(NOW * 70) * 3.5 : 0, j = o.ring ? Math.sin(NOW * 90) * 8 : 0;
  return G(x, y, s, [-74, 74].map(v => C(v + j, -268, 64, o.ring ? R : W, 12) + C(v + j, -268, 20, K, 0)).join('') + B(-10, -330, 20, 70, K, 4) + B(-150, -214, 300, 480, o.f || W, 14, 16) + B(-128, -192, 256, 436, 'none', 6, 10)
    + P('M-150,-110H-196V-60', 'none', 15) + G(-200, 0, 1, P('M-34,-66H34L24,-30V60L44,104H-44L-24,60V-30Z', K, 8)) + P(`M-200,106C-210,250 -120,330 -60,266`, 'none', 9)
    + P('M150,20H200V70', 'none', 15) + C(200, 82, 20, T2, 8) + G(0, -74, .88, eyes(o.e || 'normal', { look: o.look, seed: .3 }) + (o.brow ? P('M-92,-30L-28,-46M92,-30L28,-46', 'none', 11) : ''))
    + C(0, 92, 62, W, 12) + C(0, 92, 40 + (o.ring ? 6 * Math.sin(NOW * 40) : 0), K, 0) + B(-172, 262, 344, 34, K, 6, 6) + (o.dust ? web(-150, -214, 1.05) + web(150, 262, .9, -1) + P('M-60,262Q-40,232 -10,250Q20,226 60,262Z', T1, 6) : ''), (o.r || 0) + q); }
const rings = (x, y, s) => G(x, y, s, [-1, 1].map(d => [0, 1, 2].map(i => P(`M${d * (170 + i * 58)},${-60 - i * 34}Q${d * (210 + i * 66)},0 ${d * (170 + i * 58)},${60 + i * 34}`, 'none', 30) + P(`M${d * (170 + i * 58)},${-60 - i * 34}Q${d * (210 + i * 66)},0 ${d * (170 + i * 58)},${60 + i * 34}`, 'none', 14, (Math.floor(NOW * 12) + i) % 3 ? W : R)).join('')).join(''));
// 葬儀屋（シルクハットとひげ）
const boss = o => hum({ hair: 'short', hat: 'top', suit: K, beard: K, tie: R, ...o });
const op = o => hum({ hair: 'bun', suit: T1, skirt: 1, ...o, front: P('M-134,10C-150,-214 150,-214 134,10', 'none', 15, K) + EL(-134, 22, 26, 42, R, 9) + P('M-134,60Q-120,128 -52,112', 'none', 10) + C(-46, 110, 15, K, 0) + (o.front || '') });
// 交換台。jx,jy=差しこむ穴
function board(x, y, w, h, o = {}) { let s = B(x, y, w, h, T1, 14, 12); const nx = Math.floor(w / 92), ny = Math.floor(h / 92); for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const X = x + (i + .5) * w / nx, Yy = y + (j + .5) * h / ny; s += C(X, Yy, 27, W, 8) + C(X, Yy, 11, K, 0); } return s; }
const cord = (x0, y0, x1, y1, c = K, sag = 180) => { const d = `M${x0},${y0}C${x0},${y0 + sag} ${x1},${y1 + sag} ${x1},${y1}`; return P(d, 'none', 34, W) + P(d, 'none', 22) + P(d, 'none', 9, c) + B(x1 - 15, y1 - 40, 30, 64, c == K ? W : c, 7, 6); };
// 店 原点=足元の中央
const shopS = (x, y, s, name, o = {}) => G(x, y, s, B(-190, -360, 380, 360, W, 13) + P('M-220,-356L-180,-430H180L220,-356Z', o.c || K, 11) + B(-172, -336, 344, 96, o.c || K, 8, 8) + txt(0, -288, name, o.sz || 62, { sw: 0 }) + B(-160, -210, 150, 130, T1, 9) + B(40, -210, 112, 210, T2, 9) + C(62, -100, 8, W, 5));
// 最初と最後で同じ構図
function hold(o) { const r = o.ring; return full(W) + (r ? focus(560, 850, 470, 560, 90) : toneGrad(0, 0, 1080, 1390, -1, 11)) + floor() + P('M-60,1385H1140', 'none', 14, W) + tel(310, 860, 1.12, { dust: !r, ring: r, e: r ? 'star' : 'sad2', ...o.t }) + (r ? rings(310, 560, 1.1) : web(0, 0, 2.2)) + boss({ x: 790, y: 830, s: .98, seed: .5, look: -10, ...o.p }); }
function s0() {
  const a = ph(0, 1) - .1;
  if (NOW < a) return [mv(shake(0, .3, 16), hold({ t: { e: 'closed' }, p: { e: 'shock', m: 'shock', aL: [[-200, 230], [-130, 60]], aR: [[200, 230], [130, 60]] } })), txt(540, 140, '客を', 170, { out: '#fff', sw: 50 }) + txt(540, 340, '[盗まれた!?]', 185, { out: '#fff', sw: 54, k: 1 + .05 * Math.sin(NOW * 12) })];
  return [full(W) + toneGrad(0, 0, 1080, 1390, -1, 13) + floor() + web(0, 0, 3) + web(1080, 0, 2.4, -1) + G(540, 820, 1 + .05 * pr(a, 1.6), tel(0, 0, 1.62, { dust: 1, e: 'closed' })) + [0, 1, 2, 3, 4, 5].map(i => C(rnd(i) * 1000 + 40, 300 + ((NOW * 60 + rnd(i + 9) * 900) % 950), 6 + 6 * rnd(i + 3), W, 5)).join(''), sfx(540, 190, 'シーン…', 190, a + .15, { r: -4, dy: .12, sh: 1 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .1, plug = b + .75, q = ease(pr(b + .25, .5));
  const X = lerp(560, 777, q), Yy = lerp(1010, 520, q);
  return [mv(shake(plug, .25, 14), black(-60, -60, 1200, 2040) + board(330, 60, 730, 830) + cord(430, 1250, 425, 430, K) + cord(700, 1250, 610, 250, K) + cord(930, 1250, 960, 700, K) + B(300, 1200, 800, 200, W, 14) + [400, 520, 640, 760, 880, 1000].map(v => C(v, 1300, 24, K, 7)).join('') + floor()
    + (NOW > b ? cord(820, 1250, X, Yy, R) : '') + op({ x: 250, y: 780, s: 1.06, e: 'normal', m: 'smile', look: 14, armsUnder: 0, aR: NOW > b ? [[300, 300], [(X - 250) / 1.06 - 4, (Yy - 780) / 1.06 + 40]] : [[200, 260], [230, 330]] })),
    NOW < b ? txt(540, 200, '昔の電話', 190, { k: pop(a), out: '#fff', sw: 52 }) + lab(790, 1130, '人がつなぐ', 76, a + .25, { r: -3 }) : sfx(700, 215, 'カチッ！', 190, plug, { f: R }) + lab(255, 1290, '交換手', 90, b + .1, { r: -4 })];
}
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 2) - .1, t = b + .55;
  if (NOW < b) { const c = ph(2, 1) - .06, on = NOW > c; return [full(K) + focus(540, 760, 430, 520, 100, W) + toneGrad(0, 0, 1080, 600, -1, 12, W) + op({ x: 540, y: 730, s: 1.5, e: on ? 'sly' : 'closed', m: on ? 'sly' : 'line', brow: on ? .6 : 0, noleg: 1, tilt: on ? -5 : 0 }) + floor(), on ? sfx(740, 250, 'ニヤリ', 180, c + .05, { f: R, r: 10 }) : '']; }
  const q = ease(pr(b + .15, .4)), rg = NOW > t;
  return [mv(shake(t, .3, 20), full(W) + toneGrad(0, 0, 1080, 1390, 1, 8) + floor() + shopS(235, 1385, 1.02, '葬儀屋', {}) + shopS(835, 1385, 1.12, 'ライバル', { c: R }) + (rg ? rings(835, 1000, 1.1) : '')
    + P('M540,470C540,760 235,640 235,930', 'none', 16, '#999', 'stroke-dasharray="26 26"') + txt(300, 745, '×', 190, { f: W, sw: 46, k: pop(b + .1) })
    + (() => { const id = 'M540,470C540,760 835,640 835,' + lerp(500, 870, q); return P(id, 'none', 52, W) + P(id, 'none', 40) + P(id, 'none', 20, R) + (q >= 1 ? P('M775,800L835,872L895,800', 'none', 44) + P('M775,800L835,872L895,800', 'none', 20, R) : ''); })()
    + op({ x: 540, y: 330, s: .74, e: 'sly', m: 'sly', noleg: 1 }) + sil(90, 560, .8, {}) + sil(200, 600, .9, {}) + lab(150, 250, 'お客さん', 62, b) + arrow(260, 480, 400, 440, ease(pr(b + .05, .25)), 24)),
    sfx(815, 185, 'ジリリリ', 118, t, { f: R, r: 5 }) + (NOW > ph(2, 3) - .05 ? stamp(540, 1130, '諸説あり', 120, ph(2, 3) - .05, -8) : '')];
}
function s3() {
  const a = ph(3, 0) - .13;
  if (NOW < T_ANG) { const z = 1 + .12 * pr(a, 1.6); return [mv([(rnd(Math.floor(NOW * 24)) - .5) * 16, (rnd(Math.floor(NOW * 24) + 5) - .5) * 16], full(R) + focus(540, 800, 430, 500, 110) + G(540, 830, z, boss({ x: 0, y: 40, s: 1.45, e: 'normal', m: 'grin', brow: 2, noleg: 1, aL: [[-210, 230], [-165, 90]], aR: [[210, 230], [165, 90]] }) + [-1, 1].map(d => [0, 1].map(i => { const u = (NOW * 1.8 + i * .5) % 1; return `<g opacity="${1 - u}">` + C(d * (230 + u * 190), -60 - u * 120, 30 + u * 46, W, 9) + '</g>'; }).join('')).join(''))) + floor(), sfx(235, 330, 'ゴゴゴ', 135, a + .05, { f: W, r: -16 }) + sfx(860, 270, 'ゴゴゴ', 120, a + .3, { f: W, r: 12 })]; }
  const c = T_ANG + .5, on = NOW > c;
  return [mv(shake(c, .25, 18), full(on ? W : K) + (on ? focus(540, 760, 460, 560, 100, R) : toneGrad(0, 0, 1080, 1390, -1, 11, W)) + boss({ x: 540, y: 890, s: 1.28, e: on ? 'star' : 'closed', m: on ? 'grin' : 'line', noleg: 1, tilt: on ? 0 : 7, aR: on ? [[230, 220], [220, -40]] : [[200, 300], [60, 170]] }) + floor()), on ? sfx(540, 215, 'ひらめいた', 165, c, { f: R }) : sfx(790, 320, 'まてよ…', 120, T_ANG + .08, { r: 6 })];
}
// 発明品：丸い箱にピンが並び、腕が回って自動でつながる機械。原点=中央
function mach(x, y, s, o = {}) { const n = 10, st = Math.floor(NOW * (o.v || 6)), on = st % n; let c = C(0, 14, 258, K, 0) + C(0, 0, 250, W, 16) + C(0, 0, 222, T1, 7) + C(0, 0, 150, W, 9);
  for (let i = 0; i < n; i++) { const th = i / n * 6.283 - 1.57, X = 186 * Math.cos(th), Yy = 186 * Math.sin(th); c += C(X, Yy, 23, i == on ? R : W, 9) + C(X, Yy, 7, K, 0); }
  const th = on / n * 360 - 90; c += G(0, 0, 1, B(60, -13, 112, 26, K, 5, 10) + C(168, 0, 19, R, 7), th) + C(0, 0, 98, W, 11) + G(0, 6, .78, eyes(o.e || 'star', {}) + G(0, -14, 1, mouth(o.m || 'open')));
  return G(x, y, s, c, o.r || 0); }
function s4() {
  const a = ph(4) - .13;
  if (NOW < T_INV) return [full(K) + boss({ x: 540, y: 880, s: 1.42, shade: 2, m: 'sly', noleg: 1, hatf: K }) + floor(), txt(540, 220, 'なら…', 230, { k: pop(a), sw: 30, out: 0 })];
  const k = pop(T_INV, .3), b = T_INV + .5;
  return [mv(shake(T_INV, .5, 46), full(W) + focus(540, 800, 500, 560, 130, R) + focus(540, 800, 620, 680, 70) + boss({ x: 540, y: 690, s: 1.1, e: 'star', m: 'open', brow: 1, noleg: 1, aL: [[-230, 260], [-205, 330]], aR: [[230, 260], [205, 330]] }) + G(540, 1120, k, mach(0, 0, 1.02, { v: 9 })) + floor() + [-1, 1].map(d => C(540 + d * 268, 1090, 42, W, 10)).join('')),
    txt(540, 145, '[自動]電話だ！', 158, { k: pop(T_INV + .1), out: '#fff', sw: 46 }) + stamp(820, 420, '交換手ゼロ', 84, b, 10)];
}
const conf = (n = 40) => Array.from({ length: n }, (_, i) => G(rnd(i) * 1080, (rnd(i + 20) * 1500 + NOW * (260 + 200 * rnd(i + 3))) % 1450, 1, B(-13, -8, 26, 16, i % 3 ? (i % 2 ? R : W) : K, 5), NOW * 300 * (rnd(i) - .5) + i * 40)).join('');
function s5() {
  const a = ph(5) - .13, y2 = ph(5, 1) - .08;
  if (NOW < y2) { const st = a + .95; return [mv(shake(st, .3, 24), full(W) + toneGrad(0, 0, 1080, 1390, 1, 11) + paper(540, 830, 1.12, -3 + 1.5 * pr(a, 1), txt(0, -310, '特許証', 110, { f: K, sw: 0 }) + P('M-240,-236H240', 'none', 9) + mach(0, -40, .62, { v: 5 }) + lines(170, 4, 460)) + floor()), txt(540, 190, '[1891年]', 220, { k: pop(a), out: '#fff', sw: 56 }) + stamp(740, 1160, '特許', 170, st)]; }
  if (NOW < T_OPEN) return [full(K) + focus(540, 760, 300, 260, 100, R), txt(540, 760, '翌年！', 300, { k: pop(y2, .15), sw: 60, out: '#fff' })];
  const c = ph(5, 3) - .05, fin = NOW > c;
  if (!fin) { const X = [160, 920]; return [full(W) + toneGrad(0, 0, 1080, 1390, -1, 9) + P('M250,760H830', 'none', 46) + P('M250,760H830', 'none', 26, R) + [0, 1, 2, 3].map(i => C(250 + ((NOW * 900 + i * 150) % 580), 760, 17, W, 6)).join('') + mach(540, 760, 1.05, { v: 12 }) + tel(150, 820, .62, { e: 'happy' }) + tel(930, 820, .62, { ring: 1, e: 'star' }) + floor(), sfx(540, 220, 'ガチャガチャ', 148, T_OPEN, { f: R, dy: .04 }) + lab(540, 1180, '人の手なし', 100, T_OPEN + .35, { r: -3 })]; }
  return [mv(shake(c, .35, 26), full(W) + focus(540, 760, 560, 600, 90, R) + G(540, 1385, pop(c, .25), B(-400, -690, 800, 690, W, 15) + P('M-450,-684L0,-900L450,-684Z', K, 13) + mach(0, -772, .3, { v: 8 }) + B(-350, -640, 700, 150, K, 9, 10) + txt(0, -562, '電話局', 128, { sw: 0 }) + [-270, 270].map(v => B(v - 75, -430, 150, 190, T1, 10)).join('') + B(-110, -430, 220, 430, T2, 12) + P('M0,-430V0', 'none', 10)) + Array.from({ length: 8 }, (_, i) => sil(20 + i * 150, 1480 - Math.abs(Math.sin(NOW * 8 + i)) * 40, .95, {})).join('') + conf() + floor()), txt(540, 190, '[1892年]開業！', 148, { k: pop(c), out: '#fff', sw: 46 })];
}
function s6() {
  const a = ph(6) - .13;
  if (NOW < T_LAST) return [full(W) + focus(540, 760, 480, 560, 80) + boss({ x: 300, y: 760, s: 1, e: 'normal', m: 'open', brow: 2, look: 12, noleg: 1, aR: [[250, 240], [330, 180]] }) + op({ x: 840, y: 800, s: .92, e: 'cry', m: 'wavy', noleg: 1, brow: -1 }) + floor(), txt(540, 210, '人を責める', 170, { k: pop(a), out: '#fff', sw: 48 }) + stamp(540, 1235, 'ちがう！', 120, a + .45, -8)];
  return [mv(shake(T_LAST, .35, 26), hold({ ring: 1, p: { e: 'star', m: 'open', aL: [[-220, 220], [-210, 20]], aR: [[220, 220], [210, 20]] } })), txt(540, 130, '[仕組み]で勝つ', 142, { k: pop(T_LAST), out: '#fff', sw: 42 }) + sfx(540, 340, 'ジリリリ！！', 175, T_LAST + .12, { f: R, sh: 7, dy: .03 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
