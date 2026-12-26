// こどもNISA：赤ちゃんが投資家デビュー → 税金のはさみ → 枠 → 18年の積み立て → 時間が武器
const S = T.start, END = T.end, g = (i, j, e = 0) => T.seg[i][j][e], Lk = i => S[i] - .22;
const RED = "#F0334B", YEL = "#FFC72C", MINT = "#19C39A", SKY = "#58C4F6", CREAM = "#FFF1D6", NAVY = "#1F2A5C", CORAL = "#FF6F59";
const cum = m => { let v = 0; for (let i = 0; i < m; i++) v = (v + 5000) * (1 + .03 / 12); return v; }, V143 = 143;
function floor(c, y = 1330) { ctx.fillStyle = c; ctx.fillRect(-300, y, X + 600, 900); ctx.fillStyle = INK; ctx.fillRect(-300, y - 5, X + 600, 10); }

function s0(t) {
  bg(YEL); rays(540, 980, "#FFB400", t); floor(CORAL, 1300);
  const a = g(0, 1), b = g(0, 1) + 1.05, sq = shake(t, .3, .3, 10);
  ctx.translate(sq, 0);
  const k = 1 + .02 * Math.sin(t * 5);
  at(540, 300, k, -.03, () => { tx("0歳で", 0, 12, 150, INK, 24); tx("0歳で", 0, 0, 150, WHITE, 24); });
  at(540, 480, k, -.03, () => { tx("投資家デビュー!?", 0, 12, 118, INK, 22); tx("投資家デビュー!?", 0, 0, 118, "#FFE75A", 24); });
  shadow(540, 1300, 270, 26);
  kid(550 + Math.sin(t * 2.2) * 26, 1300, 1.62, t, 0, { m: t > b ? "open" : "smile", tie: Math.max(.001, .9 * (t < 0 ? 0 : pop(t, .28))) });
  pill("投資家", 290, 1085, 78, t, .32, RED, WHITE, -.12); burst(290, 1085, t, .34, WHITE, 12, 260);
  if (t > b) { const z = spring(t, b, 2, 7); at(210, 760, z, -.1 + Math.sin(t * 5) * .04, () => { card(0, 0, 1, 0, 300, 190, WHITE, () => { rr(-150, -95, 300, 56, 26, MINT); tx("口座", 0, -66, 38, WHITE); tx("NISA", 0, 28, 92, NAVY); }); }); burst(210, 760, t, b, WHITE); }
}
function s1(t) {
  bg(MINT); dots("#2FD3AB", t); const a = g(1, 0), b = g(1, 1);
  shadow(540, 1300, 260); kid(520, 1300, 1.02, t, 0, { m: "open", tie: .9 });
  kin("こども", 540, 420, 250, t, a - .05, "#FFE75A", 26, INK, .08); kin("NISA", 540, 690, 290, t, b - .02, WHITE, 28, INK, .07);
  burst(540, 690, t, b + .1, "#FFE75A", 16, 520); pill("2027年1月スタート", 540, 235, 58, t, b + .45, RED);
}
function scissors(x, y, s, r, open) { at(x, y, s, r, () => { for (const d of [-1, 1]) at(0, 0, 1, d * open, () => { pa([[0, -22 * d], [-330, -4 * d], [-350, 8 * d], [0, 26 * d]], "#D7DDE8", INK, 11); el(120, 50 * d, 84, 52, null, INK, 58, .38 * d); el(120, 50 * d, 84, 52, null, RED, 36, .38 * d); }); ci(0, 0, 18, "#8E98AA", INK, 8); }); }
function shield(x, y, s, r, l) { at(x, y, s, r, () => { const p = o => { ctx.beginPath(); ctx.moveTo(0, -210 - o); ctx.quadraticCurveTo(110, -150 - o, 190 + o, -160 - o); ctx.quadraticCurveTo(214 + o, 90, 0, 226 + o); ctx.quadraticCurveTo(-214 - o, 90, -190 - o, -160 - o); ctx.quadraticCurveTo(-110, -150 - o, 0, -210 - o); }; p(16); ctx.fillStyle = INK; ctx.fill(); p(0); ctx.fillStyle = MINT; ctx.fill(); ctx.save(); ctx.clip(); ctx.fillStyle = "rgba(255,255,255,.22)"; ctx.fillRect(-240, -260, 240, 540); ctx.restore(); tx(l, 0, 0, 110, WHITE, 12); }); }
function s2(t) {
  const a = g(2, 0), c = g(2, 1), d = g(2, 1) + 1.1, e = g(2, 2) - .06, back = e + .42;
  bg(t > e ? lerpc("#FFE1DC", "#D8F8EC", pr(t, e, .25)) : "#FFE1DC"); dots(t > e ? "#C2F0E0" : "#FFD0C9", t, 110, 12);
  ctx.translate(shake(t, d, .3, 20) + shake(t, e + .16, .35, 26), 0);
  // 利益 = 5枚のブロック。右端の1枚(20%)が切られる
  const y = 830, w = 165; pill("投資の利益", 340, 600, 66, t, a, NAVY);
  const cut = pr(t, d, .5), ret = eo(pr(t, back, .4));
  for (let i = 0; i < 5; i++) { const k = pop(t, a + .1 + i * .07); let x = 540 + (i - 2) * w, yy = y, r = 0; if (i === 4) { const q = cut * (1 - ret); x += q * 40; yy += (q * q * 330); r = q * .7; }
    at(x, yy, k, r, () => { rr(-w / 2 + 5, -95, w - 10, 190, 26, INK); rr(-w / 2 + 5, -102, w - 10, 186, 26, i === 4 && cut > 0 && ret < .5 ? "#FF8D84" : YEL, INK, 9); face(0, -10, .95, t, i === 4 && cut > 0 && ret < .5 ? "sad" : (t > back ? "open" : t > c + .3 ? "o" : "smile"), .5, i * .3); }); }
  const come = eo(pr(t, c - .05, .55)), fly = eo(pr(t, e + .16, .6));
  const op = t < d - .12 ? .3 + .06 * Math.sin(t * 16) : lerp(.3, .02, pr(t, d - .12, .12)) + .25 * pr(t, d + .2, .3);
  if (come > 0 && fly < 1) scissors(lerp(1500, 925, come) + fly * 1000, lerp(300, 480, come) - fly * 700, 1.05, -1.18 + fly * 6, op);
  if (t > c) alpha(1 - pr(t, e, .15), () => pill("税金 約20%", 330, 1130, 88, t, c + .32, RED, WHITE, -.05));
  if (t > e) { const k = eo(pr(t, e, .2)); shield(830, lerp(-300, 470, k), .98, Math.sin(t * 3) * .03, "NISA"); burst(830, 470, t, e + .16, MINT, 14, 420); }
  if (t > e + .5) { const z = pop(t, e + .5); at(540, 1160, z, -.05, () => { tx("税金 0円", 0, 12, 170, INK, 26); tx("税金 0円", 0, 0, 170, MINT, 26, WHITE); }); }
}
function lerpc(a, b, k) { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), p = h(a), q = h(b); return `rgb(${p.map((v, i) => Math.round(lerp(v, q[i], k)))})`; }
function s3(t) {
  bg(SKY); dots("#74D0FA", t); const b = g(3, 1), c = g(3, 2), k = eio(pr(t, c - .15, .45));
  if (k < 1) at(540, 580, (1 - k * .8) * Math.max(.001, pop(t, S[3])), 0, () => { card(0, 0, 1, Math.sin(t * 2.5) * .02, 640, 620, WHITE, () => { ctx.save(); ctx.beginPath(); ctx.roundRect(-320, -310, 640, 160, 34); ctx.clip(); ctx.fillStyle = RED; ctx.fillRect(-320, -310, 640, 160); ctx.restore(); tx("1年に", 0, -226, 96, WHITE);
    const n = Math.round(60 * eo(pr(t, b, .8))); tx(n + "万円", 0, -6, 170, NAVY); tx("まで", 0, 150, 84, INK); }); for (const d of [-190, 190]) rr(d - 18, -360, 36, 110, 18, "#8E98AA", INK, 9); });
  if (t > c - .1) { const u = c + .1; for (let i = 0; i < 10; i++) { const a = u + i * .06, z = pop(t, a), x = 540 + (i % 5 - 2) * 190, y = 620 + (i > 4 ? 200 : 0); if (z > 0) card(x, y, z, 0, 168, 170, WHITE, () => { rr(-84, -85, 168, 44, 24, RED); tx("60万", 0, 18, 62, NAVY); }); }
    const n = Math.min(10, Math.max(0, Math.floor((t - u) / .06) + 1)) * 60; const z = 1 + .2 * (1 - pr(t, u + .6, .3)); if (t > u) at(540, 400, z, 0, () => { tx("全部で " + n + "万円", 0, 12, 116, INK, 22); tx("全部で " + n + "万円", 0, 0, 116, "#FFE75A", 24); }); }
  shadow(540, 1330, 230); kid(530, 1330, .82, t, 0, { m: t > c ? "open" : "smile", tie: .9, still: false });
  note("※18歳までは引き出しに制限があります", t, S[3] + .5, S[4] - .25);
}
// 積み立ての場面：t から月数を出す
const M0 = () => g(4, 0) + .25, M1 = () => g(4, 0, 1) + .1;
function world(t) { const k = pr(t, M0(), M1() - M0()); return k * 216; }
function s4(t) {
  const mo = world(t), age = mo / 12, k = mo / 216; bg(lerpc("#FFB65C", "#7A5BE0", k)); 
  for (let i = 0; i < 3; i++) { const q = (t * .9 + i / 3) % 1; }
  // 流れる年の帯（時間の速さ）
  const off = -age * 260; for (let i = 0; i <= 22; i++) { const x = 330 + i * 260 + off; if (x < -200 || x > 1280) continue; ctx.fillStyle = "rgba(255,255,255,.16)"; ctx.fillRect(x - 4, 0, 8, 1330); }
  floor(lerpc("#F0803C", "#4A35A8", k)); for (let i = 0; i <= 26; i++) { const x = 330 + i * 260 + off; if (x > -200 && x < 1280) { rr(x - 6, 1330, 12, 40, 6, WHITE); tx(i <= 18 ? i + "歳" : "", x, 1405, 46, WHITE, 8); } }
  // コインの塔
  const n = Math.round(1 + k * 27), h = 27.4; ctx.save(); shadow(780, 1330, 150); stack(780, 1328, n, 112, t);
  for (let i = 0; i < 4; i++) { const q = (t * 4 + i / 4) % 1; if (k > 0 && k < 1) coin(780, lerp(300, 1328 - n * 40, ei(q)), 58, t, { spin: q * 9 }); } ctx.restore();
  const say = 1 - k; const ag = age < 3 ? 0 : age;
  const bump = age > 3 ? spring(t, M0() + (M1() - M0()) * 3 / 18, 3, 9) : 1, bu2 = age > 12 ? spring(t, M0() + (M1() - M0()) * 12 / 18, 3, 9) : 1;
  shadow(330, 1330, 150); kid(330, 1330, (age < 3 ? .92 : 1.12) * (.8 + .2 * Math.min(bump, bu2)), t * 1.3, ag, { m: "open", cheer: k >= 1, tie: 0, look: .6 });
  pill("毎月 5,000円", 330, 250, 66, t, S[4], RED); 
  if (t > M0()) pill(Math.floor(age) + "歳", 330, 640, 84, t, M0(), WHITE, INK);
  const d = g(4, 1); if (t > d) { const z = spring(t, d + .1, 2, 7); at(500, 455, z, -.03, () => { tx("元手 108万円", 0, 12, 142, INK, 26); tx("元手 108万円", 0, 0, 142, "#FFE75A", 26); }); burst(540, 430, t, d + .1, WHITE, 16, 520); }
}
// 試算のグラフ（年3%・毎月5000円）。実際の計算値で描く
const GX = m => 130 + m / 216 * 740, GY = v => 1230 - v / 1430000 * 580;
function chart(t, k, wob = 0) {
  const n = 216 * k, W1 = m => wob ? cum(m) * (1 - wob * .5 * cl((m - 120) / 50) * (1 - .3 * Math.sin(m / 9))) : cum(m);
  const top = [], base = []; for (let m = 0; m <= n; m += 3) { top.push([GX(m), GY(W1(m))]); base.push([GX(m), GY(m * 5000)]); }
  if (top.length > 1) { const e = [GX((top.length - 1) * 3), GY(0)]; pa([...top, e, [GX(0), GY(0)]], wob ? "#FF8D84" : MINT); pa([...base, e, [GX(0), GY(0)]], YEL); pa(base, null, "#C98500", 7, false); pa(top, null, INK, 24, false); pa(top, null, wob ? RED : "#0FE0AC", 12, false); }
  rr(110, 1226, 800, 12, 6, WHITE); return top[top.length - 1] || [130, 1230];
}
function s5(t) {
  bg(NAVY); ctx.strokeStyle = "rgba(255,255,255,.09)"; ctx.lineWidth = 4; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(110, 1230 - i * 128); ctx.lineTo(910, 1230 - i * 128); ctx.stroke(); }
  const b = g(5, 1), c = g(5, 2), k = eio(pr(t, S[5] - .1, c - S[5] + .1)), p = chart(t, k);
  coin(p[0], p[1] - 62, 62, t, { face: "open", rot: Math.sin(t * 10) * .12 });
  tx("0歳", 130, 1285, 44, WHITE); tx("18歳", 870, 1285, 44, WHITE);
  pill("もし年3%なら", 330, 250, 66, t, b, MINT); 
  if (t > c) { const n = Math.round(lerp(108, V143, eo(pr(t, c, .7)))), z = .9 + .1 * spring(t, c + .5, 2.5, 7); at(500, 420, z, -.02, () => { tx(`約${n}万円`, 0, 12, 190, INK, 28); tx(`約${n}万円`, 0, 0, 190, "#FFE75A", 28); }); burst(500, 420, t, c + .6, WHITE, 16, 560); confetti(t, c + .6);
    pill("元手 108万円", 640, 1150, 52, t, c + .25, "#C98500"); pill("増えた分", 560, 880, 46, t, c + .8, "#0C8F70"); }
  note("※年3%と仮定した試算。元本保証はありません", t, S[5] + .1, S[6] - .25);
}
function clock(x, y, r, t, s) { at(x, y, s, 0, () => { ci(0, 14, r + 14, INK); ci(0, 0, r, WHITE, INK, 16); ci(0, 0, r * .86, null, MINT, 20); for (let i = 0; i < 12; i++) at(0, 0, 1, i * Math.PI / 6, () => rr(-7, -r * .72, 14, i % 3 ? 26 : 50, 7, INK)); at(0, 0, 1, t * 1.1, () => rr(-13, -r * .42, 26, r * .48, 13, INK)); at(0, 0, 1, t * 7, () => rr(-9, -r * .64, 18, r * .74, 9, RED)); ci(0, 0, 24, INK); }); }
function s6(t) {
  const b = g(6, 1), c = g(6, 2), d = g(6, 3), z = eio(pr(t, b - .15, .4));
  if (z < 1) { ctx.save(); ctx.translate(shake(t, S[6] + .15, .5, 14), 0); bg("#3A1830"); const p = chart(t, 1, eo(pr(t, S[6], .55))); coin(p[0], p[1] - 62, 62, t, { face: "sad", rot: .2 }); pill("減ることもある", 480, 400, 100, t, S[6] + .05, RED, WHITE, -.04); ctx.restore(); }
  if (z > 0) { ctx.save(); ctx.beginPath(); ctx.arc(540, 900, z * 1500, 0, 7); ctx.clip(); bg("#FFE75A"); rays(540, 800, "#FFD42E", t * 3); const k = spring(t, c, 1.8, 6); clock(540, 760, 330, t, k); floor(CORAL, 1300); shadow(540, 1300, 230);
    kid(545, 1300, 1.12, t, 0, { m: "open", tie: .9 }); pill("一番の武器は…", 540, 300, 74, t, c + .1, NAVY);
    if (t > d) { const q = spring(t, d - .04, 2, 7); at(540, 660, q, -.06, () => { tx("時間", 0, 16, 340, INK, 34); tx("時間", 0, 0, 340, WHITE, 34, RED); }); burst(540, 660, t, d, RED, 18, 640); confetti(t, d); } ctx.restore(); }
  note("※投資には元本割れの可能性があります", t, S[6] + .1, END - .6, INK);
}
const SCENES = [{ a: -9, f: s0 }, { a: Lk(1), f: s1, w: "circle", x: 210, y: 760, c: WHITE }, { a: Lk(2), f: s2, w: "slide", c: "#FFE75A" }, { a: Lk(3), f: s3, w: "up", c: WHITE }, { a: Lk(4), f: s4, w: "slide", c: WHITE }, { a: Lk(5), f: s5, w: "circle", x: 780, y: 700, c: "#FFE75A" }, { a: S[6] - .12, f: s6, w: "down", c: RED }, { a: END - .5, f: t => s0(Math.min(0, t - END)), w: "circle", y: 660, c: WHITE }];
const c_ = (a, b, ...l) => ({ a, b, l });
const CAPS = [c_(.1, g(0, 1) - .04, "2027年から"), c_(g(0, 1) - .04, g(0, 2), "[0歳の赤ちゃん]も", "NISAを使えるって"), c_(g(0, 2), S[1] - .1, "知っていましたか？"), c_(S[1], S[2] - .1, "その名も、[こどもNISA]"),
  c_(S[2], g(2, 1) - .03, "投資の利益には"), c_(g(2, 1) - .03, g(2, 2) - .06, "ふつう[約20%]の", "税金がかかりますが"), c_(g(2, 2) - .06, S[3] - .1, "[NISAならゼロ！]"), c_(S[3], g(3, 1), "使えるのは"), c_(g(3, 1), g(3, 2), "1年に[60万円]"), c_(g(3, 2), S[4] - .1, "全部で[600万円]まで"),
  c_(S[4], S[4] + 1.1, "毎月[5000円]を"), c_(S[4] + 1.1, g(4, 1) - .03, "[18年]積み立てると"), c_(g(4, 1) - .03, S[5] - .1, "元手は[108万円]"), c_(S[5], g(5, 2) - .03, "もし[年3%]で", "増え続けたら"), c_(g(5, 2) - .03, S[6] - .1, "[約143万円]に", "なる計算です"),
  c_(S[6], g(6, 1) - .05, "[減ることもある]"), c_(g(6, 1) - .05, g(6, 2) - .03, "それでも"), c_(g(6, 2) - .03, g(6, 3) - .03, "赤ちゃんの", "一番の武器は"), c_(g(6, 3) - .03, END - .5, "[時間]です")];
const d2 = g(2, 1) + 1.1, e2 = g(2, 2) - .06;
const SFX = [["pop", .32, 520, .35], ["ok", g(0, 1) + 1.05], ["whoosh", Lk(1)], ["pop", g(1, 0), 500], ["thud", g(1, 1), .5], ["tada", g(1, 1) + .1], ["pop", g(1, 1) + .45, 620], ["whoosh", Lk(2)], ...[0, 1, 2, 3, 4].map(i => ["pop", S[2] + .1 + i * .07, 380 + i * 50, .2]), ["whoosh", g(2, 1), .3], ["snip", d2 - .1], ["down", d2, .1], ["thud", e2 + .16, .8], ["ok", e2 + .5],
  ["whoosh", Lk(3)], ["pop", S[3], 420], ["tick", g(3, 1)], ["tick", g(3, 1) + .15], ["tick", g(3, 1) + .3], ...[...Array(10)].map((_, i) => ["pop", g(3, 2) + .1 + i * .06, 380 + i * 45, .18]), ["ok", g(3, 2) + .75], ["whoosh", Lk(4)], ...[...Array(9)].map((_, i) => ["coin", M0() + i * .22, 1200 + i * 60, .07]), ["pop", M0() + (M1() - M0()) / 6, 600], ["pop", M0() + (M1() - M0()) * 2 / 3, 700], ["tada", g(4, 1) + .1], ["whoosh", Lk(5)], ["rise", S[5], 2.2, .1], ["tada", g(5, 2) + .6, .16],
  ["whoosh", S[6] - .4, .25], ["down", g(6, 0, 1) - .05, .16], ["whoosh", g(6, 1) - .15], ["pop", g(6, 2), 460, .35], ["thud", g(6, 3), .7], ["tada", g(6, 3), .15], ["whoosh", END - .5, .35]];
const MUSIC = [[[60, 64, 67, 72], [57, 60, 64, 69], [65, 69, 72, 77], [55, 59, 62, 67]], [0, 2, null, 3, 1, null, 2, 3], 0];
