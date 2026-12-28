// 使い方: node render.js ja|en 作業フォルダ [秒,秒,...]   秒を渡すと下見の一覧画像だけ作る
const { chromium } = require('playwright'), fs = require('fs'), P = require('path');
const [lang, W, still] = process.argv.slice(2), TL = JSON.parse(fs.readFileSync(`${W}/timeline.json`)), FPS = 24, N = Math.round(TL.end * FPS);
const b64 = f => 'data:font/ttf;base64,' + fs.readFileSync(f).toString('base64');
(async () => { const b = await chromium.launch(), F = P.dirname(P.resolve(W));
  const js = fs.readFileSync(P.join(__dirname, '../common/manga.js'), 'utf8') + fs.readFileSync(P.join(__dirname, 'scenes.js'), 'utf8');
  const open = async () => { const p = await b.newPage(); p.on('pageerror', e => { console.error(e); process.exit(1); });
    await p.setContent(`<style>@font-face{font-family:MP;src:url(${b64(F + '/font.ttf')})}@font-face{font-family:Dela;src:url(${b64(F + '/dela.ttf')})}@font-face{font-family:Bangers;src:url(${b64(F + '/bangers.ttf')})}</style><canvas id=q width=1080 height=1920></canvas>`);
    await p.addScriptTag({ content: js + `;c=q.getContext('2d');LANG='${lang}';` }); await p.evaluate(() => Promise.all(['MP', 'Dela', 'Bangers'].map(f => document.fonts.load(`40px ${f}`, 'あA')))); return p; };
  const shot = (p, t) => p.evaluate(([t, TL]) => { render(t, TL); return q.toDataURL('image/png').split(',')[1]; }, [t, TL]).then(s => Buffer.from(s, 'base64'));
  if (still) { const p = await open(); for (const t of still.split(',')) fs.writeFileSync(`${W}/s_${(+t).toFixed(2).padStart(5, '0')}.png`, await shot(p, +t)); }
  else { let n = 0; await Promise.all([0, 1].map(async () => { const p = await open(); while (n < N) { const i = n++; fs.writeFileSync(`${W}/f/${String(i).padStart(4, '0')}.png`, await shot(p, i / FPS)); } })); }
  await b.close(); })();
