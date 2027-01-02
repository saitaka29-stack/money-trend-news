// 漫画エンジン：手描き風の線・トーン・集中線・吹き出し・描き文字・キャラ
const X=1080,Y=1920,cv=document.getElementById('c'),c=cv.getContext('2d');
let BOIL=0,T={},LANG='ja',ACC='#E5262B',ON='#fff',t=0,EVT=[];
const INK='#111',PAPER='#fff';
const L=(a,b)=>LANG=='ja'?a:b;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const ez=x=>1-Math.pow(1-cl(x),3),io=x=>{x=cl(x);return x*x*(3-2*x)};
const pop=(u,a=0,d=.28)=>{const x=(u-a)/d;return x<=0?0:x>=1?1:1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const rnd=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const nz=(x,s)=>{const i=Math.floor(x),f=x-i,k=f*f*(3-2*f);return lerp(rnd(i+s*57),rnd(i+1+s*57),k)*2-1};
function G(x,y,s,r,f){c.save();c.translate(x,y);if(r)c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);f();c.restore()}
// ---- 形（点の列）----
function dense(p,closed,step=9){const o=[];const n=p.length;for(let i=0;i<(closed?n:n-1);i++){const a=p[i],b=p[(i+1)%n],d=Math.hypot(b[0]-a[0],b[1]-a[1]),m=Math.max(1,Math.ceil(d/step));for(let k=0;k<m;k++)o.push([lerp(a[0],b[0],k/m),lerp(a[1],b[1],k/m)])}if(!closed)o.push(p[n-1]);return o}
function smooth(p,closed=true){const o=[],n=p.length;const g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];for(let i=0;i<(closed?n:n-1);i++){const[a,b,d,e]=[g(i-1),g(i),g(i+1),g(i+2)];for(let k=0;k<10;k++){const u=k/10,q=u*u,w=q*u;o.push([0,1].map(j=>.5*(2*b[j]+(d[j]-a[j])*u+(2*a[j]-5*b[j]+4*d[j]-e[j])*q+(3*b[j]-a[j]-3*d[j]+e[j])*w)))}}if(!closed)o.push(p[n-1]);return o}
function ell(x,y,a,b=a,r=0){const o=[],n=Math.max(16,Math.ceil((a+b)/5));for(let i=0;i<n;i++){const h=i/n*6.2832,p=Math.cos(h)*a,q=Math.sin(h)*b;o.push([x+p*Math.cos(r)-q*Math.sin(r),y+p*Math.sin(r)+q*Math.cos(r)])}return o}
function rr(x,y,w,h,r=0){if(!r)return dense([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],true);const o=[];[[x+w-r,y+r,-1.571],[x+w-r,y+h-r,0],[x+r,y+h-r,1.571],[x+r,y+r,3.1416]].forEach(q=>{for(let k=0;k<=6;k++){const h2=q[2]+k/6*1.571;o.push([q[0]+Math.cos(h2)*r,q[1]+Math.sin(h2)*r])}});return dense(o,true)}
function trace(p,closed){c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));if(closed)c.closePath()}
let sid=0;
function ink(p,o={}){const closed=o.open?false:true,lw=o.lw??7,s=(++sid)%97+BOIL*13;const w=o.w??1.3;
 const q=p.map((a,i)=>[a[0]+nz(i*.35,s)*w,a[1]+nz(i*.35+50,s)*w]);
 if(o.fill){trace(q,closed);c.fillStyle=o.fill;c.fill()}
 if(o.tone){c.save();trace(q,closed);c.clip();tone(o.tone,q);c.restore()}
 if(lw){const n=q.length,m=closed?n+1:n,A=[],B=[];for(let i=0;i<m;i++){const a=q[(i-1+n)%n],b=q[(i+1)%n],e=q[i%n];const pa=(!closed&&i==0)?e:a,pb=(!closed&&i==n-1)?e:b;let dx=pb[0]-pa[0],dy=pb[1]-pa[1],d=Math.hypot(dx,dy)||1;let h=lw/2*(1+.28*nz(i*.12,s%7));if(!closed&&!o.flat){const u=i/(n-1||1);h*=.25+.75*Math.min(1,Math.sin(u*Math.PI)*2.2)}A.push([e[0]-dy/d*h,e[1]+dx/d*h]);B.push([e[0]+dy/d*h,e[1]-dx/d*h])}
  c.beginPath();A.forEach((a,i)=>i?c.lineTo(...a):c.moveTo(...a));if(closed){c.closePath();B.reverse().forEach((a,i)=>i?c.lineTo(...a):c.moveTo(...a));c.closePath()}else{B.reverse().forEach(a=>c.lineTo(...a));c.closePath()}
  c.fillStyle=o.stroke||INK;c.fill('nonzero');if(closed){c.lineWidth=lw*.62;c.strokeStyle=o.stroke||INK;c.lineJoin='round';trace(q,true);c.stroke()}}}
const line=(p,lw=7,o={})=>ink(o.sm===0?dense(p,false):smooth(p,false),{open:1,lw,...o});
const poly=(p,o={})=>ink(dense(p,true),o),blob=(p,o={})=>ink(smooth(p),o);
// ---- トーン：濃さ d、間隔 g。画面に固定した45度の網点 ----
const TC={};
function tpat(d,col=INK,g=14){const k=d+col+g;if(TC[k])return TC[k];const n=document.createElement('canvas');n.width=n.height=g;const x=n.getContext('2d');x.fillStyle=col;const r=g*Math.sqrt(d/6.2832);[[0,0],[g,0],[0,g],[g,g],[g/2,g/2]].forEach(p=>{x.beginPath();x.arc(p[0],p[1],r,0,7);x.fill()});return TC[k]=c.createPattern(n,'repeat')}
function tone(d,p){c.save();const col=Array.isArray(d)?d[1]:INK,v=Array.isArray(d)?d[0]:d;c.setTransform(1,0,0,1,0,0);c.fillStyle=tpat(v,col);c.fillRect(0,0,X,Y);c.restore()}
function gtone(x,y,w,h,a,b,col=INK,g=20){c.fillStyle=col;let j=0;for(let yy=y;yy<=y+h+g;yy+=g/2,j++){const d=lerp(a,b,(yy-y)/h);if(d<=.01)continue;const r=g*Math.sqrt(d/6.2832)*1.0;for(let xx=x+(j%2)*g/2;xx<=x+w+g;xx+=g){c.beginPath();c.arc(xx,yy,r,0,7);c.fill()}}}
const wash=(col,x=0,y=0,w=X,h=Y)=>{c.fillStyle=col;c.fillRect(x,y,w,h)};
// ---- 効果線 ----
function focus(x,y,r0,o={}){const n=o.n||110,R=o.R||1700,s=Math.floor(t*10);c.fillStyle=o.col||INK;for(let i=0;i<n;i++){const a=(i+rnd(i+s*31))/n*6.2832,w=(.004+.022*rnd(i*3+s*7))*(o.k||1),r=r0*(1+.5*rnd(i*5+s*11)),e=o.e||1;c.beginPath();c.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r*e);c.lineTo(x+Math.cos(a-w)*R,y+Math.sin(a-w)*R);c.lineTo(x+Math.cos(a+w)*R,y+Math.sin(a+w)*R);c.fill()}}
function rays(x,y,n,col,rot=0,R=1700){c.fillStyle=col;for(let i=0;i<n;i++){const a=rot+i/n*6.2832,w=1.5708/n;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a-w)*R,y+Math.sin(a-w)*R);c.lineTo(x+Math.cos(a+w)*R,y+Math.sin(a+w)*R);c.fill()}}
function speed(x,y,w,h,o={}){const n=o.n||34,s=Math.floor(t*12);c.fillStyle=o.col||INK;for(let i=0;i<n;i++){const v=rnd(i*7+s*3),k=1+6*rnd(i+s*5),len=(.3+.7*rnd(i*9+s))*(o.v?h:w);if(o.v){const p=x+w*v;c.beginPath();c.moveTo(p,y);c.lineTo(p+k,y);c.lineTo(p+k/2,y+len);c.fill()}else{const p=y+h*v;c.beginPath();c.moveTo(x,p);c.lineTo(x,p+k);c.lineTo(x+len,p+k/2);c.fill()}}}
// ---- 文字 ----
const F={r:'"MPR"',d:'"Dela"',g:'"Reggae"',b:'"Bangers"'};
const setf=(n,f='r')=>{c.font=`${n}px ${F[f]},"MPR"`;c.textAlign='center';c.textBaseline='middle'};
function txt(s,x,y,n,o={}){setf(n,o.f);c.textAlign=o.al||'center';if(o.max){const w=c.measureText(s).width;if(w>o.max){n*=o.max/w;setf(n,o.f);c.textAlign=o.al||'center'}}c.lineJoin='round';if(o.st2){c.strokeStyle=o.st2;c.lineWidth=o.sw2;c.strokeText(s,x,y)}if(o.st){c.strokeStyle=o.st;c.lineWidth=o.sw||n*.2;c.strokeText(s,x,y)}c.fillStyle=o.col||INK;c.fillText(s,x,y)}
function sfx(ja,en,x,y,n,o={}){const k=o.k??1;if(k<=0)return;const s=L(ja,en),f=L('g','b');G(x,y,k,(o.r??-.12)+.012*nz(BOIL,3),()=>{c.transform(1,-.06,-.12,1,0,0);setf(n,f);const ch=[...s];let w=ch.map(a=>c.measureText(a).width*.94),W=w.reduce((a,b)=>a+b,0);const q=o.max&&W>o.max?o.max/W:1;c.scale(q,q);for(const pass of[0,1,2]){let px=-W/2;ch.forEach((a,i)=>{const z=1+(o.grow||0)*(i/ch.length);G(px+w[i]/2,nz(i*3.3,5)*n*.07,z,nz(i*2.1,9)*.07,()=>{if(pass==0)txt(a,0,0,n,{f,col:INK,st:INK,sw:n*.34});if(pass==1)txt(a,0,0,n,{f,col:'#fff',st:'#fff',sw:n*.19});if(pass==2)txt(a,0,0,n,{f,col:o.col||ACC})});px+=w[i]*(1)})}})}
const ROT='ー〜…―（）()「」',SML='っゃゅょッャュョァィゥェォ、。';
function vtext(lines,x,y,n,col=INK){setf(n);const g=n*1.04,cells=l=>l.match(/!\?|・・・|./gu);const H=Math.max(...lines.map(l=>cells(l).length))*g;lines.forEach((l,j)=>{const cx=x+((lines.length-1)/2-j)*n*1.22;cells(l).forEach((a,i)=>{const cy=y-H/2+g*(i+.5);c.save();c.translate(cx,cy);if(a=='、'||a=='。')c.translate(n*.6,-n*.55);else if(SML.includes(a))c.translate(n*.1,-n*.08);if(ROT.includes(a))c.rotate(1.5708);txt(a,0,0,n,{col});c.restore()})})}
// 吹き出し：ja は縦書き、en は横書き。kind: round / burst / think
function bubble(x,y,ja,en,o={}){const k=o.k??1;if(k<=0)return;const n=o.n||58,ls=L(ja,en);let w,h;if(LANG=='ja'){w=ls.length*n*1.22/2+n*.75;h=Math.max(...ls.map(l=>l.match(/!\?|./gu).length))*n*1.04/2+n*.85}else{setf(n);w=Math.max(...ls.map(l=>c.measureText(l).width))/2+n*.75;h=ls.length*n*1.1/2+n*.75}w*=1.12;h*=1.1;
 const mg=o.kind=='burst'?w*1.4+50:w+56;x=cl(x,mg,X-mg);
 G(x,y,k,0,()=>{let p=[];if(o.kind=='burst'){const m=26;for(let i=0;i<m;i++){const a=i/m*6.2832,r=i%2?1.02:1.34+.2*rnd(i+4);p.push([Math.cos(a)*w*r,Math.sin(a)*h*r])}p=dense(p,true)}else p=ell(0,0,w,h);
  if(o.tail&&o.kind!='burst'){const[tx,ty]=[o.tail[0]-x,o.tail[1]-y],a=Math.atan2(ty/h,tx/w),e=.16,b=[Math.cos(a-e)*w*.97,Math.sin(a-e)*h*.97],d=[Math.cos(a+e)*w*.97,Math.sin(a+e)*h*.97];poly([b,[tx,ty],d],{fill:'#fff',lw:7});ink(p,{fill:'#fff',lw:7});c.fillStyle='#fff';c.beginPath();c.moveTo(b[0]*.9,b[1]*.9);c.lineTo(b[0]*1.0+tx*.045,b[1]*1.0+ty*.045);c.lineTo(d[0]*1.0+tx*.045,d[1]*1.0+ty*.045);c.lineTo(d[0]*.9,d[1]*.9);c.fill()}else ink(p,{fill:o.fill||'#fff',lw:o.kind=='burst'?8:7});
  if(LANG=='ja')vtext(ls,0,0,n,o.col);else ls.forEach((l,i)=>txt(l,0,(i-(ls.length-1)/2)*n*1.1,n,{col:o.col||INK}))})}
function label(s,x,y,n,o={}){const k=o.k??1;if(k<=0)return;setf(n);let w=c.measureText(s).width;if(o.max&&w>o.max){n*=o.max/w;w=o.max}G(x,y,k,o.r||0,()=>{poly([[-w/2-n*.45,-n*.72],[w/2+n*.5,-n*.78],[w/2+n*.42,n*.76],[-w/2-n*.5,n*.7]],{fill:o.bg||INK,lw:o.bg?6:0});txt(s,0,n*.02,n,{col:o.col||(o.bg?INK:'#fff')})})}
// ---- コマ ----
function panel(p,u,o,f){const k=ez((u+(o.pre||0))/.22);if(k<=0)return;const[dx,dy]=o.from||[0,0];c.save();c.translate(dx*(1-k),dy*(1-k));c.save();trace(p,true);c.clip();wash('#fff');f();c.restore();c.lineWidth=11;c.strokeStyle=INK;c.lineJoin='miter';trace(p,true);c.stroke();c.restore()}
const box=(x,y,w,h,a=0,b=0)=>[[x,y],[x+w,y+a],[x+w,y+h],[x,y+h+b]];
// ---- 顔（マスコット用）----
function face(x,y,s,e='ok',o={}){G(x,y,s,0,()=>{const bl=!o.nob&&((t+1.3+(o.ph||0))%2.7<.1),d=o.d||44,lx=o.look||0,W=o.inv?'#fff':INK,H=o.inv?INK:'#fff';
 for(const m of[-1,1]){const ex=m*d;
  if(bl&&(e=='ok'||e=='sad'))line([[ex-16,0],[ex,8],[ex+16,0]],7,{stroke:W});
  else if(e=='happy')line([[ex-18,8],[ex,-12],[ex+18,8]],9,{stroke:W});
  else if(e=='shock'){ink(ell(ex,0,22,26),{fill:'#fff',lw:6});ink(ell(ex,0,5,6),{fill:INK,lw:0})}
  else if(e=='cry'){line([[ex-18,-4],[ex,8],[ex+18,-4]],8,{stroke:W});c.fillStyle='#fff';ink(smooth([[ex-8,12],[ex+8,12],[ex+12,60],[ex-12,60]]),{fill:'#fff',lw:4})}
  else if(e=='flat'){line([[ex-20,-8],[ex+20,-8]],8,{flat:1,sm:0,stroke:W});ink(ell(ex+lx*8,4,8,9),{fill:W,lw:0})}
  else if(e=='strain'){line([[ex+m*16,-14],[ex-m*14,0],[ex+m*16,14]],8,{sm:0,stroke:W})}
  else if(e=='smug'){ink(ell(ex,2,13,15),{fill:W,lw:0});line([[ex-20,-10],[ex+20,-10]],9,{flat:1,sm:0,stroke:W})}
  else{ink(ell(ex+lx*5,0,14,20),{fill:W,lw:0});ink(ell(ex+lx*5-4,-7,5,6),{fill:H,lw:0});if(e=='sad')line([[ex-m*-14,-34+0],[ex-m*14,-42]],6,{stroke:W});if(e=='angry')line([[ex+m*20,-42],[ex-m*14,-26]],8,{stroke:W})}
  if(e!='shock'&&!o.nob)for(const k of[-1,0,1])line([[ex+m*26+k*9-4,30],[ex+m*26+k*9+4,20]],3,{stroke:W,flat:1,sm:0})}
 const mo=o.talk?Math.abs(Math.sin(t*13))*.8+.25:1;
 if(e=='shock')ink(ell(0,46,16,22),{fill:INK,lw:0});
 else if(e=='happy'||(e=='ok'&&o.talk))ink(smooth([[-20,24],[0,28],[20,24],[14,24+24*mo],[0,28+28*mo],[-14,24+24*mo]]),{fill:W==INK?INK:'#fff',lw:5,stroke:W});
 else if(e=='sad'||e=='cry')line([[-16,42],[0,30],[16,42]],7,{stroke:W});
 else if(e=='strain'||e=='angry')poly([[-24,28],[24,28],[20,48],[-20,48]],{fill:'#fff',lw:6});
 else if(e=='flat')line([[-14,34],[14,34]],7,{flat:1,sm:0,stroke:W});
 else if(e=='smug')line([[-14,34],[6,36],[24,24]],7,{stroke:W});
 else line([[-15,26],[0,36],[15,26]],7,{stroke:W})})}
const limb=(a,b,o={})=>{const mx=(a[0]+b[0])/2+(o.bx||0),my=(a[1]+b[1])/2+(o.by||0);line([a,[mx,my],b],o.lw||12,{flat:1});if(o.hand)ink(ell(b[0],b[1],o.hr||16),{fill:'#fff',lw:6});if(o.foot)ink(ell(b[0]+(o.fx??8),b[1],22,12),{fill:INK,lw:0})};
function legs(w,y,h,walk,ph=0){for(const m of[-1,1]){const a=walk?Math.sin(t*walk+ph+(m>0?3.14:0)):0;limb([m*w,y],[m*w+a*26,y+h-Math.max(0,a)*14],{foot:1,fx:6})}}
// ---- 主人公の少年 ----
function boy(x,y,s,e='ok',o={}){const r=(o.r||0)+.008*Math.sin(t*2.2);G(x,y,s,r,()=>{
 // 体
 if(!o.nobody){blob([[-60,170],[-170,215],[-265,300],[-300,620],[300,620],[265,300],[170,215],[60,170]],{fill:'#fff',tone:[.34,INK],lw:10});
  poly([[-55,130],[55,130],[62,215],[0,255],[-62,215]],{fill:'#fff',lw:8});poly([[-58,180],[58,180],[30,214],[-20,222]],{fill:INK,lw:0});
  blob([[-66,190],[-150,225],[-110,300],[-10,262]],{fill:'#fff',lw:8});blob([[66,190],[150,225],[110,300],[10,262]],{fill:'#fff',lw:8});line([[-46,290],[-50,390]],7);line([[46,290],[50,380]],7)}
 // 後ろ髪
 const hr=[];const N=11;for(let i=0;i<=N;i++){const a=Math.PI*(1.12-(i/N)*-1.0)-.38;const A=Math.PI*.93+(i/N)*Math.PI*1.14;const R=i%1?0:262+30*rnd(i+2)+(i==5||i==6?34:0);hr.push([Math.cos(A)*188,Math.sin(A)*192-20]);const B=A+Math.PI*1.14/N/2+.10;if(i<N)hr.push([Math.cos(B)*R,Math.sin(B)*R*.98-24])}
 poly([...hr,[150,60],[-150,60]],{fill:INK,lw:8});
 for(const m of[-1,1]){ink(ell(m*160,38,30,44),{fill:'#fff',lw:8});line([[m*168,20],[m*152,38],[m*164,56]],5)}
 blob([[-158,-70],[-160,20],[-142,92],[-86,158],[0,192],[86,158],[142,92],[160,20],[158,-70],[0,-160]],{fill:'#fff',lw:10});
 const sh=e=='shock',W=(e=='spark');
 // 目
 for(const m of[-1,1]){const ex=m*70,ey=34;
  if(sh){ink(ell(ex,ey-4,46,54),{fill:'#fff',lw:9});ink(ell(ex+nz(t*9,m+3)*3,ey-2,8,10),{fill:INK,lw:0})}
  else if(e=='happy'){line([[ex-42,ey+12],[ex,ey-26],[ex+42,ey+12]],14)}
  else if(e=='doubt'){poly([[ex-44,ey-14],[ex+44,ey-14],[ex+36,ey+16],[ex,ey+26],[ex-36,ey+16]],{fill:'#fff',lw:6});ink(ell(ex+(o.look||0)*18,ey+3,16,18),{fill:INK,lw:0});line([[ex-50,ey-16],[ex+50,ey-16]],15,{sm:0,flat:1})}
  else if(e=='swirl'){const q=[];for(let i=0;i<34;i++){const a=i*.5+t*5;q.push([ex+Math.cos(a)*i*1.25,ey+Math.sin(a)*i*1.25])}line(q,7,{flat:1})}
  else{blob([[ex-38,ey-20],[ex,ey-48],[ex+38,ey-20],[ex+30,ey+34],[ex,ey+46],[ex-30,ey+34]],{fill:'#fff',lw:0});const lk=(o.look||0)*12;
   if(((t+1.1)%3.1)<.1&&!W)line([[ex-40,ey+6],[ex,ey+22],[ex+40,ey+6]],12);else{ink(ell(ex+lk,ey+2,28,42),{fill:INK,lw:0});ink(ell(ex+lk,ey+20,18,16),{fill:W?ACC:'#888',lw:0});ink(ell(ex+lk-9,ey-15,11,13),{fill:'#fff',lw:0});ink(ell(ex+lk+11,ey+13,6,6),{fill:'#fff',lw:0});if(W)star4(ex+lk+2,ey-6,24,'#fff');
   line([[ex-m*36,ey-28],[ex,ey-50],[ex+m*42,ey-26],[ex+m*50,ey-14]],14)}}
  const by={shock:-74,spark:-70,happy:-58,doubt:-34,sad:-58,ok:-60,swirl:-62}[e]??-60;
  const tilt={shock:-6,doubt:m*(-14)+6,sad:20,angry:-22}[e]||0;
  if(e!='swirl')line([[ex-m*38,ey+by-tilt],[ex,ey+by-8],[ex+m*42,ey+by+tilt+6]],15)}
 line([[4,78],[-7,96],[6,100]],6);
 const mo=o.talk?.35+.65*Math.abs(Math.sin(t*12)):1;
 if(sh){blob([[-44,122],[0,112],[44,122],[36,122+44*mo],[0,122+56*mo],[-36,122+44*mo]],{fill:INK,lw:6});blob([[-20,146+14*mo],[0,138+14*mo],[20,146+14*mo],[0,160+14*mo]],{fill:ACC,lw:0})}
 else if(W||e=='happy'){blob([[-52,116],[0,126],[52,116],[36,116+40*mo],[0,126+46*mo],[-36,116+40*mo]],{fill:INK,lw:6});poly([[-40,120],[40,120],[34,132],[-34,132]],{fill:'#fff',lw:0})}
 else if(e=='doubt')line([[-30,136],[-4,128],[14,136],[34,128]],8);
 else if(e=='sad'||e=='swirl'){line([[-34,146],[-12,132],[10,144],[34,132]],9)}
 else line([[-28,126],[0,140],[28,126]],8);
 // 前髪
 poly([[-176,34],[-184,-60],[-150,-170],[-40,-222],[70,-218],[158,-160],[186,-50],[174,34],[150,-32],[128,2],[104,-66],[64,-14],[38,-78],[-6,-22],[-40,-84],[-76,-12],[-108,-70],[-138,2],[-152,-30]],{fill:INK,lw:6});
 line([[-116,-122],[-60,-158],[0,-170]],10,{stroke:'#fff'});line([[34,-168],[84,-148]],9,{stroke:'#fff'});
 if(sh){G(0,0,1,0,()=>{c.globalAlpha=1;for(let i=0;i<7;i++)line([[-60+i*20,-66],[-60+i*20,-34+8*(i%2)]],4,{sm:0})})}
 if(e=='happy'||W)for(const m of[-1,1])for(const k of[-1,0,1])line([[m*112+k*14-5,98],[m*112+k*14+5,80]],5,{sm:0,flat:1});
 if(sh||e=='sad'||e=='doubt'||o.sweat)sweat(148,-52+((t*60)%26),1.3);
 if(e=='sad'){ink(smooth([[96,82],[112,104],[106,124],[92,124],[86,104]]),{fill:'#fff',lw:5})}
 })}
function sweat(x,y,s){G(x,y,s,.2,()=>ink(smooth([[0,-26],[14,4],[12,20],[0,27],[-12,20],[-14,4]]),{fill:'#fff',lw:5}))}
function star4(x,y,r,col){const p=[];for(let i=0;i<8;i++){const a=i*.7854-1.5708,q=i%2?r*.26:r;p.push([x+Math.cos(a)*q,y+Math.sin(a)*q])}trace(p,true);c.fillStyle=col;c.fill()}
const spark=(x,y,r)=>{const k=.6+.4*Math.sin(t*9+x);star4(x,y,(r+9)*k+3,INK);star4(x,y,r*k,'#fff')};
function dust(x,y,s,k=1){for(let i=0;i<9;i++){const a=i/9*6.28+t*2,r=(70+20*rnd(i))*s;ink(ell(x+Math.cos(a)*r*1.5*k,y+Math.sin(a)*r*.6*k,(34+16*rnd(i+BOIL))*s),{fill:'#fff',lw:6})}}
function arrow(x,y,s,r,o={}){G(x,y,s,r,()=>poly([[-90,-32],[20,-32],[20,-78],[110,0],[20,78],[20,32],[-90,32]],{fill:o.fill||ACC,lw:9}))}
// 値札
function tag(x,y,s,str,o={}){G(x,y,s,o.r||0,()=>{setf(110);const w=o.w||Math.max(210,c.measureText(str).width/2+50);line([[-w-20,0],[-w-90,-70],[-w-60,-140]],7);poly([[-w-80,0],[-w,-92],[w+10,-92],[w+10,92],[-w,92]],{fill:o.fill||'#fff',lw:12});ink(ell(-w-22,0,15),{fill:'#fff',lw:8});if(o.roll!=null&&o.roll<1){c.save();c.beginPath();c.rect(-w,-86,2*w,172);c.clip();txt(o.old,10,-180*o.roll+6,110);txt(str,10,180*(1-o.roll)+6,110,{col:o.col});c.restore()}else txt(str,10,6,110,{col:o.col});if(o.face)face(0,-150,1,o.face)})}
// ---- 字幕（ナレーション枠）。[ ] は差し色のマーカー ----
function caption(u,i){const s=CAP[i];if(!s)return;const d=T.dur[i],v=u/d;let a=null,st=0;for(const k of s){if(v>=k[0]){a=k;st=k[0]*d}}if(!a||u>(T.gap[i]||9e9))return;const ls=a.slice(1).join('\n').split('\n'),k=.86+.14*pop(u,st,.14),y=T.capy?.[i]||1545;let n=L(76,72);setf(n);const W=l=>{const p=l.split(/[\[\]]/);return c.measureText(p.join('')).width};let w=Math.max(...ls.map(W));if(w>880){n*=880/w;w=880;setf(n)}const h=n*1.32;
 G(530,y,k,0,()=>{const bw=w/2+44,bh=ls.length*h/2+26;c.fillStyle=INK;c.fillRect(-bw+10,-bh+12,2*bw,2*bh);poly([[-bw,-bh],[bw,-bh],[bw,bh],[-bw,bh]],{fill:'#fff',lw:9,w:.8});ls.forEach((l,j)=>{setf(n);let x=-W(l)/2,on=false;const yy=(j-(ls.length-1)/2)*h;for(const q of l.split(/([\[\]])/)){if(q=='['){on=true;continue}if(q==']'){on=false;continue}if(!q)continue;const m=c.measureText(q).width;if(on){c.fillStyle=ACC;c.fillRect(x-5,yy-n*.56,m+10,n*1.12)}txt(q,x,yy+n*.03,n,{al:'left',col:on?ON:INK});setf(n);x+=m}})})}
const note=(s,y=1700)=>{txt(s,530,y,34,{st:'#fff',sw:12})};
const ev=(i,o,n)=>EVT.push([T.start[i]+o,n]);
let SC=[],CAP=[];
window.setup=(tl,lang,vid)=>{T=tl;LANG=lang;T.gap=T.start.map((s,i)=>(i<6?T.start[i+1]-.1:T.end+1)-s+0);window[vid]();return{ev:EVT}};
window.draw=tt=>{t=tt;sid=0;BOIL=Math.floor(t*7);c.setTransform(1,0,0,1,0,0);wash('#fff');let i=0;while(i<6&&t>=T.start[i+1]-.12)i++;const u=t-T.start[i]+(i?.12:0),d=T.dur[i];SC[i](u,d);caption(t-T.start[i],i)};
window.shot=q=>cv.toDataURL('image/jpeg',q).slice(23);
