// 04 関税の返金：場面。t は場面が始まってからの秒、q(行,割合) はナレーションの行の位置（場面内の秒）
const HOOKB = { ja: ['ぼくの分は？'], en: ["Where's", 'mine?'] };
const TOP = [[34, 34], [1046, 34], [1046, 760], [34, 900]], BOT = [[34, 936], [1046, 796], [1046, 1886], [34, 1886]], FULL = [[34, 34], [1046, 34], [1046, 1886], [34, 1886]];
const HALFT = [[34, 34], [1046, 34], [1046, 880], [34, 800]], HALFB = [[34, 836], [1046, 916], [1046, 1886], [34, 1886]];
const note = (s, y = 1650) => { c.font = '32px MP'; const w = c.measureText(s).width + 40; c.fillStyle = W; c.fillRect(540 - w / 2, y - 27, w, 54); txt(s, 540, y, 32); };

function hook(t, q) { // 会社に札束の雨、客には来ない
  const B = q(0, L(.72, .8));
  panel(TOP, YE, () => { focus(560, 600, 430, 100, W); 
    for (let i = 0; i < 26; i++) { const u = (rnd(i) + t * (.55 + rnd(i * 3) * .4)) % 1; at(60 + rnd(i * 7) * 960, -80 + u * 1000, .85, t * (2 + rnd(i) * 3) + i, () => bill()); }
    at(540, 880, 1.02, 0, () => company({ eye: 'happy', mo: 'grin', aL: [[-150, -200], [-230, -260 + sin(t * 12) * 20], [-250, -390 + sin(t * 12) * 20]], aR: [[150, -200], [230, -260 - sin(t * 12) * 20], [250, -390 - sin(t * 12) * 20]] }));
    for (let i = 0; i < 16; i++) at(90 + i * 62, 830 - (i % 3) * 26 + abs(i - 8) * 3 - i * 6, .9, rnd(i) * 1.2 - .6, () => bill());
    sfx(L('アメリカの会社に', 'US COMPANIES GOT'), L(420, 540), L(125, 112), L(82, 86), 1, -.05); sfx(L('1300億ドル', '$131 BILLION'), 540, L(262, 272), L(142, 172), 1 + .03 * sin(t * 10), -.05, RE, K);
  }, 1);
  panel(BOT, '#d9d7dd', () => { c.fillStyle = tone(.3); c.fillRect(0, 780, X, 1200); const e = c.createRadialGradient(540, 1180, 60, 540, 1180, 420); e.addColorStop(0, '#fff'); e.addColorStop(.6, '#fffd'); e.addColorStop(1, '#fff0'); c.fillStyle = e; c.fillRect(0, 700, X, 1200);
    at(L(330, 330), 1410, 1.05, 0, () => boy({ eye: t > B ? 'tear' : 'shock', mo: t > B ? 'sad' : 'o', sweat: 1, aL: [[-60, -150], [-130, -140], [-185, -190]], aR: [[60, -150], [130, -140], [185, -190]] }));
    curve([[560, 1330], [700, 1300], [800, 1340], [780, 1390], [740, 1360]].map(([x, y]) => [x + sin(t * 2) * 50, y]), 7);
    if (t < B) { sfx(L('お客さんには…？', 'AND YOU...?'), L(755, 740), L(1010, 1000), L(58, 112), 1, -.06, W, K); sfx(L('シーン…', '*silence*'), 790, 1170, L(80, 88), 1, .05, '#8b8592', W); }
    else bubble(HOOKB[LANG], L(785, 760), 1060, pop(t, B), [-190, 100], L(60, 72));
  }, 1); }

function total(t, q) { // 国から会社へ、返金の総額
  const go = q(1, .45), v = floor(1300 * out((t - go * .5) / 1.1) / 10) * 10;
  panel(FULL, W, () => { focus(540, 520, 470, 120, K); at(270, 1290, .95, 0, () => gov({ mo: 'o', aR: [[190, -200], [260, -230], [270, -150 + sin(t * 14) * 40]] })); at(840, 1290, .9, 0, () => company({ eye: 'happy', mo: 'grin', aL: [[-150, -190], [-220, -230], [-215, -300 + sin(t * 14) * 30]] }));
    for (let i = 0; i < 7; i++) { const u = (t * .9 + i / 3) % 1; if (i < 3) at(lerp(420, 740, u), 1080 - sin(u * PI) * 260, .72, u * 6, () => bag()); }
    sfx('返金の総額', 540, 240, 110, pop(t, .05), -.04); sfx(v + '億ドル', 540, 480, 138, pop(t, .3) * (1 + (t > go + .7 ? .04 * sin(t * 12) : 0)), -.04, RE, K); sfx('ドサッ!', 860, 700, 90, pop(t, go + .2, .15), .12, YE, K);
  }, t / .25, [1100, 0], t > go && t < go + .3 ? 9 : 0); }

const WIN = [3, 8, 16, 22, 27, 35, 40, 46, 53, 58, 65];
function survey(t, q) { // 69社のアンケート
  const A = q(2, .02), R = LANG === 'ja' ? q(2, .8) : q(3, .02);
  panel(FULL, PA, () => { c.fillStyle = tone(.16, '#c9c4b5'); c.fillRect(0, 0, X, Y);
    for (let i = 0; i < 69; i++) { const x = 135 + (i % 9) * 101, y = 480 + floor(i / 9) * 118, k = pop(t, A + i * .012, .2), w = WIN.includes(i) && t > R, dim = t > R && !w; if (k <= 0) continue;
      at(x, y - (w ? abs(sin(t * 9 + i)) * 18 : 0), k * (w ? 1.12 : 1), 0, () => { poly([[-36, -44], [36, -44], [36, 44], [-36, 44]], w ? YE : dim ? '#aaa5b0' : W, 7, true, 1); poly([[-41, -50], [41, -50], [41, -40], [-41, -40]], K, 3, true, 1); at(0, -8, .42, 0, () => eyes(34, w ? 'happy' : dim ? 'flat' : 'dot')); at(0, 18, .4, 0, () => mouth(dim ? 'sad' : 'smile')); }); }
    if (t < R) { sfx(L('返金、何に使う？', 'WHERE DID IT GO?'), 540, 200, L(100, 132), pop(t, .1), -.03, YE, K); sfx(L('69社の答え', '69 FIRMS ANSWERED'), 540, 345, L(84, 100), pop(t, A + .4), -.03, W, K); }
    else { sfx(L('還元するのは', 'PRICE CUTS OR REBATES'), 540, 175, L(92, 94), 1, -.03, W, K); sfx(L('11社だけ!', 'ONLY 11'), 540, 318, L(150, 172), pop(t, R, .18), -.04, RE, K); }
    note(L('※使い道を答えた69社の調査（リッチモンド連銀ほか）', '69 firms that described their plans. CFO Survey, Dec 2026'), 1700);
  }, t / .25, [0, 1900], t > R && t < R + .3 ? 10 : 0); }

function doors(t, q, ln) { // お金の行き先
  const N = [[L('貯金', 'CASH'), '43%', q(ln, L(.24, .35))], [L('借金返済', 'DEBT'), '35%', q(ln, L(.5, .62))], [L('値下げ・還元', 'YOU'), '8.5%', q(ln, .92)]], X3 = [205, 540, 875];
  panel(FULL, '#efeaf6', () => { c.fillStyle = tone(.2, '#c4b9d6'); c.fillRect(0, 0, X, 1100); c.fillStyle = '#cfc8b6'; c.fillRect(0, 1100, X, 900); curve([[0, 1100], [540, 1102], [1080, 1100]], 10);
    sfx(L('返金の行き先', 'WHERE IT WENT'), 540, 165, L(118, 150), pop(t, .05), -.03, YE, K);
    N.forEach(([n, p, a], i) => { const x = X3[i]; poly([[x - 118, 520], [x + 118, 520], [x + 118, 1100], [x - 118, 1100]], i < 2 ? K : '#6e6780', 12);
      if (i === 2) { for (let m = 0; m < 4; m++) curve([[x - 118, 520 + m * 45], [x - 118 + m * 32, 520 + m * 32], [x - 118 + m * 45, 520]], 5, W); curve([[x - 118, 520], [x + 10, 650]], 5, W); at(x + 60, 640 + sin(t * 2) * 30, .8, 0, () => { curve([[0, -130], [0, 0]], 4, W); ell(0, 0, 18, 18, K, 5); for (const m of [-1, 1]) curve([[m * 10, 0], [m * 34, -14], [m * 40, 14]], 5); }); }
      else { c.fillStyle = '#fff3b0'; c.globalAlpha = .25 + .12 * sin(t * 8); c.fillRect(x - 108, 530, 216, 562); c.globalAlpha = 1; }
      poly([[x - 150, 400], [x + 150, 400], [x + 150, 505], [x - 150, 505]], W, 10); txt(n, x, 456, L(n.length > 4 ? 45 : n.length > 3 ? 66 : 78, 78)); sfx(p, x, 720, i < 2 ? 124 : 96, pop(t, i < 2 ? a : a - .5), -.06, i < 2 ? YE : W, K, 'Bangers'); });
    for (let i = 0; i < 12; i++) { const d = i % 2, u = (t * .62 + i / 12) % 1, x = lerp(d ? 640 : 90, X3[d], io(u * 1.2)), y = lerp(1400, 1085, u); c.save(); c.globalAlpha = u > .9 ? (1 - u) * 10 : 1; at(x, y, lerp(1, .55, u), 0, () => bill(true, t * 16 + i)); c.restore(); }
    at(895, 1400, .8, 0, () => boy({ eye: 'tear', mo: 'wavy', aL: [[-60, -150], [-130, -200], [-120, -300]], aR: [[60, -150], [130, -200], [120, -300]] }));
    note(L('※69社の平均。残りは設備投資など', 'Average share across 69 firms. The rest: other uses'), 1700);
  }, t / .25, [-1100, 0]); }

function importer(t, q, ln) { // 返金は、関税を払った会社へ
  const B = q(ln, .5);
  panel(HALFT, '#dff0fb', () => { focus(540, 560, 520, 70, W); at(250, 790, .82, 0, () => gov({ aR: [[190, -200], [270, -210], [330, -190 + sin(t * 8) * 10]] })); at(800, 800, .84, 0, () => company({ eye: 'happy', mo: 'grin', aL: [[-150, -200], [-210, -210], [-250, -200 + sin(t * 8) * 10]] }));
    const u = (t * .8) % 1; at(lerp(460, 640, io(u)), 660 - sin(u * PI) * 70, .62, 0, () => bag());
    at(800, 268, pop(t, .5), .06, () => { rr(-190, -84, 380, 150, 8, W, 9); txt(L('関税の領収書', 'TARIFF RECEIPT'), 0, -40, L(50, 42)); sfx(L('支払済', 'PAID'), 10, 28, L(66, 78), 1, -.1, RE, K); });
    sfx(L('払った会社へ', 'PAYERS ONLY!'), L(330, 350), 150, L(88, 96), pop(t, .15), -.05, YE, K);
  }, t / .22, [0, -900]);
  panel(HALFB, '#e6e3ea', () => { c.fillStyle = tone(.24, '#a9a3b3'); c.fillRect(0, 800, X, 1200); at(320, 1420, 1.0, 0, () => boy({ eye: t > B ? 'shock' : 'dot', mo: t > B ? 'o' : 'smile', sweat: t > B, aR: [[60, -150], [130, -170], [170, -250]] }));
    for (const x of [90, 560]) { rr(x - 12, 1180, 24, 230, 8, '#999', 8); ell(x, 1175, 22, 22, YE, 8); } curve([[90, 1230], [325, 1310 + sin(t * 3) * 6], [560, 1230]], 20); curve([[90, 1230], [325, 1310 + sin(t * 3) * 6], [560, 1230]], 9, RE);
    bubble(L(['え、ぼくじゃ', 'ないの!?'], ['Wait...', 'not me?!']), 770, 1080, pop(t, B), [-205, 80], L(50, 60), true);
  }, (t - .12) / .22, [0, 1200]); }

function norush(t, q) { // 売れているうちは急いで下げない
  const B = q(5, L(.6, .46));
  panel(HALFT, YE, () => { c.fillStyle = tone(.2, '#e8b400'); c.fillRect(0, 0, X, 900); for (let i = 0; i < 5; i++) { const u = (t * .28 + i / 5) % 1, x = lerp(-140, 1200, u); at(x, 800, .74, 0, () => { boy({ eye: 'happy', mo: i % 2 ? 'grin' : 'smile', col: ['#3b82c4', RE, '#3f9e6b', '#8a5bb5', '#f08a2c'][i], hair: [K, '#7a4a2a', '#4a4458', '#b5651d', K][i], aR: [[60, -150], [100, -110], [110, -100]] }); }); at(x + 82, 770, .8, 0, () => { rr(-50, -90, 100, 100, 6, W, 8); curve([[-24, -90], [0, -130], [24, -90]], 7); txt('$', 0, -38, 56, RE); }); }
    const kk = floor(t * 2.2); sfx(L('売れてる!', 'STILL SELLING!'), 540, 180, L(130, 140), pop(t, .1), -.05, W, K); sfx(L('チャリン♪'.slice(0, 4), 'KA-CHING!'), 250 + (kk % 3) * 280, 370, 74, pop((t * 2.2) % 1, 0, .3), .08, RE, K);
  }, t / .22, [1100, 0]);
  panel(HALFB, '#d8f0e2', () => { c.fillStyle = tone(.18, '#9accb0'); c.fillRect(0, 800, X, 1200); 
    at(330, 1290, 1, 0, () => { poly([[-250, -40], [260, -40], [260, 20], [-250, 20]], RE, 10); curve([[-210, 20], [-220, 80]], 16); curve([[220, 20], [230, 80]], 16); at(190, -80, .82, -PI / 2 + .12, () => company({ eye: 'flat', mo: 'smile', aL: [[-150, -240], [-215, -320], [-150, -400]] })); });
    bubble(L(['急いで下げなくて', 'いいか〜'], ['No rush to', 'cut prices...']), 710, 1060, pop(t, B), [-190, 130], L(56, 64));
  }, (t - .12) / .22, [-1100, 0]); }

function rocket(t, q) { // 上がるのは速い、下がるのは遅い
  const U = q(6, L(.2, .1)), F = q(6, L(.58, .52)), Z = q(6, 1);
  panel([[34, 34], [560, 34], [500, 1886], [34, 1886]], '#ffe27a', () => { speed('v', 34, W, 34, 560); const u = t - U, y = 1180 - (u > 0 ? (u * 2.2) ** 2 * 260 : 0) , yy = u > .9 ? 520 + sin(t * 11) * 14 : max(520, y);
    for (let i = 0; i < 9; i++) { const a = (t * 3 + i / 9) % 1; ell(265 + (rnd(i) - .5) * 130 * (1 + a), yy + 170 + a * 420, 28 + a * 60, 28 + a * 60, a < .3 ? YE : W, 7); }
    at(265, yy, 1.05, 0, () => { poly([[-90, 60], [-150, 160], [-80, 140]], RE, 9); poly([[90, 60], [150, 160], [80, 140]], RE, 9); poly([[-90, 140], [-96, -60], [0, -250], [96, -60], [90, 140]], W, 11); poly([[-62, -128], [0, -250], [62, -128]], RE, 9); txt('$', 0, -60, 86, RE); at(0, 34, .9, 0, () => eyes(38, 'happy')); at(0, 78, .8, 0, () => mouth('grin')); });
    sfx(L('値上げ', 'PRICES UP'), 275, 170, L(112, 104), pop(t, .1), -.06, RE, K); if (u > 0 && t < Z - .75) sfx(L('ゴォォ!', 'WHOOSH!'), 280, 1010, 100, pop(t, U), -.15, YE, K);
  }, t / .2, [0, 1900]);
  panel([[600, 34], [1046, 34], [1046, 1886], [540, 1886]], '#d5e6f5', () => { c.fillStyle = tone(.18, '#a8c4dc'); c.fillRect(500, 0, 600, Y); const u = max(0, t - F + .3), y = 420 + u * 95, r = sin(u * 2.4) * .35;
    at(810 + sin(u * 2.4) * 75, y, .95, r, () => { curve([[-30, -70], [-70, -190], [10, -290]], 9); poly([[-30, -70], [-120, -170], [-90, -270], [30, -330], [40, -210], [-10, -100]], W, 9); curve([[-28, -76], [-34, -190], [24, -318]], 7); for (let i = 0; i < 4; i++) curve([[-32, -110 - i * 45], [-84, -160 - i * 34]], 5); pricetag('$', 'flat'); });
    at(810, 1405, .82, 0, () => boy({ eye: 'dot', mo: 'wavy', sweat: 1, aL: [[-60, -150], [-130, -200], [-120, -330]], aR: [[60, -150], [130, -200], [120, -330]] }));
    sfx(L('値下げ', 'DOWN'), 820, 170, L(112, 122), pop(t, F - .3), .05, '#5aa7e6', K); if (u > .2 && t < Z - .75) sfx(L('ふわ…', 'float...'), 900, 860, 72, pop(t, F), .1, W, '#5d86a8');
  }, (t - .1) / .2, [0, -1900]);
  if (t > Z - .75) { sfx(L('価格の硬直性', 'ROCKETS & FEATHERS'), 540, 900, L(128, 122), pop(t, Z - .75), -.04, YE, K); } }

const SC = LANG_ => LANG_ === 'ja' ? [[0, hook], [1, total], [2, survey], [3, doors], [4, importer], [5, norush], [6, rocket]] : [[0, hook], [1, importer], [2, survey], [4, doors], [5, norush], [6, rocket]];
const CAPS = { ja: [[0, 0, .7, ['会社に[巨額の関税]が', '返ってきました']], [0, .72, 1.03, ['でも、値段は', '[ほとんど下がらない]']], [1, 0, 1.08, ['返金の総額は', '[およそ1300億ドル]']], [2, 0, .46, ['使い道を答えた', '[69社]のうち']], [2, .46, .78, ['お客さんに', '[還元する]のは']], [2, .78, 1.05, ['[11社だけ]']], [3, 0, 1.08, ['多くは、[貯金]や', '[借金の返済]に']], [4, 0, .4, ['返金を受け取るのは']], [4, .4, 1.06, ['[関税を払った会社]', 'だから']], [5, 0, .58, ['今の値段で', '[売れるなら]']], [5, .58, 1.06, ['急いで下げる', '[理由がない]']], [6, 0, .56, ['値段は、上がる', 'ときは[速く]']], [6, .56, 1.12, ['下がるときは', '[遅い]んです']]],
  en: [[0, 0, .8, ['[$131 billion] in', 'tariff refunds']], [0, .8, 1.06, ['Where is [yours]?']], [1, 0, 1.1, ['Refunds go to firms', 'that [paid tariffs]']], [2, 0, 1.1, ['[69 firms] shared', 'what they did']], [3, 0, 1.1, ['Only 11: [price cuts]', 'or [rebates]']], [4, 0, 1.1, ['Most went to', '[cash] and [debt]']], [5, 0, .46, ['If shoppers', '[keep paying]...']], [5, .46, 1.08, ['little rush to', '[cut prices]']], [6, 0, .52, ['Prices rise', 'like [rockets]']], [6, .52, 1.2, ['and fall', 'like [feathers]']]] };
let base = 0;
function render(t, TL) { // 1コマ描く。最後の0.25秒は最初のコマが滑りこんでループする
  const z = TL.end - t; draw1(t, TL); if (z < .25) { base = clamp(z / .25) ** 2 * 1150; draw1(0, TL); base = 0; } }
function draw1(t, TL) {
  T = t; boil = floor(t * 8); seed = 1; c.setTransform(1, 0, 0, 1, base, 0); c.lineJoin = c.lineCap = 'round'; c.globalAlpha = 1; c.fillStyle = PA; c.fillRect(0, 0, X, Y);
  const S = TL.start, D = TL.dur, sc = SC(LANG), st = i => i ? S[sc[i][0]] - .14 : 0; let i = 0; while (i + 1 < sc.length && t >= st(i + 1)) i++;
  const run = (n, tt) => { const [l, f] = sc[n], o = st(n); f(tt - o, (ln, k) => S[ln] + D[ln] * k - o, l); };
  if (i && t < st(i) + .36) { run(i - 1, st(i)); seed = 1; } run(i, t);
  for (const [ln, a, b, l] of CAPS[LANG]) { const s = S[ln] + D[ln] * a, e = S[ln] + D[ln] * b; if (t >= s - (ln || a ? .02 : 9) && t < e) caption(l, ln || a ? out((t - s + .02) / .12) : 1); } }
