// 登場人物と小物（ひよこ・にわとり・人物・手紙など）。kit.js の部品で描く。色は白黒＋赤だけ
// 絵を輪郭線だけ・影だけに変える（消えた命、帰らない人を表す）
const ghost = (s, f = 'none', st = W) => s.replace(/fill="(?!none)[^"]*"/g, `fill="${f}"`).replace(/stroke="(?!none)[^"]*"/g, `stroke="${st}"`);
const lab = (x, y, s, size, a = 0, o = {}) => { const k = pop(a, .18); if (k <= 0) return ''; const w = s.length * size * .52 + size * .4; return G(x, y, k, B(-w, -size * .75, w * 2, size * 1.5, o.bg || K, 7) + txt(0, 2, s, size, { f: o.f || W, sw: 0 }), o.r || 0); };
// はんこ。上から落ちてくる
function stamp(x, y, s, size, a, r = -12) { if (NOW < a) return ''; const q = clamp((NOW - a) / .12), k = lerp(2.6, 1, q * q), w = s.length * size * .56 + size * .28; return `<g opacity="${.3 + .7 * q}">` + G(x, y, k, `<rect x="${-w}" y="${-size * .82}" width="${w * 2}" height="${size * 1.64}" rx="18" fill="#fff" fill-opacity=".82" stroke="${R}" stroke-width="${size * .1}"/><text text-anchor="middle" dominant-baseline="central" font-family="DG" font-size="${size}" fill="${R}">${s}</text>`, r) + '</g>'; }
const shake = (a, d = .35, n = 26) => { const q = 1 - (NOW - a) / d; return NOW < a || q < 0 ? [0, 0] : [(rnd(Math.floor(NOW * 24)) - .5) * n * 2 * q, (rnd(Math.floor(NOW * 24) + 9) - .5) * n * 2 * q]; };
const mv = (p, s) => `<g transform="translate(${p[0]} ${p[1]})">${s}</g>`;
const black = (x = 0, y = 0, w = 1080, h = 1920) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${K}"/>`;
// ひよこの目（困り顔の丸い目）
function ceyes(k, o) { const E = fn => fn(-56, 1) + fn(56, -1), lx = o.look || 0; if (k == 'normal' && NOW > .5 && (NOW * .37 + (o.seed || 0)) % 1 < .035) k = 'closed';
  if (k == 'normal' || k == 'sad') return E((x, q) => C(x, 14, 32, K, 0) + C(x - 9 + lx, 2, 11, W, 0) + C(x + 10 + lx, 24, 6, W, 0) + P(`M${x - 24},${-34 + q * 9}L${x + 22},${-34 - q * 9}`, 'none', 9)); return eyes(k, o); }
// ひよこ。原点=体の中心、足元 y≈150
function chick(x, y, s, o = {}) { const { e = 'normal', r = 0, flip = 1, look = 0, open } = o, b = Math.sin(NOW * 7 + x) * 4, w = Math.sin(NOW * 14 + x) * (o.flap ? 22 : 4);
  const c = P('M-34,116V148M-58,152L-34,142L-12,152M34,116V148M12,152L34,142L58,152', 'none', 11)
    + P(`M0,-138C78,-140 122,-86 120,-22C150,20 140,124 0,126C-140,124 -150,20 -120,-22C-122,-86 -78,-140 0,-138Z`, W, 11) + P('M-128,46C-122,118 -60,126 0,126C60,126 122,118 128,46C90,96 -90,96 -128,46Z', T1, 0) + P('M-14,-138Q-26,-172 -4,-176M4,-138Q8,-176 30,-172', 'none', 9)
    + G(-126, 30, 1, P('M6,-24C-40,-14 -52,30 -36,50C-14,48 8,34 12,10Z', W, 9), w) + G(126, 30, 1, P('M-6,-24C40,-14 52,30 36,50C14,48 -8,34 -12,10Z', W, 9), -w)
    + G(0, -58, .92, ceyes(e, { look, seed: x * .01 })) + (open ? P('M-30,2L0,-14L30,2L0,12ZM-24,10L0,20L24,10L0,46Z', T2, 8) : P('M-28,4L0,-12L28,4L0,26Z', T2, 8)) + P('M-104,2l-8,14M-90,6l-8,14M90,6l8,14M104,2l8,14', 'none', 5);
  return G(x, y + b, s, c, r, flip); }
const shell = (x, y, s) => G(x, y, s, P('M-150,-10L-104,26L-62,-14L-18,28L30,-14L72,26L112,-12L150,-10C160,110 90,170 0,170C-90,170 -160,110 -150,-10Z', W, 11) + P('M-140,60C-120,150 -60,170 0,170C60,170 120,150 140,60C90,130 -90,130 -140,60Z', T1, 0) + P('M-60,60l24,20l-10,26', 'none', 6));
const egg = (x, y, s, r = 0, f = W) => G(x, y, s, P('M0,-120C62,-120 96,-30 96,30C96,92 54,122 0,122C-54,122 -96,92 -96,30C-96,-30 -62,-120 0,-120Z', f, 10) + P('M-88,52C-76,104 -40,122 0,122C40,122 76,104 88,52C50,96 -50,96 -88,52Z', T1, 0) + P('M-48,-44Q-34,-78 -12,-90', 'none', 9), r);
// にわとり（横向き、右向き）
const hen = (x, y, s, o = {}) => { const h = Math.max(0, Math.sin(NOW * 5 + x)) * 10; return G(x, y, s, P('M-30,150V226M-64,232L-30,218L0,232M40,150V226M8,232L40,218L72,232', 'none', 13) + P('M-150,-20C-230,-90 -250,-150 -196,-176C-206,-130 -160,-96 -110,-60Z', o.tail || T2, 11) + P('M-170,-60C-190,60 -120,160 10,160C140,160 170,60 150,-40C140,-100 60,-60 20,-40C-50,-10 -110,-10 -170,-60Z', W, 12) + P('M-90,20C-60,90 40,90 70,20C30,30 -40,30 -90,20Z', T1, 9)
  + mv([h, 0], P('M70,-190C60,-240 90,-250 104,-222C112,-256 146,-250 142,-214C168,-226 180,-196 160,-176Z', R, 9) + P('M40,20C40,-80 40,-190 110,-194C176,-196 186,-130 170,-90C160,-50 170,0 150,30Z', W, 11) + P('M182,-150L232,-128L180,-108Z', T2, 9) + P('M172,-104C200,-96 196,-56 176,-58C160,-60 160,-90 172,-104Z', R, 8) + C(138, -146, 13, K, 0) + C(134, -151, 5, W, 0)), 0, o.flip || 1); };
const mark = (x, y, s, sex, col = K) => sex == '♂' ? G(x, y, s, P('M18,-18L58,-58M28,-60H60V-28', 'none', 30, W) + C(-6, 6, 32, 'none', 30, W) + P('M18,-18L58,-58M28,-60H60V-28', 'none', 15, col) + C(-6, 6, 32, 'none', 15, col)) : G(x, y, s, P('M0,20V74M-26,48H26', 'none', 30, W) + C(0, -14, 32, 'none', 30, W) + P('M0,20V74M-26,48H26', 'none', 15, col) + C(0, -14, 32, 'none', 15, col));
function belt(x, y, w, v = 120) { const o = (NOW * v) % 60; return B(x, y, w, 70, T2, 11, 30) + Array.from({ length: Math.ceil(w / 60) }, (_, i) => { const q = x + ((i * 60 + o) % w); return P(`M${q},${y + 4}V${y + 66}`, 'none', 7); }).join(''); }
// 人物。原点=頭の中心、足元 y≈560。hair: short/old/bun/none hat: cap/top/officer suit: 服の塗り
function hum(o) { const { x, y, s = 1, e = 'normal', m = 'line', hair = 'short', hf = K, hat, suit = K, tilt = 0, flip = 1, brow = 0, aL = [[-160, 250], [-150, 360]], aR = [[160, 250], [150, 360]], beard, bow, mask, front = '', back = '', skirt, sweat, noleg } = o, br = Math.sin(NOW * 4 + x) * 3;
  const lk = suit == K, arm = (a, q) => { const d = `M${q},186Q${a[0]} ${a[1]}`; return (lk ? P(d, 'none', 66, W) + P(d, 'none', 54) : limb(d, 48, suit)) + C(a[1][0], a[1][1], 30, W, 8); };
  let b = noleg ? '' : skirt ? P('M-96,350L-150,560H150L96,350Z', suit, 10) : [-46, 46].map(q => limb(`M${q},370L${q * 1.1},536`, 50, suit)).join('') + [-50, 50].map(q => P(`M${q - 36},562Q${q - 36},524 ${q},524Q${q + 40},526 ${q + 42},562Z`, K, 8)).join('');
  b += P('M-60,138C-130,156 -130,230 -128,402L128,402C130,230 130,156 60,138Z', suit, 10);
  b += skirt ? P('M-120,170Q0,260 120,170L60,138H-60Z', T1, 9) : P('M-44,142L0,280L44,142Z', W, 7) + P('M-44,142L-78,196L-10,290M44,142L78,196L10,290', 'none', 6, lk ? W : K) + (bow ? P('M0,172L-34,152V194ZM0,172L34,152V194Z', K, 6) : P('M-12,160H12L16,240L0,262L-16,240Z', o.tie || K, 5)) + [320, 360].map(v => C(0, v, 7, lk ? W : K, 0)).join('');
  const hd = P('M-124,-4C-160,-20 -160,56 -118,46M124,-4C160,-20 160,56 118,46', W, 10) + P('M-126,-30C-132,74 -78,146 0,152C78,146 132,74 126,-30C126,-150 -126,-150 -126,-30Z', W, 11);
  let h = '', hb = '';
  if (hair == 'short') h = P('M-134,18C-156,-90 -110,-172 6,-172C120,-172 156,-90 134,18L114,-46C70,-50 -10,-60 -52,-104C-66,-70 -96,-54 -114,-46Z', hf, 8) + (hf == K ? P('M-10,-150Q56,-152 100,-106', 'none', 8, W) : '');
  if (hair == 'old') h = P('M-132,30C-170,-30 -150,-110 -92,-136C-112,-90 -112,-30 -132,30ZM132,30C170,-30 150,-110 92,-136C112,-90 112,-30 132,30Z', T1, 9) + P('M-50,-112Q0,-126 50,-112', 'none', 5);
  if (hair == 'bun') { hb = C(0, -186, 56, hf, 9); h = P('M-136,40C-164,-90 -110,-172 0,-172C110,-172 164,-90 136,40C120,-30 80,-90 0,-112C-80,-90 -120,-30 -136,40Z', hf, 9); }
  if (hat == 'cap') h += P('M-140,-62C-140,-190 140,-190 140,-62Z', W, 10) + P('M-150,-62Q0,-96 150,-62Q120,-30 0,-40Q-120,-30 -150,-62Z', T2, 9);
  if (hat == 'top') h += P('M-104,-96L-116,-310Q0,-336 116,-310L104,-96Z', o.hatf || K, 9, o.hatf ? W : K) + P('M-108,-140Q0,-116 108,-140L106,-108Q0,-84 -106,-108Z', W, 6) + P('M-180,-92Q0,-50 180,-92Q170,-128 104,-112Q0,-88 -104,-112Q-170,-128 -180,-92Z', o.hatf || K, 8, o.hatf ? W : K);
  let f = o.shade ? '' : eyes(e, o); if (mask) f += P('M-100,56Q0,34 100,56L84,124Q0,160 -84,124Z', W, 9) + P('M-60,86H60M-56,106H56', 'none', 5); else f += mouth(m) + P('M-4,46L7,56L-5,60', 'none', 6);
  if (beard) f += P('M0,62C-22,50 -76,56 -92,94C-54,84 -20,92 0,78C20,92 54,84 92,94C76,56 22,50 0,62Z', beard, 8);
  f += P(`M-88,${-46 - brow * 14}Q-58,-60 -28,${-46 + brow * 16}M88,${-46 - brow * 14}Q58,-60 28,${-46 + brow * 16}`, 'none', 12);
  if (o.shade) f += P('M-124,-40C-124,-150 124,-150 124,-40L122,52Q0,20 -122,52Z', K, 0) + (o.shade == 2 ? P('M-84,8L-30,20M84,8L30,20', 'none', 12, W) : '');
  if (sweat) { const q = (NOW * 1.2) % 1; f += P(`M146,${-50 + q * 60}q-24,40 0,46q24,-6 0,-46Z`, W, 7); }
  return G(x, y, s, back + b + (o.armsUnder ? arm(aL, -98) + arm(aR, 98) : '') + `<g transform="translate(0 ${br}) rotate(${tilt} 0 120)">${hb}${hd}${f}${h}</g>` + (o.mid || '') + (o.armsUnder ? '' : arm(aL, -98) + arm(aR, 98)) + front, o.rot || 0, flip); }
// バイオリン 原点=胴の中心、棹は上
const violin = (x, y, s, r = 0, f = T2) => G(x, y, s, P('M-9,-60V-214H9V-60Z', f == T1 ? T2 : K, 6) + P('M-14,-214Q-20,-250 6,-250Q26,-246 14,-226', 'none', 11) + P('M0,-78C52,-82 62,-40 44,-12C34,4 36,14 52,34C82,86 44,124 0,122C-44,124 -82,86 -52,34C-36,14 -34,4 -44,-12C-62,-40 -52,-82 0,-78Z', f, 10) + P('M-26,-6q-12,24 2,44M26,-6q12,24 -2,44', 'none', 7) + P('M-20,64H20L14,110H-14Z', K, 4) + P('M-5,-200V70M5,-200V70', 'none', 3, W), r);
const bowS = (x, y, r, s = 1) => G(x, y, s, P('M-190,0H190', 'none', 11) + P('M-184,14H176', 'none', 4) + P('M150,0h36v16h-36Z', K, 4), r);
const player = o => { const q = Math.sin(NOW * 6 + (o.seed || 0)); return hum({ bow: 1, m: 'line', e: 'closed', ...o, tilt: 10, aL: [[-190, 230], [-150, 90 + 6]], aR: [[210, 240 + q * 8], [150 + q * 26, 150 - q * 12]], mid: violin(-62, 190, .82, -64) , front: bowS(66 + q * 26, 158 - q * 12, -14) }); };
// 便せん・請求書
const paper = (x, y, s, r, inner) => G(x, y, s, B(-300, -400, 600, 800, W, 12) + inner, r);
const lines = (y, n, w = 460, g = 56) => Array.from({ length: n }, (_, i) => P(`M${-w / 2},${y + i * g}H${w / 2 - (i % 3) * 60}`, 'none', 6)).join('');
const envl = (x, y, s, r = 0) => G(x, y, s, B(-150, -95, 300, 190, W, 11) + P('M-150,-95L0,30L150,-95', 'none', 10) + C(0, 22, 26, R, 8), r);
const cellist = o => { const q = Math.sin(NOW * 6 + (o.seed || 0)); return hum({ bow: 1, m: 'line', e: 'closed', ...o, tilt: 6, aL: [[-180, 260], [-70, 330]], aR: [[210, 210 + q * 6], [112, 216]], mid: violin(6, 400, 1.2, 24), front: bowS(-30 + q * 22, 392, -4, .9) }); };
// 波。y=水面
function sea(y, o = {}) { const { n = 4, h = 26, x = 0, w = 1080, bot = 1920 } = o; let s = ''; for (let i = 0; i < n; i++) { const yy = y + i * (o.gap || 90), ph0 = NOW * (1.4 + i * .3) * (i % 2 ? 1 : -1) + i * 2; let d = `M${x},${bot}L${x},${yy}`; for (let u = 0; u <= w; u += 45) d += `L${x + u},${yy + Math.sin(u / 95 + ph0) * h * (.7 + i * .12)}`; s += P(d + `L${x + w},${bot}Z`, i ? (i % 2 ? T3 : K) : K, 9, i ? W : W); } return s; }
// 客船（横から、右下が船首）原点=中央
function liner(x, y, s, r = 0, o = {}) { const win = (yy, n, x0) => Array.from({ length: n }, (_, i) => B(x0 + i * 44, yy, 18, 18, o.dark ? K : W, 0)).join('');
  return G(x, y, s, [-250, -90, 70, 230].map(q => P(`M${q - 34},-150L${q - 46},-330H${q + 26}L${q + 38},-150Z`, W, 10) + P(`M${q - 44},-300L${q - 46},-330H${q + 26}L${q + 28},-300Z`, K, 8) + (o.smoke ? '' : '')).join('') + P('M-420,-330V-60M400,-330V-60M-420,-326L400,-326', 'none', 6) + B(-400, -160, 780, 70, W, 9) + win(-136, 16, -370) + B(-470, -96, 930, 60, W, 9) + win(-76, 20, -440) + P('M-580,-40H600L540,130H-520Q-580,60 -580,-40Z', K, 10, W) + win(10, 23, -520) + P('M-572,60H566', 'none', 8, W), r); }
const stars = (n = 40, h = 900) => Array.from({ length: n }, (_, i) => C(rnd(i) * 1080, rnd(i + 50) * h, 2 + rnd(i + 90) * 5 * (.6 + .4 * Math.sin(NOW * 3 + i)), W, 0)).join('');
