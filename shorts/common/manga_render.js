// 漫画の scene.js をコマ画像にする。 使い方: node manga_render.js 動画フォルダ 作業フォルダ [--still 秒,秒,...]
// 本番は4つのブラウザで手分けして W/f/0000.png〜 を書く。そのあと common/overlay.py で音と合わせる。
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [V, W] = process.argv.slice(2, 4).map(p => path.resolve(p)), TL = JSON.parse(fs.readFileSync(`${W}/timeline.json`));
fs.writeFileSync(`${W}/page.html`, `<!doctype html><meta charset=utf-8><style>@font-face{font-family:mp;src:url(MPLUSRounded1c-Black.ttf)}@font-face{font-family:dela;src:url(dela.ttf)}body{margin:0}</style>
<svg id=v width=1080 height=1920 viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"></svg>
<script>${fs.readFileSync(__dirname + '/manga.js')}\n${fs.readFileSync(V + '/scene.js')}\nS=${JSON.stringify(TL.start)};D=${JSON.stringify(TL.dur)};END=${TL.end};</script>`);
async function run(jobs, kind) {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => { console.log('JS', e.message); process.exitCode = 1; });
  await p.goto(`file://${W}/page.html`); await p.evaluate(() => Promise.all([document.fonts.load('40px mp', 'あ'), document.fonts.load('40px dela', 'あ')]));
  for (const [t, f] of jobs) { await p.evaluate(t => render(t), t); await p.screenshot({ path: f, ...kind }); }
  await b.close();
}
const k = process.argv.indexOf('--still');
if (k > 0) run(process.argv[k + 1].split(',').map(v => [+v, `${W}/s_${(+v).toFixed(2).padStart(5, '0')}.jpg`]), { type: 'jpeg', quality: 88 });
else { const J = [...Array(TL.frames)].map((_, n) => [n / TL.fps, `${W}/f/${String(n).padStart(4, '0')}.png`]); Promise.all([0, 1, 2, 3].map(q => run(J.filter((_, n) => n % 4 == q), { type: 'png' }))); }
