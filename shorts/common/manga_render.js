// 使い方: node manga_render.js 動画フォルダ 作業フォルダ 出力.mp4  /  下見: 最後に --still 秒,秒,...（一覧画像 sheet.jpg）
const{chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),path=require('path');
const[V,W,OUT,,ST]=process.argv.slice(2);const FPS=24;
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
const f={};for(const k of['Dela','Reggae','Round'])f[k]=fs.readFileSync(path.join(W,'..',k+'.ttf')).toString('base64');
const tl=JSON.parse(fs.readFileSync(W+'/timeline.json')),ph=JSON.parse(fs.readFileSync(W+'/phrases.json'));
await p.evaluate(async f=>{for(const k in f){const a=new FontFace(k,`url(data:font/ttf;base64,${f[k]})`);await a.load();document.fonts.add(a)}},f);
await p.addScriptTag({content:fs.readFileSync(__dirname+'/mangadraw.js','utf8')+`\nconst S=${JSON.stringify(tl.start)},D=${JSON.stringify(tl.dur)},END=${tl.end},PH=${JSON.stringify(ph)};const at_=(i,j=0)=>S[i]+PH[i][j][0];\n`+fs.readFileSync(V+'/page.js','utf8')+`
const cvs=document.createElement('canvas');cvs.width=X;cvs.height=Y;c=cvs.getContext('2d');
function frame(t){T=t;c.setTransform(1,0,0,1,0,0);c.fillStyle=PAPER;c.fillRect(0,0,X,Y);c.save();draw(t);c.restore();let k=null;for(const q of CAPS)if(t>=q[0]-.14)k=q;if(k&&t<END-.74)cap(k[1],k[0])}
window.shot=(t,q)=>{frame(t);return cvs.toDataURL('image/jpeg',q).slice(23)};
window.sheet=(ts)=>{const s=document.createElement('canvas'),n=Math.min(5,ts.length);s.width=n*400;s.height=Math.ceil(ts.length/n)*711;const g=s.getContext('2d');ts.forEach((t,i)=>{frame(t);g.drawImage(cvs,(i%n)*400,Math.floor(i/n)*711,394,700);g.fillStyle='#f0f';g.font='26px sans-serif';g.fillText(t,(i%n)*400+8,Math.floor(i/n)*711+28)});return s.toDataURL('image/jpeg',.88).slice(23)}`});
if(process.argv.includes('--still')){fs.writeFileSync(OUT,Buffer.from(await p.evaluate(a=>sheet(a),ST.split(',').map(Number)),'base64'));return b.close()}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-i',W+'/mix.wav','-c:v','libx264','-preset','medium','-crf','17','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',tl.end,OUT],{stdio:['pipe','inherit','inherit']});
for(let n=0;n<Math.round(tl.end*FPS);n++){const d=Buffer.from(await p.evaluate(t=>shot(t,.95),n/FPS),'base64');if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
