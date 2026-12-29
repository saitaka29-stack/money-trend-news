// オスのひよこ（漫画）。台本7文に合わせた7場面
const CAP = [[ph(0, 0), 1560, ['生まれた[その日]に']], [ph(0, 1), 1560, ['「[いらない]」']], [ph(0, 2), 1560, ['と言われる', '[命]があります']],
  [ph(1, 0), 960, ['[卵をとる鶏]の']], [ph(1, 1), 960, ['[オス]のひよこ']],
  [ph(2, 0), 900, ['卵は[産まない]']], [ph(2, 1), 900, ['肉用ほど', '大きくも[育たない]']],
  [ph(3, 0), 1560, ['だから、多くが']], [ph(3, 1), 1560, ['すぐに[処分]されます']], [ph(3, 2), 1500, ['日本だけで']], [ph(3, 3), 1500, ['年に、[およそ1億羽]']],
  [ph(4, 0), 1560, ['誰かが[残酷]だから', 'ではなく']], [ph(4, 1), 1560, ['育てるほど', '[赤字]になるから']],
  [ph(5, 0), 1560, ['[2026年]']], [ph(5, 1), 1560, ['[卵のうち]に']], [ph(5, 2), 1560, ['AIで[性別]を', '見分ける技術が']], [ph(5, 3), 1560, ['日本で[発表]']],
  [ph(6, 0), 1560, ['[安さの裏]には']], [ph(6, 1), 1560, ['値札に載らない', '[コスト]がある']]];
const T_ST = ph(0, 1) + .12, T_OUT = ph(3, 1) + .35, T_DEF = ph(4, 1) + .75, T_SCAN = ph(5, 2);
const SX = i => 68 + (i % 9) * 118, SY = i => 470 + Math.floor(i / 9) * 118;
const mini = (x, y, gone) => gone ? ghost(chickS(x, y), 'none', '#8a8a8a') : chickS(x, y);
const chickS = (x, y) => G(x, y, .42, P('M0,-120C70,-120 116,-60 116,0C140,60 110,116 0,116C-110,116 -140,60 -116,0C-116,-60 -70,-120 0,-120Z', W, 16) + C(-44, -24, 15, K, 0) + C(44, -24, 15, K, 0) + P('M-20,8L0,-4L20,8L0,24Z', K, 6));
function s0() {
  const on = NOW >= T_ST, z = 1 + .05 * pr(0, 1.2);
  let a = on ? black() + focus(540, 900, 470, 560, 110, W) : focus(540, 900, 500, 640, 80) ;
  a += G(540, 900, z, chick(0, -60, 2.5, { e: on ? 'shock' : 'normal', open: 1, flap: !on }) + shell(0, 230, 2.35));
  return [mv(shake(T_ST), a + stamp(540, 1130, '不要', 270, T_ST)), txt(540, 210, on ? '年1億羽が[消える]' : '生後[0日]', on ? 108 : 170, { k: on ? pop(T_ST + .1) : pop(-.2), out: '#fff', sw: 30 })];
}
function s1() {
  const a = ph(1, 0) - .15, b = ph(1, 1) - .1;
  const top = toneGrad(0, 0, 1080, 860, 1, 9) + [250, 830].map((x, i) => hen(x, 420, 1, { flip: i ? -1 : 1 }) + egg(x + 40, 700, .42, 80) + egg(x - 50, 712, .4, 95)).join('') + P(Array.from({ length: 13 }, (_, i) => `M${i * 90},20V760`).join('') + 'M0,560H1080M0,170H1080', 'none', 9) + P('M0,760H1080', 'none', 16);
  const on = NOW >= b + .1, bot = !on ? T2 && P('M0,1000H1080V1920H0Z', T2, 0) + ghost(chick(540, 1450, 1.75), K, K) + txt(540, 1440, '？', 260, { sw: 0, f: R }) : focus(540, 1470, 330, 330, 80) + chick(540, 1450, 1.75, { look: 7 * Math.sin(NOW * 3), flap: 1 }) + mark(850, 1300, 1.8 * pop(b + .15), '♂', R);
  return [black() + panel([[28, 28], [1052, 28], [1052, 850], [28, 800]], a, [0, -900], top) + panel([[28, 1050], [1052, 1100], [1052, 1892], [28, 1892]], a + .2, [0, 900], bot)];
}
function s2() {
  const a = ph(2, 0) - .15, b = ph(2, 1) - .1, g = ease(pr(b + .5, .7));
  const top = T1 && P('M0,0H1080V900H0Z', T1, 0) + EL(540, 640, 330, 90, T3, 12) + P('M220,630Q540,560 860,630M250,680L330,620M400,720L460,640M620,720L600,640M800,690L740,620', 'none', 10, W) + chick(500, 400, 1.35) + txt(860, 230, '卵 0個', 92, { k: pop(a + .45), f: R, st: W, sw: 26, r: -8 });
  const bot = toneGrad(0, 1000, 1080, 900, 1, 9) + P('M0,1690H1080V1920H0Z', W, 14)
    + hen(730, 1690 - 232 * (.72 + .72 * g), .72 + .72 * g, { flip: -1 }) + hen(250, 1690 - 232 * .72, .72, { tail: K }) + lab(250, 1795, '卵用のオス', 58, a + .4) + lab(740, 1795, '肉用', 62, a + .5, { bg: R }) ;
  return [black() + panel([[28, 28], [1052, 28], [1052, 760], [28, 790]], a, [-1100, 0], top) + panel([[28, 1040], [1052, 1010], [1052, 1892], [28, 1892]], a + .2, [1100, 0], bot)];
}
function s3() {
  if (NOW < ph(3, 2) - .1) {
    const out = NOW > T_OUT, v = 250; let c = '';
    for (let i = -1; i < 6; i++) { const x = ((i * 250 + NOW * v) % 1500) - 200, gone = out && x > 560; c += gone ? ghost(chick(x, 960, 1, { e: 'closed' }), 'none', W) : chick(x, 960, 1, { e: x > 300 ? 'shock' : 'normal', look: 8 }); }
    const dark = `<path d="M600,0H1080V1920H600L560,1500L640,1200L570,900L650,600L580,300Z" fill="${K}"/>`;
    const bg = toneGrad(0, 0, 1080, 1920, -1, 10) + P('M0,300H1080M0,360H1080', 'none', 8) + belt(-60, 1115, 1200, v) + P('M120,1190V1700M420,1190V1700', 'none', 22);
    return [bg + (NOW < T_OUT ? c + dark.replace(`fill="${K}"`, `fill="${K}" opacity="${.9}"`) + mark(810, 640, 2.8, '♂', R) : dark + c), sfx(300, 560, 'ガコン', 170, ph(3, 0) + .3, { till: T_OUT }) + (out ? sfx(810, 620, 'フッ…', 150, T_OUT, { f: K, sh: 1 }) : '')];
  }
  const a = ph(3, 2), q = ease(pr(a + .1, PH[3][3][1] - PH[3][2][0] - .7)), n = Math.floor(q * 1e8), man_ = n >= 1e8 ? '1億' : Math.floor(n / 1e4).toLocaleString() + '万';
  let c = black(); for (let i = 0; i < 81; i++) c += mini(SX(i), SY(i), rnd(i * 3 + 2) < q * 1.05);
  return [c, txt(540, 215, man_ + '羽', (n >= 1e8 ? 210 : 165) * (n >= 1e8 ? 1 + .15 * (1 - pr(ph(3, 3, 1) - .4, .3)) : 1), { f: R, st: W, sw: 34 }) + txt(540, 368, '※推定（1年あたり）', 46, { sw: 12 })];
}
function s4() {
  const a = ph(4, 0) - .1, b = ph(4, 1) - .1;
  if (NOW < b) return [toneGrad(0, 0, 1080, 1920, -1, 11) + P('M0,1340H1080', 'none', 12) + G(540, 720, 1.04 + .05 * pr(a, 2), hum({ x: 0, y: -90, s: 1.75, hat: 'cap', hair: 'none', mask: 1, suit: W, e: 'calm', brow: -1, sweat: 1, aL: [[-170, 280], [-70, 330]], aR: [[170, 280], [70, 330]], front: chick(0, 262, .5, { e: 'normal', look: 0 }) })), lab(540, 170, 'ふ化場の人', 64, a + .2)];
  const g = ease(pr(b + .1, .7)); // はかり
  const tl = -13 * g, bal = G(540, 640, 1, P('M0,0V560M-150,560H150', 'none', 26) + `<g transform="rotate(${tl})">` + P('M-340,0H340', 'none', 26) + '</g>' + C(0, 0, 26, R, 9));
  const yl = 640 + 340 * Math.sin(-tl / 57.3), yr = 640 - 340 * Math.sin(-tl / 57.3);
  const pan = (x, y) => P(`M${x},${y}L${x - 130},${y + 210}M${x},${y}L${x + 130},${y + 210}`, 'none', 7) + P(`M${x - 160},${y + 210}H${x + 160}Q${x + 120},${y + 280} ${x},${y + 280}Q${x - 120},${y + 280} ${x - 160},${y + 210}Z`, W, 11);
  const bag = (x, y, s) => G(x, y, s, P('M-90,0C-110,-80 -90,-160 -60,-180H60C90,-160 110,-80 90,0Z', T1, 10) + P('M-66,-180L-76,-214H76L66,-180Z', W, 9) + B(-62, -130, 124, 70, W, 6) + `<text text-anchor="middle" dominant-baseline="central" font-family="MP" font-size="50" y="-93" fill="${K}">エサ</text>`);
  return [mv(shake(T_DEF), focus(540, 700, 520, 640, 70) + bal + pan(200, yl) + pan(880, yr) + bag(125, yl + 212, .78) + bag(275, yl + 212, .78) + bag(200, yl + 58, .78) + coin(880, yr + 176, 46) + lab(200, yl + 350, 'かかるお金', 50, b + .1, { bg: R }) + lab(880, yr + 350, '売れるお金', 50, b + .1) + stamp(540, 330, '赤字', 210, T_DEF, -8))];
}
function s5() {
  const a = ph(5, 0) - .1, L = T_SCAN, k = (NOW - L) / 1.7, y = 420 + 720 * (k < 0 ? 0 : k > 1 ? 1 : k), done = k >= 1;
  let c = focus(540, 800, 520, 640, 70, '#bbb') + G(540, 780, 3.1, egg(0, 0, 1));
  if (NOW > L) c += done ? '' : `<rect x="150" y="${y - 70}" width="780" height="70" fill="${R}" opacity=".22"/>` + P(`M150,${y}H930`, 'none', 14, R);
  if (NOW > ph(5, 1)) c += P('M150,560V420H290M790,420H930V560M930,1010V1150H790M290,1150H150V1010', 'none', 20);
  if (done) c += mark(540, 820, 3 * pop(L + 1.7), '♂', R);
  return [c, txt(540, 230, '生まれる前に[判別]', 108, { k: pop(a + .1), out: '#fff', sw: 34 }) + lab(540, 1260, 'AIが画像で判定', 62, ph(5, 2) + .1) + (NOW > ph(5, 3) ? txt(540, 1385, '※実用化はこれから', 56, { sw: 14, out: '#fff' }) : '')];
}
function s6() {
  const a = ph(6, 0) - .1, b = ph(6, 1), o = ease(pr(b - .1, .6)), pk = (x, y) => G(x, y, 1, B(-330, -40, 660, 150, 'rgba(255,255,255,.6)', 11, 24) + [-260, -130, 0, 130, 260].map(q => egg(q, -20, .56)).join('') + P('M-330,30H330', 'none', 9) + B(-330, 34, 660, 80, T1, 10, 24));
  let c = black(0, 830, 1080, 1100) + B(0, 0, 1080, 830, W, 0) + toneGrad(0, 0, 1080, 830, -1, 8) + P('M0,700H1080V830H0Z', W, 12) + pk(540, 580);
  for (let i = 0; i < 7; i++) c += `<g opacity="${clamp(o * 2 - i * .13)}">` + ghost(chick(150 + (i % 4) * 260 + (i > 3 ? 130 : 0), i > 3 ? 1290 : 1050, .74, { e: 'normal' }), K, W) + '</g>';
  c += G(540, 762, 1, `<g transform="translate(0 ${-330 * 0}) rotate(${-34 * o} -210 0)">` + B(-210, -84, 420, 168, W, 13) + txt(0, 4, '特売', 120, { f: R, sw: 0 }) + '</g>');
  return [c, txt(540, 230, '安い[卵]', 190, { k: pop(a), out: '#fff', sw: 36 })];
}
function draw() { const c = [ph(1) - .15, ph(2) - .15, ph(3) - .1, ph(4) - .1, ph(5) - .1, ph(6) - .1], i = c.filter(x => NOW >= x).length; return [s0, s1, s2, s3, s4, s5, s6][i](); }
