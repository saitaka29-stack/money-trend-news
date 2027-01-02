// 使い方: node render.js 動画フォルダ 作業フォルダ/ja ja 道具フォルダ(フォント) [--still 秒,秒 出力接頭辞]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const[V,W,LG,FD]=process.argv.slice(2),st=process.argv.indexOf('--still');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('JSエラー',e.message);process.exitCode=1});p.on('console',m=>console.log(m.text()));
await p.route('http://m.local/**',r=>{const u=new URL(r.request().url()).pathname;const f=u=='/'?__dirname+'/index.html':u.startsWith('/f/')?FD+'/'+path.basename(u):u=='/scene.js'?V+'/manga.js':__dirname+u;fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404})});
await p.goto('http://m.local/');await p.evaluate(()=>Promise.all(['MPR','Dela','Reggae','Bangers'].map(f=>document.fonts.load('40px '+f,'あA'))));
const T=JSON.parse(fs.readFileSync(W+'/timeline.json'));const r=await p.evaluate(([T,l])=>setup(T,l,'main'),[T,LG]);fs.writeFileSync(W+'/ev.json',JSON.stringify(r.ev));
const get=async t=>Buffer.from(await p.evaluate(t=>{draw(t);return shot(.95)},t),'base64');
if(st>0){for(const s of process.argv[st+1].split(','))fs.writeFileSync(`${process.argv[st+2]}${(+s).toFixed(2).padStart(5,'0')}.jpg`,await get(+s))}
else{const N=Math.round(T.end*24),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',W+'/v.mp4'],{stdio:['pipe','inherit','inherit']});for(let n=0;n<N;n++){if(!ff.stdin.write(await get(n/24)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(W,N,'コマ')}
await b.close()})();
