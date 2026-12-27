// 使い方: node render.js 動画フォルダ 作業フォルダ [--still 秒,秒,...]   並列で全コマを W/f/ に描く
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [V, W] = process.argv.slice(2).map(p => path.resolve(p)), si = process.argv.indexOf('--still');
const T = JSON.parse(fs.readFileSync(W + '/timeline.json')), FONT = path.dirname(W);
(async () => {
  const b = await chromium.launch(), html = W + '/page.html', still = si > 0 && process.argv[si + 1].split(',').map(Number);
  fs.writeFileSync(html, fs.readFileSync(__dirname + '/page.html', 'utf8').replaceAll('FONTDIR', 'file://' + FONT) + `<script>${fs.readFileSync(__dirname + '/kit.js')}\nconst S=${JSON.stringify(T.start)},D=${JSON.stringify(T.dur)},END=${T.end};const at=(i,f)=>S[i]+D[i]*f;\n${fs.readFileSync(V + '/scene.js')}
  function caps(){let s='';for(const [i,a,b,y,l] of CAP){const p=at(i,a),q=at(i,b);if(NOW>=p&&NOW<q)l.forEach((x,j)=>s+=txt(540,y+(j-(l.length-1)/2)*112,x,x.replace(/[\\[\\]]/g,'').length>10?74:90,{k:.8+.2*pop(p,.14),out:'#fff',sw:22}))}return s}
  function show(t){NOW=t;_c=0;const r=draw();document.getElementById('a').innerHTML='<svg width="1080" height="1920" viewBox="0 0 1080 1920">'+DEFS.replace('SEED',Math.floor(t*6)%5)+'<rect width="1080" height="1920" fill="#fff"/><g filter="url(#ink)">'+r[0]+'</g>'+(r[1]||'')+caps()+'</svg>'}</script>`);
  fs.mkdirSync(W + '/f', { recursive: true });
  const job = still ? still.map(t => [t, `${W}/s_${t.toFixed(2).padStart(5, '0')}.png`]) : Array.from({ length: T.frames }, (_, n) => [n / T.fps, `${W}/f/${String(n).padStart(4, '0')}.png`]);
  await Promise.all([0, 1, 2, 3].map(async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERR', e.message)); await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready);
    for (let j; j = job.shift();) { await p.evaluate(t => show(t), j[0]); await p.screenshot({ path: j[1], clip: { x: 0, y: 0, width: 1080, height: 1920 } }); } }));
  await b.close();
})();
