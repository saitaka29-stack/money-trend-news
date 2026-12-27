// 使い方: node render.js 動画フォルダ 作業フォルダ [--still 秒,秒,...]   → 作業フォルダ/f/0000.jpg … を書き出す
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [V, W, m, v] = process.argv.slice(2), FPS = 24, b64 = f => fs.readFileSync(f).toString('base64');
(async () => {
  const T = JSON.parse(fs.readFileSync(`${W}/timeline.json`)), N = Math.round(T.end * FPS), J = m ? v.split(',').map(s => Math.round(s * FPS)) : [...Array(N).keys()];
  fs.mkdirSync(`${W}/f`, { recursive: true }); const up = path.dirname(path.resolve(W));
  const fonts = { MP: 'MPLUSRounded1c-Black', DG: 'DelaGothicOne-Regular', RG: 'ReggaeOne-Regular' };
  const html = `<canvas id=k width=1080 height=1920></canvas><script>${fs.readFileSync(__dirname + '/manga.js')}\n${fs.readFileSync(V + '/story.js')}\nS=${JSON.stringify(T.start)};D=${JSON.stringify(T.dur)};END=${T.end};c=document.getElementById('k').getContext('2d');</script>`;
  const b = await chromium.launch(); let q = 0;
  const work = async () => { const p = await b.newPage(); p.on('pageerror', e => { console.error(e.message); process.exit(1); }); await p.setContent(html);
    await p.evaluate(async f => { for (const [k, d] of f) { const x = new FontFace(k, `url(data:font/ttf;base64,${d})`); await x.load(); document.fonts.add(x); } }, Object.entries(fonts).map(([k, f]) => [k, b64(`${up}/${f}.ttf`)]));
    if (!q) fs.writeFileSync(`${W}/sfx.json`, JSON.stringify(await p.evaluate(() => ({ sfx: SFX(), music: MUSIC }))));
    while (q < J.length) { const n = J[q++], d = await p.evaluate(t => { render(t); return document.getElementById('k').toDataURL('image/jpeg', .95); }, n / FPS); fs.writeFileSync(m ? `${W}/still_${(n / FPS).toFixed(2).padStart(5, '0')}.jpg` : `${W}/f/${String(n).padStart(4, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); } };
  await Promise.all([1, 2, 3, 4].map(work)); await b.close();
})();
