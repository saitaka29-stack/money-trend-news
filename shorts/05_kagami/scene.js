// エレベーターの鏡は、誰のため？
ACC = "#ffd21a";
const S = TL.start, D = TL.dur, at = (i, a = 0) => S[i] + D[i] * a;
const CAPS = [[0, 0, .34, "[エレベーターの鏡]"], [0, .36, 1.05, "実は、[身だしなみ]の", "ためではありません"],
  [1, 0, .26, "昔、あるビルで"], [1, .26, .66, "[「待ち時間が長い」]と", "苦情が出た"], [1, .66, 1.05, "という", "有名な話があります"],
  [2, 0, .33, "[速くする代わり]に"], [2, .33, .7, "乗り場に置いたのは"], [2, .7, 1.08, "[鏡]でした"],
  [3, 0, .43, "問題は", "[遅さ]ではなく"], [3, .43, 1.08, "[退屈さ]だと", "考えたんです"],
  [4, 0, .5, "そして今", "[中にある鏡]には"], [4, .5, 1.07, "もっと[大切な役目]が", "あります"],
  [5, 0, .28, "[車いすの人]が"], [5, .28, .66, "[後ろを確かめ]ながら"], [5, .66, 1.08, "降りるための鏡", "なんです"],
  [6, 0, .43, "[見方]を変えると", "答えが変わる"], [6, .45, 1.2, "その鏡は、誰かの[安全]を", "映しています"]];
const MIR = [250, 330, 580, 700]; // 鏡の位置
const mirror = (s, k = 0) => R(MIR[0] - 26, MIR[1] - 26, MIR[2] + 52, MIR[3] + 52, k ? ACC : PAPER, 10) + panel(box(...MIR), s, 9) + ink([[290, 480], [330, 420], [400, 360]], 12, PAPER) + ink([[300, 540], [360, 450], [460, 360]], 6, PAPER);
// エレベーターの中（奥の壁に鏡）
function lift(inner, glow = 0, dark = 0) { let s = F("M0 0H1080V1920H0Z", PAPER);
  s += F("M0 0L120 160V1200L0 1500Z", T("t2")) + F("M1080 0L960 160V1200L1080 1500Z", T("t2")) + F("M0 0H1080L960 160H120Z", T("t1")) + F("M0 1500L120 1200H960L1080 1500V1920H0Z", T("t3")) + P("M0 0L120 160H960L1080 0M120 160V1200M960 160V1200M0 1500L120 1200H960L1080 1500", "none", 9) + R(340, 40, 400, 70, PAPER, 7);
  if (glow) s += focus(540, 680, 420, 480, 80, 4, ACC, 1.6);
  s += mirror(inner, glow) + R(140, 1090, 800, 34, PAPER, 8, 16) + g(R(-46, -170, 92, 340, PAPER, 7, 12) + [-110, -40, 30, 100].map((y, i) => C(0, y, 24, i == 1 ? ACC : PAPER, 6)).join(""), 1016, 760);
  if (dark) s += op(F("M0 0H1080V1920H0Z", T("t3")), dark); return s }
// 車いすの人（正面・上半身と車輪）
const chairF = (o = {}) => P("M-250 250V700M250 250V700", "none", 26) + El(-268, 520, 44, 210, PAPER, 16) + El(268, 520, 44, 210, PAPER, 16) + R(-190, 260, 380, 330, INK, 8, 30) + person({ hair: "bob", fem: 1, body: "knit", mouth: "smile", ...o }) + P("M-150 410Q0 380 150 410L170 560H-170Z", PAPER, 7) + F("M-150 410Q0 380 150 410L170 560H-170Z", T("t3")) + P("M-215 400H-160M215 400H160", "none", 26);
const chairB = () => P("M-250 250V700M250 250V700", "none", 26) + El(-268, 540, 44, 220, PAPER, 16) + El(268, 540, 44, 220, PAPER, 16) + back("t").replace(F("M-138 20C-166 -150 -80 -204 6 -202C120 -202 168 -130 138 20Q120 110 60 128L40 112L16 134L-10 114L-40 132L-66 118Q-124 96 -138 20Z"), HAIR.bob[0]) + R(-196, 270, 392, 420, INK, 8, 26) + ink([[-150, 310], [0, 296], [150, 310]], 8, PAPER) + P("M-196 280H-270M196 280H270", "none", 30);
// 車いす（横から・右向き）
const chairS = a => rim((e, c) => `<circle cx="40" cy="-330" r="${48 + e / 2}" fill="${c}"/>` + limb("M20 -350Q-24 -320 -14 -280", 40 + e, c) + limb("M14 -262L0 -150", 74 + e, c) + limb("M10 -134L130 -134L150 -40L180 -36", 42 + e, c) + limb("M24 -240L60 -170L20 -150", 26 + e, c), 10) + P("M-46 -280L-34 -100H120L150 -20M-46 -280H-90", "none", 14) + C(0, -88, 88, "none", 14) + C(0, -88, 66, "none", 5) + [0, 60, 120].map(r => g(P("M-66 0H66", "none", 4), 0, -88, 1, r + a)).join("") + C(130, -26, 24, PAPER, 9);
const doors = (x, y, w, h, o, inside = INK) => R(x, y, w, h, inside, 10) + panel(box(x, y, w, h), R(x - w / 2 * o, y, w / 2, h, PAPER, 8) + F(`M${x - w / 2 * o} ${y}h${w / 2}v${h}h${-w / 2}Z`, T("t1")) + R(x + w / 2 + w / 2 * o, y, w / 2, h, PAPER, 8) + F(`M${x + w / 2 + w / 2 * o} ${y}h${w / 2}v${h}h${-w / 2}Z`, T("t1")), 12, "none");
const flower = (x, y, k, r) => k <= 0 ? "" : g([0, 72, 144, 216, 288].map(a => g(El(0, -34, 22, 32, PAPER, 6), 0, 0, 1, a)).join("") + C(0, 0, 18, ACC, 6), x, y, k, r);
const crowd = [{ hair: "slick", body: "suit" }, { hair: "woman", fem: 1, body: "tone" }, { hair: "gray", old: 1, body: "plain" }, { hair: "bob", fem: 1, body: "knit" }];

function frame(t) {
  const c = [0, 1, 2, 3, 4, 5, 6].map(i => i ? S[i] - .16 : 0); let i = 6; while (t < c[i]) i--;
  let s = "", over = "";
  if (i == 0) {
    const b = at(0, .4), z = t < b ? 1 : 1 + .22 * out(prog(t, b, .3)), ev = t >= b;
    const inner = (ev ? F("M200 300H900V1100H200Z") + focus(540, 640, 200, 230, 70, 1 + Math.floor(t * 9) % 3, PAPER) : grad("mi", 250, 330, 580, 700, (u, v) => .35 - v * .4)) + g(person(ev ? { eyes: "dead", mouth: "grin", brow: 1, shade: 1 } : { eyes: "open", look: [0, -.5], mouth: "smile" }), 540, 680, 1.05);
    s = g(lift(inner, 0, ev ? .5 : 0), 540 - 540 * z, 680 - 680 * z, z) + g(back(), 540, 1330 + 60 * (z - 1) * 4, 1.35, ev ? Math.sin(t * 40) * .8 : 0);
    if (!ev) s += g(P("M-20 -190H20V150H-20Z", ACC, 8) + [0, 1, 2, 3, 4, 5].map(q => P(`M-20 ${-180 + q * 30}H-64`, "none", 9)).join(""), 730, 1190, 1, -20 + Math.sin(t * 14) * 7) + sfxt("サッ サッ", 860, 1080, 90, 12, pop(t, .25));
    over = ev ? balloon(540, 240, 430, 135, ["君のためじゃないよ"], 88, pop(t, b + .05), [40, 260], "shout", { bg: INK, fg: PAPER, seed: 5 }) : g(txt("この鏡、", 0, -80, 130, { st: PAPER, sw: 36 }) + txt("誰のため？", 0, 80, 170, { st: ACC, sw: 44 }), 540, 210, 1 + .02 * Math.sin(t * 8));
  } else if (i == 1) {
    const b = at(1, .26), k2 = out(prog(t, b - .1, .22)), rs = rnd(4);
    let bl = ""; for (let q = 0; q < 11; q++) for (let p = 0; p < 6; p++) bl += R(-170 + p * 58, -470 + q * 62, 34, 40, rs() > .5 ? INK : PAPER, 5);
    const tower = R(-200, -510, 400, 800, PAPER, 9) + P("M-140 -510V-580H140V-510M-60 -580V-650H60V-580M0 -650V-760", PAPER, 9) + F("M100 -510H200V290H100Z", T("t2")) + bl;
    const big = t < b - .1; s = F("M0 0H1080V1920H0Z") + g(panel(big ? box(40, 60, 1000, 1330) : [[40, 60], [1040, 60], [1040, 600], [40, 700]], grad("sky", 40, 50, 1000, 660, (u, v) => .8 - v * .9) + R(80, 330, 170, 500, INK) + R(250, 420, 140, 400, PAPER) + F("M250 420h140v400h-140Z", T("t3")) + R(780, 260, 230, 500, INK) + (big ? F("M40 700H1040V1400H40Z") : "") + g(tower, 560, (big ? 1130 : 600) + 30 * (1 - prog(t, c[1], 2)), big ? 1.25 : .72) + (big ? F("M40 1330H1040V1400H40Z", PAPER) : "")), 0, -800 * (1 - out(prog(t, c[1], .2))));
    over += g(R(-52, -150, 104, 300, PAPER, 7) + vtxt("ある日", 0, -80, 76, { f: "c" }), 130, 230, pop(t, c[1] + .2));
    if (k2 > 0) { const y = 0; s += g(panel([[40, 740], [1040, 640], [1040, 1390], [40, 1390]], focus(540, 1050, 420, 300, 100, 1 + Math.floor(t * 9) % 3) + crowd.map((o, q) => g(person({ ...o, eyes: "angry", brow: 1, mouth: q % 2 ? "frown" : "yell" }), 170 + q * 245, 1130 + (q % 2) * 30 + Math.sin(t * 22 + q * 2) * 5, .82)).join("")), 0, 900 * (1 - k2));
      over += balloon(290, 830, 200, 84, ["遅い！"], 92, pop(t, b + .25), [40, 150], "shout") + balloon(760, 790, 230, 84, ["まだ！？"], 88, pop(t, b + .75), [40, 170], "shout", { seed: 8 }) + sfxt("イライラ", 820, 1330, 100, -6, pop(t, b + 1.3), INK, ACC) }
    if (t > at(1, .66)) over += txt("※広く語られる逸話です", 822, 125, 36, { f: "c", fill: PAPER });
  } else if (i == 2) {
    const b = at(2, .68), k = prog(t, b, .16), sh = t > b + .14 ? Math.sin(t * 70) * 16 * (1 - prog(t, b + .14, .35)) : 0;
    let h = grad("ha", 0, 0, 1080, 1250, (u, v) => .3 - v * .3) + F("M0 1210H1080V1920H0Z", T("t3")) + P("M0 1210H1080", "none", 10) + doors(70, 420, 440, 790, 0) + R(170, 300, 240, 90, INK, 8) + txt("▼ " + (9 - Math.floor(prog(t, c[2], 3.4) * 3)), 290, 347, 64, { fill: ACC });
    if (t < b) h += g(txt("？", 0, 0, 420, { st: PAPER, sw: 40 }), 780, 760, pop(t, at(2, .33)), Math.sin(t * 4) * 6) + (t < at(2, .33) ? balloon(780, 640, 230, 120, ["もっと速く", "できない…"], 68, pop(t, c[2] + .15)) + g(P("M-60 -60L60 60M60 -60L-60 60", "none", 34), 780, 640, pop(t, at(2, .2)) * 2.4) : "");
    if (k > 0) h += focus(780, 760, 300, 480, 80, 1 + Math.floor(t * 9) % 3) + g(R(-216, -436, 432, 872, ACC, 12) + panel(box(-180, -400, 360, 800), F("M-180 -400H180V400H-180Z", PAPER) + grad("mm", -180, -400, 360, 800, (u, v) => cl((u + v - 1.1) * .9)) + ink([[-140, -120], [-60, -240], [60, -340]], 22) + ink([[-140, -40], [-20, -200], [120, -330]], 9), 9), 780, mix(-700, 770, k * k));
    h += [0, 1].map(q => g(back(q ? "t" : "suit"), 230 + q * 190, 1240 + q * 20 + (t > b + .14 ? -26 * Math.sin(Math.PI * prog(t, b + .14, .3)) : 0), .72)).join("");
    s = g(h, sh, sh * .6); over = sfxt("ドン！", 330, 180, 260, -8, pop(t, b + .14), INK, ACC);
  } else if (i == 3) {
    const b = at(3, .43), k = pop(t, b, .25), hap = t > b + .35;
    s = (hap ? grad("ha3", 0, 600, 1080, 800, (u, v) => .28 - v * .3) : F("M0 600H1080V1920H0Z", T("t2")));
    s += t < b ? g(txt("遅さ", 0, 0, 330, { st: PAPER, sw: 40 }), 540, 330, pop(t, c[3] + .1)) + (prog(t, at(3, .24), .2) > 0 ? [[96, INK], [60, ACC]].map(([w, c]) => ink([[130, 420], [130 + 820 * prog(t, at(3, .24), .2), 420 - 180 * prog(t, at(3, .24), .2)]], w, c)).join("") : "") : focus(540, 330, 470, 210, 100, 2) + g(R(-470, -190, 940, 380, ACC, 12) + txt("退屈さ", 0, 6, 290), 540, 330, k, -3);
    crowd.forEach((o, q) => { const x = 160 + q * 254, y = 1010 + (q % 2) * 70, hp = t > b + .35 + q * .16; s += g(panel(box(-122, -300, 244, 620), F("M-130 -310H130V330H-130Z", hp ? PAPER : T("t2")) + g(person({ ...o, eyes: hp ? "smile" : "dead", mouth: hp ? "open" : "flat", blush: hp, brow: hp ? 0 : -.6 }), 0, 0, .78), 10), x, y, 1 + .08 * Math.sin(Math.PI * prog(t, b + .35 + q * .16, .25))) + flower(x + 80, y - 270, pop(t, b + .4 + q * .16), t * 40) });
    over = sfxt("ヒマ…", 850, 640, 100, 8, hap ? 0 : pop(t, c[3] + .4)) + sfxt("キラッ", 300, 640, 120, -8, hap ? pop(t, b + .6) : 0, INK, ACC);
  } else if (i == 4) {
    const b = at(4, .5), k = out(prog(t, c[4], .5)), z = mix(.55, 1, k) + .06 * prog(t, c[4], 4.5), gl = t > b;
    const inner = F("M200 300H900V1100H200Z", PAPER) + (gl ? grad("em2", 250, 330, 580, 700, (u, v) => .5 - Math.hypot(u - .5, v - .5)) + g(txt("？", 0, 0, 430, { st: ACC, sw: 50 }), 540, 680, pop(t, b), Math.sin(t * 4) * 5) : grad("em", 250, 330, 580, 700, (u, v) => cl((u + v - .9) * .8)));
    s = F("M0 0H1080V1920H0Z") + g(panel(box(0, 0, 1080, 1920), lift(inner, gl), 16), 540 - 540 * z, 760 - 760 * z, z);
    over = g(R(-190, -76, 380, 152, INK, 8, 0, PAPER) + txt("そして今", 0, 2, 82, { fill: PAPER }), 260, 150, pop(t, c[4] + .15) * (gl ? 0 : 1)) + sfxt("大切な役目", 540, 175, 165, -4, pop(t, b + .1), INK, ACC);
  } else if (i == 5) {
    const b = at(5, .28), e = at(5, .66), k = out(prog(t, e - .1, .25)), o = ease(prog(t, b, .7));
    const inner = F("M200 300H900V1100H200Z", PAPER) + grad("i5", 250, 330, 580, 700, (u, v) => .3 - v * .3) + doors(370, 350, 340, 640, o, PAPER) + (o > .5 ? sfxt("うしろOK", 565, 440, 74, -4, pop(t, b + .6), INK, ACC) : "") + g(chairF({ look: t > b ? [.8, -.7] : [0, 0], eyes: "open", mouth: t > b + .7 ? "open" : "smile" }), 500, 790, .62);
    s = g(lift(inner, 1), 540 - 540 * 1.04, -110, 1.04) + g(chairB(), 540, 1240, 1.0);
    over = g(R(-330, -66, 660, 132, INK, 0) + txt("鏡＝バックミラー", 0, 2, 74, { fill: PAPER }), 540, 130, pop(t, b + .2) * (t < e ? 1 : 0));
    if (k > 0) { const m = ease(prog(t, e + .1, 1.4)); s += g(panel([[40, 780], [1040, 700], [1040, 1400], [40, 1400]], grad("s5", 40, 700, 1000, 700, (u, v) => .3 - v * .4) + F("M40 1330H1040V1400H40Z", T("t3")) + P("M40 1330H1040", "none", 9) + R(620, 740, 400, 590, PAPER, 14) + F("M620 740h400v590h-400Z", T("t2")) + R(960, 860, 44, 330, ACC, 9) + g(chairS(-m * 200), mix(790, 330, m), 1330, 1.15) + g(P("M150 -34H-60V-84L-170 0L-60 84V34H150Z", ACC, 9), 440, 880, pop(t, e + .3)) + sfxt("スーッ", 250, 1010, 100, -6, m > .3 ? 1 : 0)), 0, 800 * (1 - k)) }
  } else {
    const b = at(6, .44);
    if (t < b) { const p = prog(t, at(6, .12), .55), a = Math.cos(Math.PI * ease(p)), sd = a < 0;
      const card = sd ? R(-320, -470, 640, 940, ACC, 14) + panel(box(-280, -430, 560, 860), g(chairF({ mouth: "open" }), 0, -60, .82) + txt("誰かの安全", 0, 370, 92, { st: PAPER, sw: 24 }), 9) : R(-320, -470, 640, 940, PAPER, 14) + panel(box(-280, -430, 560, 860), F("M-280 -430H280V430H-280Z", T("t1")) + g(person(), 0, 0, 1.02) + F("M-280 300H280V430H-280Z", PAPER) + txt("身だしなみ", 0, 366, 92), 9);
      s = focus(540, 760, 430, 570, 110, 1 + Math.floor(t * 8) % 3, sd ? ACC : INK, sd ? 1.8 : 1) + `<g transform="translate(540 770) scale(${Math.max(.02, Math.abs(a)).toFixed(3)} 1)">${card}</g>`; over = sfxt("クルッ", 830, 190, 150, 8, pop(t, at(6, .14)));
    } else { const k = out(prog(t, b, .45));
      const inner = F("M200 300H900V1100H200Z", PAPER) + grad("i6", 250, 330, 580, 700, (u, v) => .25 - v * .3) + doors(370, 350, 340, 640, 1, PAPER) + g(chairF({ eyes: "smile", mouth: "open", blush: 1 }), 540, 790, .62);
      s = lift(inner, 1) + g(chairB(), 620, 1340, .86) + g(person({ eyes: "smile", mouth: "smile", blush: 1 }), mix(480, 190, k), 1120, .95) + sfxt("どうぞ", 190, 800, 110, -8, pop(t, b + .55), INK, PAPER);
      over = g(txt("誰かの安全を映す鏡", 0, 0, 104, { st: ACC, sw: 34 }), 540, 190, pop(t, b + .5)) }
  }
  return art(s + over) + captions(CAPS, t, 1560);
}
