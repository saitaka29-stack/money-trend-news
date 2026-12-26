// node render.js            → out/coin-tower.mp4 用の連番を4並列で書き出し
// node render.js still 1.0 5.2 …  → 確認用の静止画
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{
 const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.setHeader('content-type',{'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json'}[path.extname(f)]||'application/octet-stream');r.end(b)})}).listen(0);
 const url=`http://127.0.0.1:${srv.address().port}/index.html`,b=await chromium.launch();
 const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('PAGE',e.message));await p.goto(url);p.info=await p.evaluate(()=>window.ready);return p};
 const shot=(p,t,q)=>p.evaluate(([t,q])=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',q).split(',')[1]},[t,q]).then(x=>Buffer.from(x,'base64'));
 fs.mkdirSync('frames',{recursive:true});
 const p=await open();fs.writeFileSync('frames/info.json',JSON.stringify(p.info));console.log(JSON.stringify(p.info));
 if(process.argv[2]=='still'){for(const t of process.argv.slice(3))fs.writeFileSync(`frames/s_${(+t).toFixed(2).padStart(6,'0')}.jpg`,await shot(p,+t,.85))}
 else{const fps=60,n=Math.round(p.info.total*fps);let i=0;const pages=[p,await open(),await open(),await open()];
  await Promise.all(pages.map(async pg=>{while(i<n){const k=i++;fs.writeFileSync(`frames/f_${String(k).padStart(5,'0')}.jpg`,await shot(pg,k/fps,.96))}}));console.log('frames',n)}
 await b.close();srv.close();
})();
