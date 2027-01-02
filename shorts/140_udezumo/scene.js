// 裁判のかわりに腕相撲（漫画）。台本7文に合わせた7場面　差し色:#FFD91A
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['会社どうしの[ケンカ]を']], [ph(0, 1), CY, ['[腕相撲]で決めた', '社長がいます']],
  [ph(1, 0), CY, ['1992年のアメリカ']], [ph(1, 1), CY, ['2つの会社の', '[宣伝文句]が']], [ph(1, 2), CY, ['[そっくり]でした']],
  [ph(2, 0), CY, ['[裁判]をすれば']], [ph(2, 1), CY, ['[50万ドル]と']], [ph(2, 2), CY, ['[何年もの時間]が', 'かかる見込みです']],
  [ph(3, 0), CY, ['そこで']], [ph(3, 1), CY, ['[社長2人]は']], [ph(3, 2), CY, ['観客の前で']], [ph(3, 3), CY, ['[腕相撲]の勝負を', 'しました']],
  [ph(4, 0), CY, ['航空会社の社長は']], [ph(4, 1), CY, ['あっさり[負けて]', 'しまいます']],
  [ph(5, 0), CY, ['ところが']], [ph(5, 1), CY, ['[勝った相手]は']], [ph(5, 2), CY, ['その言葉を', '[使い続けていい]と']], [ph(5, 2, .68), CY, ['言いました']],
  [ph(6, 0), CY, ['[勝つ]ことより']], [ph(6, 1), CY, ['[争うお金]を', '減らすほうが']], [ph(6, 2), CY, ['[得]な時もあるのです']]];
const T_SLAM = ph(4, 1) + .12, T_GO = ph(3, 3) - .08, T_END = ph(6, 2) - .1;
// 赤コーナー＝航空会社の社長（白髪まじり・黒い服） 青コーナー＝相手の社長（黒髪・網点の服）
const A = o => hum({ hair: 'old', suit: K, tie: R, ...o }), Bb = o => hum({ hair: 'short', suit: T1, tie: K, ...o });
// 塗りつぶしのはんこ（黄色は白地だと読みにくいため）
const stampF = (...a) => stamp(...a).replace('fill="#fff" fill-opacity=".82"', `fill="${R}"`).replaceAll(`stroke="${R}"`, `stroke="${K}"`).replace(/fill="#\w+">(?=[^<])/, `fill="${K}">`);
const band = (c = R) => P('M-128,-62Q0,-96 128,-62L130,-26Q0,-60 -130,-26Z', c, 8) + P('M126,-46l44,-22l-8,34l30,18l-62,4Z', c, 7);
// 握り合った手。q=-1で左の人が負け
const fist = (x, y, s, r) => G(x, y, s, P('M-62,-30C-70,-70 -20,-84 10,-72C50,-84 78,-50 70,-10C76,40 30,66 -6,58C-50,66 -74,20 -62,-30Z', W, 11) + P('M-30,-72Q-44,-30 -22,0M4,-74Q-8,-34 12,-4M38,-66Q28,-34 44,-10', 'none', 8) + P('M-62,-10Q-20,24 34,14Q56,8 50,-8', 'none', 9), r);
const table = (y = 1160) => P(`M150,${y}H930L1010,${y + 80}H70Z`, W, 13) + P(`M70,${y + 80}H1010V${y + 130}H70Z`, R, 13) + P(`M170,${y + 130}V1920M910,${y + 130}V1920`, 'none', 44);
function arms(q, o = {}) {       // 2人が机で組み合う。q=手の傾き
  const j = o.still ? 0 : (rnd(Math.floor(NOW * 20)) - .5) * 9, hx = 540 + q * 250 + j, hy = 850 + Math.abs(q) ** 1.5 * 250, s = 1.18, y0 = 640, L = 225 + (q < 0 ? q * 20 : 0), X = 855 + (q > 0 ? q * 20 : 0);
  const at = (x, px, py) => [(px - x) / s, (py - y0) / s];
  const fore = (ex, f) => P(`M${ex},1160L${hx},${hy}`, 'none', 108) + P(`M${ex},1160L${hx},${hy}`, 'none', 86, f) + P(`M${ex - 50},1176Q${ex},1120 ${ex + 50},1176`, f, 9);
  const up = (x, sx, ex, f) => P(`M${x + sx * 110},${y0 + 225}L${ex},1150`, 'none', 104, f == K ? W : K) + P(`M${x + sx * 110},${y0 + 225}L${ex},1150`, 'none', 84, f);
  return A({ x: L, y: y0, s, noleg: 1, tilt: o.ta ?? -6, e: o.ea || 'normal', m: o.ma || 'grin', brow: o.ba ?? 1.3, sweat: o.sw, front: '', aL: [[-170, 300], [-110, 430]], aR: [[130, 250], [110, 300]], ...o.A })
    + Bb({ x: X, y: y0, s, noleg: 1, tilt: o.tb ?? 6, e: o.eb || 'normal', m: o.mb || 'grin', brow: o.bb ?? 1.3, sweat: o.sw, aR: [[170, 300], [110, 430]], aL: [[-130, 250], [-110, 300]], ...o.B })
    + table() + up(L, 1, 330, K) + up(X, -1, 750, T1) + fore(330, W) + fore(750, W) + P(`M284,1100l92,24M796,1100l-92,24`, 'none', 9) + fist(hx, hy, 1.25, q * 62);
}
const crowd = (y, n, s, f = K) => Array.from({ length: n }, (_, i) => sil(lerp(-20, 1100, (i + .5) / n), y - Math.abs(Math.sin(NOW * 9 + i * 1.7)) * 22, s, { f, st: W })).join('');
const ropes = y => [0, 90, 180].map(d => P(`M-20,${y + d}H1100`, 'none', 30) + P(`M-20,${y + d}H1100`, 'none', 15, d == 90 ? R : W)).join('');
const arena = () => black() + P('M-40,0L300,760H640L120,0ZM1120,0L780,760H440L960,0Z', T3, 0) + crowd(600, 11, .62, T2) + crowd(700, 9, .78);
const plane = (x, y, s, r = 0) => G(x, y, s, P('M-250,-20L-330,-130H-270L-170,-30Z', R, 11) + P('M-270,10C-200,-60 120,-70 220,-44C290,-26 300,20 230,38C120,62 -180,60 -270,10Z', W, 12) + P('M-30,10L-130,150H-70L90,20Z', R, 11) + P('M210,-40Q236,-10 282,-6', 'none', 9) + [-140, -90, -40, 10, 60, 110].map(q => C(q, -16, 11, K, 0)).join(''), r);
const bill = (x, y, s, r = 0) => G(x, y, s, B(-110, -52, 220, 104, R, 9, 6) + B(-94, -36, 188, 72, 'none', 5) + C(0, 0, 30, W, 6) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="48" fill="${K}">$</text>`, r);
const pile = (x, y, n, s) => Array.from({ length: n }, (_, i) => bill(x + (rnd(i) - .5) * 26 * s, y - i * 27 * s, s, (rnd(i + 4) - .5) * 9)).join('');
const gavel = (x, y, s, r) => G(x, y, s, G(0, 0, 1, P('M0,0L280,70', 'none', 44) + P('M0,0L280,70', 'none', 24, W) + G(0, 0, 1, B(-64, -120, 128, 240, T2, 12, 14) + B(-78, -128, 156, 50, W, 11, 8) + B(-78, 78, 156, 50, W, 11, 8), -14), r));
function s0() {
  const on = NOW >= ph(0, 1), z = 1.03 + .03 * pr(0, 3);
  return [mv(shake(0, .3, 22), G(540, 900, z, `<g transform="translate(-540 -900)">${wh(-60, -60, 1200, 2100)}${focus(540, 850, 470, 560, 90)}${arms(.22 * Math.sin(NOW * 5), { sw: 1, A: { front: band(W) }, B: { front: band(R) } })}</g>`)),
    txt(540, 108, '負けた社長が', 122, { k: pop(-.2), out: '#fff', sw: 36 }) + txt(540, 325, '[得をした]!?', 176, { k: on ? 1 + .05 * Math.sin(NOW * 8) : 1, out: '#fff', sw: 46 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .1, c = ph(1, 1) + .7, e = ph(1, 2) - .02;
  const ad = (y, name, t, art) => art + B(90, y, 900, 250, W, 13, 16) + txt(540, y + 62, name, 54, { f: K, sw: 0 }) + txt(540, y + 165, t, 88, { f: K, sw: 0, hi: K });
  const sky = y => toneGrad(0, y, 1080, 420, 1, 8);
  if (NOW < b) return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1300, -1, 11) + speed(300, 1200, 18) + plane(lerp(-200, 560, ease(pr(a, .9))), 760, 1.45, -8 + Math.sin(NOW * 3) * 2), txt(540, 240, '1992年', 230, { k: pop(a + .05), out: '#fff', sw: 54 })];
  return [black() + panel([[28, 28], [1052, 28], [1052, 670], [28, 720]], b, [-900, 0], sky(28) + plane(560, 195, .85, -6) + ad(345, '航空会社の宣伝', 'Just Plane Smart', '')) + panel([[28, 760], [1052, 710], [1052, 1892], [28, 1892]], c, [900, 0], sky(760) + Bb({ x: 540, y: 935, s: .8, e: NOW > e ? 'shock' : 'normal', m: NOW > e ? 'shock' : 'smile', aR: [[230, 200], [200, 60]] }) + ad(1100, '相手の会社の宣伝', 'Plane Smart', '') + wh(0, 1360, 1080, 560, K)),
    stampF(540, 700, 'そっくり！', 120, e, -5)];
}
function s2() {
  const a = ph(2, 0) - .13, m = ph(2, 1) - .05, t = ph(2, 2) - .1;
  if (NOW < m) { const hit = a + .42, r = NOW < hit ? lerp(50, 0, ease(pr(a + .15, .27))) : 0; return [mv(shake(hit), wh(-60, -60, 1200, 2040) + focus(480, 960, 360, 330, 90) + B(280, 1060, 420, 90, T2, 13, 12) + B(200, 1140, 580, 80, W, 13, 12) + gavel(470, 920, 1.3, r)), txt(540, 260, '裁判だ！', 220, { k: pop(a + .05), out: '#fff', sw: 50 }) + sfx(810, 640, 'カンッ', 150, hit, { f: R })]; }
  const q = clamp((NOW - m) / .8), n = Math.round(1 + 21 * q), yr = NOW < t ? 0 : Math.min(3, Math.floor((NOW - t) / .38));
  return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1000, -1, 11) + pile(250, 1290, n, 1.15) + pile(540, 1290, Math.round(n * .85), 1.15) + pile(830, 1290, Math.round(n * .95), 1.15) + wh(0, 1350, 1080, 570, K) + (NOW > t ? A({ x: 540, y: 850, s: .95, e: 'cry', m: 'wavy', brow: -1.5, sweat: 1, noleg: 1, aL: [[-230, 190], [-126, 50]], aR: [[230, 190], [126, 50]] }) + [0, 1, 2, 3].map(i => i <= yr ? G(165 + i * 250, 560 + (i % 2) * 24, .9 * pop(t + i * .38), B(-100, -110, 200, 220, W, 11, 8) + B(-100, -110, 200, 62, R, 11, 8) + txt(0, 34, `${i + 1}年目`, 62, { f: K, sw: 0 }), (i - 1.5) * 5) : '').join('') : ''),
    txt(540, 220, `[${Math.round(50 * q)}万ドル]`, 210, { out: '#fff', sw: 50, k: q < 1 ? 1 : pop(m + .8) }) + txt(540, 375, '※負けた社長の当時の見積もり', 46, { sw: 14 })];
}
function s3() {
  const a = ph(3, 0) - .13, c = ph(3, 2) - .1;
  const zap = P('M560,20L470,620L570,700L500,1290L640,1900', 'none', 46, W) + P('M560,20L470,620L570,700L500,1290L640,1900', 'none', 22, R);
  if (NOW < c) return [black() + panel([[28, 28], [540, 28], [450, 620], [550, 700], [480, 1290], [620, 1892], [28, 1892]], a, [-700, 0], focus(260, 800, 260, 480, 60) + A({ x: 262, y: 800, s: 1.5, seed: .4, e: 'normal', look: 10, brow: 1.8, m: 'grin', front: band(W) }) + wh(0, 1350, 1080, 600, K)) + panel([[580, 28], [1052, 28], [1052, 1892], [660, 1892], [520, 1290], [590, 700], [490, 620]], a + .1, [700, 0], toneGrad(345, 0, 680, 1300, 1, 10) + Bb({ x: 835, y: 800, s: 1.5, seed: .4, e: 'normal', look: -10, brow: 1.8, m: 'grin', front: band(R) }) + wh(0, 1350, 1080, 600, K)) + (NOW > a + .3 && Math.floor(NOW * 14) % 5 ? zap : ''), lab(250, 190, '航空会社', 76, a + .25, { bg: W, f: K }) + lab(830, 190, '相手の会社', 76, a + .35, { bg: R, f: K }) + sfx(540, 1180, 'バチバチ', 150, a + .4, { f: R })];
  if (NOW < T_GO) return [arena() + [0, 1, 2, 3, 4, 5].map(i => NOW * 7 % 6 < i + 1 && NOW * 7 % 6 > i ? burst(120 + i * 170, 420 + 90 * rnd(i), 70, 70, 9, W, 0) : '').join('') + P('M-20,980H1100V1920H-20Z', K, 12, W) + G(540, 1000, .55, `<g transform="translate(-540 -900)">${arms(0, {})}</g>`) + ropes(1180) + crowd(1560, 7, 1.2, K), txt(540, 190, 'ワアアア！', 190, { k: pop(c), out: '#fff', sw: 46, r: -4 })];
  return [mv(shake(T_GO, .4, 30), wh(-60, -60, 1200, 2040) + focus(540, 850, 430, 480, 100) + arms(.14 * Math.sin(NOW * 7), { sw: 1, A: { front: band(W) }, B: { front: band(R) } })), sfx(540, 210, 'ゴーッ！', 240, T_GO, { f: R })];
}
function s4() {
  const q = NOW < T_SLAM ? lerp(-.1, -.4, pr(ph(4), 1.2)) + .04 * Math.sin(NOW * 9) : lerp(-.4, -1.0, pr(T_SLAM, .07)), on = NOW > T_SLAM + .05;
  return [mv(shake(T_SLAM, .5, 46), wh(-60, -60, 1200, 2040) + focus(on ? 300 : 540, 850, 430, 480, 100) + arms(q, { still: on, sw: 1, ea: on ? 'shock' : 'cry', ma: on ? 'shock' : 'wavy', ba: -1.5, eb: on ? 'happy' : 'normal', mb: 'grin', A: { front: band(W) }, B: { front: band(R) } }) + (on ? burst(290, 1150, 170 * pop(T_SLAM, .15), 110 * pop(T_SLAM, .15), 14, 'none', 14) : '')),
    on ? sfx(700, 190, 'バァン！', 200, T_SLAM, { f: R, sh: 5 }) + stampF(225, 355, '負け', 104, T_SLAM + .5, -10) : txt(540, 230, 'ぐぐぐ…', 190, { out: '#fff', sw: 46, k: 1 + .03 * Math.sin(NOW * 20) })];
}
function s5() {
  const a = ph(5, 0) - .13, y = ph(5, 2) - .05, h = NOW > y + .55;
  const bg = wh(0, 0, 1080, 1920) + (NOW < y ? toneGrad(0, 0, 1080, 1350, -1, 12) : focus(540, 840, 560, 620, 80, R));
  return [bg + A({ x: 265, y: 830, s: 1.02, e: h ? 'star' : 'cry', m: h ? 'open' : 'wavy', brow: h ? 0 : -1.5, tilt: h ? 0 : -10, aR: h ? [[200, 250], [250, 210]] : [[190, 260], [150, 340]] }) + Bb({ x: lerp(1250, 815, ease(pr(a, .5))), y: 830, s: 1.02, e: 'happy', m: 'grin', aL: h ? [[-200, 250], [-250, 210]] : [[-190, 260], [-150, 340]] }) + (h ? fist(540, 1050, .8, 0) : '') + wh(0, 1385, 1080, 540, K),
    NOW < y ? txt(540, 220, '怒ってる…？', 150, { k: pop(a + .3), out: '#fff', sw: 40 }) : say(560, 330, 470, 210, ['その言葉', '使っていいよ！'], 112, y, 830, 640)];
}
function s6() {
  const a = ph(6, 0) - .13, b = ph(6, 1) - .1, q = ease(pr(b + .5, .8));
  if (NOW < T_END) return [black() + panel([[28, 28], [522, 28], [492, 1892], [28, 1892]], a, [-700, 0], toneGrad(0, 0, 560, 1300, -1, 10) + G(262, 500, .75, gavel(-40, 0, 1, 8 * Math.sin(NOW * 6))) + pile(262, 1290, 20, 1.1) + wh(0, 1350, 560, 600, K)) + panel([[568, 28], [1052, 28], [1052, 1892], [538, 1892]], a + .15, [700, 0], focus(805, 800, 230, 420, 60) + fist(805, 640, 1.5, 6 * Math.sin(NOW * 9)) + pile(805, 1290, Math.round(lerp(20, 1, q)), 1.1) + wh(500, 1350, 600, 600, K) + (NOW > b ? arrow(805, 880, 805, 1180, q, 40) : '')),
    lab(262, 190, '裁判', 110, a + .15) + lab(805, 190, '腕相撲', 110, a + .3, { bg: R, f: K }) + (NOW > b ? txt(262, 800, '50万ドル', 92, { k: pop(b), f: R, out: '#fff', sw: 28 }) : '')];
  return [mv(shake(T_END, .3, 16), wh(-60, -60, 1200, 2040) + focus(540, 850, 470, 560, 90) + arms(.12 * Math.sin(NOW * 5), { ea: 'happy', eb: 'happy', ba: 0, bb: 0, A: { front: band(W) }, B: { front: band(R) } })), txt(540, 108, '争う前に', 122, { k: pop(T_END), out: '#fff', sw: 36 }) + txt(540, 318, '[費用を計算]！', 160, { k: pop(T_END + .12), out: '#fff', sw: 46 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
