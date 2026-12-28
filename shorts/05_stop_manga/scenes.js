// 05 年末年始、わざと止める会社
function lever(k, x, y) { at(x, y, 1, 0, () => { rr(-70, -120, 140, 240, 16, '#cfcad8', 10); const a = 0, e = [0, lerp(-150, 150, k)]; curve([[0, 0], [30, e[1] * .6], [50, e[1]]], 30); curve([[0, 0], [30, e[1] * .6], [50, e[1]]], 14, '#aaa'); ell(50, e[1], 36, 36, RE, 9); }); return [x + 50, y + lerp(-150, 150, k)]; }
function hook(t, q) {
  const P = q(0, L(.36, .3)), k = io((t - P) / .14), off = t > P + .12;
  panel(TOP, off ? '#4b4559' : YE, () => { focus(620, 600, 420, 90, off ? '#38324a' : W); at(800, 900, 1.05, 0, () => server({ on: !off, eye: off ? 'shock' : 'happy', mo: off ? 'o' : 'grin' })); lever(k, 480, 640);
    at(210, 905, .95, 0, () => company({ eye: off ? 'flat' : 'dot', mo: 'smile', aR: [[150, -200], [240, lerp(-330, -140, k)], [330, lerp(-435, -118, k)]] }));
    if (!off) { sfx(L('わざと', 'ON PURPOSE:'), L(300, 540), L(125, 100), L(104, 100), 1, -.05); sfx(L('止める!?', 'SHUT DOWN?!'), 540, L(275, 262), L(158, 168), 1 + .03 * sin(t * 10), -.05, RE, K); }
    else sfx(L('バチン!', 'CLICK!'), 540, 215, 190, pop(t, P + .1, .15), -.08, YE, K);
  }, 1, [0, 0], t > P && t < P + .35 ? 12 : 0);
  panel(BOT, off ? '#a29dae' : '#d5ecfa', () => { c.fillStyle = tone(.28, off ? '#6d6780' : '#a9cfe6'); c.fillRect(0, 700, X, 1300); at(300, 1405, .98, 0, () => boy({ eye: 'shock', mo: 'o', sweat: 1, aL: [[-60, -150], [-140, -200], [-150, -300]], aR: [[60, -150], [140, -200], [150, -300]] }));
    bubble(off ? L(['自分で', '止めた!?'], ['They did it', 'themselves?!']) : L(['え、なんで?'], ['Wait, why?']), 755, 1090, off ? pop(t, P + .3) : 1, [-200, 70], L(60, off ? 46 : 60), off); }, 1); }
function notbroken(t, q) {
  const A = q(1, L(.12, .15)), B = q(1, L(.42, .62));
  panel(HALFT, '#dff0fb', () => { c.fillStyle = tone(.2, '#a9cfe6'); c.fillRect(0, 0, X, 900); at(300, 790, .98, .06 * sin(t * 20) * (t < A + .4), () => server({ eye: 'flat', mo: 'sad' })); for (let i = 0; i < 3; i++) ell(210 + i * 80 + sin(t * 3 + i) * 20, 290 - ((t * 60 + i * 40) % 90), 34, 30, '#bbb', 7);
    sfx(L('故障?', 'BROKEN?'), 740, 300, 130, pop(t, .05), .05, W, K); at(300, 560, 1, 0, () => cross(pop(t, A + .45), 1.7)); sfx(L('ちがう!', 'NOPE!'), 750, 560, 140, pop(t, A + .5), -.08, RE, K); }, t / .22, [-1100, 0]);
  panel(HALFB, '#fdeedd', () => { c.fillStyle = tone(.2, '#ecc79c'); c.fillRect(0, 800, X, 1200); rr(500, 1000, 460, 360, 14, W, 11); const g = [[540, 1050], [650, 1130], [740, 1110], [840, 1240], [920, 1320]]; curve(g, 16, RE); poly([[890, 1318], [940, 1345], [936, 1288]], RE, 6);
    sfx(L('赤字?', 'LOSING MONEY?'), L(270, 300), L(1040, 960), L(130, 84), pop(t, B - .5), -.05, W, K); at(730, 1180, 1, 0, () => cross(pop(t, B + .25), 1.6)); sfx(L('ちがう!', 'NOPE!'), 270, 1240, 125, pop(t, B + .3), -.08, RE, K); }, (t - .1) / .22, [1100, 0]); }
function attack(t, q) {
  panel(FULL, '#1a1326', () => { focus(540, 820, 430, 110, '#4a3a6e'); at(540, 1370, 1.75, 0, () => hacker({ aL: [[-110, -160], [-190, -130], [-150, -30 + sin(t * 25) * 10]], aR: [[110, -160], [190, -130], [150, -30 - sin(t * 25) * 10]] }));
    for (let i = 0; i < 12; i++) txt('01'[floor(rnd(i + boil) * 2)], 80 + rnd(i) * 920, 480 + ((rnd(i * 3) + t * .5) % 1) * 880, 50, '#7d5bd0');
    sfx(L('サイバー', 'CYBER'), 540, L(190, 190), L(150, 190), pop(t, .3), -.05, W, K); sfx(L('攻撃!', 'ATTACKS!'), 540, 375, L(190, 190), pop(t, .55), -.05, RE, K); }, t / .2, [0, -1900], t > .55 && t < .85 ? 14 : 0); }
function office(t, q) {
  const Z = q(3, L(.55, .6));
  panel(HALFT, '#fbeee0', () => { c.fillStyle = tone(.18, '#e6c9a6'); c.fillRect(0, 0, X, 620); c.fillStyle = '#d6c7b0'; c.fillRect(0, 640, X, 300); curve([[0, 640], [540, 640], [1080, 640]], 9); rr(90, 180, 260, 260, 12, W, 10); rr(90, 180, 260, 66, 12, RE, 10); txt(L('お正月', 'HOLIDAYS'), 220, 215, L(44, 40), W); txt('1/1', 220, 350, 100);
    for (const x of [470, 740]) { rr(x, 560, 230, 30, 6, '#b98b5a', 9); curve([[x + 24, 590], [x + 24, 720]], 12); curve([[x + 206, 590], [x + 206, 720]], 12); rr(x + 60, 440, 110, 82, 8, '#3a3644', 8); curve([[x + 115, 522], [x + 115, 556]], 12); }
    curve([[720, 300], [800, 280], [860, 310]], 6, '#999'); sfx(L('だれもいない…', 'NOBODY HERE...'), 710, 190, L(78, 100), pop(t, .15), -.03, W, '#7b7386'); ell(400, 745, 60, 30, W, 8); ell(400, 705, 42, 24, W, 8); ell(400, 672, 20, 18, '#f08a2c', 7); }, t / .22, [0, -900]);
  panel(HALFB, '#2d2640', () => { c.fillStyle = tone(.22, '#4b4068'); c.fillRect(0, 800, X, 1200); at(800, 1400, .92, .05, () => boy({ eye: 'dot', mo: 'o', col: '#3b82c4' })); c.save(); at(800, 1142, .92, 0, () => { for (const m of [-1, 1]) { ell(m * 57, 0, 34, 40, '#ffe9d6', 0); curve([[m * 57 - 26, 0], [m * 57, 16], [m * 57 + 26, 0]], 10); } }); c.restore();
    for (let i = 0; i < 3; i++) { const u = (t * .5 + i / 3) % 1; sfx('Z', 920 + u * 60, 1080 - u * 130, 50 + u * 50, 1, .2, W, K, 'Bangers'); }
    const x = lerp(-180, 330, out((t - .5) / (Z + .8))); at(x, 1400, .95, 0, () => hacker()); sfx(L('ソロリ…', 'sneak...'), 330, 980, 84, pop(t, .9), -.08, '#c9b6ff', K); if (t > Z) sfx(L('気づかない!', 'TOO LATE!'), 600, 1315, L(96, 120), pop(t, Z), -.05, RE, K);
  }, (t - .12) / .22, [0, 1200]);
  note(L('※年末の報道と、国の注意喚起をもとに作成', 'Based on Dec 2026 news reports and government guidance'), 1690); }
function shut(t, q) {
  const C = q(4, L(.62, .42)), k = clamp((t - C) / .12), hit = t > C + .12;
  panel(FULL, hit ? '#cfe6f5' : '#e9e2f5', () => { c.fillStyle = tone(.2, '#a99fc4'); c.fillRect(0, 0, X, Y); c.fillStyle = '#b8b0c8'; c.fillRect(0, 1330, X, 700); curve([[0, 1330], [540, 1330], [1080, 1330]], 10);
    rr(560, 470, 420, 860, 10, '#4b4559', 14); if (!hit) { c.fillStyle = '#ffe9a0'; c.fillRect(570, 480, 400, 846); at(770, 1320, .95, 0, () => server({ eye: 'dot' })); }
    c.save(); c.beginPath(); c.rect(568, 478, 404, 848); c.clip(); const h = k * 850; c.fillStyle = '#d9d5e2'; c.fillRect(568, 478, 404, h); for (let y = 478 + h; y > 478; y -= 62) curve([[568, y], [770, y], [972, y]], 8); c.restore();
    if (hit) at(770, 860, pop(t, C + .1), -.06, () => { rr(-165, -95, 330, 190, 14, W, 11); txt(L('お休み中', 'CLOSED'), 0, -28, L(66, 72)); txt(L('また来年!', 'See you soon!'), 0, 44, L(44, 38), RE); });
    const u = hit ? out((t - C - .12) / .35) : 0; at(lerp(lerp(120, 380, clamp(t / C)), 250, u), 1375, 1.02, hit ? -.22 * u : .08, () => hacker({ eye: hit ? 'shock' : 'x', aR: [[110, -160], [180, -190], [230, -200]] }));
    if (hit) { sfx(L('ガシャン!', 'SLAM!'), 540, 240, L(170, 230), pop(t, C + .1, .15), -.06, YE, K); bubble(L(['入れない…'], ["Can't get in!"]), 285, 690, pop(t, C + .5), [-10, 130], 48); } else sfx(L('狙われる前に', 'BEFORE THEY COME'), 540, 240, L(128, 136), pop(t, .1), -.04, W, K);
  }, t / .22, [1100, 0], hit && t < C + .4 ? 14 : 0); }
function scale(t, q) {
  const A = q(5, L(.06, .1)), B = q(5, L(.4, .6)), a = lerp(lerp(0, -.12, out((t - A) / .3)), .26, pop(t, B + .15, .4)), cx = 540, cy = 640, r = 290;
  panel(FULL, '#fff7dc', () => { focus(540, 760, 560, 80, '#ffe48a'); sfx(L('どっちの損が大きい?', 'WHICH COSTS MORE?'), 540, 190, L(92, 116), pop(t, .05), -.03, W, K); poly([[510, 640], [570, 640], [590, 1330], [490, 1330]], '#8d8794', 11); poly([[380, 1330], [700, 1330], [730, 1375], [350, 1375]], '#555', 11);
    const l = [cx - cos(a) * r, cy - sin(a) * r], g = [cx + cos(a) * r, cy + sin(a) * r]; curve([l, [cx, cy], g], 34); curve([l, [cx, cy], g], 16, YE); ell(cx, cy, 34, 34, RE, 10);
    for (const [p, w] of [[l, 150], [g, 165]]) { curve([p, [p[0] - w, p[1] + 300]], 7); curve([p, [p[0] + w, p[1] + 300]], 7); c.beginPath(); c.moveTo(p[0] - w, p[1] + 300); c.quadraticCurveTo(p[0], p[1] + 400, p[0] + w, p[1] + 300); c.closePath(); c.fillStyle = W; c.fill(); c.lineWidth = 10; c.strokeStyle = K; c.stroke(); }
    at(l[0], l[1] + 306, pop(t, A) * .72, 0, () => bag('')); at(l[0], l[1] + 268, pop(t, A), 0, () => clock(t * .6, 30));
    if (t > B) { const y = g[1] + 306, d = (1 - clamp((t - B) / .16)) * 700; at(g[0], y - d, 1.3, 0, () => bag(L('秘', 'ID'))); }
    sfx(L('数日止める', 'DAYS OFFLINE'), l[0] + 10, l[1] + 440, L(62, 66), pop(t, A + .1), -.04, W, K); sfx(L('情報を盗まれる', 'STOLEN DATA'), min(g[0], 800), g[1] + 440, L(60, 88), pop(t, B + .2), -.04, RE, K); if (t > B + .15) sfx(L('ドーン!', 'BOOM!'), 280, 1180 - 60, 110, pop(t, B + .15, .15), -.12, YE, K);
  }, t / .22, [-1100, 0], t > B + .15 && t < B + .45 ? 14 : 0); }
function brave(t, q) {
  const Z = q(6, 1);
  panel(FULL, '#ff9d5c', () => { const sy = 900 - out(t / 1.6) * 180; focus(540, sy, 300, 60, '#ffd08a'); ell(540, sy, 260, 260, YE, 12); poly([[0, 1100], [260, 930], [480, 1060], [760, 900], [1080, 1080], [1080, 1900], [0, 1900]], '#5a7fb5', 11); c.fillStyle = '#e9f0f7'; c.fillRect(0, 1240, X, 700); curve([[0, 1240], [540, 1236], [1080, 1240]], 10);
    c.save(); c.translate(390, 1375); poly([[-120, -420], [130, -420], [260 + sin(t * 6) * 24, -90], [-260 + sin(t * 6 + 1) * 24, -90]], RE, 11); c.restore(); at(390, 1385, 1.08, 0, () => company({ eye: 'dot', mo: 'grin', aL: [[-150, -200], [-225, -190], [-160, -110]], aR: [[150, -200], [225, -190], [160, -110]] })); at(840, 1385, .82, 0, () => server({ on: false, zz: 1 }));
    for (let i = 0; i < 2; i++) { const u = (t * .5 + i / 2) % 1; sfx('Z', 930 + u * 50, 1000 - u * 110, 50 + u * 40, 1, .2, W, K, 'Bangers'); }
    sfx(L('止める勇気', 'KNOW WHEN TO STOP'), 540, 210, L(150, 124), pop(t, .1), -.05, W, K); if (t > Z - .9) sfx(L('リスク管理', 'RISK MANAGEMENT'), 540, 410, L(150, 136), pop(t, Z - .9), -.05, YE, K);
  }, t / .22, [0, 1900]); }
const SC = () => [[0, hook], [1, notbroken], [2, attack], [3, office], [4, shut], [5, scale], [6, brave]];
const CAPS = { ja: [[0, 0, .37, ['この年末年始、', '[わざと]']], [0, .37, 1.06, ['サービスを[止める]', '会社が増えています']], [1, 0, .42, ['[壊れた]わけでも']], [1, .42, 1.06, ['[もうからない]', 'わけでもない']], [2, 0, 1.1, ['理由は', '[サイバー攻撃]']], [3, 0, .57, ['お正月は、会社に', '[人が少なく]']], [3, .57, 1.05, ['気づくのも直すのも', '[遅れやすい]']], [4, 0, .52, ['だから', '[狙われる前]に']], [4, .52, 1.08, ['[自分で]スイッチを', '切るんです']], [5, 0, .32, ['数日[止める損]より']], [5, .32, .7, ['情報を[盗まれる損]', 'のほうが']], [5, .7, 1.05, ['ずっと[大きく]', 'なりかねない']], [6, 0, .42, ['[止める勇気]も']], [6, .42, 1.15, ['立派な', '[経営判断]です']]],
  en: [[0, 0, .84, ['Companies in Japan are', '[shutting down] services']], [0, .84, 1.05, ['[On purpose.]']], [1, 0, 1.1, ['Nothing is broken,', '[business is fine]']], [2, 0, 1.2, ['The reason?', '[Cyberattacks]']], [3, 0, .5, ['Over the holidays,', 'offices are [empty]']], [3, .5, 1.05, ['Attacks are spotted', 'and [fixed late]']], [4, 0, .42, ['So they', '[pull the plug]']], [4, .42, 1.1, ['before anyone can', '[break in]']], [5, 0, .5, ['A few [days offline]']], [5, .5, 1.08, ['can cost far less', 'than [stolen data]']], [6, 0, .45, ['The [smartest move]']], [6, .45, 1.2, ['is knowing', '[when to stop]']]] };
