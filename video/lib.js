// 3本共通の小道具
const W=1080,H=1920,CX=540,c=document.getElementById('c'),g=c.getContext('2d');
const F=s=>`800 ${s}px "LINE Seed JP"`,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>cl((t-a)/(b-a)),out=x=>1-Math.pow(1-x,3),inn=x=>x*x*x,io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,sm=x=>x*x*(3-2*x);
const back=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rgb=a=>`rgb(${a.map(Math.round)})`,mixc=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
const rand=(a,b=0,s=0)=>{let h=(Math.imul(a|0,374761393)+Math.imul(b|0,668265263)+Math.imul(s|0,1442695041))|0;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
function txt(s,x,y,size,fill,al='center',maxw=980){g.font=F(size);const w=g.measureText(s).width;if(w>maxw)g.font=F(size*maxw/w);g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=fill;g.fillText(s,x,y)}
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill()}
const poly=(p,f)=>{g.fillStyle=f;g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fill()};
const el=(x,y,a,b,f,r=0)=>{g.fillStyle=f;g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fill()};
window.ready=(async()=>{window.TL=await(await fetch('timeline.json')).json();const src=await(await fetch('scene.js')).text();
  await document.fonts.load(F(50),[...new Set(src.replace(/\s/g,'')+'0123456789')].join(''));await document.fonts.ready;setup();return{total:TL.total}})();
if(!navigator.webdriver)ready.then(()=>{const t0=performance.now();(function f(){draw(((performance.now()-t0)/1000)%TL.total);requestAnimationFrame(f)})()});
