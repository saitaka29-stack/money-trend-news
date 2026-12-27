// 漫画ふうの絵を SVG で描く部品集。各動画の scene.js が frame(t) で1コマ分の SVG 文字列を返す
const X = 1080, Y = 1920, INK = "#111", PAPER = "#fff";
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, k) => a + (b - a) * k;
const prog = (t, a, d) => cl((t - a) / d), ease = x => x * x * (3 - 2 * x), out = x => 1 - (1 - x) ** 3;
const pop = (t, a, d = .22) => { const x = (t - a) / d; return x < 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2 };
const rnd = s => { let a = s * 7919 + 13; return () => { a = (a * 1103515245 + 12345) % 2147483648; return a / 2147483648 } };
const n1 = x => x.toFixed(1);
let _id = 0; const uid = () => "u" + (_id++);
const g = (s, x = 0, y = 0, k = 1, r = 0, kx = 1) => `<g transform="translate(${n1(x)} ${n1(y)}) rotate(${n1(r)}) scale(${(k * kx).toFixed(4)} ${k.toFixed(4)})">${s}</g>`;
const op = (s, o) => `<g opacity="${o.toFixed(3)}">${s}</g>`;
const P = (d, fill = "none", w = 6, st = INK, ex = "") => `<path d="${d}" fill="${fill}" stroke="${st}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${ex}/>`;
const F = (d, fill = INK) => `<path d="${d}" fill="${fill}"/>`;
const R = (x, y, w, h, fill = PAPER, sw = 6, rx = 0, st = INK) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const C = (x, y, r, fill = PAPER, sw = 6, st = INK) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const El = (x, y, a, b, fill = PAPER, sw = 6, st = INK) => `<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
// 入り抜きのある線（両端が細いペンの線）
function ink(p, w = 10, col = INK) {
  const q = []; for (let i = 0; i <= 16; i++) { const u = i / 16, v = 1 - u; const [a, b, c] = p.length == 3 ? p : [p[0], [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2], p[1]];
    q.push([v * v * a[0] + 2 * u * v * b[0] + u * u * c[0], v * v * a[1] + 2 * u * v * b[1] + u * u * c[1]]) }
  const L = [], M = []; q.forEach((c, i) => { const a = q[Math.max(0, i - 1)], b = q[Math.min(16, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, h = w / 2 * Math.sin(Math.PI * i / 16) ** .7; L.push([c[0] - dy / l * h, c[1] + dx / l * h]); M.unshift([c[0] + dy / l * h, c[1] - dx / l * h]) });
  return F("M" + L.concat(M).map(c => n1(c[0]) + " " + n1(c[1])).join("L") + "Z", col);
}
// 文字
const FONT = { t: "Dela", s: "Reggae", c: "MPR" };
function txt(s, x, y, size, o = {}) {
  const { f = "t", fill = INK, st = PAPER, sw = 0, a = "middle", hl = null, ls = 0 } = o;
  const spans = s.split(/(\[[^\]]*\])/).filter(Boolean).map(p => p[0] == "[" ? `<tspan fill="${hl || fill}">${p.slice(1, -1)}</tspan>` : `<tspan>${p}</tspan>`).join("");
  const base = `x="${n1(x)}" y="${n1(y)}" font-family="${FONT[f]}" font-size="${size}" text-anchor="${a}" dominant-baseline="central" letter-spacing="${ls}"`;
  return (sw ? `<text ${base} fill="${st}" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round">${s.replace(/[\[\]]/g, "")}</text>` : "") + `<text ${base} fill="${fill}">${spans}</text>`;
}
const vtxt = (s, x, y, size, o = {}) => [...s].map((c, i) => txt(c, x, y + i * size * 1.06, size, o)).join("");
// 描き文字（ドン！など）
const sfxt = (s, x, y, size, r = -8, k = 1, fill = INK, st = PAPER) => k <= 0 ? "" : g(txt(s, 0, 0, size, { f: "s", fill, st, sw: size * .2 }), x, y, k, r);
// スクリーントーン
const DEFS = (() => { let s = ""; for (const [n, r, st, c] of [["t1", 2.1, 14, INK], ["t2", 3.4, 14, INK], ["t3", 4.8, 14, INK], ["t4", 6.4, 14, INK], ["w1", 2.4, 16, PAPER], ["w2", 4, 16, PAPER]]) s += `<pattern id="${n}" width="${st}" height="${st}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="${st / 2}" cy="${st / 2}" r="${r}" fill="${c}"/></pattern>`;
  s += `<pattern id="hz" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="12" fill="${INK}"/></pattern>`; return s })();
const T = n => `url(#${n})`;
// 濃さが変わるトーン fn(u,v)=0..1
const _c = {}; function grad(key, x, y, w, h, fn, col = INK, st = 18) { return _c[key] ??= (() => { let d = ""; for (let j = 0, yy = y; yy < y + h; yy += st / 2, j++) for (let xx = x + (j % 2) * st / 2; xx < x + w; xx += st) { const r = Math.sqrt(cl(fn((xx - x) / w, (yy - y) / h))) * st * .62; if (r > .8) d += `M${n1(xx - r)} ${n1(yy)}a${n1(r)} ${n1(r)} 0 1 0 ${n1(2 * r)} 0a${n1(r)} ${n1(r)} 0 1 0 ${n1(-2 * r)} 0` } return F(d, col) })() }
// 集中線
function focus(cx, cy, rx, ry, n = 90, seed = 1, col = INK, w = 1) { const r = rnd(seed); let d = ""; for (let i = 0; i < n; i++) { const a = (i + r()) / n * 2 * Math.PI, k = 1 + r() * .55, h = (.004 + r() * .02) * w, L = 2300, c = Math.cos, s = Math.sin; d += `M${n1(cx + c(a) * rx * k)} ${n1(cy + s(a) * ry * k)}L${n1(cx + c(a - h) * L)} ${n1(cy + s(a - h) * L)}L${n1(cx + c(a + h) * L)} ${n1(cy + s(a + h) * L)}Z` } return F(d, col) }
// 流線（縦・横）
function streak(x, y, w, h, n, seed, vert = 1, col = INK) { const r = rnd(seed); let s = ""; for (let i = 0; i < n; i++) { const a = r(), b = r() * .5, l = .3 + r() * .5, k = 3 + r() * 9; s += vert ? ink([[x + a * w, y + b * h], [x + a * w, y + (b + l) * h]], k, col) : ink([[x + b * w, y + a * h], [x + (b + l) * w, y + a * h]], k, col) } return s }
// コマ：poly の中に絵を切り抜いて黒枠
function panel(pts, s, sw = 11, bg = PAPER) { const i = uid(), d = "M" + pts.map(p => p.map(n1).join(" ")).join("L") + "Z"; return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${F(d, bg)}${s}</g>${sw ? P(d, "none", sw, INK, 'style="stroke-linejoin:miter"') : ""}` }
const box = (x, y, w, h, sk = 0) => [[x, y], [x + w, y], [x + w, y + h - sk], [x, y + h]];
// 吹き出し
function balloon(x, y, rx, ry, lines, size, k = 1, tail = null, kind = "n", o = {}) {
  if (k <= 0) return ""; let d = "";
  if (kind == "shout") { const r = rnd(o.seed || 3), n = 22; for (let i = 0; i < n * 2; i++) { const a = i / n * Math.PI, q = i % 2 ? .98 : 1.18 + r() * .22; d += (i ? "L" : "M") + n1(Math.cos(a) * rx * q) + " " + n1(Math.sin(a) * ry * q) } d += "Z" }
  else d = `M${-rx} 0A${rx} ${ry} 0 1 1 ${rx} 0A${rx} ${ry} 0 1 1 ${-rx} 0Z`;
  const bg = o.bg || PAPER, fg = o.fg || INK; let tl = "", tf = "";
  if (tail) { const [tx, ty] = tail, l = Math.hypot(tx, ty), ux = -ty / l * 32, uy = tx / l * 32, bx = tx / l * rx * .75, by = ty / l * ry * .8, p = `M${n1(bx + ux)} ${n1(by + uy)}L${tx} ${ty}L${n1(bx - ux)} ${n1(by - uy)}`; tl = P(p, bg, 14, fg); tf = P(p, bg, 0, "none") }
  return g(tl + P(d, bg, 7, fg) + tf + lines.map((l, i) => txt(l, 0, (i - (lines.length - 1) / 2) * size * 1.22, size, { f: "c", fill: fg, hl: o.hl })).join(""), x, y, k);
}
// ナレーション枠（字幕）
let ACC = "#0bb";
const _cv = document.createElement("canvas").getContext("2d");
const wid = (s, size) => (_cv.font = size + "px MPR", _cv.measureText(s).width);
function caption(lines, y = 1560, k = 1, size = 76) { if (k <= 0) return ""; const ws = lines.map(l => wid(l.replace(/[\[\]]/g, ""), size)), w = Math.max(...ws) + 76, h = lines.length * size * 1.3 + 40; let s = "";
  lines.forEach((l, i) => { const yy = (i - (lines.length - 1) / 2) * size * 1.3; let x = -ws[i] / 2; for (const p of l.split(/(\[[^\]]*\])/).filter(Boolean)) { const q = p.replace(/[\[\]]/g, ""), a = wid(q, size); if (p[0] == "[") s += F(`M${x - 4} ${yy + size * .02}H${x + a + 4}V${yy + size * .56}H${x - 4}Z`, ACC); x += a } s += txt(l.replace(/[\[\]]/g, ""), 0, yy, size, { f: "c" }) });
  return g(R(-w / 2 + 12, -h / 2 + 14, w, h, INK, 0) + R(-w / 2, -h / 2, w, h, PAPER, 8) + s, 540, y, k) }
// 字幕の一覧 [文番号, 開始割合, 終了割合, 行…] から今の1つを出す
function captions(L, t, y) { for (const [i, a, b, ...l] of L) { const s = TL.start[i] + TL.dur[i] * a, e = TL.start[i] + TL.dur[i] * b; if (t >= s && t < e) return caption(l, y, .82 + .18 * pop(t, s, .16)) } return "" }
// ---- 人物（胸から上）。頭の中心が原点、頭の幅およそ260 ----
function eye(x, kind, m, look = [0, 0], big = 1, fem = 1) { // m=-1 左 / 1 右
  const s = []; const lx = look[0] * 10, ly = look[1] * 8;
  if (kind == "closed") s.push(ink([[-36, 2], [0, 30], [36, 0]], 11));
  else if (kind == "smile") s.push(ink([[-36, 12], [0, -26], [36, 12]], 12));
  else if (kind == "dead") s.push(P("M-34 -8Q0 -22 34 -8Q30 22 0 24Q-30 22 -34 -8Z", PAPER, 5), C(lx, ly + 4, 7, INK, 0));
  else { const h = kind == "wide" ? 40 : kind == "angry" ? 24 : 34, ir = kind == "wide" ? 15 : 25; const c = uid();
    const d = `M-36 ${-h * .25}Q-14 ${-h * 1.05} 12 ${-h}Q34 ${-h * .8} 38 ${-h * .1}Q30 ${h * .85} 2 ${h * .9}Q-28 ${h * .85} -36 ${-h * .25}Z`;
    s.push(`<clipPath id="${c}"><path d="${d}"/></clipPath>`, F(d, PAPER), `<g clip-path="url(#${c})">${El(lx, ly, ir, ir * 1.28, INK, 0)}${El(lx, ly + ir * .55, ir * .7, ir * .5, "#888", 0)}${El(lx - 9, ly - ir * .55, ir * .36, ir * .42, PAPER, 0)}${C(lx + 9, ly + ir * .5, ir * .17, PAPER, 0)}</g>`);
    s.push(ink([[-42, -h * .1], [-4, -h * 1.75], [44, -h * .05]], fem ? 15 : 13), fem ? ink([[36, -h * .3], [50, -h * .2], [54, -h * .65]], 7) : "", ink([[-16, h * .98], [6, h * 1.08], [26, h * .72]], 5)); }
  return g(s.join(""), x, 18, big, 0, m) }
function face(o = {}) { const { eyes = "open", mouth = "smile", brow = 0, look = [0, 0], blush = 0, fem = 0, sweat = 0, shade = 0, old = 0 } = o; let s = "";
  const jaw = fem ? "M-124 -40C-128 40 -104 92 -56 128Q0 166 56 128C104 92 128 40 124 -40C120 -150 -120 -150 -124 -40Z" : "M-126 -40C-128 44 -112 86 -66 130Q0 178 66 130C112 86 128 44 126 -40C120 -152 -120 -152 -126 -40Z";
  s += El(-128, 24, 20, 34, PAPER, 6) + El(128, 24, 20, 34, PAPER, 6) + P(jaw, PAPER, 7);
  if (shade) s += F("M-124 -60L124 -60L124 -6Q0 40 -124 -6Z", T("t2"));
  s += eye(-56, eyes, -1, [-look[0], look[1]], fem ? 1.08 : .88, fem) + eye(56, eyes, 1, look, fem ? 1.08 : .88, fem);
  const b = brow * 22; s += ink([[-96, -44 - b * .6], [-62, -66 - b * .1], [-22, -46 + b]], fem ? 8 : 14) + ink([[96, -44 - b * .6], [62, -66 - b * .1], [22, -46 + b]], fem ? 8 : 14);
  s += ink([[2, 52], [10, 66], [-4, 68]], 6);
  if (mouth == "smile") s += ink([[-30, 92], [0, 116], [32, 90]], 8);
  if (mouth == "flat") s += ink([[-24, 102], [0, 99], [24, 103]], 8);
  if (mouth == "frown") s += ink([[-30, 110], [0, 86], [30, 110]], 9);
  if (mouth == "wavy") s += P("M-30 102q8 -12 15 0t15 0t15 0t15 0", "none", 6);
  if (mouth == "o") s += El(0, 102, 12, 16, INK, 0);
  if (mouth == "open") s += P("M-36 86Q0 96 36 86Q30 130 0 130Q-30 130 -36 86Z", INK, 6) + F("M-18 122Q0 106 18 122Q0 132 -18 122Z", "#bbb");
  if (mouth == "yell") s += P("M-46 82Q0 66 46 82Q46 146 0 148Q-46 146 -46 82Z", INK, 6) + F("M-36 84Q0 74 36 84L32 95Q0 88 -32 95Z", PAPER) + F("M-24 138Q0 110 24 138Q0 146 -24 138Z", "#bbb");
  if (mouth == "grin") s += P("M-70 78Q0 128 70 78Q50 136 0 138Q-50 136 -70 78Z", PAPER, 7) + P("M-46 96V120M-22 106V132M0 109V136M22 106V132M46 96V120", "none", 4);
  if (blush) for (const m of [-1, 1]) for (let i = 0; i < 4; i++) s += ink([[m * 78 + i * 12 - 24, 74], [m * 78 + i * 12 - 32, 90]], 5);
  if (old) s += ink([[-54, 74], [-70, 92], [-58, 112]], 6) + ink([[54, 74], [70, 92], [58, 112]], 6) + ink([[-40, -96], [0, -104], [40, -96]], 5);
  return s }
const HAIR = {
  man: [F("M-142 10C-176 -150 -90 -208 10 -204C130 -204 170 -110 142 10L124 -30Q120 -70 104 -92Z"), F("M-142 6L-128 -96Q-60 -180 60 -172Q136 -140 142 6L122 -34L112 -88L84 -52L70 -96L30 -44L18 -98L-30 -46L-44 -98L-84 -44L-98 -84L-122 -30Z") + ink([[-84, -140], [-20, -176], [50, -158]], 11, PAPER) + ink([[-60, -128], [-20, -148], [16, -144]], 5, PAPER)],
  woman: [F("M-150 -20C-176 -210 170 -216 152 -20C160 90 176 170 150 236Q110 214 96 236L-98 236Q-120 212 -152 236C-172 160 -160 90 -150 -20Z"), F("M-146 40C-168 -120 -110 -196 0 -196C112 -196 168 -120 146 40Q132 -20 118 -56Q70 -70 40 -118Q0 -64 -96 -52Q-124 -10 -146 40Z") + ink([[-96, -116], [-30, -168], [60, -146]], 12, PAPER) + ink([[-134, 80], [-140, 140], [-128, 200]], 6, PAPER) + ink([[134, 70], [142, 140], [128, 200]], 6, PAPER)],
  bob: [P("M-148 -20C-170 -206 168 -206 148 -20Q170 60 152 124Q120 140 100 120L-100 120Q-120 140 -152 124Q-168 60 -148 -20Z", PAPER, 7) + F("M-148 -20C-170 -206 168 -206 148 -20Q170 60 152 124Q120 140 100 120L-100 120Q-120 140 -152 124Q-168 60 -148 -20Z", T("t3")), P("M-140 14C-160 -120 -100 -188 0 -188C104 -188 160 -120 140 14Q126 -30 120 -52Q0 -84 -120 -52Q-128 -20 -140 14Z", PAPER, 7) + F("M-140 14C-160 -120 -100 -188 0 -188C104 -188 160 -120 140 14Q126 -30 120 -52Q0 -84 -120 -52Q-128 -20 -140 14Z", T("t3")) + ink([[-70, -166], [-104, -120], [-108, -56]], 8) + ink([[-20, -180], [-50, -130], [-52, -68]], 8) + ink([[20, -180], [30, -130], [22, -72]], 8) + ink([[70, -166], [92, -120], [84, -60]], 8) + ink([[-60, -178], [0, -150], [70, -176]], 16, PAPER)],
  slick: [F("M-138 0C-160 -140 -80 -186 0 -186C90 -186 158 -130 138 0L122 -20L112 -84L-112 -84L-122 -20Z"), F("M-134 -8Q-150 -176 0 -184Q150 -176 134 -8L120 -60Q60 -118 -20 -108Q-92 -100 -120 -56Z") + ink([[-70, -120], [0, -168], [80, -140]], 7, PAPER) + ink([[-40, -118], [10, -142], [70, -124]], 5, PAPER)],
  gray: [F("M-138 0L-138 -30Q-150 -178 0 -182Q150 -178 138 -30L138 0L110 -60H-110Z", PAPER) + P("M-134 14Q-164 -20 -146 -70Q-140 -176 0 -182Q140 -176 146 -70Q164 -20 134 14", PAPER, 7), P("M-134 12Q-158 -30 -144 -76Q-110 -60 -118 -20ZM134 12Q158 -30 144 -76Q110 -60 118 -20Z", PAPER, 6) + ink([[-140, -50], [-128, -30], [-130, 0]], 5) + ink([[140, -50], [128, -30], [130, 0]], 5) + ink([[-70, -132], [0, -156], [70, -132]], 5)] };
function body(k) { // 肩から胸
  const neck = P("M-44 110V190H44V110", PAPER, 7) + F("M-42 134Q0 178 42 134V160Q0 186 -42 160Z", T("t3"));
  if (k == "suit") return neck + F("M-250 415H250V1000H-250Z") + F("M-250 420Q-250 230 -90 192L0 300L90 192Q250 230 250 420Z") + P("M-52 184L0 300L52 184L60 420H-60Z", PAPER, 6) + F("M-16 214H16L24 250L12 262L24 400H-24L-12 262L-24 250Z") + ink([[-90, 194], [-70, 280], [-8, 400]], 7, PAPER) + ink([[90, 194], [70, 280], [8, 400]], 7, PAPER) + ink([[-172, 300], [-164, 360], [-168, 420]], 5, PAPER) + ink([[172, 300], [164, 360], [168, 420]], 5, PAPER);
  const d = "M-220 420Q-226 232 -76 190Q0 250 76 190Q226 232 220 420Z";
  return neck + P(d, PAPER, 7) + (k == "tone" ? F(d, T("t2")) : k == "knit" ? F(d, T("hz")).replace("/>", ' opacity=".55"/>') : "") + ink([[-140, 310], [-130, 360], [-136, 420]], 7) + ink([[140, 310], [130, 360], [136, 420]], 7) }
function person(o = {}) { const [b, f] = HAIR[o.hair || "man"]; const nod = o.nod || 0; return g(b, 0, nod) + body(o.body || "suit") + g(face(o) + f + (o.sweat ? P("M104 -60q34 52 0 64q-34 -12 0 -64Z", PAPER, 6) : ""), 0, nod) }
// 影の男（帽子・白い笑い）
function shadow(o = {}) { const { eye = 1, grin = 1 } = o; return F("M-560 900Q-560 330 -190 230L-110 150V60H110V150L190 230Q560 330 560 900Z") + F("M-140 -60Q-150 110 0 190Q150 110 140 -60Z") + F("M-290 -66Q0 -8 290 -66Q300 -104 160 -112L130 -270Q0 -310 -130 -270L-160 -112Q-300 -104 -290 -66Z") + P("M-160 -112L-130 -270Q0 -310 130 -270L160 -112", "none", 6, PAPER) + ink([[-150, -112], [0, -76], [150, -112]], 12, PAPER) + ink([[-276, -72], [0, -18], [276, -72]], 7, PAPER) + ink([[-188, 236], [-360, 300], [-470, 470]], 9, PAPER) + ink([[188, 236], [360, 300], [470, 470]], 9, PAPER) + ink([[-110, 200], [-60, 330], [0, 480]], 8, PAPER) + ink([[110, 200], [60, 330], [0, 480]], 8, PAPER)
  + (eye > .05 ? g(F("M-90 -4Q-56 -26 -22 10Q-58 18 -90 -4Z", PAPER) + F("M90 -4Q56 -26 22 10Q58 18 90 -4Z", PAPER) + C(-52, 2, 6, ACC, 0) + C(52, 2, 6, ACC, 0), 0, 14, 1, 0).replace("scale(1.0000 1.0000)", `scale(1 ${eye.toFixed(2)})`) : "")
  + (grin > .05 ? `<g transform="translate(0 84) scale(${grin.toFixed(2)} ${grin.toFixed(2)})">` + F("M-92 -22Q0 34 92 -22Q62 54 0 56Q-62 54 -92 -22Z", PAPER) + P("M-60 0V34M-34 10V50M-10 14V56M14 14V56M38 9V48M62 -2V32", "none", 4) + "</g>" : "") }
// ダイヤの指輪（原点＝輪の中心、輪の半径100）
function gem(k = 1, glow = 0) { const c = ACC; return g((glow ? [0, 45, 90, 135].map((a, i) => g(ink([[0, -230 * glow * (i % 2 ? .6 : 1)], [0, 230 * glow * (i % 2 ? .6 : 1)]], 16, c), 0, 0, 1, a)).join("") : "") + P("M-78 -20L-46 -58H46L78 -20L0 66Z", PAPER, 8) + F("M-78 -20L-46 -58H46L78 -20Z", c + "88") + F("M-30 -20H30L0 66Z", c + "bb") + P("M-78 -20H78M-46 -58L-30 -20L0 -58L30 -20L46 -58M-30 -20L0 66L30 -20", "none", 5), 0, 0, k) }
const ring = (glow = 0) => C(0, 0, 100, "none", 34) + C(0, 0, 100, "none", 20, PAPER) + ink([[-88, 40], [-60, 92], [10, 102]], 8) + P("M-30 -98L-44 -128M30 -98L44 -128", "none", 14) + g(gem(1, glow), 0, -160);
// 手書きらしい線のゆれ
function page(s, t, rough = 1.7) { const sd = 1 + Math.floor(t * 8) % 3; return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>${DEFS}<filter id="rough" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="${sd}"/><feDisplacementMap in="SourceGraphic" scale="${rough * 2}" xChannelSelector="R" yChannelSelector="G"/></filter></defs><rect width="1080" height="1920" fill="#fff"/>${s}</svg>` }
const art = s => `<g filter="url(#rough)">${s}</g>`;

// 影絵の人物（太い線で作る）。足もとが原点
const limb = (d, w, c) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const rim = (f, w = 12) => f(w, PAPER) + f(0, INK);
const kneel = () => rim((e, c) => limb("M-20 -120L-34 -24L-150 -18", 52 + e, c) + limb("M-10 -118L104 -132L104 -20L136 -16", 50 + e, c) + limb("M-14 -130L6 -262", 92 + e, c) + limb("M14 -278L84 -214L168 -286", 32 + e, c) + limb("M12 -300L16 -340", 34 + e, c) + `<circle cx="22" cy="-378" r="${50 + e / 2}" fill="${c}"/>` + limb("M-18 -404Q10 -436 58 -414", 26 + e, c));
const stand = () => rim((e, c) => `<path d="M-34 -400Q-52 -300 -40 -280Q-96 -150 -84 -96Q0 -70 84 -96Q92 -150 36 -280Q50 -330 40 -400Z" fill="${c}" stroke="${c}" stroke-width="${10 + e}" stroke-linejoin="round"/>` + limb("M-22 -90L-22 -8L-44 -4M22 -90L22 -8L0 -4", 24 + e, c) + limb("M34 -376L-6 -330L-40 -440", 26 + e, c) + limb("M0 -400V-440", 28 + e, c) + `<circle cx="0" cy="-478" r="${48 + e / 2}" fill="${c}"/>` + `<path d="M-30 -516Q20 -548 52 -498Q74 -420 96 -350Q50 -340 30 -380L20 -470Z" fill="${c}" stroke="${c}" stroke-width="${8 + e}" stroke-linejoin="round"/>`);
// 白い手袋の手（下向きにつまむ）と黒い袖
const glove = () => F("M-84 -900H84V-150H-84Z") + ink([[-50, -800], [-44, -500], [-52, -200]], 8, PAPER) + P("M-76 -170H76V-110H-76Z", PAPER, 8) + P("M-70 -110Q-96 -20 -58 24Q-46 70 -20 70Q-4 70 -2 40Q4 84 30 72Q48 62 44 24Q74 40 78 0Q92 -50 70 -110Z", PAPER, 8) + P("M-26 -96V-50M4 -96V-46M34 -96V-50M-2 40V8M44 24V-6", "none", 6);
// 後ろ姿
const back = (k = "suit") => (k == "suit" ? F("M-250 415H250V1000H-250Z") + F("M-250 420Q-250 230 -80 184H80Q250 230 250 420Z") + ink([[0, 210], [4, 320], [0, 420]], 6, PAPER) + ink([[-172, 290], [-160, 360], [-166, 420]], 6, PAPER) + ink([[172, 290], [160, 360], [166, 420]], 6, PAPER) + ink([[-70, 186], [0, 206], [70, 186]], 10, PAPER) : P("M-220 1000V420Q-226 232 -76 184H76Q226 232 220 420V1000Z", PAPER, 7) + F("M-220 1000V420Q-226 232 -76 184H76Q226 232 220 420V1000Z", T("t2"))) + P("M-46 100V190H46V100Z", PAPER, 7) + El(-130, 20, 18, 32) + El(130, 20, 18, 32) + F("M-138 20C-166 -150 -80 -204 6 -202C120 -202 168 -130 138 20Q120 110 60 128L40 112L16 134L-10 114L-40 132L-66 118Q-124 96 -138 20Z") + ink([[-90, -120], [-20, -170], [60, -150]], 12, PAPER) + ink([[-60, -110], [-10, -136], [30, -132]], 5, PAPER);
