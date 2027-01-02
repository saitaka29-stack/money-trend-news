// 契約書を書きかえた男と、読まずに押した銀行（漫画）。台本7文に合わせた7場面　差し色:#E8202A
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['銀行から届いた', '[契約書]を']], [ph(0, 1), CY, ['こっそり[書きかえた]', '男がいます']],
  [ph(1, 0), CY, ['[金利は0%]']], [ph(1, 1), CY, ['[手数料も]なし']], [ph(1, 2), CY, ['使える金額は', '[無制限]']],
  [ph(2, 0), CY, ['送り返すと']], [ph(2, 1), CY, ['銀行は[気づかず]']], [ph(2, 2), CY, ['そのまま[カード]を', '発行しました']],
  [ph(3, 0), CY, ['数年後']], [ph(3, 1), CY, ['銀行は']], [ph(3, 2), CY, ['[4万5000ルーブル]を', '払えと']], [ph(3, 3), CY, ['男を[訴えます]']],
  [ph(4, 0), CY, ['ところが[裁判所]は']], [ph(4, 1), CY, ['書きかえた契約を']], [ph(4, 2), CY, ['[有効]と判断']],
  [ph(5, 0), CY, ['男が払うのは']], [ph(5, 1), CY, ['借りた', '[1万9000ルーブル]']], [ph(5, 1, .68), CY, ['[だけ]になりました']],
  [ph(6, 0), CY, ['[読まずに]押した', 'ハンコにも']], [ph(6, 1), CY, ['[責任]は残る']], [ph(6, 2), CY, ['契約書は']], [ph(6, 3), CY, ['[読んだ人]が', '強いんです']]];
const T_IN = .28, T_OK = ph(4, 2) + .12, T_SUE = ph(3, 3) - .02, T_LAST = ph(6, 2) - .08;
// 男＝黒髪・網点の服  銀行の人＝白髪・黒い服
const otoko = o => hum({ hair: 'short', suit: T1, tie: R, ...o }), bank = o => hum({ hair: 'old', suit: K, tie: R, ...o });
const floor = (f = K) => wh(0, 1385, 1080, 540, f);
// 契約書。rows=[[項目,値,出る時刻],...]
const keiyaku = (x, y, s, r, rows, o = {}) => G(x, y, s, B(-360, -470, 720, 940, W, 14) + P('M270,-470V-380H360', 'none', 8) + txt(0, -385, '契約書', 100, { f: K, sw: 0, font: 'DG' }) + P('M-300,-310H300', 'none', 8) + rows.map(([a, b, t], i) => txt(-165, -215 + i * 165, a, 74, { f: K, sw: 0 }) + P(`M-310,${-150 + i * 165}H310`, 'none', 4) + (t == null || NOW > t ? txt(165, -215 + i * 165, b, o.v || 92, { f: R, sw: 0, k: t == null ? 1 : pop(t) }) : P(`M60,${-235 + i * 165}h210v42h-210Z`, K, 6))).join('') + (o.fine === 0 ? '' : [0, 1, 2].map(i => P(`M-310,${290 + i * 46}H${[310, 250, 60][i]}`, 'none', 5, '#777')).join('')) + (o.in || ''), r);
const ROWS = (t = []) => [['金利', '0%', t[0]], ['手数料', 'なし', t[1]], ['限度額', '無制限', t[2]]];
// はんこの道具。原点=印面の中央
const hanko = (x, y, s, o = {}) => G(x, y, s, P('M-46,-120C-60,-210 -96,-240 -96,-300C-96,-390 96,-390 96,-300C96,-240 60,-210 46,-120Z', o.face ? W : T2, 13) + B(-120, -130, 240, 84, W, 13, 12) + B(-106, -50, 212, 46, R, 11, 6) + (o.face ? G(0, -300, .6, eyes(o.e || 'normal', {}) + mouth(o.m || 'wavy')) : ''), o.r || 0);
const pc = (x, y, s) => G(x, y, s, B(-230, -330, 460, 330, K, 14, 20) + B(-230, -330, 460, 330, 'none', 6, 20) + B(-40, 0, 80, 50, W, 10) + B(-150, 46, 300, 34, W, 10, 10));
const gavel = (x, y, s, r) => G(x, y, s, P('M0,0L300,76', 'none', 44) + P('M0,0L300,76', 'none', 24, W) + G(0, 0, 1, B(-64, -120, 128, 240, T2, 12, 14) + B(-78, -128, 156, 50, W, 11, 8) + B(-78, 78, 156, 50, W, 11, 8), -14), r);
const ginko = (x, y, s) => G(x, y, s, P('M-330,-400L0,-570L330,-400Z', W, 13) + txt(0, -452, '銀行', 92, { f: K, sw: 0, font: 'DG' }) + B(-340, -404, 680, 50, W, 12) + [-240, -80, 80, 240].map(q => B(q - 38, -354, 76, 290, q % 3 ? W : T1, 11)).join('') + B(-340, -64, 680, 64, W, 12) + P('M-40,-66V-200H40V-66Z', K, 8));
const fuutou = (x, y, s, r) => G(x, y, s, B(-210, -130, 420, 260, W, 13) + P('M-210,-130L0,40L210,-130', 'none', 11) + C(0, 34, 34, R, 9), r);
const card = (x, y, s, r = 0) => G(x, y, s, B(-270, -165, 540, 330, K, 14, 32) + B(-270, -165, 540, 330, 'none', 6, 32) + B(-256, -151, 512, 302, K, 0, 24) + B(-210, -50, 96, 76, R, 9, 12) + txt(30, -92, 'カード', 70, { sw: 0 }) + txt(0, 92, '限度額 [無制限]', 58, { sw: 0, hi: R }), r);
const bill = (x, y, s, r = 0) => G(x, y, s, B(-110, -50, 220, 100, W, 9, 6) + B(-94, -34, 188, 68, T1, 5) + C(0, 0, 30, R, 7), r);
const pile = (x, y, n, s) => Array.from({ length: n }, (_, i) => bill(x + (rnd(i) - .5) * 24 * s, y - i * 27 * s, s, (rnd(i + 4) - .5) * 8)).join('');
const loupe = (x, y, s, r = 0) => G(x, y, s, P('M84,84L230,240', 'none', 62) + P('M84,84L230,240', 'none', 38, R) + C(0, 0, 124, 'rgba(255,255,255,.2)', 42) + C(0, 0, 124, 'none', 20, W) + P('M-70,-34Q-50,-76 -8,-84', 'none', 13, W), r);
const saibankan = o => hum({ hair: 'old', suit: K, tie: W, e: 'calm', m: 'line', ...o });
function s0() {
  const c = ph(0, 1) - .08;
  if (NOW < c) { const q = clamp(NOW / T_IN), on = NOW > T_IN, y = on ? 1010 - 430 * ease(pr(T_IN + .22, .3)) : lerp(260, 1010, q * q);
    return [mv(shake(T_IN, .4, 46), wh(-60, -60, 1200, 2040) + focus(540, 880, 470, 600, 100) + keiyaku(540, 860, 1.08, -2, ROWS(), {}) + (on ? G(540, 1010, 1, '') : '')), (on ? stamp(540, 1010, '承認', 210, 0, -12) : '') + (NOW < T_IN + .6 ? G(0, 0, 1, hanko(lerp(540, 860, ease(pr(T_IN + .22, .3))), y, 1.5)) : '') + txt(540, 180, '[読まずに]ドン！', 128, { k: 1, out: '#fff', sw: 40 })]; }
  const hit = Math.floor(NOW * 9) % 2;
  return [black() + stars(24, 700) + P('M540,960L-100,360V1400H1180V360Z', T3, 0) + otoko({ x: 540, y: 800, s: 1.45, seed: .5, e: 'sly', m: 'sly', brow: 1.5, noleg: 1, aL: [[-210, 260], [-120, 330 + hit * 14]], aR: [[210, 260], [120, 344 - hit * 14]] }) + B(60, 1290, 960, 110, W, 13, 12) + G(540, 1275, 1, P('M-300,20L-260,-60H260L300,20Z', K, 12, W) + Array.from({ length: 24 }, (_, i) => wh(-228 + (i % 8) * 58, -46 + Math.floor(i / 8) * 20, 42, 12, (Math.floor(NOW * 9) * 5 + i) % 7 ? W : R)).join('')) + floor(), sfx(270, 400, 'カタカタ', 120, c + .1, { f: W, r: -14 }) + txt(540, 170, 'こっそり[書きかえ]', 112, { k: pop(c), out: '#fff', sw: 36 })];
}
function s1() {
  const a = ph(1, 0) - .13, t = [ph(1, 0) + .42, ph(1, 1) + .12, ph(1, 2) + .65], h = t.filter(x => NOW > x), l = h.length ? h[h.length - 1] : -9;
  return [mv(shake(l, .22, 18), wh(-60, -60, 1200, 2040) + toneGrad(0, 0, 1080, 1900, 1, 9) + (h.length == 3 ? focus(540, 800, 560, 680, 90, R) : '') + keiyaku(540, lerp(1700, 820, ease(pr(a, .3))), 1.2, Math.sin(NOW * 2) * 1.2, ROWS(t), { fine: 0, in: h.length > 2 ? G(0, 330, .62, otoko({ x: 0, y: 0, s: .9, e: 'star', m: 'grin', noleg: 1 }).replace(/<g /, '<g clip-path="none" ')) : '' }) + floor()), txt(540, 130, h.length > 2 ? '[やりたい放題！]' : '条件を変更中…', 130, { k: pop(h.length > 2 ? t[2] : a), out: '#fff', sw: 40, hi: R })];
}
function s2() {
  const a = ph(2, 0) - .13, b = ph(2, 1) - .1, c = ph(2, 2) - .08;
  if (NOW < b) { const q = ease(pr(a, .75)); return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1000, -1, 10) + speed(300, 1200, 20) + ginko(740, 1390, .95) + fuutou(lerp(-100, 640, q), lerp(700, 1040, q) - Math.sin(q * 3.14) * 360, lerp(1.2, .5, q), q * 380 - 20) + floor(), sfx(400, 260, 'シュッ！', 200, a + .05, { f: R })]; }
  if (NOW < c) { const p = (NOW - b) / .19, n = Math.floor(p), f = p - n, dy = f < .35 ? f / .35 : 1 - (f - .35) / .65;
    return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1300, 1, 8) + bank({ x: 400, y: 720, s: 1.4, seed: .5, e: 'closed', m: 'open', noleg: 1, tilt: -6, aL: [[-200, 260], [-120, 340]], aR: [[240, 200], [250, 190 + dy * 130]] }) + B(40, 1250, 1000, 140, W, 13, 10) + [0, 1, 2, 3].map(i => G(760, 1230 - i * 22, 1, P('M-200,20L-150,-30H190L150,20Z', W, 9))).join('') + hanko(752, 1130 + dy * 26, .8) + floor() + [0, 1].map(i => { const q = (p / 2 + i / 2) % 1; return G(lerp(800, 1300, q), 1130 - 300 * q, .5, B(-130, -170, 260, 340, W, 12) + `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="100" fill="${R}">OK</text>`, q * 160); }).join(''), sfx(540, 200, 'ポンポン！', 180, b, { f: R }) + say(800, 480, 210, 110, ['はい次〜'], 82, b + .1, 560, 700)]; }
  return [mv(shake(c + .1, .3, 22), wh(-60, -60, 1200, 2040) + focus(540, 700, 540, 560, 100, R) + otoko({ x: 540, y: 900, s: 1.2, e: 'star', m: 'grin', noleg: 1, aL: [[-230, 180], [-210, -150]], aR: [[230, 180], [210, -150]] }) + floor() + card(540, 560, 1.15 * pop(c, .25), -5 + Math.sin(NOW * 5) * 3)), txt(540, 190, '発行！', 230, { k: pop(c + .15), out: '#fff', sw: 54 })];
}
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .05, c = T_SUE;
  if (NOW < b) return [black() + txt(540, 840, '数年後…', 220, { k: pop(a), sw: 0 }), ''];
  const fire = P('M0,0', 'none', 1);
  if (NOW < c) { const m = ph(3, 2) - .05; return [mv(shake(m, .35, 30), wh(-60, -60, 1200, 2040) + focus(400, 800, 420, 480, 100) + bank({ x: 360, y: 860, s: 1.35, e: 'shock', m: NOW > m ? 'shock' : 'line', brow: 2, noleg: 1, tilt: 6, aR: [[220, 180], [330, 130]], aL: [[-200, 260], [-130, 320]] }) + otoko({ x: 890, y: 980, s: .85, e: 'normal', m: 'wavy', sweat: 1, noleg: 1, tilt: 10, look: -10, brow: -1 }) + floor()), G(540, 330, pop(m), burst(0, 0, 510, 250, 20, W, 12) + txt(0, -62, '[4万5000ルーブル]', 80, { f: K, sw: 0, hi: R }) + txt(0, 70, '払え！', 150, { f: K, sw: 0 }))]; }
  return [mv(shake(c + .12, .4, 36), black(-60, -60, 1200, 2040) + panel([[28, 28], [1052, 28], [1052, 900], [28, 1010]], c, [0, -900], focus(540, 560, 400, 300, 80) + gavel(470, 560, 1.3, NOW < c + .12 ? 50 : 0) + B(260, 700, 470, 90, W, 13, 12)) + panel([[28, 1050], [1052, 940], [1052, 1892], [28, 1892]], c + .08, [0, 900], bank({ x: 280, y: 1190, s: .8, noleg: 1, e: 'normal', brow: 2, m: 'line', look: 10 }) + otoko({ x: 800, y: 1170, s: .8, noleg: 1, e: 'normal', brow: 1.5, m: 'sly', look: -10 }) + txt(540, 1200, 'VS', 130, { f: R, out: '#fff', sw: 34 }) + wh(0, 1385, 1080, 540, K))), sfx(540, 200, '裁判だ！', 210, c + .1, { f: R })];
}
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .08, g = T_OK;
  if (NOW < b) return [black() + P('M540,-60L-100,1390H1180Z', T3, 0) + saibankan({ x: 540, y: 700, s: 1.35, noleg: 1, seed: .5 }) + B(120, 1130, 840, 300, T2, 14) + B(80, 1090, 920, 80, W, 14) + floor(), txt(540, 220, 'シーン…', 170, { k: pop(a + .1), sw: 44 })];
  if (NOW < g) { const q = pr(b, 1); return [black() + toneGrad(0, 0, 1080, 1900, 1, 9, W) + keiyaku(540, 800, 1.2 + .14 * q, 0, ROWS()) + floor() + loupe(lerp(300, 760, ease(q)), lerp(480, 830, ease(q)), 1.5), txt(540, 130, '契約書には…', 130, { k: pop(b), out: '#fff', sw: 40 })]; }
  return [mv(shake(g, .5, 48), wh(-60, -60, 1200, 2040) + focus(540, 760, 470, 430, 110, R) + bank({ x: 245, y: 900, s: 1.0, e: 'shock', m: 'shock', brow: -2, noleg: 1, sweat: 1, aL: [[-190, 120], [-130, 20]], aR: [[190, 120], [130, 20]] }) + otoko({ x: 825, y: 900, s: 1.0, e: 'happy', m: 'grin', noleg: 1, aL: [[-200, 200], [-210, 20]], aR: [[200, 200], [210, 20]] }) + floor()), stamp(540, 390, '有効！', 250, g - .1, -6) + lab(245, 1290, '銀行', 70, g + .1) + lab(825, 1290, '男', 70, g + .1)];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) + .1, q = ease(pr(b + .1, .7)), v = Math.round(lerp(45000, 19000, q) / 1000), n = Math.round(lerp(30, 13, q));
  const f = v >= 10 ? `${Math.floor(v / 10)}万${v % 10 ? (v % 10) + '000' : ''}` : v;
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1390, -1, 10) + pile(540, 1340, n, 1.25) + otoko({ x: 880, y: 940, s: .85, e: q > .9 ? 'happy' : 'normal', m: q > .9 ? 'grin' : 'line', noleg: 1, look: -12 }) + bank({ x: 200, y: 940, s: .85, e: q > .5 ? 'cry' : 'normal', m: q > .5 ? 'wavy' : 'smile', noleg: 1, look: 12 }) + floor(),
    (q > 0 ? txt(540, 130, '請求 4万5000', 92, { sw: 28, out: '#fff' }) + P(`M200,130H${lerp(200, 880, pr(b, .2))}`, 'none', 20, R) : '') + txt(540, q > 0 ? 300 : 240, `[${f}]`, 190, { k: q >= 1 ? 1 + .1 * (1 - pr(b + .8, .2)) : pop(a), out: '#fff', sw: 50 }) + txt(540, q > 0 ? 440 : 380, 'ルーブル', 80, { k: pop(a), out: '#fff', sw: 26 }) + txt(540, 1800, '※2013年の海外報道による', 36, { sw: 12 })];
}
function s6() {
  const a = ph(6, 0) - .13, b = ph(6, 1) - .08;
  if (NOW < T_LAST) { const on = NOW > b; return [mv(shake(b, .35, 30), wh(-60, -60, 1200, 2040) + (on ? focus(540, 840, 430, 540, 100) : toneGrad(0, 0, 1080, 1390, 1, 10)) + floor() + hanko(540, 1400, 2.3, { face: 1, e: on ? 'cry' : 'normal', m: on ? 'wavy' : 'line', r: on ? Math.sin(NOW * 40) * 1.5 : 0 })), on ? sfx(540, 220, '責任', 330, b, { f: R, r: -4 }) : txt(540, 210, '読んでないけど…', 130, { k: pop(a), out: '#fff', sw: 38 })]; }
  const c = T_LAST, d = ph(6, 3) - .05;
  return [wh(-60, -60, 1200, 2040) + focus(540, 800, 520, 560, 100, R) + otoko({ x: 540, y: 690, s: 1.3, seed: .5, e: NOW > d ? 'star' : 'normal', m: NOW > d ? 'grin' : 'line', noleg: 1, armsUnder: 1 }) + keiyaku(540, 1265, .72, -2, ROWS()) + loupe(770, 1080, .95) + C(312, 1180, 42, W, 10) + floor(), txt(540, 130, '押す前に', 130, { k: pop(c), out: '#fff', sw: 40 }) + txt(540, 320, '[まず読む！]', 200, { k: pop(c + .12) * (NOW > d ? 1 + .03 * Math.sin(NOW * 9) : 1), out: '#fff', sw: 52 }) + txt(540, 1800, '※海外の例です。日本でも同じ結果になるとは限りません', 36, { sw: 12 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
