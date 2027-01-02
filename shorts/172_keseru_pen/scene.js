// 消した文字が冷凍庫でよみがえる、消せるペン（漫画）。台本7文に合わせた7場面　差し色:#22BDF2
const CY = 1500;
const CAP = [[ph(0, 0), CY, ['[消したはず]の文字が']], [ph(0, 1), CY, ['[冷凍庫]で', 'よみがえりました']],
  [ph(1, 0), CY, ['[おばけ]ではありません']], [ph(1, 1), CY, ['正体は']], [ph(1, 2), CY, ['[消せるボールペン]です']],
  [ph(2, 0), CY, ['実は']], [ph(2, 1), CY, ['文字は', '[削れていません]']], [ph(2, 2), CY, ['[こすった熱]で']], [ph(2, 3), CY, ['[透明]になるだけ']],
  [ph(3, 0), CY, ['だから']], [ph(3, 1), CY, ['[マイナス20度]まで', '冷やすと']], [ph(3, 2), CY, ['また[見えてくる]']],
  [ph(4, 0), CY, ['元になったのは']], [ph(4, 1), CY, ['[1975年]に生まれた']], [ph(4, 2), CY, ['[色が変わるインク]']],
  [ph(5, 0), CY, ['およそ[30年後]']], [ph(5, 1), CY, ['[ペン]に使ったら']], [ph(5, 2), CY, ['世界で[大ヒット]']],
  [ph(6, 0), CY, ['新しい発明がなくても']], [ph(6, 1), CY, ['[使い道]を変えれば']], [ph(6, 2), CY, ['[武器]になる']]];
const floor = (y = 1370) => wh(0, y, 1080, 1920 - y, K);
const kid = o => hum({ hair: 'short', suit: W, hf: K, tie: R, ...o });
// 書いた文字（v=見える濃さ）。中央寄せ
const ink = (x, y, s, size, v, r = 0, f = K) => v <= 0 ? '' : `<g opacity="${v}">${G(x, y, 1, `<text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="${size}" fill="${f}">${s}</text>`, r)}</g>`;
const note = (x, y, s, r, inner) => G(x, y, s, B(-300, -380, 600, 760, W, 13, 14) + P(Array.from({ length: 7 }, (_, i) => `M-240,${-240 + i * 90}H260`).join(''), 'none', 3, '#111', 'opacity=".28"') + Array.from({ length: 8 }, (_, i) => C(-274, -310 + i * 88, 13, K, 0)).join('') + inner, r);
// 霜のついた冷凍庫の中
const freezer = () => black() + toneGrad(0, 0, 1080, 1370, 1, 11, R) + Array.from({ length: 15 }, (_, i) => P(`M${i * 78 - 10},0L${i * 78 + 26},${120 + 150 * rnd(i)}L${i * 78 + 62},0Z`, W, 9)).join('') + P('M0,1270Q120,1190 230,1262T470,1250T720,1262T930,1240T1100,1262V1400H0Z', W, 11);
const snow = (n = 36) => Array.from({ length: n }, (_, i) => { const q = (NOW * (.1 + .16 * rnd(i)) + rnd(i + 30)) % 1; return C((rnd(i + 9) * 1080 + Math.sin(NOW * 2 + i) * 30), q * 1370, 4 + 8 * rnd(i + 2), W, 0); }).join('');
// ペンのキャラ。縦、原点=中央、先は下
const pen = (x, y, s, r = 0, o = {}) => G(x, y, s, (o.arms ? limb(`M-70,40Q-170,20 ${o.arms == 2 ? '-176,-90' : '-120,110'}`, 26, W) + limb(`M70,40Q170,20 ${o.arms == 2 ? '176,-90' : '120,110'}`, 26, W) : '') + P('M-34,300L0,392L34,300Z', W, 12) + C(0, 388, 7, K, 0) + P('M-74,-240V230Q-70,290 -34,306H34Q70,290 74,230V-240Z', R, 14) + P('M44,-226V236', 'none', 13, W) + B(-80, -250, 160, 44, K, 10, 8) + P('M-52,-250V-322Q-50,-366 0,-366Q50,-366 52,-322V-250Z', T1, 13) + (o.e ? G(0, 0, 1, C(0, 46, 0, W, 0) + EL(0, 40, 124, 124, W, 11) + eyes(o.e, o) + mouth(o.m || 'smile')) : ''), r);
const ghostie = (x, y, s, o = {}) => { const w = NOW * 6; return G(x, y + Math.sin(NOW * 3) * 22, s, P(`M-170,230C-190,-60 -150,-230 0,-230C150,-230 190,-60 170,230Q${128 + 10 * Math.sin(w)},180 86,230Q42,${280 + 12 * Math.sin(w + 1)} 0,230Q-42,${180 + 12 * Math.sin(w + 2)} -86,230Q-128,280 -170,230Z`, W, 14) + EL(-56, -50, 30, 42, K, 0) + EL(56, -50, 30, 42, K, 0) + C(-64, -66, 9, W, 0) + C(48, -66, 9, W, 0) + EL(0, 60, 42, 54, K, 0) + P('M-164,20Q-260,-10 -238,-90M164,20Q260,-10 238,-90', 'none', 30) + P('M-164,20Q-260,-10 -238,-90M164,20Q260,-10 238,-90', 'none', 12, W), o.r || 0); };
// 温度計 q=0〜1
const thermo = (x, y, s, q, f = R) => G(x, y, s, B(-46, -420, 92, 760, W, 13, 46) + C(0, 360, 88, W, 13) + C(0, 360, 60, f, 0) + wh(-20, lerp(320, -380, q), 40, lerp(40, 740, q), f) + P(Array.from({ length: 9 }, (_, i) => `M58,${-360 + i * 78}H${i % 2 ? 84 : 104}`).join(''), 'none', 9));
const heat = (x, y, s, n = 4) => G(x, y, s, Array.from({ length: n }, (_, i) => P(`M${(i - (n - 1) / 2) * 78},${20 * Math.sin(NOW * 8 + i)}q34,-44 0,-88t0,-88`, 'none', 26, W) + P(`M${(i - (n - 1) / 2) * 78},${20 * Math.sin(NOW * 8 + i)}q34,-44 0,-88t0,-88`, 'none', 14, R)).join(''));
const flask = (x, y, s, f) => G(x, y, s, P('M-50,-260V-90L-190,170Q-206,230 -140,236H140Q206,230 190,170L50,-90V-260Z', W, 14) + P('M-120,40L-182,162Q-194,222 -136,226H136Q194,222 182,162L120,40Q60,70 0,40T-120,40Z', f, 9) + B(-74, -290, 148, 38, W, 11, 10) + [0, 1, 2].map(i => C(-50 + i * 56, 150 - ((NOW * 90 + i * 50) % 120), 13, W, 6)).join(''));
function s0() {
  const b = ph(0, 1) - .1, v = clamp((NOW - b - .15) / .9);
  if (NOW < b) return [toneGrad(0, 0, 1080, 1370, -1, 9) + focus(540, 780, 430, 520, 70) + note(540, 820, 1.3, -3, ink(20, -60, 'すき', 260, .09)) + floor(), txt(540, 170, '消した文字が…', 140, { out: '#fff', sw: 36 }) + sfx(800, 1180, 'まっ白', 120, .5, { f: R })];
  const w = (1 - v) * 24 * Math.sin(NOW * 30); return [mv([w * .3, 0], freezer() + note(540, 800, 1.24 + .1 * v, -3, ink(20 + w, -60, 'すき', 270, v, 0, K) + (v > .1 && v < 1 ? ink(20 - w, -60 + w, 'すき', 270, .4, 0, R) : ''))) + snow() + fog(1100, 1360, 5, .4) + floor(), sfx(540, 190, v > .55 ? 'ギャー！' : 'ゾワ…ゾワ…', v > .55 ? 200 : 150, v > .55 ? b + .15 + .5 : b + .1, { f: v > .55 ? R : W })];
}
function s1() {
  const a = ph(1, 0) - .13, n = ph(1, 0, .6), b = ph(1, 1) - .1, c = ph(1, 2) - .06;
  if (NOW < b) return [black() + toneGrad(0, 300, 1080, 1070, 1, 10, R) + ghostie(700, 620, 1.25, { r: 8 }) + kid({ x: 270, y: 910, s: .9, e: 'shock', m: 'shock', sweat: 1, aL: [[-220, 200], [-120, 70]], aR: [[220, 200], [120, 70]] }) + floor() + (NOW > n ? G(700, 620, pop(n, .15), P('M-230,-230L230,230M230,-230L-230,230', 'none', 84, W) + P('M-230,-230L230,230M230,-230L-230,230', 'none', 50, R)) : ''), NOW > n ? '' : sfx(330, 260, 'ヒュ〜', 170, a + .1, { f: W })];
  if (NOW < c) return [black() + P('M440,0H640L960,1370H120Z', W, 0) + `<g>${ghost(pen(540, 800, 1.35), K, K)}</g>` + floor(), txt(540, 210, '正体は…', 150, { k: pop(b), out: '#fff', sw: 36 })];
  return [mv(shake(c, .4, 30), wh(0, 0, 1080, 1920) + focus(540, 800, 420, 560, 100) + pen(540, 820, 1.42 * pop(c, .2), 4 * Math.sin(NOW * 6), { e: 'happy', m: 'open', arms: 2 }) + floor()), txt(540, 200, '[消せる]ペン！', 156, { k: pop(c), out: '#fff', sw: 38 })];
}
function s2() {
  const a = ph(2, 0) - .13, n = ph(2, 1) - .08, h = ph(2, 2) - .12, c = ph(2, 3) - .05;
  if (NOW < h) return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1370, 1, 8) + C(540, 800, 430, W, 30) + `<clipPath id="lens"><circle cx="540" cy="800" r="412"/></clipPath><g clip-path="url(#lens)">${P('M0,980Q270,950 540,980T1080,980V1300H0Z', T1, 9)}${[0, 1, 2, 3, 4, 5].map(i => G(210 + i * 132, 900 + (i % 2) * 24, .76, C(0, 0, 84, K, 0) + eyes('happy', {}).replaceAll('#111', '#fff') + mouth('smile').replaceAll('#111', '#fff'))).join('')}</g>` + P('M850,1100L1000,1290', 'none', 76) + floor(), (NOW < n ? txt(540, 210, '実は…', 170, { k: pop(a + .05), out: '#fff', sw: 40 }) : txt(540, 190, 'まだ[いる]！', 170, { k: pop(n), out: '#fff', sw: 40 }) + lab(540, 560, '文字のインク', 72, n + .2))];
  const q = clamp((NOW - h) / (c - h + .35)), sh = NOW < c + .2 ? Math.sin(NOW * 44) * 90 : 120; return [wh(0, 0, 1080, 1920) + note(560, 840, 1.36, 0, ink(10, 30, 'すき', 240, 1 - q * .93)) + (NOW < c + .2 ? G(sh, 0, 1, G(620, 800, 1, pen(0, -270, .95, 180 + 14)) ) : pen(880, 930, .9, 196, {})) + floor() + heat(300, 620, 1.2) , sfx(540, 190, NOW < c ? 'ゴシゴシ' : 'スッ…', 170, NOW < c ? h + .05 : c, { f: R }) + (NOW > c ? lab(540, 400, '60度以上で透明', 84, c + .1, { bg: R }) : '')];
}
function s3() {
  const a = ph(3, 0) - .13, b = ph(3, 1) - .05, c = ph(3, 2) - .06, q = clamp((NOW - b) / 1.2), v = clamp((NOW - c) / .35), deg = Math.round(lerp(20, -20, q));
  return [freezer() + (NOW < c ? G(0, 0, 1, note(410, 860, 1, -4, ink(20, -40, 'すき', 240, .05 + .2 * q))) + thermo(880, 760, 1, lerp(.8, .12, ease(q))) : focus(540, 800, 480, 560, 90, W) + note(540, 840, 1.25 * pop(c, .2), -4, ink(20, -40, 'すき', 290, v))) + snow(50) + fog(1120, 1360, 4, .4) + floor(), (NOW < c ? txt(540, 220, `${deg}℃`, 220, { out: '#fff', sw: 46, f: deg < 0 ? Y : W }) : sfx(540, 210, 'ふっかつ！', 165, c, { f: R })) + `<text x="540" y="1700" text-anchor="middle" font-family="MP" font-size="38" fill="#fff">※ご家庭の冷凍庫で必ず戻るとは限りません</text>`];
}
function s4() {
  const a = ph(4, 0) - .13, b = ph(4, 1) - .08, c = ph(4, 2) - .06, sci = o => hum({ hair: 'old', suit: W, skirt: 0, tie: K, ...o });
  if (NOW < c) { const y = NOW < b ? 2007 - Math.floor(clamp((NOW - a) / (b - a)) * 31) : 1975; return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1370, -1, 9) + (NOW < b ? focus(540, 760, 330, 300, 110) + C(540, 800, 330, W, 16) + `<g transform="rotate(${-NOW * 900} 540 800)">${P('M540,800V560', 'none', 24)}</g><g transform="rotate(${-NOW * 200} 540 800)">${P('M540,800V640', 'none', 30)}</g>` + C(540, 800, 26, R, 8) : sci({ x: 330, y: 840, s: 1, e: 'calm', m: 'smile', aR: [[220, 230], [270, 150]] }) + flask(740, 960, 1.05, T1)) + floor(), txt(540, 230, y + '年', 230, { f: NOW < b ? W : Y, out: '#fff', sw: 48 })]; }
  const k = (NOW - c) * 1.6, cold = Math.floor(k) % 2; return [black() + panel([[28, 28], [1052, 28], [1052, 1892], [28, 1892]], null, null, wh(0, 0, 1080, 1920) + focus(540, 800, 420, 480, 90) + flask(540, 860, 1.9 * pop(c, .2), cold ? W : R) + floor()), txt(540, 210, '温度で[色が変わる]', 124, { k: pop(c), out: '#fff', sw: 32 }) + lab(200, 470, cold ? 'あつい' : 'つめたい', 66, c + .1, { bg: cold ? K : R }) + `<text x="540" y="1700" text-anchor="middle" font-family="MP" font-size="38" fill="#fff">※しくみのイメージです</text>`];
}
function s5() {
  const a = ph(5, 0) - .13, b = ph(5, 1) - .08, c = ph(5, 2) - .06;
  if (NOW < b) { const y = Math.min(2006, 1975 + Math.floor(clamp((NOW - a - .1) / .75) * 31)); return [speed(0, 1370, 50) + focus(540, 720, 500, 260, 90) + floor(), txt(540, 720, y + '年', 250, { f: y == 2006 ? Y : W, out: '#fff', sw: 60 })]; }
  if (NOW < c) return [wh(0, 0, 1080, 1920) + toneGrad(0, 0, 1080, 1370, 1, 8) + flask(250, 940, 1.1, R) + arrow(430, 860, 640, 860, pr(b + .08, .2), 40) + pen(840, 830, 1.15 * pop(b + .25, .2), 0, { e: 'star', m: 'open', arms: 2 }) + floor(), txt(540, 220, 'インク→[ペン]', 150, { k: pop(b + .1), out: '#fff', sw: 38 })];
  const rainP = Array.from({ length: 22 }, (_, i) => { const t = NOW - c - rnd(i) * .5; return t < 0 ? '' : pen(rnd(i + 40) * 1080, -200 + t * (1000 + 500 * rnd(i + 3)), .3 + .14 * rnd(i), rnd(i) * 360 + t * 200); }).join('');
  return [mv(shake(c, .5, 36), wh(0, 0, 1080, 1920, R) + focus(540, 860, 430, 430, 110, W) + rainP + G(540, 900, pop(c, .2), C(0, 0, 390, W, 16) + P('M-250,-190C-160,-300 -40,-260 -60,-180C-80,-100 -180,-120 -170,-20C-180,60 -280,40 -300,-40Z', T2, 9) + P('M40,-250C160,-300 300,-180 300,-60C260,0 180,-60 120,-40C60,-20 20,-160 40,-250Z', T2, 9) + P('M150,120C220,100 270,140 230,220C190,260 130,240 120,190Z', T2, 9) + P('M-190,150C-120,110 -60,170 -90,250C-130,310 -190,240 -190,150Z', T2, 9) + G(0, 0, 1.7, EL(0, 46, 126, 116, W, 8) + eyes('happy', {}) + mouth('open'))) + floor()), txt(540, 200, '[4億本]超え', 190, { k: pop(c), out: '#fff', sw: 46 }) + lab(540, 372, '発売から約6年で', 66, c + .2)];
}
function s6() {
  const a = ph(6, 0) - .13, b = ph(6, 1) - .08, c = ph(6, 2) - .03;
  if (NOW < b) return [black() + focus(540, 760, 440, 520, 80, W) + kid({ x: 540, y: 800, s: 1.3, e: 'closed', m: 'wavy', brow: -1, sweat: 1, aL: [[-230, 200], [-130, 60]], aR: [[230, 200], [130, 60]] }) + floor(), txt(540, 220, 'アイデアが[ない]…', 118, { k: pop(a + .1), out: '#fff', sw: 32 })];
  if (NOW < c) return [black() + panel([[28, 28], [1052, 28], [1052, 640], [28, 740]], b, [-1100, 0], toneGrad(0, 0, 1080, 700, 1, 8) + flask(540, 420, .95, T2)) + panel([[28, 790], [1052, 690], [1052, 1892], [28, 1892]], b + .25, [1100, 0], wh(0, 0, 1080, 1920, R) + focus(540, 1060, 330, 300, 90, W) + pen(540, 1060, .82, 70) + floor(1390)), lab(230, 130, '今ある技術', 70, b + .1) + lab(250, 860, '別の使い道', 70, b + .35)];
  return [mv(shake(c, .45, 40), wh(0, 0, 1080, 1920) + focus(540, 800, 450, 560, 110) + kid({ x: 480, y: 880, s: 1.1, e: 'star', m: 'open', aL: [[-220, 240], [-150, 330]], aR: [[220, 130], [250, -50]] }) + pen(800, 690, 1.05, 200) + floor()), txt(540, 210, '[武器]になる！', 160, { k: pop(c), out: '#fff', sw: 42 })];
}
function draw() { const c = [1, 2, 3, 4, 5, 6].map(i => ph(i) - .13), i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
