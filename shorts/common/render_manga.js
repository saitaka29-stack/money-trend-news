// 漫画をコマ画像にする。 使い方: node render_manga.js 動画フォルダ 作業フォルダ [--still 秒,秒,...]
const fs=require("fs"),path=require("path"),{chromium}=require("playwright");
const [V,W]=process.argv.slice(2,4),st=process.argv.indexOf("--still"),T=JSON.parse(fs.readFileSync(`${W}/timeline.json`));
const b64=f=>fs.readFileSync(`${W}/${f}`).toString("base64");
const html=`<style>@font-face{font-family:Dela;src:url(data:font/ttf;base64,${b64("DelaGothicOne-Regular.ttf")})}@font-face{font-family:Reggae;src:url(data:font/ttf;base64,${b64("ReggaeOne-Regular.ttf")})}
@font-face{font-family:Round;src:url(data:font/ttf;base64,${b64("MPLUSRounded1c-Black.ttf")})}*{margin:0}svg{display:block}</style>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs id="d"></defs><g id="s"></g></svg><i style="font-family:Dela">あ</i><i style="font-family:Reggae">あ</i><i style="font-family:Round">あ</i>`;
(async()=>{const br=await chromium.launch(),n=st>0?process.argv[st+1].split(",").map(s=>Math.min(T.frames-1,Math.round(s*T.fps))):[...Array(T.frames).keys()];
 const js=fs.readFileSync(path.join(__dirname,"manga.js"),"utf8")+fs.readFileSync(`${V}/scene.js`,"utf8")+";window.draw=t=>{_id=0;document.getElementById('s').innerHTML=scene(t)}";
 let i=0;await Promise.all([0,1,2,3].map(async()=>{const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on("pageerror",e=>{console.error(e);process.exit(1)});
  await pg.setContent(html);await pg.evaluate(()=>document.fonts.ready);await pg.addScriptTag({content:`const T=${JSON.stringify(T)};`+js});await pg.evaluate(()=>{document.getElementById("d").innerHTML=defs()});
  while(i<n.length){const f=n[i++];await pg.evaluate(t=>draw(t),f/T.fps);await pg.screenshot({path:st>0?`${W}/still_${String(f).padStart(4,"0")}.png`:`${W}/f/${String(f).padStart(4,"0")}.png`});if(f%100==0)console.log(f)}}));
 await br.close()})();
