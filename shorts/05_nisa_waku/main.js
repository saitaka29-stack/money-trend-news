// 戻る枠の謎：150万円で売る → 枠は100万円しか戻らない → 枠は買った値段で数える → 簿価
const S = T.start, END = T.end, g = (i, j, e = 0) => T.seg[i][j][e], Lk = i => S[i] - .22;
const IND = "#3B22A8", PINK = "#FF4F8B", LIME = "#C9F24A", CY = "#42D9F5", ORG = "#FF9F2E", NAVY = "#1C1440", RED = "#F0334B", GRN = "#19B884";
const big = (s, x, y, n, c = WHITE, st = 22, sc = INK) => { tx(s, x, y + 12, n, INK, st, INK); tx(s, x, y, n, c, st, sc); };
// 主役：投資ブロック（x,y は底の中央）
function block(x, y, w, h, t, label, c, m = "smile", o = {}) { at(x, y, o.s || 1, o.r || 0, () => { rr(-w / 2, -h + 16, w, h, 44, INK); rr(-w / 2, -h, w, h, 44, c, INK, 12); rr(-w / 2 + 24, -h + 20, w * .3, 16, 8, "rgba(255,255,255,.5)"); face(0, -h * .62, w / 215, t, m, o.look || 0); tx(label, 0, -h * .22, Math.min(w * .21, 92), INK); }); }
function machine(x, y, w, h, l, c = "#5E3BE0") { rr(x - w / 2, y - h + 18, w, h, 46, INK); rr(x - w / 2, y - h, w, h, 46, c, INK, 13); rr(x - w / 2 + 60, y - h - 6, w - 120, 46, 23, INK); if (l) { rr(x - 210, y - h + 80, 420, 110, 55, WHITE, INK, 10); tx(l, x, y - h + 138, 68, IND); } }
function ticket(x, y, s, r, l, c = LIME) { at(x, y, s, r, () => { for (const [d, f] of [[14, INK], [0, c]]) { ctx.beginPath(); ctx.roundRect(-200, -90 + d, 400, 180, 26); ctx.fillStyle = f; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 11; ctx.stroke(); } ctx.setLineDash([14, 14]); ctx.beginPath(); ctx.moveTo(-100, -76); ctx.lineTo(-100, 76); ctx.lineWidth = 6; ctx.stroke(); ctx.setLineDash([]); tx("枠", -148, 4, 60, INK); tx(l, 50, 4, 72, INK); }); }

function s0(t) {
  const d = 1.0, o = g(0, 2) + .5; bg(PINK); rays(540, 860, "#FF6A9E", t); ctx.fillStyle = NAVY; ctx.fillRect(-300, 1330, 1700, 900);
  const sh = shake(t, d + .28, .4, 18) + (t > d + .4 && t < o ? Math.sin(t * 60) * 5 : 0);
  at(540, 225, 1 + .02 * Math.sin(t * 5), -.03, () => big("150万円で売ったのに", 0, 0, 98));
  at(540, 380, 1 + .02 * Math.sin(t * 5), -.03, () => big("戻る枠は少ない!?", 0, 0, 118, "#FFE75A"));
  const k = ei(pr(t, d, .3)), by = 850 + (t < d ? Math.sin(t * 7) * 14 : 0);
  if (k < 1) { ctx.save(); ctx.beginPath(); ctx.rect(-100, 0, 1300, 905); ctx.clip(); block(540, by + k * 480, 330, 340, t, "150万円", ORG, "smile", { r: Math.sin(t * 5) * .03 * (1 - k) }); ctx.restore(); }
  ctx.save(); ctx.translate(sh, 0); machine(540, 1330, 640, 440, "NISAの枠"); rr(330, 1205, 420, 60, 30, INK);
  ctx.restore();
  if (t > o) { const q = spring(t, o, 2, 7); ctx.save(); ctx.beginPath(); ctx.rect(-100, 1235 - 2000 * 0, 1300, 900); ctx.restore(); ticket(540, lerp(1230, 1210, q), .5 + .8 * q, -.05, "100万"); burst(540, 1120, t, o + .1, WHITE, 14, 460);
    for (const [x, r, e] of [[170, -.25, 0], [910, .25, .12]]) at(x, 830 + Math.sin(t * 8 + x) * 12, pop(t, o + .3 + e), r, () => big("?", 0, 0, 230, "#FFE75A")); }
}
function s1(t) {
  bg("#FFE75A"); dots("#FFD93A", t, 110, 14); const a = S[1];
  at(540, 400, pop(t, a), -.03, () => big("損じゃない！", 0, 0, 160, WHITE, 26, GRN));
  for (let i = 0; i < 12; i++) { const q = ((t - a) * .8 + rnd(i)) % 1; if (t > a) coin(90 + rnd(i + 40) * 900, lerp(520, 1500, q), 46, t, { spin: t * 5 + i }); }
  shadow(540, 1300, 280); block(540, 1300 - Math.abs(Math.sin(t * 7)) * 40, 420, 420, t, "150万円", ORG, "open");
  pill("お金は150万円、受け取れる", 540, 640, 58, t, a + .45, GRN);
}
function tagS(x, y, s, r, a, b, c = WHITE) { at(x, y, s, r, () => { ctx.strokeStyle = INK; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(0, -240); ctx.quadraticCurveTo(-60, -520, 30, -900); ctx.stroke(); const p = [[-110, -290], [110, -290], [270, -130], [270, 290], [-270, 290], [-270, -130]]; ctx.save(); ctx.translate(0, 18); pa(p, INK, INK, 14); ctx.restore(); pa(p, c, INK, 14); ci(0, -215, 30, INK); tx(a, 0, -60, 70, INK); tx(b, 0, 110, 124, IND); }); }
function s2(t) {
  bg(CY); dots("#6BE4F8", t); const b = g(2, 1), c = g(2, 2), sw = Math.sin((t - S[2]) * 4) * .16 * Math.exp(-(t - S[2]) * .7);
  tagS(540, lerp(-500, 850, spring(t, S[2] - .1, 1.6, 5)), 1.12, sw, "買った時の値段", "100万円");
  if (t > c + .35) { const q = spring(t, c + .35, 2.2, 8); at(760, 1130, Math.max(.01, 2.2 - 1.2 * q), -.2, () => { ci(0, 0, 150, "rgba(240,51,75,.12)", RED, 16); tx("これで", 0, -34, 66, RED); tx("数える", 0, 44, 66, RED); }); burst(760, 1130, t, c + .4, RED, 14, 330); }
}
function gauge(t, a, used, lab, c = LIME) { at(540, 350, pop(t, a), 0, () => { rr(-430, -110, 860, 240, 40, INK); rr(-430, -124, 860, 240, 40, WHITE, INK, 11); tx(lab, -390, -64, 54, INK, 0, INK, "left"); rr(-390, -14, 780, 96, 30, "#DDD6F5", INK, 9); rr(-390, -14, 780 * used, 96, 30, c, INK, 9); }); }
function s3(t) {
  bg("#7B5CF5"); rays(540, 900, "#8A6DFA", t * .7); ctx.fillStyle = IND; ctx.fillRect(-300, 1330, 1700, 900); const a = S[3], b = g(3, 1), c = g(3, 2);
  const k = eio(pr(t, b + .25, 1.0)), v = Math.round(lerp(100, 150, k)), f = eo(pr(t, a + .35, .4));
  gauge(t, a, .02 + f * .46, "使った枠"); at(345, 384, pop(t, a + .5), 0, () => tx("100万円", 0, 0, 72, INK));
  shadow(540, 1330, 200 + k * 60); const w = lerp(300, 450, k), wob = 1 + (k > 0 && k < 1 ? Math.sin(t * 34) * .025 : 0), q = spring(t, a, 2, 6);
  block(540, 1330 - (1 - q) * 700, w * wob, w * 1.02 / wob, t, v + "万円", k > .5 ? ORG : "#FFC72C", k > .05 ? "open" : "smile");
  if (t < b + .3) pill("買った時", 540, 940, 62, t, a + .2, NAVY); if (k > .2) pill("+50万円", 880, 900, 62, t, b + .8, GRN, WHITE, .1);
  if (k > 0 && k < 1) for (const x of [180, 900]) arrow(x, 1260, x, 1080, k, LIME, 24);
  if (t > c) { const z = spring(t, c + .1, 2.4, 8); at(540, 560, z, -.04, () => big("100万円のまま", 0, 0, 122, "#FFE75A", 24)); at(900, 215, z, .12, () => { ctx.beginPath(); ctx.arc(0, -26, 38, Math.PI, 0); ctx.lineWidth = 36; ctx.strokeStyle = INK; ctx.stroke(); ctx.lineWidth = 16; ctx.strokeStyle = "#D7DDE8"; ctx.stroke(); rr(-62, -28, 124, 100, 22, ORG, INK, 11); ci(0, 14, 13, INK); rr(-6, 14, 12, 32, 5, INK); }); burst(900, 230, t, c + .15, WHITE, 12, 190); }
}
function s4(t) {
  const a = S[4], b = g(4, 1), k = ei(pr(t, a + .35, .55)); bg("#FF8FB6"); dots("#FFA3C3", t, 110, 13);
  at(540, 330, pop(t, a), 0, () => big("売ったら…", 0, 0, 140));
  // ブロックが飛び立ち、跡に100万円の枠が残る
  const z = pop(t, b - .02), W0 = 460; ctx.save(); ctx.setLineDash([34, 26]); ctx.lineDashOffset = -t * 60; rr(540 - W0 / 2, 840, W0, W0, 48, "rgba(255,255,255,.45)", INK, 12); ctx.setLineDash([]); ctx.restore();
  if (t > b - .1) { at(540, 1070, z, 0, () => { rr(-W0 / 2 + 22, -208, W0 - 44, W0 - 44, 36, LIME, INK, 10); tx("戻る枠", 0, -64, 82, INK); tx("100万円", 0, 58, 94, IND); }); burst(540, 1070, t, b, WHITE, 16, 520); }
  if (k < 1) block(540 + k * 700, 1296 - k * 1300, 450, 450, t, "150万円", ORG, "open", { r: k * .5, s: 1 - k * .35 }); 
  if (t > a + .75) pill("お金は手元へ", 780, 560, 54, t, a + .75, NAVY, WHITE, .06);
}
function cal(x, y, s, r, top, main, c, dim) { card(x, y, s, r, 620, 600, WHITE, () => { ctx.save(); ctx.beginPath(); ctx.roundRect(-310, -300, 620, 170, 34); ctx.clip(); ctx.fillStyle = c; ctx.fillRect(-310, -300, 620, 170); ctx.restore(); tx(top, 0, -212, 100, WHITE); tx(main, 0, 70, 190, dim ? "#A9A3BD" : INK); for (const d of [-180, 180]) rr(d - 18, -350, 36, 110, 18, "#B9B4CC", INK, 9); }); }
function s5(t) {
  const a = S[5], b = g(5, 1), k = eio(pr(t, b - .12, .4)); bg(k > .5 ? LIME : "#A79BD8"); dots(k > .5 ? "#D6FA62" : "#B4A9E2", t);
  if (k < 1) { ctx.save(); ctx.translate(-k * 1200, 0); cal(540, 760, Math.max(.001, pop(t, a - .05)), -.03 - k * .4, "売った年", "12月", "#7E72A8", true);
    pill("まだ戻らない", 540, 1090, 92, t, a + .8, RED, WHITE, -.05); ctx.restore(); }
  if (k > 0) { cal(540 + (1 - k) * 1200, 700, 1 + .04 * Math.sin(t * 8), (1 - k) * .4, "次の年", "1月", RED); ticket(540, 1150, pop(t, b + .3), -.05 + .03 * Math.sin(t * 7), "100万", WHITE); confetti(t, b + .35); }
  if (t > b + .3) at(540, 230, pop(t, b + .25), -.02, () => big("ここで復活！", 0, 0, 130, "#FFE75A"));
}
function s6(t) {
  const a = S[6], b = g(6, 2) - .3, c = g(6, 3), z = eio(pr(t, c - .12, .35)); bg(CY); dots("#6BE4F8", t);
  const bad = t > a + .75, ok = t > b + .5, s1_ = pop(t, a - .1), s2_ = pop(t, b);
  const row = (y, k, l, v, col, good) => card(540, y, k, 0, 860, 300, good === false ? "#C9C6D6" : WHITE, () => { tx(l, -200, -60, 62, INK); tx(v, -180, 50, 116, good === false ? "#7C7892" : IND); });
  row(560, s1_, "今の値段", "150万円", 0, bad ? false : null); if (bad) at(790, 560, Math.max(.01, 2 - spring(t, a + .75, 2.2, 8)), 0, () => { for (const [w, q] of [[60, INK], [36, RED]]) { pa([[-80, -80], [80, 80]], null, q, w); pa([[80, -80], [-80, 80]], null, q, w); } });
  row(960, s2_, "買った値段", "100万円"); if (ok) { at(790, 960, Math.max(.01, 2 - spring(t, b + .5, 2.2, 8)), 0, () => { ci(0, 0, 68, null, INK, 54); ci(0, 0, 68, null, GRN, 32); }); burst(790, 960, t, b + .55, GRN, 12, 240); }
  if (z > 0) { ctx.save(); ctx.beginPath(); ctx.arc(540, 900, z * 1500, 0, 7); ctx.clip(); bg(IND); rays(540, 800, "#4A2FC4", t * 2); const d = g(6, 4) - .02, q = spring(t, d, 2, 7);
    pill("買った値段で数える ＝", 540, 330, 68, t, c, NAVY); if (t > d) { at(540, 760, q, -.04, () => { big("簿価", 0, 0, 380, "#FFE75A", 36); tx("ぼ か", 0, -270, 80, WHITE, 14); }); burst(540, 760, t, d, LIME, 18, 680); confetti(t, d); }
    block(540, 1330, 230, 240, t, "100万", "#FFC72C", "open"); ctx.restore(); }
}
const note_ = f => t => { f(t); };
const SCENES = [{ a: -9, f: s0 }, { a: Lk(1), f: s1, w: "circle", y: 1120, c: WHITE }, { a: Lk(2), f: s2, w: "down", c: WHITE }, { a: Lk(3), f: s3, w: "slide", c: LIME }, { a: Lk(4), f: s4, w: "up", c: WHITE }, { a: Lk(5), f: s5, w: "slide", c: WHITE }, { a: Lk(6), f: t => s6(t), w: "circle", y: 700, c: WHITE }, { a: END - .5, f: t => s0(Math.min(0, t - END)), w: "circle", y: 760, c: WHITE }];
for (const [i, x] of [[4, "※戻るのは生涯の枠。1年に使える枠とは別です"], [5, "※2026年12月時点の制度"], [6, "※2026年12月時点の制度"]]) { const f = SCENES[i].f; SCENES[i].f = t => { f(t); note(x, t, S[i] + .1, (S[i + 1] || END) + .3); }; }
const c_ = (a, b, ...l) => ({ a, b, l });
const CAPS = [c_(.1, g(0, 0) + .7, "NISAで"), c_(g(0, 0) + .7, g(0, 2) - .03, "[150万円分]を", "売ったのに"), c_(g(0, 2) - .03, S[1] - .1, "戻る枠は", "[100万円]だけ"), c_(S[1], S[2] - .1, "[損したわけ]では", "ありません"), c_(S[2], g(2, 1) - .03, "NISAの枠は"), c_(g(2, 1) - .03, S[3] - .1, "[買った時の値段]で", "数えるんです"),
  c_(S[3], g(3, 1) - .03, "[100万円]で買って"), c_(g(3, 1) - .03, g(3, 2) - .03, "[150万円]に育っても"), c_(g(3, 2) - .03, S[4] - .1, "使った枠は", "[100万円のまま]"), c_(S[4], g(4, 1) - .03, "だから売った時に", "戻るのも"), c_(g(4, 1) - .03, S[5] - .1, "[100万円分]"), c_(S[5], g(5, 1) - .03, "しかも戻るのは", "すぐではなく"), c_(g(5, 1) - .03, S[6] - .1, "[次の年]です"),
  c_(S[6], g(6, 1) - .1, "今の値段ではなく"), c_(g(6, 1) - .1, g(6, 3) - .03, "[買った値段]で数える"), c_(g(6, 3) - .03, g(6, 4) - .03, "これが"), c_(g(6, 4) - .03, END - .5, "[簿価]です")];
const SFX = [["whoosh", .95, .4], ["thud", 1.28, .7], ["tick", 1.7], ["tick", 1.95], ["tick", 2.2], ["tick", 2.5], ["tick", 2.8], ["pop", g(0, 2) + .5, 400, .4], ["ng", g(0, 2) + .8, .16], ["whoosh", Lk(1)], ["ok", S[1]], ["coin", S[1] + .2], ["coin", S[1] + .5], ["coin", S[1] + .8], ["whoosh", Lk(2)], ["thud", g(2, 2) + .42, .7], ["whoosh", Lk(3)], ["pop", S[3], 400], ["pop", S[3] + .5, 560], ["rise", g(3, 1) + .25, 1, .14], ["ok", g(3, 1) + 1.25], ["thud", g(3, 2) + .1, .5],
  ["whoosh", Lk(4)], ["pop", S[4], 460], ["whoosh", S[4] + .35, .45], ["coin", S[4] + .8], ["tada", g(4, 1)], ["whoosh", Lk(5)], ["ng", S[5] + .8, .2], ["whoosh", g(5, 1) - .12], ["tada", g(5, 1) + .3], ["whoosh", Lk(6)], ["ng", S[6] + .75, .2], ["ok", g(6, 2) + .2], ["whoosh", g(6, 3) - .12, .4], ["thud", g(6, 4), .7], ["tada", g(6, 4), .15], ["whoosh", END - .5, .35]];
const MUSIC = [[[57, 60, 64, 69], [53, 57, 60, 65], [60, 64, 67, 72], [55, 59, 62, 67]], [0, null, 2, 3, null, 3, 2, 1], 2];
