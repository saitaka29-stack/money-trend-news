// 怖い実話用の部品：人物・光・大波・船・海（中心が原点、人物は boy と同じ大きさ）
const clip=(p,f)=>{c.save();trace(p,true);c.clip();f();c.restore()};
function glow(x,y,r,a=1,col=ACC){const g=c.createRadialGradient(x,y,0,x,y,r),h=v=>col+Math.round(cl(v*a)*255).toString(16).padStart(2,'0');g.addColorStop(0,h(.95));g.addColorStop(.25,h(.5));g.addColorStop(.6,h(.14));g.addColorStop(1,h(0));c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
const dark=()=>wash(INK);
const shake=(u,a,d,m=22)=>{const k=cl(1-(u-a)/d);return u<a||k<=0?[0,0]:[nz(t*28,1)*m*k,nz(t*28,2)*m*k]};
function title(a,b,o={}){const y=o.y||60;poly([[50,y],[1030,y],[1012,y+286],[50,y+294]],{fill:o.bg||INK,lw:o.bg?10:0});txt(a,540,y+72,o.n1||70,{col:o.c1||'#fff',max:900});txt(b,540,y+194,o.n2||136,{col:o.c2||ACC,max:920,f:'d'})}
// e: ok calm(目を閉じて笑顔。talk で口を開ける) hollow scared evil laugh shout sad   type: girl boss doc sailor mp
function person(x,y,s,type,e='ok',o={}){G(x,y,s,(o.r||0)+.006*Math.sin(t*2+x),()=>{
 const g=type=='girl',old=type=='boss'||type=='mp',hd=g?[[-150,-60],[-150,30],[-124,100],[-66,160],[0,190],[66,160],[124,100],[150,30],[150,-60],[0,-170]]:old?[[-162,-70],[-166,40],[-158,120],[-96,184],[0,204],[96,184],[158,120],[166,40],[162,-70],[0,-170]]:[[-152,-70],[-154,30],[-138,110],[-76,178],[0,198],[76,178],[138,110],[154,30],[152,-70],[0,-170]];
 if(!o.nobody){const w=g?.84:old?1.16:1,b=[[-60,165],[-170*w,215],[-262*w,300],[-310*w,1500],[310*w,1500],[262*w,300],[170*w,215],[60,165]];
  if(old)blob(b,{lw:26,stroke:'#fff'});blob(b,{fill:old?INK:'#fff',tone:g?.16:type=='sailor'?0:null,lw:10});
  if(type=='sailor')clip(smooth(b),()=>{for(let i=0;i<24;i++)line([[-320,270+i*50],[0,290+i*50],[320,270+i*50]],20,{flat:1})});
  poly([[-54,130],[54,130],[62,226],[0,262],[-62,226]],{fill:'#fff',tone:.2,lw:8});
  if(old){poly([[-66,214],[66,214],[0,470]],{fill:'#fff',lw:6});poly([[-26,250],[26,250],[36,400],[0,450],[-36,400]],{fill:ACC,lw:6});for(const m of[-1,1])poly([[m*64,206],[m*120,262],[m*84,330],[0,480]],{fill:INK,lw:5,stroke:'#fff'})}
  if(type=='doc'){for(const m of[-1,1])poly([[m*62,204],[m*132,262],[m*70,420],[0,500]],{fill:'#fff',lw:8});poly([[-22,256],[22,256],[28,400],[0,440],[-28,400]],{fill:INK,lw:4})}
  if(g)for(const m of[-1,1])blob([[m*8,238],[m*90,200],[m*128,270],[m*50,306]],{fill:'#fff',lw:8})}
 if(g)blob([[-196,120],[-212,-20],[-184,-170],[-70,-248],[70,-248],[184,-170],[212,-20],[196,120],[150,176],[90,150],[-90,150],[-150,176]],{fill:o.hairc||INK,lw:8,stroke:o.rim||INK});
 else for(const m of[-1,1]){ink(ell(m*160,34,30,44),{fill:'#fff',lw:8});line([[m*168,16],[m*152,34],[m*164,52]],5)}
 blob(hd,{fill:'#fff',lw:10});
 if(o.shade)clip(smooth(hd),()=>{c.fillStyle=tpat(.42);for(const q of[1]){c.save();c.beginPath();c.moveTo(-220,-220);c.lineTo(220,-220);c.lineTo(220,30);c.lineTo(0,70);c.lineTo(-220,30);c.fill();c.restore()}for(let i=0;i<13;i++)line([[-150+i*25,-120],[-150+i*25,-24+26*rnd(i)]],4,{sm:0})});
 if(o.lit)clip(smooth(hd),()=>glow(o.lit[0],o.lit[1],o.lit[2]||240,.75));
 for(const m of[-1,1]){const ex=m*(g?66:70),ey=30;
  if(e=='scared'||e=='shout'){ink(ell(ex,ey,40,e=='shout'?34:46),{fill:'#fff',lw:9});ink(ell(ex+nz(t*10,m+4)*4,ey+2,8,9),{fill:INK,lw:0});if(e=='scared')for(const k of[0,1])line([[ex-28,ey+58+k*10],[ex+28,ey+56+k*10]],4)}
  else if(e=='laugh'||e=='calm')line([[ex-42,ey+10],[ex,ey-24],[ex+42,ey+10]],14);
  else if(e=='evil'){poly([[ex-m*46,ey+14],[ex+m*48,ey-22],[ex+m*40,ey+20],[ex,ey+32]],{fill:'#fff',lw:7});ink(ell(ex-m*4,ey+8,10,12),{fill:o.eye||INK,lw:0});line([[ex-m*52,ey+18],[ex+m*54,ey-26]],15,{sm:0,flat:1})}
  else if(e=='hollow'){blob([[ex-38,ey-10],[ex,ey-32],[ex+38,ey-10],[ex+30,ey+28],[ex,ey+38],[ex-30,ey+28]],{fill:'#fff',lw:7});ink(ell(ex,ey+6,25,30),{fill:'#fff',tone:.55,lw:5});line([[ex-m*36,ey-14],[ex,ey-32],[ex+m*46,ey-6]],14);line([[ex-30,ey+54],[ex,ey+64],[ex+30,ey+54]],5)}
  else{blob([[ex-38,ey-20],[ex,ey-46],[ex+38,ey-20],[ex+30,ey+34],[ex,ey+44],[ex-30,ey+34]],{fill:'#fff',lw:0});const lk=(o.look||0)*12;ink(ell(ex+lk,ey+2,27,40),{fill:INK,lw:0});ink(ell(ex+lk,ey+20,17,15),{fill:o.eye||'#888',lw:0});ink(ell(ex+lk-9,ey-15,10,12),{fill:'#fff',lw:0});line([[ex-m*36,ey-26],[ex,ey-48],[ex+m*42,ey-24],[ex+m*52,ey-10]],14);if(g)line([[ex+m*36,ey-30],[ex+m*60,ey-40]],8)}
  const a={scared:[-72,14],sad:[-58,18],hollow:[-58,14],evil:[-54,-26],shout:[-46,-30],laugh:[-62,0]}[e]||[-62,0];line([[ex-m*36,ey+a[0]-a[1]],[ex,ey+a[0]-8],[ex+m*42,ey+a[0]+a[1]+6]],old?22:13)}
 line([[4,76],[-8,98],[8,102]],6);const mo=o.talk?.4+.6*Math.abs(Math.sin(t*12)):1;
 if(old){if(type=='mp')blob([[-162,40],[-176,130],[-110,230],[0,262],[110,230],[176,130],[162,40],[120,110],[60,112],[0,104],[-60,112],[-120,110]],{fill:'#fff',tone:.45,lw:9});}
 if(e=='evil'||e=='laugh'){const p=smooth([[-82,112],[0,134],[82,106],[62,150],[0,174],[-58,154]]);ink(p,{fill:'#fff',lw:8});clip(p,()=>{for(let i=-3;i<=3;i++)line([[i*22,100],[i*22,184]],5,{sm:0,flat:1});line([[-80,138],[0,154],[80,134]],5,{flat:1})})}
 else if(e=='shout')blob([[-54,112],[0,104],[54,112],[46,120+66*mo],[0,120+82*mo],[-46,120+66*mo]],{fill:INK,lw:7});
 else if(e=='scared')blob([[-38,130],[-14,118],[14,130],[38,118],[34,146],[8,154],[-14,146],[-36,156]],{fill:INK,lw:6});
 else if(o.mouth=='open')blob([[-24,126],[0,116],[24,126],[20,152],[0,160],[-20,152]],{fill:INK,lw:6});
 else if(e=='sad'||e=='hollow')line([[-26,142],[0,130],[26,142]],8);
 else if(o.talk)blob([[-34,120],[0,126],[34,120],[24,124+34*mo],[0,126+40*mo],[-24,124+34*mo]],{fill:INK,lw:6});
 else line([[-26,128],[0,140],[26,128]],8);
 if(type=='boss')for(const m of[-1,1])blob([[0,88],[m*50,84],[m*112,110],[m*128,82],[m*108,134],[m*40,122]],{fill:INK,lw:4});
 if(g){blob([[-172,40],[-190,-70],[-120,-200],[0,-226],[120,-200],[190,-70],[172,40],[140,-30],[96,-78],[30,-70],[-40,-100],[-100,-64],[-142,-10]],{fill:o.hairc||INK,lw:6,stroke:o.rim||INK});line([[-128,-128],[-70,-176],[0,-190]],10,{stroke:'#fff'});blob([[-196,-90],[0,-168],[196,-90],[192,-50],[0,-128],[-192,-50]],{fill:ACC,lw:8})}
 if(type=='doc'){poly([[-170,10],[-182,-90],[-110,-214],[40,-226],[150,-170],[180,-70],[168,10],[140,-70],[60,-110],[-40,-90],[-120,-120],[-148,-50]],{fill:'#fff',tone:.5,lw:9});for(const m of[-1,1])ink(ell(m*70,32,58,56),{lw:8});line([[-14,26],[0,18],[14,26]],8)}
 if(type=='sailor'){blob([[-172,-30],[-160,-150],[-60,-236],[60,-236],[160,-150],[172,-30],[0,-70]],{fill:INK,lw:8});blob([[-184,-20],[0,-78],[184,-20],[178,-78],[0,-134],[-178,-78]],{fill:'#fff',tone:.3,lw:9});for(let i=0;i<16;i++)line([[-90+i*12,166+10*rnd(i)-Math.abs(i-8)*3],[-88+i*12,176+10*rnd(i)-Math.abs(i-8)*3]],4,{sm:0,flat:1})}
 if(type=='boss'){poly([[-138,-86],[-150,-350],[150,-350],[138,-86]],{lw:26,stroke:'#fff'});blob([[-240,-92],[0,-60],[240,-92],[226,-54],[0,-24],[-226,-54]],{lw:24,stroke:'#fff'});poly([[-138,-86],[-150,-350],[150,-350],[138,-86]],{fill:INK,lw:8});poly([[-141,-140],[141,-140],[138,-86],[-138,-86]],{fill:ACC,lw:6});blob([[-240,-92],[0,-60],[240,-92],[226,-54],[0,-24],[-226,-54]],{fill:INK,lw:8});line([[-112,-320],[-106,-170]],9,{stroke:'#fff'})}
 if(type=='mp')for(const m of[-1,1])blob([[m*140,60],[m*184,20],[m*190,-90],[m*140,-150],[m*150,-60]],{fill:'#fff',tone:.45,lw:8});
 if(e=='scared'||o.sweat)for(const q of[[150,-40],[-158,20],[128,-110]])sweat(q[0],q[1]+((t*70+q[0])%30),1.2);
 })}
// 影の人
function mini(x,y,s,o={}){const col=o.col||INK,m={stroke:col,flat:1,sm:0,w:.4},f=o.run?t*13+(o.ph||0):0;G(x,y-(o.run?Math.abs(Math.sin(f))*12*s:0),[s*(o.dir||1),s],o.run?.16:0,()=>{
 for(const k of[0,3.14]){const a=o.run?Math.sin(f+k):(k?.18:-.18),b=o.run?Math.max(0,Math.cos(f+k))*1.1:0,kx=Math.sin(a)*46,ky=60+Math.cos(a)*46;line([[0,56],[kx,ky],[kx+Math.sin(a-b)*48,ky+Math.cos(a-b)*48]],19,m)}
 blob([[-24,-28],[24,-28],[24,64],[-24,64]],{fill:col,lw:4,stroke:col,w:.4});
 if(o.up){line([[-18,-18],[-50,-60],[-38,-108]],13,m);line([[18,-18],[50,-60],[38,-108]],13,m)}else for(const k of[0,3.14]){const a=o.run?Math.sin(f+k)*1.1:(k?.3:-.3),ex=Math.sin(a)*34,ey=-16+Math.cos(a)*34;line([[0,-16],[ex,ey],[ex+(o.run?30:4),ey+(o.run?-14:30)]],13,m)}
 ink(ell(4,-64,23,26),{fill:col,lw:0});if(o.dress)poly([[-22,4],[22,4],[44,92],[-44,92]],{fill:col,lw:4,stroke:col,w:.4});if(o.hat){line([[-32,-80],[42,-80]],9,m);poly([[-20,-80],[28,-80],[24,-112],[-16,-112]],{fill:col,lw:3,stroke:col,w:.4})}})}
// 上の1コマを全画面で見せてから、at 秒で縮めて下のコマに場所をゆずる
function grow(u,at,h,b,dy,from,bg,f){const q=ez((u-at)/.22);panel(box(36,36,1008,lerp(1848,h,q),0,b*q),u,{from},()=>{bg();c.translate(0,dy*(1-q));f()})}
function pound(x,y,s,r){G(x,y,[s*Math.max(.15,Math.abs(Math.cos(r))),s],.1,()=>{ink(ell(0,0,100),{fill:'#fff',lw:14});ink(ell(0,0,78),{lw:6,stroke:ACC});txt('£',0,6,130,{f:'d',col:ACC})})}
function paper(x,y,s,f,o={}){G(x,y,s,o.r||0,()=>{poly([[-230,-300],[230,-300],[230,300],[-230,300]],{fill:'#fff',lw:12});f&&f()})}
function goo(x,y,s){G(x,y,s,0,()=>{const P=smooth([[-900,1200],[-900,-520],[-420,-760],[-40,-790],[270,-660],[420,-420],[400,-250],[330,-190],[290,-300],[170,-430],[10,-430],[-90,-280],[-90,20],[30,330],[260,520],[620,600],[1100,640],[1100,1200]]);for(let i=0;i<7;i++){const q=[[395,-300],[345,-250],[290,-330],[240,-390],[190,-440],[130,-465],[60,-470]][i],h=110+70*rnd(i)+20*Math.sin(t*4+i);blob([[q[0]-16,q[1]-30],[q[0]+16,q[1]-30],[q[0]+15,q[1]+h],[q[0],q[1]+h+16],[q[0]-15,q[1]+h]],{fill:i%2?ACC:INK,lw:6})}
 ink(P,{fill:INK,lw:12});
 clip(P,()=>{for(let i=0;i<7;i++){const k=i*62;line([[-420-k,900],[-250-k*.8,200],[-250-k*.7,-250-k*.1],[-60-k*.5,-540-k*.32],[180-k*.2,-560-k*.3],[350-k*.05,-360-k*.4]].map((p,j)=>[p[0]+16*nz(t*2+j,i),p[1]+16*nz(t*2+j,i+9)]),i%2?20:10,{stroke:i%3==1?'#fff':ACC})}
  for(let i=0;i<5;i++)line([[-300,560+i*110],[40,640+i*100],[420,760+i*90],[1100,800+i*90]].map((p,j)=>[p[0],p[1]+14*nz(t*3+j,i)]),12,{stroke:i%2?'#fff':ACC})});
})}
function tank(x,y,s,o={}){G(x,y,s,o.r||0,()=>{for(const k of[-210,-70,70,210])poly([[k-18,300],[k+18,300],[k+18,380],[k-18,380]],{fill:INK,lw:0});ink(rr(-290,-330,580,640,12),{fill:o.fill||'#fff',tone:o.fill?null:.18,lw:14});poly([[-310,-330],[0,-420],[310,-330]],{fill:INK,lw:10});
 for(let j=0;j<4;j++){line([[-290,-190+j*140],[290,-190+j*140]],6,{sm:0,flat:1});for(let i=0;i<14;i++)ink(ell(-270+i*41,-174+j*140,5),{fill:INK,lw:0})}for(const k of[-150,0,150])line([[k,-330],[k,310]],4,{sm:0,flat:1});
 const n=o.leak||0;for(let i=0;i<6;i++){if(!n)break;const px=-240+i*94,py=-190+(i*2%4)*140,h=(70+150*rnd(i))*n+12*Math.sin(t*3+i);blob([[px-10,py],[px+10,py],[px+13,py+h],[px,py+h+20],[px-13,py+h]],{fill:o.goo||INK,lw:5});}o.f&&o.f()})}
function crack(p,k,lw=16,col=INK){const n=Math.max(2,Math.ceil(p.length*k));if(k>0)line(p.slice(0,n),lw,{sm:0,stroke:col,flat:1})}
// 海・雨・船
function sea(y,a=26,o={}){const p=[[-20,Y+20]];for(let x=-20;x<=1100;x+=20)p.push([x,y+a*Math.sin(x*.012+t*1.7+(o.ph||0))+a*.5*Math.sin(x*.027-t*2.3)]);p.push([1100,Y+20]);ink(p,{fill:o.fill||INK,lw:9,stroke:o.st||INK});for(let i=0;i<20;i++){const x=(i*217+t*40)%1200-60,yy=y+60+i*(o.sp||38);line([[x-60,yy],[x-20,yy-14],[x+20,yy],[x+70,yy-10]],6,{stroke:'#fff'})}}
function rain(col='#fff',n=60){c.strokeStyle=col;c.lineWidth=4;c.beginPath();for(let i=0;i<n;i++){const k=(t*1.7+rnd(i))%1,x=rnd(i+9)*1300-60-k*160,y=k*2100-100;c.moveTo(x,y);c.lineTo(x-16,y+80)}c.stroke()}
function ship(x,y,s,o={}){G(x,y,s,o.r||0,()=>{const S=o.sil,f=S?INK:'#fff';for(const m of[-170,120]){line([[m,-10],[m,-460]],16,{sm:0,flat:1,stroke:S?INK:INK});for(const j of[0,1]){const w=130-j*34,yy=-250-j*140;poly([[m-w,yy-90],[m+w,yy-90],[m+w+14,yy+20],[m+40,yy+34],[m,yy+(o.torn?-10:30)],[m-40,yy+34],[m-w-14,yy+20]],{fill:f,tone:S?null:.12,lw:9});if(o.torn&&!S)poly([[m-60,yy-30],[m-10,yy-50],[m-24,yy+16],[m-70,yy+20]],{fill:INK,lw:0})}}
 const n=o.load||0;for(let i=0;i<n;i++){const r=Math.floor(i/6),q=i%6,k=o.drop?pop(o.drop-i*.13):1;if(k>0)ink(rr(-290+q*96+r*24,-88-r*78-(1-Math.min(1,k))*500,90,74),{fill:i%4==1?ACC:'#fff',tone:i%3==0?.3:null,lw:8})}
 const H=[[-400,-60],[-350,-10],[350,-10],[450,-80],[380,90],[300,190],[-290,190],[-360,90]];poly(H,{fill:S?INK:'#fff',tone:S?null:.38,lw:13});if(!S)clip(H,()=>{for(let i=0;i<4;i++)line([[-420,36+i*44],[440,30+i*44]],6,{sm:0,flat:1});if(o.line)line([[-420,o.liney||80],[450,o.liney||80]],20,{sm:0,flat:1,stroke:ACC})});if(o.hole)poly([[-60,60],[-20,40],[20,70],[60,50],[40,110],[70,150],[0,130],[-50,160],[-30,110]],{fill:INK,lw:6});o.f&&o.f()})}
function mark(x,y,s){G(x,y,s,0,()=>{for(const[col,e]of[[INK,30],['#fff',0]]){c.lineWidth=20+e;c.strokeStyle=col;c.lineCap='butt';c.beginPath();c.arc(-60,0,86,0,7);c.stroke();c.beginPath();const z=e/2;c.moveTo(-190-z,0);c.lineTo(70+z,0);c.moveTo(170,-110-z);c.lineTo(170,110+z);for(const q of[-100,-50,0,50,100]){c.moveTo(170,q);c.lineTo(240+z,q)}c.stroke()}})}
function skull(x,y,s,o={}){const C=o.col||ACC,b=o.bg||INK,j=o.jaw||0;G(x,y,s,o.r||0,()=>{blob([[-130,-20],[-136,-120],[-70,-200],[70,-200],[136,-120],[130,-20],[92,44],[-92,44]],{fill:C,lw:0});for(const m of[-1,1])ink(ell(m*58,-40,38,42),{fill:b,lw:0});poly([[0,0],[18,34],[-18,34]],{fill:b,lw:0});
 for(let i=-3;i<=3;i++)ink(rr(i*22-9,48,18,24,4),{fill:C,lw:0});
 G(0,j*24,1,j*.12,()=>{for(let i=-3;i<=3;i++)ink(rr(i*22-9,80,18,22,4),{fill:C,lw:0});blob([[-112,30],[-92,110],[-52,162],[0,176],[52,162],[92,110],[112,30],[92,60],[74,106],[0,112],[-74,106],[-92,60]],{fill:C,lw:0});if(o.crack){for(const q of[[[-60,100],[-46,124],[-62,138],[-44,166]],[[20,104],[8,130],[28,146],[14,180]],[[78,84],[62,108],[84,124],[70,150]]])crack(q,o.crack,9,b)}})})}
