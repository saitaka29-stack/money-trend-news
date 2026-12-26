// 手数料0円：入口は無料 → ビルの中で別の階が稼ぐ → 無料は入口の作り方
const S = T.start, END = T.end, g = (i, j, e = 0) => T.seg[i][j][e], Lk = i => S[i] - .22;
const YEL = "#FFD21F", BLUE = "#2F6BFF", RED = "#FF3D3D", CREAM = "#FFF4DC", NAVY = "#152047", GRN = "#14B87A", PUR = "#8A4DFF", ORG = "#FF8A1F";
const CO = [BLUE, RED, GRN, PUR, ORG, "#FF6FAE", "#23C2E0"];
const big = (s, x, y, n, c = WHITE, st = 22, sc = INK) => { tx(s, x, y + 12, n, INK, st, INK); tx(s, x, y, n, c, st, sc); };
// ビル：n階（小数で伸びる）。底 y
function tower(x, y, w, n, t, o = {}) { const h = 150; for (let i = 0; i < Math.ceil(n); i++) { const k = i < Math.floor(n) ? 1 : eo(n - Math.floor(n)), yy = y - 330 - i * h - h * k; rr(x - w / 2 + 14, yy, w - 28, h + 20, 14, i % 2 ? "#4C82FF" : BLUE, INK, 11); for (let j = 0; j < 4; j++) rr(x - w / 2 + 52 + j * (w - 104 - 62) / 3, yy + 38, 62, 74 * k, 10, (i * 3 + j + Math.floor(t * 3)) % 4 ? "#FFE98A" : "#BFD3FF", INK, 7); }
  const top = y - 330 - Math.floor(n) * h - h * eo(n % 1); if (o.sign !== false) at(x, top - 14, 1, Math.sin(t * 8) * .02, () => { rr(-150, -86, 300, 100, 20, RED, INK, 11); tx("証券会社", 0, -34, 60, WHITE); });
  rr(x - w / 2, y - 330, w, 330, 20, WHITE, INK, 12); for (let i = 0; i < 6; i++) { ctx.fillStyle = i % 2 ? WHITE : RED; ctx.beginPath(); ctx.rect(x - w / 2 - 14 + i * (w + 28) / 6, y - 330, (w + 28) / 6, 56); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 8; ctx.stroke(); }
  rr(x - 95, y - 236, 190, 236, 14, "#FFE98A", INK, 11); face(x, y - 140, 1, t, o.m || "smile"); }
function city(t, c) { ctx.fillStyle = c; for (let i = 0; i < 9; i++) { const h = 240 + rnd(i) * 420; ctx.fillRect(-60 + i * 140, 1330 - h, 112, h); } }
function ground(c = "#2B2140") { ctx.fillStyle = c; ctx.fillRect(-300, 1330, 1700, 900); ctx.fillStyle = INK; ctx.fillRect(-300, 1325, 1700, 10); }

function s0(t) {
  const c = g(0, 1); bg(YEL); rays(540, 1000, "#FFC400", t); city(t, "rgba(255,150,0,.35)"); ground();
  ctx.translate(shake(t, c + .05, .4, 14), 0);
  const n = 1.3 + Math.max(0, t) * .3 ; tower(540, 1330, 470, Math.min(2.3, n), t, { m: t > c ? "open" : "smile" });
  for (const [x, d, r, cc] of [[150, 0, -.1, BLUE], [935, .4, .1, GRN]]) { const q = (Math.max(0, t) * .8 + d) % 1; mini(x + (540 - x) * q * .55, 1330, .95, t, cc, { ph: d * 9, look: x < 540 ? 1 : -1, m: "open" }); }
  at(540, 225, 1 + .025 * Math.sin(t * 6), -.04, () => big("手数料0円", 0, 0, 178, WHITE, 28, RED));
  at(540, 405, 1 + .025 * Math.sin(t * 6 + 1), -.04, () => big("なぜ潰れない!?", 0, 0, 124, "#FFE75A"));
  if (t > c) for (const [x, y, r, e] of [[140, 760, -.25, 0], [940, 720, .25, .12]]) at(x, y + Math.sin(t * 8 + x) * 14, pop(t, c + e), r, () => big("?", 0, 0, 230));
}
function s1(t) {   // 外壁が開いて、別の階が光る
  bg(NAVY); rays(540, 800, "#1C2A5C", t); ground("#0D1530"); const a = g(1, 2), k = eio(pr(t, a - .2, .6)), z = lerp(.86, 1, eo(pr(t, S[1] - .1, .8)));
  at(540, 1330, z, 0, () => { rr(-330, -900, 660, 900, 24, CREAM, INK, 14);
    const fl = [["入口", "0円", WHITE, "#C9C6D6"], ["2階", "？", GRN, "#D9FBEA"], ["3階", "？", PUR, "#EADCFF"]];
    fl.forEach(([l, m, c, b], i) => { const y = -300 * (i + 1), on = i && t > a + .25 + i * .18; ctx.save(); ctx.fillStyle = on ? b : i ? "#D8CFB8" : "#EFEDE6"; ctx.fillRect(-318, y + 8, 636, 286); ctx.restore(); ctx.fillStyle = INK; ctx.fillRect(-330, y - 5, 660, 12);
      at(0, y + 165, i ? Math.max(.001, pop(t, a + .25 + i * .18)) : 1, 0, () => { if (i) { coin(-205, 0, 78, t, { face: "open", rot: Math.sin(t * 6 + i) * .15 }); big("稼ぐ！", 85, 0, 112, WHITE, 18, c); } else big("手数料 0円", 0, 0, 100, WHITE, 18, RED); }); });
    ctx.save(); ctx.beginPath(); ctx.rect(-345, -920, 690, 620); ctx.clip(); for (const d of [-1, 1]) { ctx.save(); ctx.translate(d * k * 350, 0); rr(d < 0 ? -330 : 0, -900, 330, 600, 10, BLUE, INK, 12); for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) rr((d < 0 ? -285 : 45) + j * 130, -850 + i * 185, 90, 120, 14, "#FFE98A", INK, 8); ctx.restore(); } ctx.restore();
    at(0, -900, 1, 0, () => { rr(-190, -100, 380, 116, 22, RED, INK, 12); tx("証券会社", 0, -40, 76, WHITE); }); });
  at(540, 210, pop(t, a), -.03, () => big("稼ぐ場所は、別", 0, 0, 124, "#FFE75A"));
}
function s2(t) {   // 投資信託の袋から、日がたつごとに少しずつ
  bg("#BFF5DD"); dots("#A9EDD0", t, 110, 13); ground("#0E9A66"); const a = S[2], b = g(2, 1);
  pill("稼ぎ方 1", 540, 210, 66, t, a, GRN); at(540, 360, pop(t, b - .05), 0, () => big("持つ間の費用", 0, 0, 138, WHITE, 24, GRN));
  const d = Math.max(1, Math.floor((t - b) * 14) + 1); at(850, 640, pop(t, b + .3), .05, () => { card(0, 0, 1, 0, 270, 250, WHITE, () => { rr(-135, -125, 270, 74, 28, RED); tx("日にち", 0, -86, 44, WHITE); tx(Math.min(d, 365) + "日目", 0, 32, 70, INK); }); });
  const s = pop(t, a + .1), br = 1 + .02 * Math.sin(t * 6); shadow(330, 1330, 230);
  at(330, 1330, [s * br, s / br], 0, () => { ctx.beginPath(); ctx.moveTo(-70, -470); ctx.bezierCurveTo(-330, -340, -300, 0, -190, 0); ctx.lineTo(190, 0); ctx.bezierCurveTo(300, 0, 330, -340, 70, -470); ctx.closePath(); ctx.fillStyle = ORG; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 13; ctx.stroke(); pa([[-70, -470], [-120, -560], [-40, -530], [0, -575], [40, -530], [120, -560], [70, -470]], ORG, INK, 13); rr(-95, -490, 190, 44, 22, RED, INK, 10); face(0, -290, 1.7, t, "smile", .5); rr(-165, -190, 330, 96, 48, WHITE, INK, 10); tx("投資信託", 0, -140, 66, INK); });
  // 会社の瓶
  at(850, 1330, pop(t, a + .3), 0, () => { rr(-130, -330, 260, 330, 50, "rgba(255,255,255,.75)", INK, 12); const n = Math.min(9, Math.max(0, Math.floor((t - b - .5) * 3.4))); for (let i = 0; i < n; i++) coin(-62 + (i % 3) * 62, -48 - Math.floor(i / 3) * 62, 34, t); rr(-146, -372, 292, 54, 20, BLUE, INK, 11); rr(-118, -86, 236, 74, 20, BLUE, INK, 9); tx("証券会社", 0, -47, 50, WHITE); });
  if (t > b) for (let i = 0; i < 3; i++) { const q = ((t - b) * 1.13 + i / 3) % 1; if (t - b > i / 3.4) coin(lerp(430, 850, q), lerp(900, 950, q) - Math.sin(q * Math.PI) * 190, 34, t, { spin: q * 5 }); }
  note("※費用の一部が販売会社（証券会社）に入ります", t, a + .3, S[3] - .25);
}
function bag(x, y, s, r, l) { at(x, y, s, r, () => { ctx.beginPath(); ctx.moveTo(-34, -120); ctx.bezierCurveTo(-140, -70, -120, 40, -80, 40); ctx.lineTo(80, 40); ctx.bezierCurveTo(120, 40, 140, -70, 34, -120); ctx.closePath(); ctx.fillStyle = "#C98A4B"; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 10; ctx.stroke(); rr(-48, -140, 96, 28, 14, "#8C5A2B", INK, 8); tx(l, 0, -26, 58, WHITE, 8); }); }
function s3(t) {
  bg("#E3D2FF"); dots("#D8C2FF", t, 110, 13); ground("#5E2BC4"); const a = S[3], b = g(3, 1), c = g(3, 2);
  pill("稼ぎ方 2", 540, 210, 66, t, a, PUR); at(540, 360, pop(t, c - .05), 0, () => big("金利など", 0, 0, 170, "#FFE75A", 26));
  const s = pop(t, a + .1); at(230, 1330, s, 0, () => { rr(-160, -560, 320, 560, 26, BLUE, INK, 13); for (let i = 0; i < 4; i++) rr(-110 + (i % 2) * 130, -500 + Math.floor(i / 2) * 100, 90, 66, 12, "#FFE98A", INK, 8); face(0, -220, 1.7, t, t > c ? "open" : "smile", .6); rr(-140, -108, 280, 84, 20, WHITE, INK, 10); tx("証券会社", 0, -64, 60, INK); });
  mini(850, 1330, 1.9 * Math.max(.001, pop(t, a + .25)), t, ORG, { m: t > b + .8 ? "open" : "smile", look: -.6, still: false });
  const go = eio(pr(t, b, .85)), bk = eio(pr(t, b + 1.45, .95));
  arrow(400, 700, 690, 700, eo(pr(t, b, .6)), GRN, 24); pill("貸す", 545, 610, 62, t, b + .1, GRN);
  if (t > b + 1.3) { arrow(690, 1235, 400, 1235, eo(pr(t, b + 1.4, .6)), RED, 24); pill("返す＋金利", 545, 1140, 58, t, b + 1.5, RED); }
  const X_ = lerp(lerp(250, 850, go), 260, bk), Y_ = lerp(860, 900, go) - Math.sin(go * Math.PI) * 90 * (bk ? 0 : 1) - (bk ? Math.sin(bk * Math.PI) * 40 : 0); if (t > b - .1) bag(X_, Y_ + 30, pop(t, b - .1), Math.sin(t * 8) * .06, "金・株");
  if (bk > 0) for (let i = 0; i < 3; i++) { const q = eio(pr(t, b + 1.6 + i * .16, .9)); coin(lerp(850, 200 + i * 84, q), 1000 - Math.sin(q * Math.PI) * 160 - 240 * q, 48, t, { spin: q * 12, s: "利" }); }
  note("※借りて行う取引は、損失が大きくなることがあります", t, a + .3, S[4] - .25);
}
function s4(t) {
  bg("#FFE75A"); rays(540, 1000, "#FFD93A", t * 2); ground("#E8542F"); const a = S[4], b = g(4, 1);
  tower(540, 1330, 560, 2, t, { sign: false, m: "open" }); at(540, 640, pop(t, a), Math.sin(t * 5) * .03, () => { rr(-290, -110, 580, 200, 40, INK); rr(-290, -122, 580, 200, 40, RED, INK, 13); tx("手数料 0円", 0, -18, 104, WHITE); });
  burst(540, 640, t, a + .05, WHITE, 16, 560);
  for (let i = 0; i < 34; i++) { const l = i % 2 ? 1 : -1, t0 = b - .7 + i * .085, q = pr(t, t0, 1.7); if (q <= 0 || q >= 1) continue; const row = i % 3; mini(540 + l * lerp(720, 0, q), 1318 + row * 24 - 20 * q, (.72 + row * .14) * (1 - .25 * Math.max(0, q - .8) * 5), t, CO[i % 7], { ph: i, look: -l, m: "open" }); }
  at(540, 300, pop(t, b), -.03, () => big("お客さん、集まる！", 0, 0, 108, WHITE, 24, BLUE));
}
function s5(t) {
  bg("#CFE4FF"); dots("#BFD9FF", t, 110, 13); ground(NAVY); const a = S[5], b = g(5, 1), c = g(5, 3);
  // 24人。うち5人だけ色がつき、上へ
  const sel = [3, 8, 13, 16, 22], up = eio(pr(t, b + .25, .9)); rr(140, 470, 800, 250, 36, INK); rr(140, 456, 800, 250, 36, WHITE, INK, 12); pill("別のサービス", 540, 456, 60, t, a, PUR);
  for (let i = 0; i < 24; i++) { const x = 175 + (i % 6) * 146, y = 940 + Math.floor(i / 6) * 128, j = sel.indexOf(i), s = pop(t, a + i * .012) * .74; if (j < 0) mini(x, y, s, t, up > 0 ? "#B9C3D8" : "#94A6C8", { ph: i, still: true, m: "smile" }); }
  sel.forEach((i, j) => { const x = 175 + (i % 6) * 146, y = 940 + Math.floor(i / 6) * 128, q = eio(pr(t, b + .2 + j * .08, .8)); mini(lerp(x, 232 + j * 154, q), lerp(y, 690, q) - Math.sin(q * 3.14) * 60, (.74 + .22 * q) * pop(t, a + i * .012), t, t > b ? CO[j] : "#94A6C8", { ph: j, m: q > .5 ? "open" : "smile", still: q <= 0 }); });
  if (t > g(5, 2)) for (let i = 0; i < 5; i++) { const q = pr(t, g(5, 2) + .2 + i * .1, .7); if (q > 0 && q < 1) coin(232 + i * 154, 560 - 260 * eo(q), 44, t, { spin: q * 8 }); }
  if (t > b && t < c) pill("一部の人が利用", 540, 260, 84, t, b, GRN); if (t >= c) { at(540, 265, spring(t, c, 2, 7), -.03, () => big("会社は成り立つ", 0, 0, 128, "#FFE75A", 24)); confetti(t, c + .1); }
}
function s6(t) {
  const a = S[6], b = g(6, 1), c = g(6, 2), z = eio(pr(t, c - .12, .35)); bg("#FF7A5C"); dots("#FF8C70", t, 110, 13);
  at(540, 560, pop(t, a - .1), 0, () => big("無料", 0, 0, 330, WHITE, 34)); at(540, 900, pop(t, b - .05), 0, () => { card(0, 0, 1, 0, 800, 260, WHITE, () => tx("＝ サービス", 0, 6, 128, INK)); });
  if (t > b + .45) at(540, 900, Math.max(.01, 2 - spring(t, b + .45, 2.2, 8)), 0, () => { for (const [w, q] of [[58, INK], [34, RED]]) pa([[-360, 60], [360, -60]], null, q, w); });
  if (z > 0) { ctx.save(); ctx.beginPath(); ctx.arc(540, 900, z * 1500, 0, 7); ctx.clip(); bg(YEL); const o = eio(pr(t, c + .15, .5)); rays(540, 1000, "#FFC400", t * 3); ground();
    at(540, 260, pop(t, c), -.03, () => big("無料は", 0, 0, 130)); at(540, 455, spring(t, c + .1, 2, 7), -.03, () => big("入口の作り方", 0, 0, 162, "#FFE75A", 28)); 
    rr(260, 640, 560, 692, 40, WHITE, INK, 14); rr(330, 720, 420, 610, 20, "#FFF7C2", INK, 12); if (o > 0) { ctx.save(); ctx.beginPath(); ctx.rect(336, 726, 408, 600); ctx.clip(); rays(540, 1050, "#FFE066", t * 4, 10); coin(540, 960 + Math.sin(t * 6) * 14, 130, t, { face: "open" }); ctx.restore(); }
    for (const d of [-1, 1]) { const w = 210 * (1 - o * .82); ctx.save(); ctx.translate(540 + d * 210, 0); rr(d > 0 ? -w : 0, 720, w, 610, 10, RED, INK, 12); ctx.restore(); if (o < .5) ci(540 + d * 34, 1040, 16, YEL, INK, 7); }
    at(540, 650, 1, 0, () => { rr(-190, -56, 380, 112, 56, RED, INK, 12); tx("入口 0円", 0, 4, 76, WHITE); }); for (const [x, d] of [[130, 0], [950, 1]]) mini(x, 1330, 1.15, t, d ? GRN : BLUE, { ph: d * 2, look: d ? -1 : 1, m: "open" }); burst(540, 960, t, c + .4, WHITE, 16, 560); confetti(t, c + .4); ctx.restore(); }
}
const SCENES = [{ a: -9, f: s0 }, { a: Lk(1), f: s1, w: "circle", y: 1100, c: WHITE }, { a: Lk(2), f: s2, w: "up", c: YEL }, { a: Lk(3), f: s3, w: "slide", c: WHITE }, { a: Lk(4), f: s4, w: "circle", y: 640, c: WHITE }, { a: Lk(5), f: s5, w: "up", c: YEL }, { a: Lk(6), f: s6, w: "slide", c: WHITE }, { a: END - .5, f: t => s0(Math.min(0, t - END)), w: "circle", y: 1000, c: WHITE }];
const c_ = (a, b, ...l) => ({ a, b, l }), M = 1520;
const CAPS = [c_(.1, 1.75, "株の売買", "[手数料0円]の"), c_(1.75, g(0, 1) - .03, "証券会社"), c_(g(0, 1) - .03, S[1] - .1, "[なぜ潰れない]のでしょう？"), c_(S[1], g(1, 2) - .03, "実は"), c_(g(1, 2) - .03, S[2] - .1, "[稼ぐ場所]が", "別にあるんです"), c_(S[2], g(2, 1) - .03, "1つ目は"), c_(g(2, 1) - .03, g(2, 1) + 1.15, "[投資信託]を持つ間に"), c_(g(2, 1) + 1.15, S[3] - .1, "かかる[費用の一部]"),
  c_(S[3], g(3, 1) - .03, "2つ目は"), c_(g(3, 1) - .03, g(3, 1) + 1.3, "[お金や株]を借りて"), c_(g(3, 1) + 1.3, g(3, 2) - .03, "取引する人が払う"), c_(g(3, 2) - .03, S[4] - .1, "[金利]など"), c_(S[4], g(4, 1) - .03, "[手数料を0円]にすると"), c_(g(4, 1) - .03, S[5] - .1, "お客さんが", "[たくさん]集まります"),
  c_(S[5], g(5, 2) - .03, "その[一部の人]が"), c_(g(5, 2) - .03, g(5, 3) - .03, "別のサービスを使えば"), c_(g(5, 3) - .03, S[6] - .1, "[会社は成り立つ]"), c_(S[6], g(6, 1) - .03, "無料は"), c_(g(6, 1) - .03, g(6, 2) - .03, "サービスではなく"), c_(g(6, 2) - .03, END - .5, "[入口の作り方]です")];
const SFX = [["coin", .15], ["pop", 1, 420, .2], ["pop", 1.9, 480, .2], ["ng", g(0, 1), .2], ["pop", g(0, 1) + .1, 520], ["whoosh", Lk(1)], ["whoosh", g(1, 2) - .2, .4], ["coin", g(1, 2) + .43], ["coin", g(1, 2) + .61, 1760], ["whoosh", Lk(2)], ["pop", S[2] + .1, 380], ["pop", S[2] + .3, 480], ["ok", g(2, 1)], ...[...Array(7)].map((_, i) => ["coin", g(2, 1) + .8 + i * .3, 1300 + i * 60, .07]), ["whoosh", Lk(3)], ["pop", S[3] + .1, 400], ["pop", S[3] + .25, 520], ["whoosh", g(3, 1), .35], ["whoosh", g(3, 1) + 1.45, .35], ["coin", g(3, 1) + 2.4], ["tada", g(3, 2) - .02, .1],
  ["whoosh", Lk(4)], ["thud", S[4], .5], ...[...Array(12)].map((_, i) => ["pop", g(4, 1) - .3 + i * .14, 360 + (i * 97) % 260, .15]), ["tada", g(4, 1), .11], ["whoosh", Lk(5)], ["pop", S[5], 420], ...[0, 1, 2, 3, 4].map(i => ["pop", g(5, 1) + .2 + i * .08, 420 + i * 70, .22]), ...[0, 1, 2, 3, 4].map(i => ["coin", g(5, 2) + .2 + i * .1, 1300 + i * 100, .08]), ["tada", g(5, 3), .14], ["whoosh", Lk(6)], ["pop", S[6], 380], ["ng", g(6, 1) + .45, .24], ["whoosh", g(6, 2) - .12, .4], ["thud", g(6, 2) + .1, .6], ["tada", g(6, 2) + .4, .15], ["whoosh", END - .5, .35]];
const MUSIC = [[[62, 65, 69, 74], [55, 59, 62, 67], [60, 64, 67, 72], [57, 61, 64, 69]], [0, 3, null, 2, null, 1, 2, null], 0];
