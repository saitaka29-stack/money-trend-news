// 同じ商品なのに違う値段：7場面の漫画
A = '#FFC400'; CAPST = { hi: '#E8232B' };
const P1 = '$3.99', P2 = '$4.89', R_ = '#E8232B';
const snack = (x, y, s, r = 0) => g(x, y, s, r, () => { ink([[-88, -120], [88, -120], [96, 0], [88, 120], [-88, 120], [-96, 0]], { fill: A, w: 9 }); for (const q of [-104, 104]) ln([[-86, q], [86, q]], 5); ell(0, -4, 62, 50, { fill: W_, w: 7 }); face(0, -10, .55, 'happy'); });
const phone = (x, y, s, r, fn) => g(x, y, s, r, () => { ink([[-150, -270], [150, -270], [168, -250], [168, 250], [150, 270], [-150, 270], [-168, 250], [-168, -250]], { smooth: false, fill: K, w: 9 }); C.save(); C.beginPath(); C.rect(-146, -236, 292, 472); C.clip(); rect(-146, -236, 292, 472, W_); fn && fn(); C.restore(); });
const shop = (p, col) => () => { snack(0, -70, .95); txt(p, 0, 138, 126, { font: 'Bangers', fill: col, max: 270 }); };
function s0() {
  panel([[30, 345], [1050, 325], [1050, 830], [30, 900]], () => { focus(330, 650, 300, { n: 80 }); person(330, 640, .92, { e: 'shock', hair: 'spiky', cloth: 'hood', look: 1 }); phone(800, 600, .8, .07, shop(P1, K)); });
  panel([[30, 940], [1050, 870], [1050, 1890], [30, 1890]], () => { rect(0, 0, X, Y, A); half(30, 870, 1020, 1020, (u, v) => .08 + v * .3); focus(740, 1220, 360, { n: 70 }); person(770, 1180, .95, { e: 'shock', hair: 'long', cloth: 'tone', look: -1 }); phone(290, 1185, .84, -.07, shop(P2, R_)); });
  g(540, 185, .95, -.02, () => { rect(-490, -140, 980, 290, K); rect(-502, -152, 980, 290, W_); C.lineWidth = 11; C.strokeStyle = K; C.strokeRect(-502, -152, 980, 290); txt(L('同じ店の、同じお菓子', 'SAME STORE. SAME SNACK.'), -12, -76, 84, { max: 930 }); txt(L('値段が違う!?', 'DIFFERENT PRICE!?'), -12, 46, 140, { max: 930, font: FJ(), fill: R_ }); });
  sfx(L('えっ!?', 'HUH!?'), 165, 410, 84, -.12, .1); sfx(L('なんで!?', 'WHY!?'), 850, 945, 90, .07, .25);
  cap(0, 0, EN ? .62 : .42, L(['同じ店の、[同じお菓子]'], ['SAME STORE.', '[SAME SNACK.]']), 1550); cap(0, EN ? .62 : .42, 1, L(['人によって', '[値段が違った]んです'], ['[DIFFERENT] PRICES.']), 1550);
}
function s1() {
  const a = S[1];
  panel(R4(30, 30, 1020, 1860), () => {
    half(30, 30, 1020, 900, (u, v) => .5 - v * .5); const q = [[60, 260], [180, 420], [300, 330], [420, 560], [560, 380], [680, 500], [810, 300], [930, 440]];
    q.forEach(([x, h], i) => { box(x - 30, 1130 - h, 124, h + 60, { fill: i % 2 ? K : W_, tn: i % 2 ? null : tone(13, 2.4), w: 8 }); for (let r = 0; r < h / 62 - 1; r++) for (const c of [0, 1]) rect(x - 8 + c * 46, 1160 - h + r * 60, 26, 32, i % 2 ? ((r + c + i) % 3 ? A : K) : K); });
    rect(0, 1185, X, 720, W_); rect(0, 1180, X, 13, K); speed(30, 1200, 1020, 260, { n: 14 });
    phone(560, 960, 1.55, .04, () => { rect(-146, -236, 292, 66, A); txt(L('お買い物', 'GROCERY'), 0, -200, 50); for (const [i, r] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { box(-130 + i * 136, -150 + r * 190, 122, 174, { fill: W_, w: 5 }); g(-69 + i * 136, -84 + r * 190, 1, 0, () => i + r == 1 ? food(i ? 'cup' : 'bottle', 0, 10, .38) : i ? food('can', 0, 6, .42) : snack(0, 0, .5)); } });
    const cx = lerp(-300, 235, ease(prog(a + .15, .6))); g(cx, 1290, 1.1, 0, () => { ln([[-170, -170], [-120, -165], [-80, 40], [110, 40]], 13); ink([[-110, -130], [150, -130], [116, 0], [-88, 0]], { smooth: false, fill: W_, tn: tone(18, 2), w: 10 }); for (const m of [-60, 90]) ell(m, 78, 24, 24, { fill: K, w: 5 }); snack(20, -165, .6, .2); });
  }, { t0: a, from: [0, 1900] });
  txt(L('アメリカで', 'IN THE U.S.'), 540, 170, 140, { font: FJ(), st: W_, sw: .22, st2: K, sw2: .34 }); sfx(L('実話です!', 'TRUE STORY!'), 540, 370, 170, -.07, a + D[1] * .5, { fill: R_ });
  cap(1, 0, EN ? .45 : .52, L(['アメリカの', '[買い物アプリ]で'], ['IT [REALLY] HAPPENED'])); cap(1, EN ? .45 : .52, 1, L(['[実際に見つかった]話'], ['ON A U.S.', '[GROCERY APP]'])); note(L('※2025年に見つかった事例です', '*Found in 2025'));
}
function s2() {
  const a = S[2], c = at(2, EN ? .6 : .55);
  panel(R4(30, 30, 1020, 1860), () => { rect(0, 0, X, Y, A); half(30, 30, 1020, 1860, (u, v) => .05 + v * .25); focus(540, 1000, 620, { n: 60 });
    const pr = [P1, '$4.31', '$4.59', '$4.69', P2]; [[240, 640], [800, 620], [230, 960], [840, 960], [530, 800]].forEach(([x, y], i) => ptag(pr[i], x, y, 330, { rot: (rnd(i) - .5) * .4, size: 104, k: pop(a + i * .12) }));
    const m = ease(prog(a + .2, .5)), px = T < c ? 540 + Math.sin((T - a) * 3) * 270 : lerp(540, 540, 1), py = T < c ? 800 + Math.cos((T - a) * 4.2) * 150 : 860; if (T < c) g(px, lerp(2200, py, m), 1, 0, () => { ln([[120, 130], [300, 400]], 46); C.globalAlpha = .12; dot(0, 0, 170, 170, W_); C.globalAlpha = 1; ell(0, 0, 172, 172, { w: 26 }); ln([[-110, -40], [-60, -100]], 14, { col: W_ }); });
  }, { t0: a });
  if (T > c) panel([[30, 560], [1050, 440], [1050, 1330], [30, 1420]], () => { focus(540, 940, 470, { n: 110 }); ptag(P1, 290, 1110, 440, { size: 150, rot: -.05 }); ptag(P2, 765, 790, 500, { size: 176, rot: -.05, col: R_ }); ink([[470, 1030], [540, 960], [505, 925], [625, 900], [610, 1020], [575, 990], [505, 1062]], { smooth: false, fill: R_, w: 8 }); }, { t0: c, from: [1100, 0], shake: T < c + .5 ? 14 : 0 });
  if (T > c) txt(L('最大 約23%', 'UP TO 23%'), 540, 330, 230, { font: FJ(), fill: R_, st: W_, sw: .14, st2: K, sw2: .22, rot: -.05, max: 980, k: pop(c + .1) }); else sfx(L('じーっ', 'STARE...'), 540, 260, 170, -.08, a + .2);
  cap(2, 0, EN ? .55 : .32, L(['[調査]によると'], ['ONE [INVESTIGATION]', 'FOUND'])); cap(2, EN ? .55 : .32, 1, L(['値段の差は', '最大でおよそ[23%]'], ['PRICE GAPS OF', 'UP TO [23%]'])); note(L('※米消費者団体などの調査（2025年12月公表）|※一部商品の最大値。値札の一部はイメージ', '*Consumer Reports & others, Dec 2025|*Max gap, some items. Some tags are illustrative'));
}
function s3() {
  const a = S[3], c = at(3, EN ? .5 : .62), pr = [P1, '$4.59', P2], i = Math.floor((T - a) / .62) % 3, f = ((T - a) / .62) % 1;
  panel(R4(30, 30, 1020, 1000), () => { half(30, 30, 1020, 1000, (u, v) => .3 * v); focus(540, 560, 470, { n: 70 });
    tagkun(540, 640, 1.65, { price: pr[i], e: ['normal', 'smug', 'happy'][i], coat: 1, hat: [null, 'cap', 'top'][i], arm: 'up', sq: f < .25 ? .12 * (1 - f * 4) : 0 }); for (const m of [-1, 1]) for (let q = 0; q < 3; q++) ln([[540 + m * (330 + q * 40), 420 + q * 110], [540 + m * (390 + q * 40), 400 + q * 110]], 9); }, { t0: a, from: [0, -1000] });
  sfx(L('コロコロ', 'SWITCH!'), 220, 190, 100, -.13, a + .3); 
  panel(R4(30, 1070, 1020, 820), () => { rect(0, 0, X, Y, A); [['short', 'happy', P1, 1], ['long', 'normal', '$4.59', 1], ['spiky', 'angry', P2, 0]].forEach(([h, e, p, ok], n) => { person(200 + n * 340, 1290, .72, { hair: h, e, cloth: n % 2 ? 'tone' : 'hood' }); const t0 = a + .5 + n * .3; g(200 + n * 340 + 100, 1155, pop(t0), 0, () => { dot(0, 0, 54, 54, W_); if (ok) ell(0, 0, 38, 38, { w: 14 }); else { ln([[-30, -30], [30, 30]], 16, { col: R_ }); ln([[30, -30], [-30, 30]], 16, { col: R_ }); } }); }); }, { t0: a + .1, from: [0, 900] });
  if (T > c) txt(L('価格テスト', 'PRICE TESTING'), 540, 960, 190, { font: FJ(), fill: A, st: K, sw: .2, st2: W_, sw2: .32, rot: -.04, max: 980, k: pop(c) });
  cap(3, 0, EN ? .5 : .62, L(['[いくらなら売れるか]', 'を試す'], ['THE REASON?', '[PRICE TESTING]']), 1600); cap(3, EN ? .5 : .62, 1, L(['[価格テスト]'], ['HOW MUCH WOULD', 'SHOPPERS [PAY?]']), 1600);
}
function s4() {
  const a = S[4], c = at(4, .62), f = u => 1 - ((u - .56) / .56) ** 2;
  panel(R4(30, 30, 1020, 1010), () => { half(30, 30, 1020, 1010, (u, v) => .04 + v * .16); ln([[130, 180], [130, 880], [980, 880]], 15, { smooth: false }); txt(L('売上', 'SALES'), 150, 115, 70, { st: W_, sw: .3 }); txt(L('値段', 'PRICE'), 900, 950, 70, { st: W_, sw: .3 });
    const pt = u => [150 + u * 800, 880 - 590 * Math.max(0, f(u))], n = 24, k = ease(prog(a + .1, .7)); ln(Array.from({ length: n + 1 }, (_, i) => pt(i / n * k)), 16);
    const u = T < c ? .56 + .4 * Math.sin((T - a) * 4.2) * (1 - .5 * prog(a, c - a)) : .56, p = pt(u); ln([[p[0], p[1]], [p[0], 880]], 6); g(p[0], p[1] - 118, 1, 0, () => tagkun(0, 0, .55, { price: '$?', e: T > c ? 'happy' : 'worry', arm: 'up' })); if (T > c) { ell(p[0], p[1], 26, 26, { fill: R_, w: 8 }); sfx(L('ココ!', 'HERE!'), p[0] + 260, p[1] - 10, 140, -.1, c, { fill: R_ }); } }, { t0: a, from: [-1100, 0] });
  panel(R4(30, 1080, 1020, 810), () => { half(30, 1080, 1020, 810, (u, v) => .08 + v * .3); focus(540, 1330, 340, { n: 90 }); person(540, 1330, .95, { hair: 'short', cloth: 'suit', glasses: 'shine', e: 'smug', arm: 'cross' }); }, { t0: a + .15, from: [1100, 0] });
  bubble(215, 1230, 150, 100, L(['便利だ…'], ['HANDY...']), EN ? 76 : 60, { t0: a + .5, tail: [190, 40] }); sfx(L('キラッ', 'GLINT'), 890, 1210, 80, .1, a + .8);
  cap(4, 0, .35, L(['[会社]にとっては'], ['FOR [COMPANIES]...']), 1640); cap(4, .35, 1, L(['[ちょうどいい値段]を探す', '便利な方法'], ['A HANDY WAY TO FIND', 'THE [RIGHT PRICE]']), 1640);
}
function s5() {
  const a = S[5], c = at(5, EN ? .55 : .52);
  panel(R4(30, 30, 1020, 1860), () => { rect(0, 0, X, Y, W_); half(30, 30, 1020, 1860, (u, v) => .5 - v * .45); focus(540, 1130, 420, { n: 80 }); for (const [i, x] of [180, 900].entries()) person(x, 1290, .8, { hair: i ? 'long' : 'spiky', e: 'angry', cloth: i ? 'tone' : 'hood', look: i ? -1 : 1 }); tagkun(540, 1200, 1.15, { e: T > c ? 'dead' : 'worry', arm: 'cheek', price: P2, sq: Math.sin(T * 30) * .012 }); }, { t0: a, shake: T < c ? 3 : 0 });
  bubble(310, 230, 205, 125, L(['ズルい!'], ['UNFAIR!']), EN ? 110 : 92, { spiky: 1, t0: a + .1, tail: [-60, 260] }); bubble(775, 330, 200, 125, L(['なんで私だけ!?'], ['WHY ME!?']), EN ? 100 : 58, { spiky: 1, t0: a + .4, tail: [60, 260], fill: A }); bubble(310, 590, 205, 115, L(['説明して!'], ['EXPLAIN IT!']), EN ? 90 : 72, { spiky: 1, t0: a + .7, tail: [-90, 260] });
  if (T > c) { const k = 1 + 1.6 * (1 - ease(prog(c, .18))); g(560, 850, k, -.12, () => { box(-400, -135, 800, 270, { fill: W_, w: 24, col: R_ }); C.strokeStyle = R_; C.lineWidth = 7; C.strokeRect(-368, -104, 736, 208); txt(L('テスト終了', 'TESTS ENDED'), 0, 4, 150, { font: FJ(), fill: R_, max: 690 }); }); sfx(L('ドン!', 'BAM!'), 870, 1080, 110, .1, c + .1); }
  cap(5, 0, EN ? .55 : .52, L(['でも、[批判]が集まり'], ['BUT THE [BACKLASH]', 'CAME FAST'])); cap(5, EN ? .55 : .52, 1, L(['このテストは[終了]しました'], ['THE TESTS WERE', '[SHUT DOWN]']));
}
function s6() {
  const a = S[6], c = at(6, EN ? .45 : .5);
  panel(fold([[30, 30], [1050, 30], [1050, 620], [30, 730]], prog(c, .25)), () => { half(30, 30, 1020, 1860, (u, v) => .08 + v * .3); if (T < c + .3) { focus(540, 1050, 430, { n: 60 }); person(540, 1000, 1.25, { e: 'worry', hair: 'long', cloth: 'tone' }); txt('?', 870, 760, 230, { font: FJ(), fill: R_, st: W_, sw: .2, rot: .15 }); } tagkun(220, 420, .85, { price: '$?', e: 'normal' }); txt(L('いくらで売れるか', 'A SMART PRICE'), 690, 250, 110, { font: FJ(), st: W_, sw: .24, max: 640 }); txt(L('だけじゃない', "ISN'T ENOUGH"), 690, 410, 100, { st: W_, sw: .28, max: 600 }); }, { t0: a, from: [0, -800] });
  panel([[30, 770], [1050, 650], [1050, 1890], [30, 1890]], () => { rect(0, 0, X, Y, A); focus(540, 1200, 560, { col: W_, n: 90, w: .026 }); person(850, 1230, 1.1, { e: 'happy', hair: 'long', cloth: 'tone', look: -1 }); tagkun(290, 1220, 1.2, { price: P1, e: 'happy', arm: 'up' });
    g(330, 905, pop(c + .35), -.05, () => { box(-265, -105, 530, 200, { fill: W_, w: 11 }); txt(L('この値段の理由', 'WHY THIS PRICE'), 0, -45, 62, { max: 480 }); for (const q of [15, 55]) ln([[-215, q], [q == 15 ? 215 : 90, q]], 8, { col: '#777' }); }); }, { t0: c, from: [0, 1300], shake: T < c + .45 ? 10 : 0 });
  if (T > c) { txt(L('説明できるか', 'CAN YOU EXPLAIN IT?'), 540, 700, 165, { font: FJ(), fill: R_, st: W_, sw: .16, st2: K, sw2: .26, rot: -.07, max: 990, k: pop(c + .05) }); bubble(860, 960, 160, 90, L(['納得!'], ['I SEE!']), EN ? 84 : 72, { t0: c + .9, tail: [0, 130] }); }
  cap(6, 0, EN ? .45 : .5, L(['大事なのは[いくらで売れるか]', 'だけじゃない'], ['A SMART PRICE', "[ISN'T ENOUGH]"])); cap(6, EN ? .45 : .5, 1, L(['お客さんに', '[説明できるか]です'], ['YOU HAVE TO BE ABLE', 'TO [EXPLAIN] IT']));
}
const SC = [s0, s1, s2, s3, s4, s5, s6];
