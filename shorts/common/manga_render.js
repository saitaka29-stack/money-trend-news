// 使い方: node manga_render.js 動画フォルダ 作業フォルダ ja|en [確認する秒,秒,...]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [V, W, LANG, STILL] = process.argv.slice(2), FONT = path.dirname(path.resolve(W));
(async () => {
  const tl = JSON.parse(fs.readFileSync(`${W}/timeline.json`)), b = await chromium.launch(), n = Math.round(tl.end * 24);
  const js = fs.readFileSync(`${__dirname}/manga.js`, 'utf8') + '\n' + fs.readFileSync(`${V}/scene.js`, 'utf8') + `
;S=${JSON.stringify(tl.start)};D=${JSON.stringify(tl.dur)};END=${tl.end};EN=${LANG == 'en'};C=document.querySelector('canvas').getContext('2d');
window.shot=(t,q)=>{T=t;B=Math.floor(t*8);C.setTransform(1,0,0,1,0,0);C.fillStyle='#fff';C.fillRect(0,0,X,Y);let i=6;while(i&&t<S[i]-.04)i--;C.save();SC[i]();C.restore();
 const o=t-(END-.3);if(o>0){const k=1-(o/.3)**2,s=C.canvas,z=document.createElement('canvas');z.width=X;z.height=Y;z.getContext('2d').drawImage(s,0,0);T=0;B=0;C.fillStyle='#fff';C.fillRect(0,0,X,Y);C.save();SC[0]();C.restore();const y=document.createElement('canvas');y.width=X;y.height=Y;y.getContext('2d').drawImage(s,0,0);C.drawImage(z,-(1-k)*X,0);C.drawImage(y,k*X,0);rectK(k*X)}
 return C.canvas.toDataURL('image/jpeg',q)};function rectK(x){C.fillStyle=K;C.fillRect(x-8,0,16,Y)}`;
  const font = f => 'data:font/ttf;base64,' + fs.readFileSync(`${FONT}/${f}`).toString('base64');
  const html = `<canvas width=1080 height=1920></canvas><style>@font-face{font-family:Round;src:url(${font('MPLUSRounded1c-Black.ttf')})}@font-face{font-family:Dela;src:url(${font('Dela.ttf')})}@font-face{font-family:Bangers;src:url(${font('Bangers.ttf')})}</style>`;
  const list = STILL ? STILL.split(',').map(Number) : Array.from({ length: n }, (_, i) => i / 24), K = STILL ? 1 : 2; fs.mkdirSync(`${W}/f`, { recursive: true });
  await Promise.all(Array.from({ length: K }, async (_, k) => { const p = await b.newPage(); p.on('pageerror', e => { console.error(e.message); process.exit(1); }); await p.setContent(html); await p.evaluate(() => Promise.all(['Round', 'Dela', 'Bangers'].map(f => document.fonts.load('40px ' + f, 'あA')))); await p.addScriptTag({ content: js });
    for (let i = k; i < list.length; i += K) { const u = await p.evaluate(([t, q]) => shot(t, q), [list[i], .95]); fs.writeFileSync(STILL ? `${W}/s_${list[i].toFixed(2).padStart(5, '0')}.jpg` : `${W}/f/${String(i).padStart(4, '0')}.jpg`, Buffer.from(u.split(',')[1], 'base64')); } }));
  await b.close(); console.log(W, STILL ? 'stills' : n);
})();
