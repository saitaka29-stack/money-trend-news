// 減税前の値上げラッシュ：7場面の漫画
A = '#E8232B';
const Yn = n => '¥' + n, PG = [30, 30, 1020, 1860];
function bakery() { for (let r = 0; r < 3; r++) { rect(0, 900 + r * 330, X, 16, K); for (let i = 0; i < 6; i++) ell(90 + i * 190, 868 + r * 330, 74, 38, { fill: W_, tn: tone(12, 2), w: 6 }); } }
function s0() {
  const turn = at(0, EN ? .6 : .67), sh = T >= turn;
  panel(R4(30, 30, 1020, 1860), () => {
    if (!sh) { half(30, 900, 1020, 1000, (u, v) => v * .5); focus(540, 900, 520, { ry: 640, n: 80 }); } else { rect(0, 0, X, Y, K); focus(540, 1000, 480, { ry: 600, col: W_, n: 110, w: .022 }); }
    person(360, 1010, 1.45, { e: sh ? 'shock' : 'happy', arm: sh ? 'head' : 'up', cloth: 'apron', hair: 'bun', dark: 0, look: sh ? 1 : 0 });
    const k = ease(prog(turn, .5)), up = sh ? 111 : 108;
    bread(850, lerp(1290, 1180, k), lerp(.92, 1.12, k), { e: sh ? 'smug' : 'normal', arm: sh ? 'hip' : 'down' });
    ptag(Yn(up), 850, 1000 - k * 60, 260, { rot: -.12 + Math.sin(T * 6) * .04, col: sh ? A : K, size: 88, k: 1 + .25 * (sh ? 1 - prog(turn, .35) : 0) });
  }, { shake: sh && T < turn + .5 ? 10 : 0 });
  g(540, 215, 1, -.02, () => { rect(-490, -150, 980, 300, K); rect(-502, -162, 980, 300, W_); C.lineWidth = 11; C.strokeStyle = K; C.strokeRect(-502, -162, 980, 300);
    txt(L('4月から食品の税 [8%→1%]', "JAPAN'S FOOD TAX [8% TO 1%]"), -12, -84, 78, { max: 920 }); txt(L('なのに[値上がり]!?', 'BUT PRICES [GO UP]!?'), -12, 40, 128, { max: 930, font: FJ() }); });
  if (!sh) sfx(L('やったー!', 'YAY!'), 300, 520, 115, -.12, .1); else sfx(L('えっ!?', 'HUH!?'), 250, 510, 150, -.14, turn, { fill: A });
  cap(0, 0, EN ? .33 : .28, L(['[食品の消費税]は'], ['JAPAN IS CUTTING', 'ITS [FOOD TAX]'])); cap(0, EN ? .33 : .28, EN ? .6 : .66, L(['[8%から1%]へ'], ['FROM [8% TO 1%]']));
  note(L('※2027年4月から2年間。酒類・外食は対象外', '*For 2 years from April 2027. Alcohol & dining out excluded'));
  cap(0, EN ? .6 : .66, 1, L(['でも、[安くなる]とは', '限りません'], ['SO WHY MIGHT BREAD', '[COST MORE?]']));
}
function s1() {
  const a = S[1];
  panel(R4(30, 30, 1020, 1860), () => {
    half(30, 30, 1020, 900, (u, v) => (1 - v) * .35); focus(540, 1000, 700, { n: 70 });
    const q = [['bread', 540, 1330, 1.25], ['can', 230, 1300, 1.0], ['bottle', 880, 1290, 1.0], ['cheese', 190, 900, .85], ['cup', 880, 880, .9], ['bag', 540, 860, .95]];
    q.map((v, i) => [...v, i]).sort((m, n) => m[2] - n[2]).forEach(([k, x, y, s, i]) => { const t0 = a + i * .16, d = 1 - ease(prog(t0, .28)); if (T < t0) return; const o = { e: 'angry', run: 1, ph: i * 1.3, arm: i % 2 ? 'run' : 'up' }; k == 'bread' ? bread(x, y + d * 900, s, o) : food(k, x, y + d * 900, s, o); });
    speed(30, 1470, 1020, 400, { n: 30 });
  });
  const n = Math.round(4144 * ease(prog(a + D[1] * .35, D[1] * .45)));
  g(540, 280, 1, -.03, () => { txt(L('値上げ予定の食品', 'FOOD ITEMS GOING UP'), 0, -110, 84, { st: W_, sw: .3, max: 960 }); txt(n.toLocaleString('en') , EN ? 0 : -115, 60, 260, { font: FJ(), fill: A, st: W_, sw: .1, st2: K, sw2: .17, max: EN ? 900 : 700 }); if (!EN) txt('品目', 390, 90, 104, { font: FJ(), st: W_, sw: .25 }); });
  sfx(L('ドドドド', 'RUMBLE'), 540, 660, 130, .07, a + .3);
  cap(1, 0, EN ? .55 : .5, L(['4月までに', '[値上げ予定]の食品は'], ['OVER [4,000] ITEMS'])); cap(1, EN ? .55 : .5, 1, L(['わかっているだけで', '[4144品目]'], ['SET TO GO UP', '[BY APRIL]']));
  note(L('※2027年1〜4月・判明分（帝国データバンク 主要195社調査）', '*Jan-Apr 2027, known so far. Teikoku Databank, 195 makers'));
}
function s2() {
  const a = S[2], k = ease(prog(a + .35, .7));
  panel(R4(30, 30, 1020, 1860), () => {
    half(30, 30, 1020, 1400, (u, v) => .1 + v * .4); C.save(); C.globalAlpha = 1; focus(650, 800, 620, { n: 60 }); C.restore(); rect(0, 1390, X, 600, W_); rect(0, 1384, X, 13, K);
    bread(690, 1390 - 385 * k * 1.0 - 60, 2.35 * Math.max(.2, k), { e: 'smug', arm: 'hip' }); bread(185, 1275, .5, { e: 'shock' });
  }, { shake: T > a + .9 && T < a + 1.25 ? 16 : 0 });
  txt(L('前の年', 'A YEAR AGO'), 190, 1035, 58, { st: W_, sw: .3 }); txt('1,044', 190, 1110, 92, { st: W_, sw: .28, font: 'Bangers' });
  txt(L('今回', 'NOW'), 690, 1130, 70, { st: W_, sw: .3, k: pop(a + .9) }); txt('4,144', 690, 1232, 150, { st: W_, sw: .22, font: 'Bangers', fill: A, k: pop(a + .9) });
  txt(L('約4倍!', 'ABOUT 4X!'), 540, 250, 250, { font: FJ(), fill: A, st: W_, sw: .12, st2: K, sw2: .2, rot: -.05, max: 960, k: pop(a + D[2] * .5) });
  sfx(L('ズーン', 'BOOM'), 205, 660, 110, -.2, a + .9);
  cap(2, 0, 1, L(['前の年の同じ時期の', 'およそ[4倍]のペース'], ["ABOUT [4 TIMES]", "LAST YEAR'S PACE"]));
}
function truck(x, y, s) {
  g(x, y - Math.abs(Math.sin(T * 22)) * 7, s, 0, () => { box(-330, -250, 420, 320, { fill: W_, w: 11 }); box(-330, -20, 420, 40, { fill: A, w: 6 }); ink([[90, -170], [220, -170], [300, -50], [310, 70], [90, 70]], { smooth: false, fill: W_, tn: tone(13, 2.6), w: 11 }); ink([[126, -138], [204, -138], [254, -50], [126, -50]], { smooth: false, fill: W_, w: 8 });
    bread(-120, -110, .52, { e: 'worry' }); for (const q of [-210, 200]) { ell(q, 80, 62, 62, { fill: K, w: 6 }); ell(q, 80, 26, 26, { fill: W_, w: 5 }); ln([[q, 80], [q + 24 * Math.cos(T * 20), 80 + 24 * Math.sin(T * 20)]], 6); } });
}
const arrow = (x, y, s, k) => k > 0 && g(x, y, s * k, .0, () => ink([[-36, 150], [-36, -20], [-92, -20], [0, -140], [92, -20], [36, -20], [36, 150]], { smooth: false, fill: A, w: 11 }));
function s3() {
  const a = S[3], b = at(3, EN ? .35 : .3);
  panel([[30, 30], [1050, 30], [1050, 820], [30, 960]], () => { focus(470, 560, 380, { n: 80 });
    ink([[250, 380], [330, 330], [360, 280], [480, 290], [580, 280], [610, 330], [690, 380], [720, 620], [660, 830], [280, 830], [220, 620]], { fill: W_, tn: tone(13, 2.4), w: 11 }); ln([[340, 336], [470, 350], [600, 336]], 9); face(470, 540, 1.5, 'worry'); txt(L('小麦', 'WHEAT'), 470, 745, 92, { font: FJ() });
    for (const m of [-1, 0, 1]) g(470 + m * 60, 280, 1, m * .4, () => { ln([[0, 0], [0, -150]], 8); for (let i = 0; i < 4; i++) for (const q of [-1, 1]) ell(q * 15, -150 + i * 28, 13, 19, { fill: W_, w: 6 }); });
    arrow(870, 480 - Math.sin(T * 9) * 12, 1.15, pop(a + .2)); }, { t0: a, from: [-1100, 0] });
  txt(L('原料', 'INGREDIENTS'), EN ? 330 : 170, 120, 120, { font: FJ(), st: W_, sw: .22, max: 560 });
  panel([[30, 1000], [1050, 860], [1050, 1890], [30, 1890]], () => { speed(30, 900, 1020, 900, { n: 50, th: 10 }); half(30, 1395, 1020, 500, () => .16); rect(0, 1395, X, 14, K); truck(400, 1290, 1.12); arrow(910, 1180 - Math.sin(T * 9) * 12, 1.1, pop(b + .2)); }, { t0: b, from: [1100, 0] });
  if (T > b) { txt(L('運ぶコスト', 'SHIPPING'), 760, 975, 100, { font: FJ(), st: W_, sw: .22, rot: -.13, max: 520 }); sfx(L('ブロロロ', 'VROOM'), 190, 1420, 84, -.08, b + .2); }
  cap(3, 0, 1, L(['原料や[運ぶコスト]が', '上がっているのに加えて'], ['INGREDIENTS & SHIPPING', '[COST MORE]']), 1590);
}
function gate(x, y, s, k) { // 減税の門
  g(x, y, s, 0, () => { box(-330, -620, 90, 900, { fill: W_, tn: tone(14, 3), w: 12 }); box(240, -620, 90, 900, { fill: W_, tn: tone(14, 3), w: 12 }); rect(-240, -560, 480, 840, W_); const w = 240 * k; for (const m of [-1, 1]) { const q = m < 0 ? -240 : 240 - w; box(q, -500, w, 780, { fill: K, w: 6 }); for (let i = 1; i < 6; i++) ln([[q + 14, -500 + i * 130], [q + w - 14, -500 + i * 130]], 5, { col: W_ }); }
    box(-390, -760, 780, 210, { fill: A, w: 13 }); txt(L('4/1 減税', 'APR 1 TAX CUT'), 0, -652, 130, { font: FJ(), fill: W_, max: 720 }); });
}
function s4() {
  const a = S[4], d = D[4], c = at(4, .55), e = at(4, .8);
  if (T < c) { panel(R4(30, 30, 1020, 1860), () => {
      half(30, 30, 1020, 1300, (u, v) => .3 - v * .3); gate(745, 830, .74, .15 + .55 * clamp((T - a) / (c - a))); speed(30, 1130, 1020, 360, { n: 40, th: 10 });
      [[250, 1230, .95, 0], [560, 1290, 1.05, 2], [860, 1240, .9, 4]].forEach(([x, y, s, ph], i) => bread(x + Math.sin(T * 3 + i) * 24 - 600 * (1 - ease(prog(a + i * .1, .35))), y, s, { e: i == 1 ? 'shut' : 'yell', run: 1, arm: 'run', rot: .13, ph, tag: '+10%', tagc: A })); }, { t0: a, from: [0, 0] });
    bubble(262, 390, 165, 135, L(['減税の前に', '急げー!'], ['BEFORE THE', 'TAX CUT!']), EN ? 62 : 52, { tail: [40, 330], t0: a + .5, spiky: 1 }); sfx(L('ダダダダ', 'DASH!'), 270, 850, 120, -.12, a + .3); }
  else { panel(R4(30, 30, 1020, 620), () => { rect(0, 0, X, Y, K); focus(540, 340, 240, { col: W_, ry: 180, n: 80 }); gate(540, 520, .62, lerp(.7, 1, ease(prog(c + .25, .3)))); }, { t0: c, from: [0, -700], shake: T > c + .5 && T < c + .8 ? 14 : 0 }); sfx(L('ガシャーン', 'SLAM!'), 800, 560, 100, -.1, c + .5);
    panel(R4(30, 690, 1020, 1200), () => { focus(540, 1080, 420, { n: 80 }); bread(540, 1130, 1.65, { e: T > e ? 'smug' : 'shut', arm: T > e ? 'hip' : 'cheek', tag: '+10%', tagc: A }); }, { t0: c + .1, from: [0, 1200] });
    bubble(215, 860, 160, 110, L(['間に合った!'], ['MADE IT!']), EN ? 80 : 56, { t0: c + .7, tail: [150, 100] }); }
  if (!EN) { cap(4, 0, .5, ['減税のあとは', '[値上げしにくい]から']); cap(4, .5, .8, ['その前に[急ぐ動き]もある']); cap(4, .8, 1, ['と[見られています]']); }
  else { cap(4, 0, .52, ['ANALYSTS SAY SOME', 'MAY BE [RUSHING]']); cap(4, .52, 1, ["IT'S HARDER TO RAISE PRICES", '[AFTER] THE TAX CUT']); }
  note(L('※帝国データバンクの見方です', "*Teikoku Databank's view, not a proven fact"));
}
function s5() {
  const a = S[5], f = EN ? [0, .32, .56, .82] : [0, .33, .56, .78], q = f.map(v => at(5, v));
  panel(R4(30, 30, 1020, 1860), () => { half(30, 30, 1020, 1860, (u, v) => .06 + v * .3); });
  const row = (y, h, t0, l, big, sub, hot, from) => panel([[30, y + 24], [1050, y - 8], [1050, y + h - 32], [30, y + h]], () => { if (hot) { rect(0, 0, X, Y, K); focus(700, y + h / 2, 300, { col: W_, ry: 170, n: 110 }); } txt(l, 270, y + h * .3, 66, { max: 440, st: W_, sw: .3 }); txt(sub, 270, y + h * .62, 54, { max: 440, st: W_, sw: .35 }); txt(big, 760, y + h / 2 - 8, hot ? 230 : 180, { font: big.includes('→') ? 'Round' : FJ(), max: 520, fill: hot ? A : K, st: W_, sw: .14, st2: hot ? K : null, k: hot ? pop(t0 + .1) : 1 }); }, { t0, from: [from, 0], shake: hot && T < t0 + .5 ? 12 : 0 });
  row(50, 300, q[0], L('今のパン', 'BREAD NOW'), L('108円', '¥108'), L('税8%こみ', 'WITH 8% TAX'), 0, -1100);
  row(370, 300, q[1], L('1割 値上げ', 'PRICE +10%'), L('100→110円', '¥100→110'), L('税ぬき', 'BEFORE TAX'), 0, 1100);
  row(690, 330, q[2], L('税1%でも…', 'WITH 1% TAX'), L('約111円', '¥111'), L('値上げすると', 'ABOUT'), 1, -1100);
  bread(540, 1255, .98, { e: T > q[2] ? 'smug' : 'normal', arm: T > q[2] ? 'up' : 'down' });
  if (T > q[3] - .5) { sfx(L('高い!', 'MORE!'), 860, 1210, 140, .12, q[3] - .4, { fill: A }); C.save(); C.beginPath(); C.rect(36, 1000, 1008, 884); C.clip(); g(215, 1290, .8, 0, () => person(0, 0, 1, { e: 'shock', hair: 'bun', dark: 0, cloth: 'apron' })); C.restore(); }
  cap(5, 0, f[1] + .06, L(['[税込108円]のパンが'], ['TAKE A [108-YEN] LOAF'])); cap(5, f[1] + .06, f[2], L(['[1割]値上げすると'], ['RAISE IT [10%]'])); cap(5, f[2], f[3], L(['税金が1%でも'], ['EVEN AFTER THE TAX CUT'])); cap(5, f[3], 1, L(['およそ[111円]!'], ["IT'S ABOUT [111 YEN]!"]));
  note(L('※1割値上げした場合の計算例（平均値上げ率は約10%）', '*Example: a 10% rise, the average in the survey'));
}
function s6() {
  const a = S[6], c = at(6, EN ? .62 : .56);
  panel(fold([[30, 30], [1050, 30], [1050, 640], [30, 760]], prog(c, .25)), () => { half(30, 30, 1020, 1860, (u, v) => .08 + u * .25); if (T < c + .3) { focus(540, 1050, 430, { n: 60 }); bread(540, 1130, 1.6, { e: 'normal', arm: 'cheek', rot: Math.sin(T * 5) * .06 }); txt('?', 890, 850, 230, { font: FJ(), fill: A, st: W_, sw: .2, rot: .15 }); } g(230, 400, 1.1, -.1, () => ptag('+10%', 0, 0, 330, { size: 104 })); txt(L('いくら', 'HOW MUCH'), 720, 260, 180, { font: FJ(), st: W_, sw: .2, max: 560 }); txt(L('上げるか', 'YOU RAISE'), 740, 450, 100, { st: W_, sw: .28, max: 520 }); }, { t0: a, from: [-1100, 0] });
  panel([[30, 800], [1050, 680], [1050, 1890], [30, 1890]], () => { rect(0, 0, X, Y, K); focus(560, 1150, 460, { col: W_, n: 120, w: .024 });
    ell(300, 1130, 205, 205, { fill: W_, w: 14 }); for (let i = 0; i < 12; i++) g(300, 1130, 1, i * .5236, () => ln([[0, -180], [0, -155]], 9)); const h = T * 5; ln([[300, 1130], [300 + 95 * Math.cos(h / 12), 1130 + 95 * Math.sin(h / 12)]], 17); ln([[300, 1130], [300 + 150 * Math.cos(h), 1130 + 150 * Math.sin(h)]], 11, { col: A });
    bread(770, 1180, 1.35, { e: 'smug', arm: 'hip', glasses: 1 }); }, { t0: c, from: [1100, 0], shake: T < c + .5 ? 12 : 0 });
  if (T > c) { txt(L('いつ上げるか', 'WHEN'), 540, 830, EN ? 260 : 160, { font: FJ(), fill: A, st: W_, sw: .14, st2: K, sw2: .24, rot: -.08, max: 980, k: pop(c + .05) }); sfx(L('キラーン', 'BLING'), 890, 960, 66, .1, c + .5); }
  cap(6, 0, EN ? .62 : .54, L(['値上げは、[いくら]上げるか', 'だけじゃない'], ["IT'S NOT JUST", '[HOW MUCH]'])); cap(6, EN ? .62 : .54, 1, L(['[いつ]上げるかも', '戦略なんです'], ["IT'S ABOUT", '[WHEN]']));
}
const SC = [s0, s1, s2, s3, s4, s5, s6];
