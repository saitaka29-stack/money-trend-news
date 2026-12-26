// node render.js <フォルダ>  /  node render.js <フォルダ> still 0 3.5 …
const dir=process.argv[2],A=process.argv.slice(3),FR=dir+'/frames';const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{
 const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.setHeader('content-type',{'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json'}[path.extname(f)]||'application/octet-stream');r.end(b)})}).listen(0);
 const url=`http://127.0.0.1:${srv.address().port}/${dir}/index.html`,b=await chromium.launch();
 const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('PAGE',e.message));await p.goto(url);p.info=await p.evaluate(()=>window.ready);return p};
 const shot=(p,t,q)=>p.evaluate(([t,q])=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',q).split(',')[1]},[t,q]).then(x=>Buffer.from(x,'base64'));
 fs.mkdirSync(FR,{recursive:true});
 const p=await open();fs.writeFileSync(FR+'/info.json',JSON.stringify(p.info));console.log(JSON.stringify(p.info));
 if(A[0]=='still'){for(const t of A.slice(1))fs.writeFileSync(`${FR}/s_${(+t).toFixed(2).padStart(6,'0')}.jpg`,await shot(p,+t,.85))}
 else{const fps=60,n=Math.round(p.info.total*fps);let i=0;const pages=[p];while(pages.length<(+process.env.JOBS||4))pages.push(await open());
  await Promise.all(pages.map(async pg=>{while(i<n){const k=i++;fs.writeFileSync(`${FR}/f_${String(k).padStart(5,'0')}.jpg`,await shot(pg,k/fps,.96))}}));console.log(FR,n)}
 await b.close();srv.close();
})();
