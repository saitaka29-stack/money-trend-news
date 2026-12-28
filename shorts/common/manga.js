// 漫画の部品（ブラウザのcanvasで描く）。白黒＋黄色＋赤。線は8コマ/秒でわずかに揺らして手描きらしくする
const X = 1080, Y = 1920, K = '#15111a', W = '#fff', YE = '#ffd426', RE = '#ee3b32', PA = '#fbf8f0';
let c, T = 0, LANG = 'ja', boil = 0, seed = 1;
const { sin, cos, PI, min, max, abs, floor } = Math;
const clamp = (x, a = 0, b = 1) => max(a, min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
const out = x => 1 - (1 - clamp(x)) ** 3, io = x => (x = clamp(x), x * x * (3 - 2 * x));
const pop = (t, a, d = .22) => { const x = (t - a) / d; return x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; };
const rnd = n => { const v = sin(n * 127.1 + 311.7) * 43758.5453; return v - floor(v); };
const j = (a = 2) => (rnd(seed++ + boil * 97) - .5) * 2 * a;
const L = (ja, en) => LANG === 'ja' ? ja : en;
function at(x, y, s, r, f) { c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); f(); c.restore(); }
function poly(p, fill = W, lw = 9, close = true, w = 2) {
  c.beginPath(); p.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x + j(w), y + j(w))); if (close) c.closePath();
  if (fill) { c.fillStyle = fill; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = K; c.stroke(); } }
function ell(x, y, a, b = a, fill = W, lw = 8, r = 0) {
  c.beginPath(); c.ellipse(x + j(1), y + j(1), a + j(1), b + j(1), r, 0, 7); if (fill) { c.fillStyle = fill; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = K; c.stroke(); } }
function curve(p, lw = 8, col = K) { // 点を通るなめらかな線
  c.beginPath(); c.moveTo(p[0][0], p[0][1]); for (let i = 1; i < p.length - 1; i++) c.quadraticCurveTo(p[i][0] + j(1), p[i][1] + j(1), (p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2);
  const e = p[p.length - 1]; c.lineTo(e[0], e[1]); c.lineWidth = lw; c.strokeStyle = col; c.stroke(); }
const limb = (p, w, col = W) => { curve(p, w); curve(p, w - 15, col); };
const rr = (x, y, w, h, r, fill = W, lw = 9) => { c.beginPath(); c.roundRect(x + j(1), y + j(1), w, h, r); if (fill) { c.fillStyle = fill; c.fill(); } if (lw) { c.lineWidth = lw; c.strokeStyle = K; c.stroke(); } };
const tones = {};
function tone(d = .3, col = K, g = 16) { // スクリーントーン（網点）
  const k = d + col + g; if (tones[k]) return tones[k];
  const q = document.createElement('canvas'); q.width = q.height = g * 2; const e = q.getContext('2d'); e.fillStyle = col;
  for (const [x, y] of [[0, 0], [2, 0], [0, 2], [2, 2], [1, 1]]) { e.beginPath(); e.arc(x * g, y * g, g * d * 1.25, 0, 7); e.fill(); }
  return tones[k] = c.createPattern(q, 'repeat'); }
function focus(x, y, r0, n = 90, col = K, sd = 0) { // 集中線
  c.fillStyle = col; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + rnd(i + sd + boil * 13) * .06, w = .008 + rnd(i * 3 + boil) * .016, r = r0 * (1 + rnd(i * 7 + boil * 5) * .45);
    c.beginPath(); c.moveTo(x + cos(a) * r, y + sin(a) * r); c.lineTo(x + cos(a - w) * 2400, y + sin(a - w) * 2400); c.lineTo(x + cos(a + w) * 2400, y + sin(a + w) * 2400); c.fill(); } }
function speed(dir, n = 40, col = K, x0 = 0, x1 = X) { // 流線（縦 or 横）
  c.fillStyle = col; for (let i = 0; i < n; i++) { const u = rnd(i + 5), q = (rnd(i * 3) + T * (1.5 + rnd(i * 9))) % 1, w = 3 + rnd(i * 5) * 8, l = 200 + rnd(i * 11) * 500;
    dir === 'v' ? c.fillRect(lerp(x0, x1, u), q * 2700 - 500, w, l) : c.fillRect(q * 1800 - 500, u * Y, l, w); } }
function panel(p, bg, draw, t = 1, from = [0, 0], shake = 0) { // コマ。tで外から滑りこむ
  if (t <= 0) return; const k = 1 - out(t); c.save(); c.translate(from[0] * k + j(shake), from[1] * k + j(shake));
  const path = () => { c.beginPath(); p.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x, y)); c.closePath(); };
  c.save(); path(); c.clip(); c.fillStyle = bg; c.fillRect(-60, -60, X + 120, Y + 120); draw(); c.restore(); path(); c.lineJoin = 'miter'; c.lineWidth = 13; c.strokeStyle = K; c.stroke(); c.lineJoin = 'round'; c.restore(); }
const fam = () => L('Dela', 'Bangers');
function sfx(s, x, y, size, k = 1, r = -.1, col = W, edge = K, f = fam()) { // 描き文字
  if (k <= 0) return; at(x, y, k, r, () => { c.font = `${size}px ${f}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    c.strokeStyle = edge === K ? W : K; c.lineWidth = size * .34; c.strokeText(s, 0, 0); c.strokeStyle = edge; c.lineWidth = size * .2; c.strokeText(s, 0, 0); c.fillStyle = col; c.fillText(s, 0, 0); }); }
function txt(s, x, y, size, col = K, al = 'center', f = 'MP') { c.font = `${size}px ${f}`; c.textAlign = al; c.textBaseline = 'middle'; c.fillStyle = col; c.fillText(s, x, y); }
function bubble(lines, x, y, k, tail, size = 58, spiky = false) { // 吹き出し
  if (k <= 0) return; at(x, y, k, 0, () => { c.font = `${size}px MP`; const w = max(...lines.map(l => c.measureText(l).width)) / 2 * 1.25 + 34, h = lines.length * size * .78 + 38, n = spiky ? 40 : 60;
    const pts = []; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI, m = spiky ? (i % 2 ? 1.28 : 1) : 1; pts.push([cos(a) * w * m, sin(a) * h * m]); }
    const a = Math.atan2(tail[1] / h, tail[0] / w), tl = [[cos(a - .22) * w * .93, sin(a - .22) * h * .93], tail, [cos(a + .22) * w * .93, sin(a + .22) * h * .93]];
    poly(tl, W, 9); poly(pts, W, 9, true, 1); poly([tl[0], tail.map(v => v * .93), tl[2]], W, 0);
    lines.forEach((l, i) => txt(l, 0, (i - (lines.length - 1) / 2) * size * 1.22, size)); }); }
function eyes(d, o, s = 1) { // 目 o: dot happy shock flat tear wink
  for (const m of [-1, 1]) at(m * d, 0, s, 0, () => {
    if (o === 'happy') curve([[-24, 8], [0, -26], [24, 8]], 10);
    else if (o === 'flat') { ell(0, 4, 13, 13, K, 0); curve([[-26, -14], [26, -14]], 10); }
    else if (o === 'shock') { ell(0, 0, 30, 34, W, 8); ell(j(2), 0, 7, 7, K, 0); }
    else { const b = (T * .37 + .2) % 1 < .035 ? .12 : 1; ell(0, 0, 19, 26 * b, K, 0); if (b === 1) ell(6, -9, 7, 8, W, 0); 
      if (o === 'tear') { c.beginPath(); const q = (T * 1.3 + m * .2 + 1) % 1; c.ellipse(m * 14, 28 + q * 50, 8, 12, 0, 0, 7); c.fillStyle = W; c.fill(); c.lineWidth = 5; c.stroke(); } } }); }
function mouth(o) { if (o === 'grin') { c.beginPath(); c.moveTo(-50, -8); c.quadraticCurveTo(0, 0, 50, -8); c.quadraticCurveTo(38, 48, 0, 48); c.quadraticCurveTo(-38, 48, -50, -8); c.fillStyle = K; c.fill(); c.lineWidth = 8; c.strokeStyle = K; c.stroke(); ell(0, 34, 22, 9, RE, 0); }
  else if (o === 'o') ell(0, 12, 20, 27, K, 0); else if (o === 'sad') curve([[-28, 18], [0, -10], [28, 18]], 9); else if (o === 'wavy') curve([[-36, 8], [-20, -6], [0, 12], [20, -6], [36, 8]], 9);
  else curve([[-28, 0], [0, 24], [28, 0]], 9); }
// ---- キャラ（原点は足もと） ----
function company(o = {}) { const b = sin(T * 9) * (o.b ?? 5), { eye = 'dot', mo = 'smile', aL = [[-150, -190], [-215, -150], [-235, -90]], aR = [[150, -190], [215, -150], [235, -90]] } = o;
  limb([[-65, -60], [-68, -10]], 50, '#555'); limb([[65, -60], [68, -10]], 50, '#555'); ell(-80, -6, 48, 20, K, 0); ell(80, -6, 48, 20, K, 0);
  c.translate(0, b); limb(aL, 46); limb(aR, 46);
  poly([[-150, -450], [150, -450], [150, -50], [-150, -50]], W, 11); c.save(); c.beginPath(); c.rect(92, -444, 52, 388); c.fillStyle = tone(.3, K, 12); c.fill(); c.restore();
  poly([[-168, -478], [168, -478], [168, -440], [-168, -440]], K, 6); curve([[90, -480], [90, -550]], 9); ell(90, -556, 13, 13, RE, 6);
  for (const x of [-112, -48, 16]) rr(x, -412, 44, 44, 4, o.gold ? YE : '#cfe3ee', 7);
  at(-14, -285, 1.15, 0, () => eyes(48, eye)); at(-14, -232, 1, 0, () => mouth(mo));
  poly([[-30, -150], [2, -150], [-4, -128], [12, -72], [-14, -54], [-40, -72], [-24, -128]], RE, 7);
  for (const h of [aL, aR]) ell(...h[h.length - 1], 27, 27, W, 9); }
function boy(o = {}) { const { eye = 'dot', mo = 'smile', aL = [[-60, -150], [-120, -110], [-130, -50]], aR = [[60, -150], [120, -110], [130, -50]] } = o, b = sin(T * 5) * 3;
  limb([[-34, -50], [-38, -8]], 46, '#444'); limb([[34, -50], [38, -8]], 46, '#444'); ell(-48, -4, 38, 17, K, 0); ell(48, -4, 38, 17, K, 0); c.translate(0, b);
  poly([[-62, -185], [62, -185], [80, -42], [-80, -42]], o.col || RE, 10); curve([[-34, -80], [34, -80]], 7); limb(aL, 46, o.col || RE); limb(aR, 46, o.col || RE); for (const h of [aL, aR]) ell(...h[h.length - 1], 24, 24, '#ffe9d6', 8);
  ell(-122, -292, 24, 28, '#ffe9d6', 9); ell(122, -292, 24, 28, '#ffe9d6', 9); ell(0, -300, 126, 118, '#ffe9d6', 10);
  poly([[-132, -300], [-150, -400], [-112, -384], [-108, -452], [-58, -420], [-22, -478], [18, -424], [72, -462], [84, -400], [148, -408], [130, -300], [100, -352], [62, -338], [34, -372], [0, -338], [-34, -374], [-62, -338], [-100, -352]], o.hair || K, 6);
  at(0, -280, 1.1, 0, () => eyes(52, eye)); at(0, -222, .85, 0, () => mouth(mo)); c.globalAlpha = .5; ell(-86, -238, 20, 11, '#ff8f7a', 0); ell(86, -238, 20, 11, '#ff8f7a', 0); c.globalAlpha = 1;
  if (o.sweat) { c.beginPath(); c.moveTo(112, -400); c.quadraticCurveTo(142, -350, 112, -344); c.quadraticCurveTo(84, -350, 112, -400); c.fillStyle = '#bfe6ff'; c.fill(); c.lineWidth = 7; c.strokeStyle = K; c.stroke(); } }
function gov(o = {}) { const { aL = [[-190, -200], [-260, -170], [-280, -100]], aR = [[190, -200], [260, -170], [280, -100]] } = o; c.translate(0, sin(T * 7) * 4); limb(aL, 46); limb(aR, 46);
  poly([[-215, -40], [215, -40], [215, 0], [-215, 0]], '#ddd', 10); poly([[-190, -270], [190, -270], [190, -40], [-190, -40]], '#8d8794', 10); for (const x of [-160, -96, 56, 120]) rr(x, -262, 42, 220, 6, W, 8);
  poly([[-225, -315], [225, -315], [225, -268], [-225, -268]], W, 10); poly([[-225, -315], [0, -470], [225, -315]], W, 11); ell(0, -385, 24, 24, YE, 7);
  rr(-86, -236, 172, 160, 30, W, 9); at(0, -170, .85, 0, () => eyes(44, o.eye || 'dot')); at(0, -124, .7, 0, () => mouth(o.mo || 'smile')); for (const h of [aL, aR]) ell(...h[h.length - 1], 27, 27, W, 9); }
function bill(face = false, walk = 0) { if (walk) { const q = sin(walk) * 16; curve([[-22, 34], [-24 + q, 66]], 9); curve([[22, 34], [24 - q, 66]], 9); }
  rr(-78, -42, 156, 84, 10, YE, 8); rr(-64, -29, 128, 58, 6, null, 4); if (face) { at(0, -6, .5, 0, () => eyes(42, face === true ? 'dot' : face)); at(0, 10, .36, 0, () => mouth('smile')); } else txt('$', 0, 3, 52); }
function bag(s = '$') { poly([[-28, -120], [28, -120], [44, -150], [-44, -150]], YE, 9); c.beginPath(); c.moveTo(-28, -118); c.bezierCurveTo(-130, -70, -110, 0, -60, 0); c.lineTo(60, 0); c.bezierCurveTo(110, 0, 130, -70, 28, -118); c.closePath(); c.fillStyle = YE; c.fill(); c.lineWidth = 10; c.strokeStyle = K; c.stroke(); txt(s, 0, -48, 74); }
function pricetag(s, eye = 'dot', mo = 'smile') { poly([[-110, -70], [70, -70], [130, 0], [70, 70], [-110, 70]], W, 10); ell(92, 0, 13, 13, K, 0); txt(s, -28, -26, 58, RE); at(-28, 22, .5, 0, () => eyes(50, eye)); at(-28, 44, .4, 0, () => mouth(mo)); }
function caption(lines, k) { // ナレーションの箱。[ ]の中は黄色いマーカー
  if (k <= 0) return; const size = 74, lh = 106, yy = 1500; c.font = `${size}px MP`; const wd = l => c.measureText(l.replace(/[\[\]]/g, '')).width, w = max(...lines.map(wd)) + 76, h = lines.length * lh + 34;
  at(540, yy, .85 + .15 * k, 0, () => { c.fillStyle = K; c.fillRect(-w / 2 + 14, -h / 2 + 14, w, h); c.fillStyle = W; c.fillRect(-w / 2, -h / 2, w, h); c.lineWidth = 9; c.strokeStyle = K; c.strokeRect(-w / 2, -h / 2, w, h);
    lines.forEach((l, i) => { let x = -wd(l) / 2; const y = (i - (lines.length - 1) / 2) * lh, seg = l.split(/([\[\]])/); let hi = false; c.font = `${size}px MP`;
      for (const s of seg) { if (s === '[') { hi = true; continue; } if (s === ']') { hi = false; continue; } if (!s) continue; c.font = `${size}px MP`; const q = c.measureText(s).width; if (hi) { c.fillStyle = YE; c.fillRect(x - 4, y + 2, q + 8, 40); } txt(s, x, y, size, K, 'left'); x += q; } }); }); }
