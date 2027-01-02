// 使い方: node render.js 動画フォルダ 作業フォルダ [--still 秒,秒,...]   並列で全コマを W/f/ に描く
// フォント（MPLUSRounded1c-Black.ttf と DelaGothicOne-Regular.ttf）は作業フォルダの1つ上に置く
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [V, W] = process.argv.slice(2).map(p => path.resolve(p)), si = process.argv.indexOf('--still');
const SRC = fs.readFileSync(V + '/scene.js', 'utf8'), AC = (SRC.match(/差し色:(#\w+)/) || [, '#E8202A'])[1];   // 差し色は scene.js の「差し色:#rrggbb」で変える
const T = JSON.parse(fs.readFileSync(W + '/timeline.json')), PH = fs.readFileSync(W + '/phrases.json'), FONT = path.dirname(W);
(async () => {
  const b = await chromium.launch(), html = W + '/page.html', still = si > 0 && process.argv[si + 1].split(',').map(Number);
  const js = f => fs.readFileSync(f, 'utf8');
  fs.writeFileSync(html, js(__dirname + '/page.html').replaceAll('FONTDIR', 'file://' + FONT) + `<script>${js(__dirname + '/kit.js').replace("Y = '#FFD91A', R = '#E8202A'", AC == '#E8202A' ? "Y = '#FF3B30', R = '#E8202A'" : `Y = '${AC}', R = '${AC}'`)}
  const S=${JSON.stringify(T.start)},D=${JSON.stringify(T.dur)},END=${T.end},PH=${PH};
  const ph=(i,j=0,f=0)=>S[i]+PH[i][j][0]+(PH[i][j][1]-PH[i][j][0])*f;   // i文目のj句目が始まる時刻（f=1で終わり）
  ${js(__dirname + '/cast.js')}
  ${js(__dirname + '/props.js')}
  ${js(V + '/scene.js')}
  function caps(){let s='';CAP.forEach(([p,y,l],n)=>{const q=n+1<CAP.length?CAP[n+1][0]-.16:END;if(NOW>=p&&NOW<q)l.forEach((x,j)=>s+=txt(540,y+(j-(l.length-1)/2)*116,x,x.replace(/[\\[\\]]/g,'').length>10?78:92,{k:.85+.15*pop(p,.12),out:'#fff',sw:24}))});return s}
  function show(t){NOW=t;_c=0;const r=draw();document.getElementById('a').innerHTML='<svg width="1080" height="1920" viewBox="0 0 1080 1920">'+DEFS.replace('SEED',Math.floor(t*6)%5)+'<rect width="1080" height="1920" fill="#fff"/><g filter="url(#ink)">'+r[0]+'</g>'+(r[1]||'')+caps()+'</svg>'}</script>`);
  fs.mkdirSync(W + '/f', { recursive: true });
  const job = still ? still.map(t => [t, `${W}/s_${t.toFixed(2).padStart(5, '0')}.png`]) : Array.from({ length: T.frames }, (_, n) => [n / T.fps, `${W}/f/${String(n).padStart(4, '0')}.png`]);
  let bad = 0;
  await Promise.all([0, 1, 2, 3].map(async () => { const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => { bad++; console.log('ERR', e.message); }); await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready);
    for (let j; j = job.shift();) { await p.evaluate(t => show(t), j[0]); await p.screenshot({ path: j[1], clip: { x: 0, y: 0, width: 1080, height: 1920 } }); } }));
  await b.close(); process.exit(bad ? 1 : 0);
})();
