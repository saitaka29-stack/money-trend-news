// 電話に曲を聞かせると曲名が届いた（漫画）。台本7文に合わせた7場面　差し色:#21D4E0
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['今流れてる曲']], [ph(0, 1), CY, ['[なんて名前？]']], [ph(0, 2), CY, ['[2002年]']], [ph(0, 3), CY, ['[電話]が', '答えてくれました']],
  [ph(1, 0), CY, ['イギリスで']], [ph(1, 1), CY, ['[2580]に', '電話をかけて']], [ph(1, 2), CY, ['携帯を[音楽]に', '近づけます']],
  [ph(2, 0), CY, ['すると電話は', '[自動で切れて]']], [ph(2, 1), CY, ['[曲名]がメールで', '届くんです']],
  [ph(3, 0), CY, ['裏では機械が']], [ph(3, 1), CY, ['およそ[100万曲]の', '中から']], [ph(3, 2), CY, ['[同じ曲]を', '探していました']],
  [ph(4, 0), CY, ['スマホのアプリが']], [ph(4, 1), CY, ['まだ[当たり前]じゃ', 'ない時代']], [ph(4, 2), CY, ['だから', '[誰もが持つ電話]を']], [ph(4, 3, .62), CY, ['使ったんです']],
  [ph(5, 0), CY, ['[6年後]']], [ph(5, 1), CY, ['[スマホのアプリ]に', 'なり']], [ph(5, 2), CY, ['[世界中]に', '広まりました']],
  [ph(6, 0), CY, ['新しい道具を', '待たず']], [ph(6, 1), CY, ['[今ある道具]で', '始める']], [ph(6, 2), CY, ['それが']], [ph(6, 3), CY, ['[シャザム]の', '始まりです']]];
const BT = 60 / 124, beat = () => Math.exp(-((NOW % BT) / BT) * 4);      // 曲の拍（sound.py と同じ速さ）
const SEA = '#21D4E0', T_MAIL = ph(2, 1) + .05, T_HIT = ph(3, 2) + .15, T_LAST = ph(6, 2) - .08;
const note = (x, y, s, r = 0, f = K) => G(x, y, s, P('M-26,40V-70L54,-90V20', 'none', 34, W) + EL(-44, 42, 30, 22, W, 12) + EL(36, 22, 30, 22, W, 12) + P('M-22,40V-70L58,-90V20', 'none', 14, f == K ? K : K) + P('M-22,-66L58,-86V-60L-22,-40Z', f, 6) + EL(-44, 42, 24, 18, f, 7) + EL(36, 22, 24, 18, f, 7), r);
const notes = (n, x0, x1, y0, y1, sd = 0) => Array.from({ length: n }, (_, i) => { const q = (NOW * (.28 + .2 * rnd(i + sd)) + rnd(i + 30 + sd)) % 1; return note(lerp(x0, x1, rnd(i + 7 + sd)) + Math.sin(NOW * 4 + i) * 26, lerp(y1, y0, q), (.55 + .5 * rnd(i + sd)) * Math.min(1, q * 6, (1 - q) * 6), Math.sin(NOW * 5 + i) * 16, i % 2 ? Y : K); }).join('');
// 2002年ごろの携帯電話（架空の形）。原点=中央 280x640  on=押しているキー
function keitai(x, y, s, o = {}) { const k = '123456789*0#'; let c = P('M96,-300V-392', 'none', 40) + P('M96,-300V-392', 'none', 20, W) + B(-144, -320, 288, 640, o.dark ? T2 : W, 13, 52) + B(-112, -270, 224, 216, o.face || o.scr ? W : T1, 10, 18) + P('M-34,-294H34', 'none', 9);
  if (o.face) c += G(0, -174, .74, eyes(o.e || 'normal', { look: o.look }) + mouth(o.m || 'smile'));
  c += o.scr || '';
  [...k].forEach((h, i) => { const on = (o.on || []).includes(h), X = -76 + (i % 3) * 76, Yy = 6 + Math.floor(i / 3) * 74; c += B(X - 31, Yy - 28 + (on ? 5 : 0), 62, 54, on ? Y : W, 8, 20) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="42" x="${X}" y="${Yy + 1 + (on ? 5 : 0)}" fill="${K}">${h}</text>`; });
  return G(x, y, s, c, o.r || 0); }
const sumaho = (x, y, s, o = {}) => G(x, y, s, B(-160, -320, 320, 640, o.f || K, 13, 46) + B(-134, -262, 268, 480, o.scr || W, 8, 8) + C(0, 268, 26, o.f ? W : W, 7) + (o.in || ''), o.r || 0);
// スピーカー 原点=足元の中央 360x760
const spk = (x, y, s, o = {}) => { const b = beat(), cone = (cy, r) => C(0, cy, r, K, 12, W) + C(0, cy, r * (.78 + .08 * b), T3, 8) + C(0, cy, r * (.4 + .1 * b), Y, 9); return G(x, y, s * (1 + .025 * b), B(-180, -760, 360, 760, K, 22, 22) + B(-180, -760, 360, 760, 'none', 8, 22) + P('M-166,-746H166V-14H-166Z', 'none', 7, W) + cone(-545, 128) + cone(-215, 158), o.r || 0); };
// 音の波 (x,y)から右(dir=1)へ広がる
const wave = (x, y, dir = 1, n = 5, g = 92, c = Y, from = 120) => Array.from({ length: n }, (_, i) => { const q = ((NOW / BT) * .5 + i / n) % 1, r = from + q * n * g, a = .55; return `<g opacity="${Math.min(1, (1 - q) * 2.4)}">` + P(`M${x + dir * r * Math.cos(a)},${y - r * Math.sin(a)}A${r},${r} 0 0,${dir > 0 ? 1 : 0} ${x + dir * r * Math.cos(a)},${y + r * Math.sin(a)}`, 'none', 34) + P(`M${x + dir * r * Math.cos(a)},${y - r * Math.sin(a)}A${r},${r} 0 0,${dir > 0 ? 1 : 0} ${x + dir * r * Math.cos(a)},${y + r * Math.sin(a)}`, 'none', 17, c) + '</g>'; }).join('');
const crowd = (y, n, s, f = K) => Array.from({ length: n }, (_, i) => sil(lerp(-20, 1100, (i + .5) / n), y - beat() * 26 * (.5 + rnd(i)), s, { f, st: W })).join('');
const club = () => black() + P('M540,-60L-60,900H300ZM540,-60L780,900H1140Z', T3, 0) + G(540, 130, 1, P('M0,-140V0', 'none', 10, W) + C(0, 76, 92, W, 10, W) + C(0, 76, 88, CK, 6) + P('M-70,20L-30,60M30,96L60,130', 'none', 12, Y));
const floor = (f = K) => wh(0, 1385, 1080, 540, f);
const boy = o => hum({ hair: 'short', suit: T1, tie: Y, ...o });
// 音に携帯を突き出す人（冒頭と最後で同じ絵）
function hold(o = {}) { const b = beat(); return wh(-60, -60, 1200, 2040) + focus(700, 820, 560, 640, 80) + notes(8, 400, 1060, 420, 1250) + floor() + spk(215, 1390, 1.08) + wave(300, 850, 1, 4, 74) + boy({ x: 830, y: 700 + b * 8, s: 1.22, seed: .5, e: 'normal', m: 'open', look: -9, tilt: -5 + b * 3, ...o.p, aL: [[-210, 260], [-200, 120]] }) + keitai(560, 868 - b * 8, .62, { face: 1, r: -12, look: -9, ...o.k }) + C(610, 900, 38, W, 9) + C(604, 948, 34, W, 9); }
function s0() {
  const a = ph(0, 2) - .1, z = 1 + .03 * pr(0, 2);
  if (NOW < a) return [G(540, 900, z, `<g transform="translate(-540 -900)">${hold({ p: { e: 'shock', m: 'open' } })}</g>`), txt(540, 125, 'この曲', 150, { k: 1, out: '#fff', sw: 46 }) + txt(540, 335, '[なに!?]', 215, { k: 1 + .08 * beat(), out: '#fff', sw: 60 })];
  const c = ph(0, 3) - .05, on = NOW > c;
  return [mv(shake(a, .25, 14), wh(-60, -60, 1200, 2040) + focus(540, 900, 430, 560, 90, on ? Y : K) + keitai(540, 960, 1.22, { face: 1, e: on ? 'star' : 'closed', m: on ? 'open' : 'line', r: on ? Math.sin(NOW * 22) * 4 : 0 })), txt(540, 200, '[2002年]', 230, { k: pop(a), out: '#fff', sw: 54 }) + (on ? say(255, 480, 220, 130, ['はいはい', 'その曲は…'], 62, c, 430, 720) : '') + sfx(880, 560, 'プルル', 120, c + .1, { f: Y, r: 12 })];
}
function s1() {
  const a = ph(1, 0) - .13, b = ph(1, 1) - .06, c = ph(1, 2) - .08;
  if (NOW < b) return [club() + crowd(980, 9, 1.0, T2) + crowd(1250, 7, 1.35, K) + floor(), txt(540, 480, '[イギリス]', 200, { k: pop(a + .05), out: '#fff', sw: 50 })];
  if (NOW < c) { const t0 = b + .12, n = Math.floor((NOW - t0) / .24), q = NOW > t0 && (NOW - t0) % .24 < .17 && n < 4 ? '2580'[n] : '', num = '2580'.slice(0, clamp(n + 1, 0, 4));
    return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1900, 1, 9) + keitai(470, 830, 1.72, { on: n >= 4 ? [...'2580'] : q ? [q] : [], scr: txt(0, -164, num, 70, { f: K, sw: 0 }) }), (n >= 4 ? arrow(905, 840, 905, 1290, ease(pr(t0 + .96, .25)), 36) + txt(905, 690, 'まっすぐ', 70, { k: pop(t0 + .96), out: '#fff', sw: 22 }) + txt(905, 775, '下へ！', 70, { k: pop(t0 + .96), out: '#fff', sw: 22 }) : '')]; }
  const q = ease(pr(c, .45));
  return [black() + P('M1080,0L300,1400H1080Z', T3, 0) + spk(820, 1390, 1.5) + wave(760, 820, -1, 5, 96, Y, 150) + floor() + G(lerp(-200, 300, q), lerp(1300, 860, q), 1, P('M-60,70L-420,520', 'none', 176, W) + P('M-60,70L-420,520', 'none', 156, T1) + keitai(0, 0, 1.02, { face: 1, e: 'happy', m: 'open', r: 14 }) + [0, 1, 2].map(i => P(`M-170,${-10 + i * 72}H-96`, 'none', 74) + P(`M-170,${-10 + i * 72}H-96`, 'none', 56, W)).join('')), sfx(330, 240, 'ズンズン', 150, c + .1, { f: Y })];
}
function s2() {
  const a = ph(2) - .13, e = ph(2, 0, .62), m = T_MAIL, on = NOW > e;
  if (NOW < m - .1) return [mv(shake(e, .25, 20), wh(-60, -60, 1200, 2040) + (on ? focus(540, 860, 480, 620, 80) : toneGrad(0, 0, 1080, 1900, -1, 10) + wave(1100, 800, -1, 4, 90)) + keitai(540, 870, 1.5, { face: !on, e: 'closed', m: 'smile', dark: 0, r: on ? 0 : Math.sin(NOW * 9) * 3, scr: on ? B(-112, -270, 224, 216, K, 10, 18) + txt(0, -196, '通話', 62, { sw: 0 }) + txt(0, -126, '終了', 62, { sw: 0 }) : '' })), on ? sfx(540, 190, 'プツッ！', 210, e, { f: W }) : txt(540, 200, '聞いてます…', 150, { k: pop(a), out: '#fff', sw: 42 })];
  const k = pop(m, .25);
  return [mv(shake(m, .35, 26), wh(-60, -60, 1200, 2040) + focus(540, 760, 520, 560, 100, Y) + notes(8, 60, 1020, 760, 1380, 4) + keitai(265, 1010, 1.0, { face: 1, e: 'happy', m: 'open', r: -12 }) + boy({ x: 800, y: 860, s: 1.02, e: 'star', m: 'open', noleg: 1, aR: [[220, 200], [200, 40]], aL: [[-220, 200], [-190, 60]] }) + floor() + G(540, 560, k, B(-440, -150, 880, 290, W, 14, 26) + P('M-440,-124L0,10L440,-124', 'none', 9) + B(-400, -76, 800, 190, W, 9, 14) + txt(0, -20, 'ねこのディスコ', 84, { f: K, sw: 0 }) + txt(0, 64, '歌：ミケとなかまたち', 50, { f: K, sw: 0 }), -3)),
    sfx(540, 200, 'ピロン！', 230, m, { f: Y })];
}
// レコード
const disc = (x, y, r, f = K, rot = 0) => G(x, y, 1, C(0, 0, r, f, 9) + C(0, 0, r * .74, 'none', 4, f == K ? W : K) + C(0, 0, r * .56, 'none', 4, f == K ? W : K) + C(0, 0, r * .34, Y, 7) + C(0, 0, r * .07, W, 5) + P(`M${r * .5},${-r * .62}L${r * .36},${-r * .46}`, 'none', 9, f == K ? W : K), rot);
const robo = (x, y, s, o = {}) => G(x, y, s, P('M0,-190V-250', 'none', 14) + C(0, -266, 24, Y, 9) + [-1, 1].map(q => limb(`M${q * 120},130Q${q * 210},${150 + (o.up || 0) * -40} ${q * 196},${40 - (o.up || 0) * 90}`, 34, W) + C(q * 196, 34 - (o.up || 0) * 90, 32, T2, 9)).join('') + B(-120, 90, 240, 210, T1, 12, 20) + C(0, 190, 46, Y, 10) + B(-175, -190, 350, 290, W, 13, 50) + B(-136, -140, 272, 190, K, 8, 30) + C(-58, -52, 38, W, 0) + C(58, -52, 38, W, 0) + C(-58 + (o.look || 0), -48, 18, K, 0) + C(58 + (o.look || 0), -48, 18, K, 0) + P(o.ok ? 'M-36,10Q0,44 36,10' : 'M-26,18H26', 'none', 10, W) + B(-130, 300, 90, 50, K, 8, 24) + B(40, 300, 90, 50, K, 8, 24), o.r || 0);
// 曲の形（棒グラフの波）
const bars = (x, y, w, h, c, sd, n = 15) => Array.from({ length: n }, (_, i) => { const v = h * (.25 + .75 * rnd(i + sd)); return B(x - w / 2 + i * w / n + 4, y - v / 2, w / n - 12, v, c, 6, 8); }).join('');
function s3() {
  const a = ph(3, 0) - .13, n0 = ph(3, 1) - .05, m = ph(3, 2) - .08;
  if (NOW < m) { const off = (NOW * (NOW > n0 ? 1500 : 500)) % 210; let sh = '';
    for (let j = 0; j < 7; j++) { for (let i = -1; i < 7; i++) sh += disc(i * 210 + off * (j % 2 ? -1 : 1) + 100, 130 + j * 215, 84, (i + j) % 3 ? K : T2); sh += B(-40, 222 + j * 215, 1160, 26, W, 10); }
    const q = clamp((NOW - n0) / .9);
    return [wh(0, 0, 1080, 1920) + sh + robo(540, 930, 1.25, { look: 20 * Math.sin(NOW * 17), up: .5 + .5 * Math.sin(NOW * 20), r: Math.sin(NOW * 12) * 5 }) + floor(), NOW > n0 ? txt(540, 250, `[${q < 1 ? Math.floor(q * 100) : 100}万曲]`, 205, { k: 1 + .15 * (1 - pr(n0 + .9, .2)) * (q >= 1), out: '#fff', sw: 60 }) + txt(540, 395, '※およその数', 46, { sw: 14 }) : sfx(540, 260, 'ダダダダ', 190, a + .1, { f: Y })]; }
  const h = NOW > T_HIT + .35, x = h ? 0 : lerp(-700, 0, ease(pr(m, .5)));
  return [mv(shake(T_HIT + .35, .4, 34), black(-60, -60, 1200, 2040) + (h ? focus(540, 640, 560, 380, 90, Y) : '') + B(90, 300, 900, 300, W, 12, 20) + txt(260, 300, '電話の音', 62, { sw: 20 }) + bars(540, 460, 820, 210, h ? Y : T2, 3) + mv([x, 0], B(90, 680, 900, 300, W, 12, 20) + txt(260, 680, '棚の曲', 62, { sw: 20 }) + bars(540, 840, 820, 210, h ? Y : K, h || NOW > m + .3 ? 3 : Math.floor(NOW * 14))) + robo(540, 1230, .68, { ok: h, up: h ? 1 : 0 })), h ? stamp(540, 640, '一致！', 190, T_HIT + .35, -8) : ''];
}
function s4() {
  const a = ph(4, 0) - .13, n = ph(4, 1) + .25, c = ph(4, 2) - .1;
  if (NOW < c) return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1400, 1, 12) + boy({ x: 800, y: 800, s: 1.08, e: NOW > n ? 'cry' : 'normal', m: NOW > n ? 'wavy' : 'line', look: -12, brow: -1, aL: [[-210, 230], [-190, 110]] }) + floor() + `<g opacity="${NOW > n && Math.floor(NOW * 9) % 2 ? .25 : 1}">` + ghost(sumaho(330, 820, 1.15, { in: B(-90, -200, 180, 180, W, 8, 30) + note(0, -96, .9) + B(-90, 20, 180, 60, W, 8, 20) }), '#fff', '#777').replace(/stroke-width="(\d+)"/g, 'stroke-width="$1" stroke-dasharray="26 18"') + '</g>', txt(540, 210, 'アプリ', 190, { k: pop(a), out: '#fff', sw: 50 }) + (NOW > n ? stamp(330, 820, 'まだ', 170, n, -12) : '')];
  const ps = [[170, 760, .62, 0], [540, 690, .7, 3], [910, 770, .62, 5]];
  return [wh(0, 0, 1080, 1920) + focus(540, 700, 560, 520, 90) + ps.map(([x, y, s, i]) => keitai(x, y - 20 * beat() * (i ? 1 : .6), s * pop(c + i * .05), { face: 1, e: ['happy', 0, 0, 'star', 0, 'happy'][i], m: 'open', r: Math.sin(NOW * 7 + i) * 7 })).join('') + [0, 1, 2, 3, 4].map(i => P(`M${[150, 200, 540, 880, 930][i]},1500L${[170, 190, 540, 890, 910][i]},1000`, 'none', 90) + P(`M${[150, 200, 540, 880, 930][i]},1500L${[170, 190, 540, 890, 910][i]},1000`, 'none', 72, [T1, T1, K, T2, T2][i])).join('') + [170, 540, 910].map(x => C(x, 985, 54, W, 10)).join('') + crowd(1440, 7, 1.1, K) + floor(), txt(540, 210, 'みんな[持ってる！]', 130, { k: pop(c + .15), out: '#fff', sw: 38 })];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .05, c = ph(5, 2) - .08;
  if (NOW < c) { const q = pr(b, .3), f = NOW >= b; const sq = f ? Math.abs(1 - 2 * q) : 1;
    return [mv(shake(b + .15, .35, 22), wh(-60, -60, 1200, 2040) + (q > .5 ? focus(540, 880, 440, 560, 100, Y) : toneGrad(0, 0, 1080, 1900, -1, 11)) + `<g transform="translate(540 870) scale(${Math.max(.04, sq)} 1)">` + (q > .5 ? sumaho(0, 0, 1.45, { in: G(0, -130, .95, eyes('star', {}) + mouth('open')) + note(0, 110, 1.1, 0, Y) }) : keitai(0, 0, 1.45, { face: 1, e: 'closed', m: 'smile' })) + '</g>'), txt(540, 200, q > .5 ? '[2008年]' : '6年後', 230, { k: pop(q > .5 ? b + .15 : a), out: '#fff', sw: 54 })]; }
  const ang = NOW * 50, land = [[-90, -60, 90, 60], [60, 50, 80, 90], [110, -100, 70, 44], [-60, 120, 60, 40]];
  return [black() + stars(50, 1400) + Array.from({ length: 8 }, (_, i) => { const th = i * .785 + NOW * .5, r = 380 * pop(c + i * .04, .3); return sumaho(540 + r * Math.cos(th), 760 + r * Math.sin(th), .3, { scr: Y, f: W, r: Math.sin(NOW * 6 + i) * 12, in: note(0, -20, 1.5) }); }).join('') + G(540, 760, 1.05, C(0, 0, 230, W, 14, W) + C(0, 0, 224, W, 10) + `<clipPath id="gl"><circle r="218"/></clipPath><g clip-path="url(#gl)">` + [-1, 0, 1].map(k => land.map(([x, y, w, h]) => EL(((x + ang * 2) % 520) + k * 520, y, w, h, T2, 9)).join('')).join('') + '</g>' + eyes('happy', {}) + mouth('open')) + notes(8, 40, 1040, 200, 1400, 9), txt(540, 190, '[世界中]へ！', 190, { k: pop(c), out: '#fff', sw: 50 })];
}
function s6() {
  const a = ph(6, 0) - .13, b = ph(6, 1) - .1;
  if (NOW < T_LAST) return [black() + panel([[28, 28], [1052, 28], [1052, 640], [28, 740]], a, [-900, 0], toneGrad(0, 0, 1080, 740, 1, 12) + G(400, 330, 1, boy({ x: 0, y: 0, s: .9, e: 'closed', m: 'wavy', noleg: 1, brow: -1 })) + web(28, 28, 1.9) + txt(790, 430, '新しい道具', 74, { sw: 24 }) + txt(790, 520, '待ち…', 90, { sw: 26 }), {}) + panel([[28, 780], [1052, 680], [1052, 1892], [28, 1892]], b, [900, 0], focus(540, 1080, 400, 330, 80, Y) + boy({ x: 330, y: 1020, s: .95, e: 'star', m: 'open', noleg: 1, aR: [[250, 230], [270, 90]] }) + keitai(640, 1080, .72, { face: 1, e: 'happy', m: 'open', r: 10 }) + wh(0, 1385, 1080, 540, K)), lab(820, 130, '待つ', 100, a + .2, { r: 4 }) + lab(850, 850, 'すぐ始める', 84, b + .2, { bg: Y, f: K, r: -4 })];
  return [hold({ p: { e: 'happy', m: 'open' }, k: { e: 'happy', m: 'open' } }), txt(540, 130, '[今ある道具]で', 130, { k: pop(T_LAST), out: '#fff', sw: 38 }) + txt(540, 330, '始める！', 210, { k: pop(T_LAST + .12) * (1 + .05 * beat()), out: '#fff', sw: 54 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
