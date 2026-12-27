// 婚約指輪「給料3か月分」は誰が決めた？
ACC = "#19c8e6";
const S = TL.start, D = TL.dur, at = (i, a = 0) => S[i] + D[i] * a;
const CAPS = [[0, 0, .54, "婚約指輪は", "[給料の3か月分]"], [0, .54, 1.03, "これ、[誰が決めた]と", "思いますか？"],
  [1, 0, .4, "[法律]でも"], [1, .4, 1.1, "[昔からのしきたり]でも", "ありません"],
  [2, 0, .58, "1970年代に", "[ダイヤの会社]が広めた"], [2, .58, 1.07, "[広告の言葉]なんです"],
  [3, 0, .34, "[1967年]、日本で"], [3, .34, .74, "ダイヤの婚約指輪を", "もらう人は"], [3, .74, 1.06, "およそ[5%]"],
  [4, 0, .34, "それが[14年ほど]で"], [4, .34, .68, "およそ[60%]まで増えた"], [4, .68, 1.07, "と言われています"],
  [5, 0, .36, "値段に[迷う人]へ"], [5, .36, 1.1, "会社が先に", "[「ものさし」]を渡した"],
  [6, 0, .42, "[基準を作った人]が", "値段を動かす"], [6, .45, .66, "あなたのその", "[「普通」]も"], [6, .66, 1.2, "誰かが[作った言葉]", "かもしれません"]];
const stars = (() => { const r = rnd(5); let s = ""; for (let i = 0; i < 46; i++) { const x = r() * 1080, y = r() * 900, k = 3 + r() * 7; s += F(`M${n1(x)} ${n1(y - k * 2)}L${n1(x + k * .5)} ${n1(y - k * .5)}L${n1(x + k * 2)} ${n1(y)}L${n1(x + k * .5)} ${n1(y + k * .5)}L${n1(x)} ${n1(y + k * 2)}L${n1(x - k * .5)} ${n1(y + k * .5)}L${n1(x - k * 2)} ${n1(y)}L${n1(x - k * .5)} ${n1(y - k * .5)}Z`, PAPER) } return s })();
const city = (() => { const r = rnd(9); let s = ""; for (let x = -40; x < 1120;) { const w = 60 + r() * 90, h = 110 + r() * 260; s += R(x, 1360 - h, w, h + 40, INK, 4, 0, PAPER); for (let j = 0; j < h / 34 - 1; j++) for (let i = 0; i < w / 26 - 1; i++) if (r() > .55) s += F(`M${n1(x + 12 + i * 26)} ${n1(1376 - h + j * 34)}h12v16h-12Z`, PAPER); x += w } return s })();
// プロポーズの場面。str=糸の濃さ sh=背後の影の濃さ
function propose(t, { str = 0, sh = 0, gl = 1 } = {}) {
  let s = F("M0 0H1080V1920H0Z") + stars;
  s += C(560, 880, 370, PAPER, 0) + grad("moon", 190, 510, 740, 740, (u, v) => { const d = Math.hypot(u - .5, v - .5); return d > .47 ? 0 : cl((v - .55) * 1.1) });
  if (sh) s += op(g(shadow({ eye: sh, grin: sh }), 560, 760, 1.32), cl(sh * 2));
  s += city + F("M0 1385H1080V1920H0Z", PAPER) + grad("flo", 0, 1390, 1080, 530, (u, v) => .15 + v * .8);
  if (str) { const L = (x, y, x2) => ink([[x2, -60], [(x + x2) / 2 + Math.sin(t * 3) * 10, y / 2], [x, y]], 9, ACC); s += op(L(410, 975, 380) + L(520, 1105, 520) + L(752, 860, 760) + L(700, 1000, 690), str) }
  s += g(kneel(), 360, 1420, 1.12) + g(stand(), 750, 1420, 1.12);
  s += g(gem(.42, gl * (1 + .25 * Math.sin(t * 7))), 562, 1072);
  return s }
const title = (t, k) => g(txt("給料3か月分", 0, 0, 150, { fill: PAPER, st: INK, sw: 40 }), 540, 190, k) + g(txt("誰が決めた？", 0, 0, 160, { fill: ACC, st: INK, sw: 40 }), 540, 370, k * (1 + .02 * Math.sin(t * 8)));
const bride = (hit) => HAIR.woman[0] + body("plain") + face({ fem: 1, eyes: hit ? "smile" : "open", mouth: hit ? "open" : "flat", blush: hit }) + HAIR.woman[1];
const cross = (k, x, y, r) => k <= 0 ? "" : op([[90, INK], [56, ACC]].map(([w, c]) => ink([[x - r, y - r], [x + r * cl(k * 2) * 2 - r, y - r + r * 2 * cl(k * 2)]], w, c) + (k > .5 ? ink([[x + r, y - r], [x + r - r * 4 * (cl(k) - .5), y - r + r * 4 * (cl(k) - .5)]], w, c) : "")).join(""), 1);

function frame(t) {
  const c = [0, 1, 2, 3, 4, 5, 6].map(i => i ? S[i] - .16 : 0); let i = 6; while (t < c[i]) i--;
  const u = t - c[i]; let s = "", over = "";
  if (i == 0) {
    const b = at(0, .54), z = 1 + .05 * cl(t / 2.5);
    if (t < b) { s = g(propose(t), 540 - 540 * z, 900 - 900 * z, z); over = title(t, 1) }
    else { const k = pop(t, b, .25); s = F("M0 0H1080V1920H0Z") + focus(540, 930, 330, 380, 110, 1 + Math.floor(t * 10) % 3, PAPER, 1.1) + g(ring(1 + .2 * Math.sin(t * 8)), 540, 1010, 1.75 * k); over = g(txt("誰が", 0, -90, 190, { fill: PAPER, st: INK, sw: 40 }) + txt("決めた？", 0, 120, 220, { fill: ACC, st: INK, sw: 44 }), 540, 330, k) }
  } else if (i == 1) {
    const b = at(1, .4), k2 = out(prog(t, b - .1, .22));
    const book = P("M-190 -130L150 -170L210 130L-130 180Z", INK, 9) + P("M-130 180L210 130L214 160L-124 212Z", PAPER, 7) + ink([[-120, 196], [40, 172], [205, 146]], 4) + g(txt("法律", 0, 0, 120, { fill: PAPER }), 10, 0, 1, -7) + P("M-165 -108L130 -143L183 112L-112 156Z", "none", 5, PAPER);
    const tori = P("M-250 -190Q0 -150 250 -190L240 -140Q0 -106 -240 -140Z", INK, 6) + R(-200, -70, 400, 34, INK) + P("M-150 -130L-172 250H-122L-104 -130ZM150 -130L172 250H122L104 -130Z", INK, 6) + R(-26, -120, 52, 56, PAPER, 6);
    s = F("M0 0H1080V1920H0Z");
    s += g(panel([[40, 60], [1040, 60], [1040, 690], [40, 790]], focus(540, 410, 380, 270, 80, 2) + g(book, 520, 430, 1.25)), 0, -900 * (1 - out(prog(t, c[1], .2))));
    s += g(panel([[40, 830], [1040, 730], [1040, 1390], [40, 1390]], grad("to", 40, 720, 1000, 680, (u, v) => .3 - v * .35) + F("M40 1330H1040V1400H40Z", T("t3")) + g(tori, 560, 1090, 1.1)), 1100 * (1 - k2), 0);
    const x1 = prog(t, at(1, .2), .2), x2 = prog(t, at(1, .74), .2);
    over = sfxt("ちがう！", 760, 250, 130, 10, pop(t, at(1, .2) + .12), INK, ACC) + sfxt("ちがう！", 330, 1240, 150, -10, pop(t, at(1, .74) + .12), INK, ACC);
    s += cross(x1, 510, 440, 210) + cross(x2, 580, 1080, 210);
  } else if (i == 2) {
    const b = at(2, .56), op1 = ease(prog(t, c[2] + .3, 1)), dx = 430 * op1;
    if (t < b) { // 絵が裂けて影の男が出る
      s = F("M0 0H1080V1920H0Z") + focus(540, 900, 420, 480, 90, 1 + Math.floor(t * 8) % 3, "#555", .8) + g(shadow({ eye: cl(op1 * 1.5), grin: cl(op1 * 2 - .7) }), 540, 830, 1.55);
      const p = propose(t); s += g(panel([[-20, -20], [760, -20], [320, 1940], [-20, 1940]], p, 16, INK), -dx * 1.15, 0) + g(panel([[760, -20], [1100, -20], [1100, 1940], [320, 1940]], p, 16, INK), dx * 1.25, 0);
      over = sfxt("ビリッ", 540, 300, 190, -10, op1 > .02 ? pop(t, c[2] + .35) * (1 - prog(t, c[2] + 1.3, .15)) : 0, INK, PAPER) + sfxt("ニヤリ", 830, 1230, 130, 8, pop(t, c[2] + 1.5), PAPER, INK) + g(R(-240, -58, 480, 116, PAPER, 8) + txt("1970年代", 0, 2, 78), 290, 130, pop(t, c[2] + 1.5), -4);
    } else {
      const k = pop(t, b, .25), fl = Math.floor(t * 14) % 2;
      const tv = P("M-90 -330L-250 -560M90 -330L230 -580", "none", 12) + C(-250, -560, 14, INK) + C(230, -580, 14, INK) + P("M-300 330L-340 440M300 330L340 440", "none", 34) + R(-430, -340, 860, 680, PAPER, 14, 50) + F("M-430 -290Q-430 -340 -380 -340H380Q430 -340 430 -290V290Q430 340 380 340H-380Q-430 340 -430 290Z", T("t3")) + R(-385, -285, 600, 570, INK, 12, 90) + R(-365, -262, 560, 524, PAPER, 6, 90) + C(320, -190, 52) + C(320, -40, 52) + P("M320 -190L350 -225M320 -40L290 -75", "none", 12) + [90, 130, 170, 210, 250].map(y => ink([[260, y], [380, y]], 12)).join("");
      s = focus(540, 800, 470, 470, 100, 1 + Math.floor(t * 8) % 3) + g(tv + g(gem(1.05, 1), -85, -130) + txt("婚約指輪は", -85, 10, 62) + txt("給料の", -85, 90, 78) + txt("3か月分", -85, 185, 112, { st: ACC, sw: 26 }) + (fl ? ink([[-360, -60], [190, -60]], 5) : ""), 540, 860, k);
      over = sfxt("広告！", 540, 170, 230, -5, pop(t, b + .15), INK, ACC);
    }
  } else if (i == 3 || i == 4) {
    const up = i == 4 ? ease(prog(t, at(4, .05), D[4] * .5)) : 0, show3 = pop(t, at(3, .74)), n = i == 3 ? (show3 > 0 ? 1 : 0) : 1 + Math.floor(up * 11 + .001), ord = [7, 11, 3, 16, 9, 0, 18, 5, 14, 12, 1, 19];
    s = F("M0 0H1080V1920H0Z", PAPER);
    for (let q = 0; q < 20; q++) { const x = 50 + (q % 5) * 198, y = 385 + Math.floor(q / 5) * 246, hit = ord.indexOf(q) >= 0 && ord.indexOf(q) < n, e = i == 3 ? pop(t, c[3] + .05 + q * .025, .2) : 1;
      s += g(panel(box(-93, -115, 186, 230), F("M-93 -115H93V115H-93Z", hit ? ACC : T("t2")) + g(bride(hit), 0, 12, .5) + (hit ? "" : F("M-93 -115H93V115H-93Z", "#ffffff66")), 8), x + 93, y + 115, e) + (hit ? g(gem(.42, .8 + .2 * Math.sin(t * 9 + q)), x + 146, y + 196) : "") }
    const pct = i == 3 ? 5 : Math.round(5 + 55 * up), yr = i == 3 ? "1967年" : "14年後";
    over = g(R(-185, -62, 370, 124, INK, 0) + txt(yr, 0, 2, 84, { fill: PAPER }), 230, 130, pop(t, c[3] + .1)) + txt("ダイヤの婚約指輪", 230, 245, 44, { f: "c" }) + txt("をもらった人", 230, 305, 44, { f: "c" });
    over += g(txt("約" + pct + "%", 0, 0, 148, { st: ACC, sw: 36 }), 755, 205, i == 3 ? show3 : 1 + .06 * (up > 0 && up < 1 ? Math.sin(t * 40) : 0)) + txt("※1982年の米誌記事などで紹介された数字", 540, 1400, 34, { f: "c", st: PAPER, sw: 12 });
  } else if (i == 5) {
    const h = out(prog(t, at(5, .36), .45)), y = mix(-1250, 0, h), hap = t > at(5, .74);
    s = grad("wo", 0, 0, 1080, 1920, (u, v) => .5 - v * .5) + [["10万?", 190, 420, -8], ["50万?", 880, 520, 9], ["100万?", 170, 760, 6]].map(([a, x, yy, r], q) => g(P("M-150 -60H110L160 0L110 60H-150Z", PAPER, 8) + C(112, 0, 12) + txt(a, -20, 2, 68), x, yy, pop(t, c[5] + .1 + q * .12) * (hap ? 0 : 1), r + Math.sin(t * 4 + q) * 3)).join("");
    s += g(person({ eyes: hap ? "wide" : "open", mouth: hap ? "o" : "wavy", brow: -1, look: hap ? [0, -.6] : [Math.sin(t * 5), -.4], sweat: 1 }), 540, 1040, 1.25);
    s += sfxt("う〜ん…", 830, 850, 110, 8, hap ? 0 : pop(t, c[5] + .3));
    const ruler = R(-440, 0, 880, 130, ACC, 10) + Array.from({ length: 31 }, (_, q) => P(`M${-420 + q * 28} 0v${q % 10 == 0 ? 60 : 30}`, "none", 5)).join("") + txt("給料 3か月", 0, 86, 74);
    s += g(g(glove(), 0, 20, 1.5) + g(ruler, 0, 90), 540, 470 + y, 1, Math.sin(t * 2) * 1.5);
    over = sfxt("スッ…", 850, 330, 130, 8, pop(t, at(5, .55)), INK, PAPER);
  } else {
    const b = at(6, .43), e = at(6, .68);
    if (t < b) { const k = 1 + Math.min(2, Math.floor(prog(t, c[6] + .5, 1.6) * 3)), ty = 1180 - 90 * (k - 1), wob = Math.sin(t * 9) * 3;
      s = F("M0 0H1080V1920H0Z") + focus(540, 700, 430, 560, 100, 1 + Math.floor(t * 8) % 3, "#444", .8) + g(shadow(), 540, 560, 1.45) + ink([[250, 740], [300, 900], [330, ty - 80]], 10, ACC) + ink([[830, 740], [780, 900], [750, ty - 80]], 10, ACC);
      s += g(glove(), 250, 700, .95, -38) + g(glove(), 830, 700, .95, 38) + g(P("M-330 -110H330V110H-330Z", PAPER, 12) + C(-210, -76, 12) + C(210, -76, 12) + txt(k + "か月分", 0, 16, 140, { st: ACC, sw: 22 }), 540, ty, 1, wob);
      over = sfxt("クイッ", 830, 200, 140, 10, pop(t, c[6] + .5), PAPER, INK);
    } else if (t < e) { const k = pop(t, b, .25), w = Math.sin(t * 5) * 4;
      s = focus(540, 760, 480, 420, 120, 1 + Math.floor(t * 10) % 3) + [[280, 0], [460, 1], [640, 0], [820, 1]].map(([x]) => ink([[x, -40], [x + 10, 300], [x, 600]], 10, ACC)).join("") + g(txt("普通", 0, 0, 440, { st: PAPER, sw: 60 }), 540, 800, k, w);
      over = g(R(-250, -60, 500, 120, INK, 0) + txt("あなたの", 0, 2, 92, { fill: PAPER }), 540, 220, k);
    } else { const z = 1.05 - .05 * out(prog(t, e, 1.6)), sh = ease(prog(t, e + .25, .9)); s = g(propose(t, { str: cl(sh * 2), sh }), 540 - 540 * z, 900 - 900 * z, z); over = title(t, pop(t, TL.end - .55, .25)) }
  }
  return art(s + over) + captions(CAPS, t, 1560);
}
