// 2Dモーション用の部品。各動画の main.js が SCENES / CAPS / SFX / MUSIC を決める
const X = 1080, Y = 1920, INK = "#1A1420", WHITE = "#fff";
let ctx, T;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), lerp = (a, b, k) => a + (b - a) * k;
const pr = (t, a, d) => cl((t - a) / d);
const eo = k => 1 - (1 - k) ** 4, ei = k => k ** 3, eio = k => k < .5 ? 8 * k ** 4 : 1 - (-2 * k + 2) ** 4 / 2;
const spring = (t, a, f = 2.6, z = 6.5) => t <= a ? 0 : 1 - Math.exp(-z * (t - a)) * Math.cos(2 * Math.PI * f * (t - a));   // はずんで1に落ち着く
const pop = (t, a) => Math.max(0, spring(t, a, 2.4, 9));
const out = (t, a, d = .25) => 1 - ei(pr(t, a, d));
const rnd = i => { const s = Math.sin(i * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const shake = (t, a, d = .35, m = 22) => t < a || t > a + d ? 0 : Math.sin((t - a) * 75) * m * (1 - (t - a) / d) ** 2;
function at(x, y, s, r, fn) { if (s === 0) return; ctx.save(); ctx.translate(x, y); if (r) ctx.rotate(r); Array.isArray(s) ? ctx.scale(s[0], s[1]) : ctx.scale(s, s); fn(); ctx.restore(); }
function alpha(a, fn) { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= cl(a); fn(); ctx.restore(); }
function bg(c) { ctx.fillStyle = c; ctx.fillRect(-300, -300, X + 600, Y + 600); }
function rays(cx, cy, c, t, n = 14) { ctx.fillStyle = c; for (let i = 0; i < n; i++) { const a = i / n * 2 * Math.PI + t * .12; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, 2400, a, a + Math.PI / n); ctx.fill(); } }
function dots(c, t, g = 90, r = 9) { ctx.fillStyle = c; const o = (t * 26) % g; for (let y = -g; y < Y + g; y += g) for (let x = -g; x < X + g; x += g) { ctx.beginPath(); ctx.arc(x + o + ((Math.round(y / g) & 1) ? g / 2 : 0), y + o, r, 0, 7); ctx.fill(); } }
function rr(x, y, w, h, r, f, s, lw = 10) { if (w <= 0 || h <= 0) return; ctx.beginPath(); ctx.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); if (f) { ctx.fillStyle = f; ctx.fill(); } if (s) { ctx.strokeStyle = s; ctx.lineWidth = lw; ctx.lineJoin = "round"; ctx.stroke(); } }
function ci(x, y, r, f, s, lw = 10) { if (r <= 0) return; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); if (f) { ctx.fillStyle = f; ctx.fill(); } if (s) { ctx.strokeStyle = s; ctx.lineWidth = lw; ctx.stroke(); } }
function el(x, y, a, b, f, s, lw = 10, r = 0) { ctx.beginPath(); ctx.ellipse(x, y, a, b, r, 0, 7); if (f) { ctx.fillStyle = f; ctx.fill(); } if (s) { ctx.strokeStyle = s; ctx.lineWidth = lw; ctx.stroke(); } }
function pa(p, f, s, lw = 10, close = true) { ctx.beginPath(); p.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); if (close) ctx.closePath(); if (f) { ctx.fillStyle = f; ctx.fill(); } if (s) { ctx.strokeStyle = s; ctx.lineWidth = lw; ctx.lineJoin = ctx.lineCap = "round"; ctx.stroke(); } }
const F = n => `900 ${n}px MP`;
function tx(s, x, y, n, c = INK, st = 0, sc = INK, al = "center") { ctx.font = F(n); ctx.textAlign = al; ctx.textBaseline = "middle"; if (st) { ctx.lineJoin = "round"; ctx.lineWidth = st * 2; ctx.strokeStyle = sc; ctx.strokeText(s, x, y); } ctx.fillStyle = c; ctx.fillText(s, x, y); }
function tw(s, n) { ctx.font = F(n); return ctx.measureText(s).width; }
// 1文字ずつ跳ねて出る見出し
function kin(s, x, y, n, t, a, c = WHITE, st = 18, sc = INK, step = .035) {
  const w = tw(s, n); let p = x - w / 2; [...s].forEach((ch, i) => { const q = tw(ch, n), k = spring(t, a + i * step, 2.2, 8); if (k > 0) at(p + q / 2, y + (1 - k) * 90, Math.max(.01, k), (1 - k) * .5, () => { ctx.globalAlpha *= cl((t - a - i * step) / .06); tx(ch, 0, 12, n, sc, st, sc); tx(ch, 0, 0, n, c, st, sc); }); p += q; }); }
function pill(s, x, y, n, t, a, f, c = WHITE, r = 0) { const k = pop(t, a); if (k <= 0) return; at(x, y, k, r, () => { const w = tw(s, n) + n * 1.1, h = n * 1.65; rr(-w / 2, -h / 2 + 10, w, h, h, INK); rr(-w / 2, -h / 2, w, h, h, f, INK, 9); tx(s, 0, 3, n, c); }); }
function face(x, y, s, t, m = "smile", look = 0, blink = 0) {   // m: smile open sad o flat
  at(x, y, s, 0, () => { const b = ((t + blink + 1.3) % 2.7) < .11 ? .12 : 1;
    for (const d of [-1, 1]) { el(d * 34 + look * 8, -6, 11, 15 * b, INK); if (b === 1) ci(d * 34 + look * 8 + 4, -12, 4.5, WHITE); el(d * 58, 18, 13, 8, "rgba(255,90,110,.45)"); }
    ctx.strokeStyle = ctx.fillStyle = INK; ctx.lineWidth = 7; ctx.lineCap = "round"; ctx.beginPath(); const u = look * 8;
    if (m === "smile") { ctx.arc(u, 10, 15, .35, Math.PI - .35); ctx.stroke(); } else if (m === "sad") { ctx.arc(u, 38, 15, Math.PI + .4, -.4); ctx.stroke(); }
    else if (m === "open") { ctx.arc(u, 12, 17, 0, Math.PI); ctx.closePath(); ctx.fill(); el(u, 23, 8, 5, "#FF6B7A"); } else if (m === "o") { el(u, 25, 9, 12, INK); } else { ctx.moveTo(u - 12, 24); ctx.lineTo(u + 12, 24); ctx.stroke(); } }); }
function coin(x, y, r, t, o = {}) { const sx = o.spin === undefined ? 1 : Math.cos(o.spin); at(x, y, [Math.max(.08, Math.abs(sx)), 1], o.rot || 0, () => { ci(0, r * .07, r, INK); ci(0, 0, r, o.c || "#FFC72C", INK, Math.max(5, r * .09)); ci(0, 0, r * .74, null, o.c2 || "#F09A00", Math.max(3, r * .06)); if (o.face) face(0, 0, r / 85, t, o.face, o.look || 0, o.blink || 0); else tx(o.s || "円", 0, r * .04, r * .85, o.c2 || "#C97800"); }); }
function stack(x, y, n, r, t, o = {}) { for (let i = 0; i < n; i++) { const w = Math.sin(i * 1.7) * r * .05, yy = y - i * r * .36; rr(x - r + w, yy - r * .36, r * 2, r * .36, r * .14, i % 2 ? o.a || "#FFC72C" : o.b || "#FFB000", INK, 6); } }
function burst(x, y, t, a, c = WHITE, n = 12, R = 260) { const k = pr(t, a, .45); if (k <= 0 || k >= 1) return; ctx.strokeStyle = c; ctx.lineCap = "round"; ctx.lineWidth = 16 * (1 - k); for (let i = 0; i < n; i++) { const g = i / n * 6.283; ctx.beginPath(); ctx.moveTo(x + Math.cos(g) * R * eo(k), y + Math.sin(g) * R * eo(k)); ctx.lineTo(x + Math.cos(g) * R * (.35 + .65 * k * k), y + Math.sin(g) * R * (.35 + .65 * k * k)); ctx.stroke(); } }
function confetti(t, a, cs = ["#FF4F6D", "#FFD42E", "#24C78E", "#3E7BFA", "#fff"], x = 540, y = 900) { const u = t - a; if (u < 0 || u > 2.4) return; for (let i = 0; i < 70; i++) { const g = rnd(i) * 6.283, v = 500 + rnd(i + 99) * 1300; at(x + Math.cos(g) * v * (1 - Math.exp(-2.5 * u)) * .6, y + Math.sin(g) * v * (1 - Math.exp(-2.5 * u)) * .6 + 420 * u * u, [1, Math.cos(u * 9 + i)], i + u * 4, () => { ctx.globalAlpha *= cl(2.4 - u); rr(-13, -9, 26, 18, 4, cs[i % cs.length]); }); } }
function shadow(x, y, w, h = 22) { el(x, y, w, h, "rgba(20,10,30,.22)"); }
function arrow(x0, y0, x1, y1, k, c, w = 26) { if (k <= 0) return; const a = Math.atan2(y1 - y0, x1 - x0), x = lerp(x0, x1, k), y = lerp(y0, y1, k); for (const [cc, e] of [[INK, 16], [c, 0]]) { ctx.strokeStyle = cc; ctx.lineCap = "round"; ctx.lineWidth = w + e; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x, y); ctx.stroke(); at(x, y, 1, a, () => pa([[-6, -w * 1.3], [w * 1.5, 0], [-6, w * 1.3]], cc, cc, e + 6)); } }
const man = v => Math.round(v).toLocaleString("en-US");
function note(s, t, a, b, c = INK) { if (t < a || t > b) return; alpha(pr(t, a, .2), () => { const w = tw(s, 34) + 44; rr(540 - w / 2, 1657, w, 58, 29, "rgba(255,255,255,.9)"); tx(s, 540, 1688, 34, c); }); }

// ---- 人物：age 0..18 を連続で描く。0は赤ちゃん（ハイハイ）
function kid(x, y, s, t, age, o = {}) {
  const wob = Math.sin(t * 9), sk = "#FFD9B8", hair = "#4A2C22", cloth = age < 3 ? "#6FD3F2" : age < 12 ? "#FF7A59" : "#2E4374";
  at(x, y, s, o.rot || 0, () => {
    if (age < 3) {      // y は床
      const w = o.still ? 0 : wob; for (const [px, q] of [[-150, w], [-85, -w]]) { rr(px + q * 16 - 32, -62, 84, 54, 27, cloth, INK, 9); }
      el(-100, -130, 128, 92 + Math.abs(w) * 4, cloth, INK, 10); ci(-222, -150, 20, "#fff", INK, 8);
      for (const [px, q] of [[20, w], [78, -w]]) { rr(px + q * 16 - 25, -110, 50, 100, 24, cloth, INK, 9); ci(px + q * 16 + 4, -16, 25, sk, INK, 8); }
      const hy = -265 + Math.abs(w) * 7; head(70, hy, 1);
      if (o.tie) at(48, hy + 150, o.tie, .1, () => { pa([[-20, -20], [20, -20], [12, 8], [-12, 8]], "#F0334B", INK, 7); pa([[-13, 8], [13, 8], [26, 74], [0, 98], [-26, 74]], "#F0334B", INK, 7); });
    } else { const h = lerp(120, 330, (age - 3) / 15), bw = lerp(84, 104, (age - 3) / 15), leg = h * .48; const w = o.still ? 0 : wob;
      for (const d of [-1, 1]) { at(d * 34, -leg - 10, 1, d * w * .2, () => { rr(-23, 0, 46, leg, 20, age < 12 ? "#3B5BA9" : "#22304F", INK, 9); rr(-28, leg - 22, 66, 32, 16, WHITE, INK, 8); }); }
      if (age < 13) rr(-bw - 24, -h - 8, 62, h * .5, 20, "#D7263D", INK, 9);
      at(-bw + 8, -h + 14, 1, .35 + w * .25, () => rr(-19, 0, 38, h * .42, 19, cloth, INK, 9));
      rr(-bw, -h - 14, bw * 2, h * .56, 38, cloth, INK, 10);
      if (age >= 12) { pa([[-26, -h - 12], [26, -h - 12], [0, -h + 50]], WHITE, INK, 7); pa([[-9, -h + 14], [9, -h + 14], [14, -h + 88], [0, -h + 104], [-14, -h + 88]], "#F0334B", INK, 6); }
      at(bw - 8, -h + 14, 1, o.cheer ? -2.5 + w * .15 : -.35 - w * .25, () => { rr(-19, 0, 38, h * .42, 19, cloth, INK, 9); ci(0, h * .42, 21, sk, INK, 8); });
      head(0, -h - lerp(120, 104, (age - 3) / 15), lerp(.92, .78, (age - 3) / 15)); }
    function head(hx, hy, k) { at(hx, hy, k, (o.tilt || 0) + Math.sin(t * 4.5) * .03, () => {
      ci(-146, 14, 30, sk, INK, 9); ci(146, 14, 30, sk, INK, 9); el(0, 0, 150, 138, sk, INK, 11);
      if (age < 3) { ctx.strokeStyle = hair; ctx.lineWidth = 15; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(-6, -136); ctx.bezierCurveTo(-46, -214, 46, -226, 28, -178); ctx.stroke(); }
      else { ctx.beginPath(); ctx.moveTo(-150, 6); ctx.bezierCurveTo(-176, -190, 176, -190, 150, 6); ctx.bezierCurveTo(128, -44, 96, -62, 66, -72); ctx.lineTo(34, -34); ctx.lineTo(8, -76); ctx.bezierCurveTo(-50, -34, -110, -50, -150, 6); ctx.closePath(); ctx.fillStyle = hair; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 10; ctx.lineJoin = "round"; ctx.stroke(); }
      face(8, 28, 1.42, t, o.m || "smile", o.look || 0); }); } }); }
function mini(x, y, s, t, c, o = {}) { at(x, y - Math.abs(Math.sin(t * 9 + (o.ph || 0))) * (o.still ? 0 : 16) * s, s, Math.sin(t * 9 + (o.ph || 0)) * (o.still ? 0 : .06), () => { for (const d of [-1, 1]) rr(d * 24 - 13, -28, 26, 32, 12, INK); rr(-58, -150, 116, 134, 56, c, INK, 9); face(0, -98, .72, t, o.m || "smile", o.look || 0, o.ph || 0); if (o.fn) o.fn(); }); }
function card(x, y, s, r, w, h, f, fn) { at(x, y, s, r, () => { rr(-w / 2, -h / 2 + 16, w, h, 34, INK); rr(-w / 2, -h / 2, w, h, 34, f, INK, 11); fn && fn(); }); }

// ---- 字幕・場面転換
function caption(t) {
  for (const c of CAPS) if (t >= c.a && t < c.b) { const n = c.n || 80, k = .82 + .18 * spring(t, c.a, 2.5, 13);
    c.l.forEach((l, j) => at(540, (c.y || 1510) + (j - (c.l.length - 1) / 2) * n * 1.26, k, 0, () => { const p = l.split(/[\[\]]/), W = tw(l.replace(/[\[\]]/g, ""), n), z = Math.min(1, 940 / W); ctx.scale(z, z);
      for (const pass of [0, 1, 2]) { let x = -W / 2; p.forEach((s, i) => { if (pass < 2) tx(s, x, pass ? 0 : 8, n, INK, 15, INK, "left"); else tx(s, x, 0, n, i % 2 ? (c.hl || "#FFE03A") : WHITE, 0, INK, "left"); x += tw(s, n); }); } })); } }
const WIPE = { circle: (k, o) => { ctx.beginPath(); ctx.arc(o.x ?? 540, o.y ?? 900, eio(k) * 2100, 0, 7); }, slide: k => { const e = eio(k); ctx.beginPath(); ctx.moveTo(X + 260 - e * 1700, 0); ctx.lineTo(X + 800, 0); ctx.lineTo(X + 800, Y); ctx.lineTo(X - e * 1700, Y); ctx.closePath(); },
  up: k => { const e = eio(k), y = Y - e * (Y + 160); ctx.beginPath(); ctx.moveTo(0, y + 90); ctx.quadraticCurveTo(540, y - 90, X, y + 90); ctx.lineTo(X, Y + 50); ctx.lineTo(0, Y + 50); }, down: k => { const e = eio(k), y = e * (Y + 160); ctx.beginPath(); ctx.moveTo(0, -50); ctx.lineTo(X, -50); ctx.lineTo(X, y - 90); ctx.quadraticCurveTo(540, y + 90, 0, y - 90); } };
function drawAll(t) {
  ctx.save(); ctx.clearRect(0, 0, X, Y); const DU = .5;
  let i = SCENES.findLastIndex(s => t >= s.a); const s = SCENES[i];
  const run = q => { ctx.save(); q.f(t); ctx.restore(); };
  if (i > 0 && t < s.a + DU) { run(SCENES[i - 1]); [["#fff", 0], [null, .06]].forEach(([c, d]) => { const k = cl((t - s.a - d) / (DU - .06)); if (k <= 0) return; ctx.save(); WIPE[s.w || "circle"](k, s); if (c) { ctx.fillStyle = s.c || c; ctx.fill(); } else { ctx.clip(); run(s); } ctx.restore(); }); } else run(s);
  caption(t); ctx.restore(); }
async function boot(tl, font) { T = tl; const f = new FontFace("MP", `url(data:font/ttf;base64,${font})`); await f.load(); document.fonts.add(f); const c = document.createElement("canvas"); c.width = X; c.height = Y; document.body.append(c); ctx = c.getContext("2d"); window.cv = c; }
function shot(t, q = .95) { drawAll(t); return cv.toDataURL("image/jpeg", q).slice(23); }
