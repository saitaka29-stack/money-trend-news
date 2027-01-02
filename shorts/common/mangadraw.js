// 平面の漫画を Canvas で描く道具箱。場面は各フォルダの page.js に draw(t) と CAPS を書く。
const X=1080,Y=1920,INK='#17121c',PAPER='#fffdf6',SKIN='#ffe3cb',RED='#e8273b',YEL='#ffd92e';
let c,T=0;const TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const ez=(t,a,d=.3)=>{const k=cl((t-a)/d);return 1-(1-k)**3};
const pop=(t,a,d=.28)=>{const k=(t-a)/d;return k<=0?0:k>=1?1:1+2.4*(k-1)**3+1.4*(k-1)**2};
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let r=Math.imul(s^s>>>15,1|s);r=r+Math.imul(r^r>>>7,61|r)^r;return((r^r>>>14)>>>0)/4294967296};
const beat=(f=8)=>Math.floor(T*f),osc=(f,p=0)=>Math.sin(T*TAU*f+p);
function at(x,y,s,r,fn){c.save();c.translate(x,y);if(r)c.rotate(r);Array.isArray(s)?c.scale(...s):c.scale(s,s);fn();c.restore()}
const shake=(t,a,d=.35,p=22)=>{const k=cl(1-(t-a)/d);return t<a||k<=0?[0,0]:[Math.sin(t*95)*p*k,Math.cos(t*81)*p*k]};
// ---- 線と面 ----
function ink(fill,lw=8,col=INK){if(fill){c.fillStyle=fill;c.fill()}if(lw){c.strokeStyle=col;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke()}}
function P(fn,fill,lw,col){c.beginPath();fn(c);ink(fill,lw,col)}
const pol=(a,fill,lw,col)=>P(()=>{a.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath()},fill,lw,col);
const el=(x,y,a,b,fill,lw,r=0,col)=>P(()=>c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,TAU),fill,lw,col);
const box=(x,y,w,h,fill,lw,r=0,col)=>P(()=>c.roundRect(x,y,w,h,r),fill,lw,col);
const ln=(a,lw=8,col=INK)=>P(()=>a.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p)),0,lw,col);
function cv(a,lw=8,col=INK,fill){P(()=>{c.moveTo(...a[0]);if(a.length==2)c.lineTo(...a[1]);for(let i=1;i<a.length-1;i++){const e=i==a.length-2?a[i+1]:[(a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2];c.quadraticCurveTo(...a[i],...e)}},fill,lw,col)}
function limb(a,w,col,lw=8){cv(a,w+lw*2);cv(a,w,col)}
// ---- トーン、集中線、流線 ----
const _p={};
function tone(col,gap=18,r=5){const k=col+gap+r;if(!_p[k]){const o=document.createElement('canvas');o.width=o.height=gap*2;const g=o.getContext('2d');g.fillStyle=col;for(const[x,y]of[[gap/2,gap/2],[gap*1.5,gap*1.5]]){g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}_p[k]=c.createPattern(o,'repeat')}return _p[k]}
const fillAll=f=>{c.fillStyle=f;c.fillRect(-200,-200,X+400,Y+400)};
function grad(col,y0,y1,gap=22,x0=0,x1=X){c.fillStyle=col;c.beginPath();const n=Math.ceil(Math.abs(y1-y0)/(gap*.5)),d=Math.sign(y1-y0);for(let j=0;j<n;j++){const r=gap*.62*j/n;if(r<1)continue;for(let x=x0+(j%2)*gap/2;x<x1+gap;x+=gap){const y=y0+d*j*gap*.5;c.moveTo(x+r,y);c.arc(x,y,r,0,TAU)}}c.fill()}
function focus(x,y,rx,ry,n=90,col=INK,w=1){const q=rnd(beat(9)*77+5);c.fillStyle=col;c.beginPath();for(let i=0;i<n;i++){const a=(i+q()*.9)/n*TAU,k=1+q()*.38,d=(.004+q()*.017)*w;c.moveTo(x+Math.cos(a)*rx*k,y+Math.sin(a)*ry*k);c.lineTo(x+Math.cos(a-d)*2400,y+Math.sin(a-d)*2400);c.lineTo(x+Math.cos(a+d)*2400,y+Math.sin(a+d)*2400)}c.fill()}
function burst(x,y,n,c1,c2,rot=0){fillAll(c1);c.fillStyle=c2;c.beginPath();for(let i=0;i<n;i++){const a=i/n*TAU+rot,b=(i+.5)/n*TAU+rot;c.moveTo(x,y);c.lineTo(x+Math.cos(a)*2400,y+Math.sin(a)*2400);c.lineTo(x+Math.cos(b)*2400,y+Math.sin(b)*2400)}c.fill()}
function speed(y0,y1,n=40,col=INK,dir=-1){const q=rnd(9);c.fillStyle=col;for(let i=0;i<n;i++){const y=lerp(y0,y1,q()),l=250+q()*700,v=1800+q()*1800,h=3+q()*8;let x=((q()*2400+dir*T*v)%2600+2600)%2600-800;c.beginPath();c.moveTo(x,y);c.lineTo(x+l,y-h/2);c.lineTo(x+l,y+h/2);c.fill()}}
// ---- コマ ----
function panel(a,fn,o={}){if(o.at!=null&&T<o.at)return;const k=o.at==null?1:pop(T,o.at,o.d||.25);const mx=a.reduce((s,p)=>s+p[0],0)/a.length,my=a.reduce((s,p)=>s+p[1],0)/a.length,f=o.from||[0,0];c.save();c.translate(f[0]*(1-k),f[1]*(1-k));if(!o.from){c.translate(mx,my);c.scale(.86+.14*k,.86+.14*k);c.translate(-mx,-my)}c.save();c.beginPath();a.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();c.fillStyle=o.bg||PAPER;c.fill();c.clip();fn();c.restore();pol(a,0,o.lw||13);c.restore()}
const R=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
// ---- 文字 ----
const F=(n,f='Dela')=>{c.font=`${n}px ${f}`};
function big(s,x,y,n,col='#fff',o={}){if((o.k??1)<=0)return;at(x,y,o.k??1,o.r||0,()=>{F(n,o.f);c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';const w=o.w??n*.2;if(o.w2!==0){c.strokeStyle=o.c2||INK;c.lineWidth=w*2.1;c.strokeText(s,0,n*.06)}c.strokeStyle=o.c1||'#fff';if(o.c1){c.lineWidth=w*1.1;c.strokeText(s,0,0)}c.fillStyle=col;c.fillText(s,0,0)})}
const sfx=(s,x,y,n,col,r=-.12,k=1)=>big(s,x,y,n,col,{f:'Reggae',r,k,c1:'#fff',w:n*.16});
function plain(s,x,y,n,col=INK,o={}){F(n,o.f||'Round');c.textAlign=o.al||'center';c.textBaseline='middle';c.fillStyle=col;c.fillText(s,x,y)}
function vtext(cols,x,y,n,col=INK,f='Round'){F(n,f);c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';const lh=n*1.05,cw=n*1.25,h=Math.max(...cols.map(s=>[...s].length))*lh;cols.forEach((s,i)=>{const cx=x+((cols.length-1)/2-i)*cw;[...s].forEach((ch,j)=>{const cy=y-h/2+(j+.5)*lh;if('ー〜…（）「」―'.includes(ch))at(cx,cy,1,Math.PI/2,()=>c.fillText(ch,0,0));else if('、。'.includes(ch))c.fillText(ch,cx+n*.55,cy-n*.5);else if('っゃゅょッャュョァィ'.includes(ch))c.fillText(ch,cx+n*.1,cy-n*.08);else c.fillText(ch,cx,cy)})})}
function bubble(x,y,w,h,cols,n,o={}){const k=o.at==null?1:pop(T,o.at,.22);if(k<=0)return;at(x,y,k,0,()=>{const g=()=>{if(o.spike){const q=rnd(o.seed||3),m=26;for(let i=0;i<m*2;i++){const a=i/m/2*TAU,z=i%2?1.02:1.2+q()*.22;c[i?'lineTo':'moveTo'](Math.cos(a)*w*.56*z,Math.sin(a)*h*.55*z)}c.closePath()}else c.ellipse(0,0,w/2,h/2,0,0,TAU)};
 const tl=()=>{const[a,b]=o.tail,z=Math.atan2(b,a)+Math.PI/2,u=Math.cos(z)*w*.09,v=Math.sin(z)*w*.09,m=.34;c.moveTo(a*m+u,b*m+v);c.lineTo(a,b);c.lineTo(a*m-u,b*m-v)};
 const bg=o.bg||'#fff';c.beginPath();g();if(o.tail&&!o.spike){}ink(0,18);if(o.tail){c.beginPath();tl();c.closePath();ink(0,18);c.beginPath();tl();c.closePath();c.fillStyle=bg;c.fill()}c.beginPath();g();c.fillStyle=bg;c.fill();vtext(cols,0,0,n,o.col||INK,o.f)})}
function label(s,x,y,n,o={}){const k=o.at==null?1:pop(T,o.at);if(k<=0)return;at(x,y,k,o.r||0,()=>{F(n,'Round');const w=c.measureText(s).width+n*.9;box(-w/2+7,-n*.75+8,w,n*1.5,INK,0);box(-w/2,-n*.75,w,n*1.5,o.bg||'#fff',7);plain(s,0,n*.04,n,o.col||INK)})}
function cap(lines,a){const k=.86+.14*pop(T,a,.16);lines.forEach((l,j)=>{const y=1440+(j-(lines.length-1)/2)*112;at(540,y,k,0,()=>{F(84,'Round');const ps=l.split(/[\[\]]/),w=ps.map(p=>c.measureText(p).width),W=w.reduce((a,b)=>a+b,0);for(const m of[0,1]){let x=-W/2;ps.forEach((p,i)=>{c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';if(!m){c.strokeStyle=INK;c.lineWidth=30;c.strokeText(p,x,4)}else{c.fillStyle=i%2?YEL:'#fff';c.fillText(p,x,0)}x+=w[i]})}})})}
const note=(s,y=1612)=>big(s,540,y,34,'#fff',{f:'Round',w:7});
// ---- 人物 ----
function hand(x,y,r,o={}){at(x,y,r/30,o.r||0,()=>{const k=o.skin||SKIN;if(o.p=='open')for(const a of[-.75,-.28,.16,.6])limb([[0,0],[Math.sin(a)*52,-Math.cos(a)*56]],15,k,6);if(o.p=='point')limb([[0,0],[0,-66]],17,k,6);el(0,0,30,29,k,6);limb([[-14,4],[-34,-16]],14,k,5);el(0,2,25,23,k,0);if(o.p!='open')for(const d of[-10,2,13])ln([[d,-20],[d+1,-7]],4)})}
function eye(x,k,lx,ly){at(x,2,[x<0?1:-1,1],0,()=>{const L=x<0?lx:-lx;switch(k){
 case'laugh':cv([[-27,12],[0,-26],[27,12]],9);break;case'close':cv([[-26,-4],[0,18],[26,-4]],8);break;
 case'shock':el(0,-4,33,39,'#fff',7);el(L*.6,-4+ly,6,7,INK,0);break;case'white':el(0,-2,30,34,'#fff',7);break;
 case'angry':P(()=>{c.moveTo(-32,-16);c.lineTo(30,6);c.quadraticCurveTo(16,32,-8,28);c.quadraticCurveTo(-28,20,-32,-16)},'#fff',7);el(2+L,8,9,11,INK,0);ln([[-34,-18],[32,8]],11);break;
 case'smug':P(()=>{c.moveTo(-32,-4);c.lineTo(28,-4);c.quadraticCurveTo(20,26,-4,26);c.quadraticCurveTo(-26,22,-32,-4)},'#fff',5);c.save();c.beginPath();c.rect(-30,-3,60,30);c.clip();el(4+L,4,14,19,INK,0);el(9+L,2,4,5,'#fff',0);c.restore();ln([[-37,-6],[31,-5]],11);break;
 case'cry':el(0,0,30,32,'#fff',6);el(L,4,20,24,INK,0);el(7,-6,8,9,'#fff',0);el(-7,12,6,6,'#fff',0);el(0,27,24,8,'#8fd6ff',4);cv([[-32,-14],[0,-40],[32,-16]],9);break;
 default:el(0,2,25,30,'#fff',0);el(L,3+ly,17,26,INK,0);el(6+L,-7+ly,7,9,'#fff',0);el(-5+L,14+ly,4,5,'#fff',0);cv([[-30,-8],[-4,-38],[29,-15]],10);ln([[-30,-8],[-36,-14]],7)}})}
function brow(x,k){at(x,-50,[x<0?1:-1,1],0,()=>{const a={up:[[-26,2],[0,-16],[26,-6]],angry:[[-32,-18],[0,-4],[28,16]],sad:[[-28,12],[0,-4],[26,-16]],smug:[[-30,-8],[0,-10],[28,6]]}[k]||[[-28,2],[0,-8],[26,0]];cv(a,11)})}
function mouth(k){const d='#8e1930';switch(k){
 case'grin':P(()=>{c.moveTo(-44,56);c.quadraticCurveTo(0,70,46,50);c.quadraticCurveTo(40,98,2,98);c.quadraticCurveTo(-34,96,-44,56)},'#fff',7);ln([[-38,76],[40,73]],4);break;
 case'open':P(()=>{c.moveTo(-46,50);c.quadraticCurveTo(0,60,46,50);c.quadraticCurveTo(42,112,0,112);c.quadraticCurveTo(-42,112,-46,50)},d,7);el(0,98,24,10,'#ff8a8f',0);P(()=>{c.moveTo(-40,55);c.quadraticCurveTo(0,63,40,55);c.lineTo(36,67);c.quadraticCurveTo(0,74,-36,67)},'#fff',0);break;
 case'talk':Math.floor(T*9)%2?mouth('open'):mouth('smirk');break;
 case'jaw':P(()=>c.roundRect(-34,48,68,92,28),d,8);el(0,126,22,11,'#ff8a8f',0);break;
 case'o':el(0,76,14,18,d,7);break;case'frown':cv([[-30,84],[0,58],[30,84]],9);break;case'smirk':cv([[-34,66],[6,88],[40,54]],8);break;
 case'wavy':cv([[-36,74],[-24,60],[-10,82],[4,62],[18,82],[36,68]],8);break;
 case'teeth':box(-42,56,84,36,'#fff',7,14);ln([[-40,74],[40,74]],4);for(const x of[-20,0,20])ln([[x,58],[x,90]],4);break;
 default:cv([[-22,70],[0,80],[22,70]],8)}}
const HAIR={
 slick(h){P(()=>{c.moveTo(-94,6);c.bezierCurveTo(-120,-90,-70,-158,10,-156);c.bezierCurveTo(92,-154,116,-84,94,6);c.lineTo(80,-22);c.bezierCurveTo(74,-72,46,-86,6,-80);c.bezierCurveTo(-40,-92,-74,-70,-80,-22);c.closePath()},h,8);cv([[-62,-102],[-20,-142],[40,-132]],9,'#ffffffb0');cv([[-50,-84],[-10,-118],[60,-108]],5,'#ffffff70')},
 short(h){P(()=>{c.moveTo(-94,16);c.bezierCurveTo(-122,-100,-60,-158,6,-152);c.bezierCurveTo(90,-150,116,-80,94,16);c.lineTo(80,-30);c.lineTo(52,-62);c.lineTo(34,-34);c.lineTo(2,-72);c.lineTo(-24,-36);c.lineTo(-50,-66);c.lineTo(-80,-26);c.closePath()},h,8);cv([[-56,-100],[-10,-134],[46,-118]],8,'#ffffff80')},
 bob(h){P(()=>{c.moveTo(-88,84);c.bezierCurveTo(-142,40,-130,-152,4,-154);c.bezierCurveTo(132,-152,142,40,88,84);c.bezierCurveTo(92,20,92,-20,74,-48);c.bezierCurveTo(30,-36,-14,-54,-34,-78);c.bezierCurveTo(-50,-40,-72,-34,-82,-20);c.bezierCurveTo(-92,20,-88,50,-88,84)},h,8);cv([[-74,-84],[0,-136],[74,-84]],9,'#ffffff90')},
 bun(h){el(0,-166,46,40,h,8);HAIR.bob(h)},
 mage(h){P(()=>{c.moveTo(-94,10);c.bezierCurveTo(-112,-60,-92,-104,-62,-122);c.bezierCurveTo(-68,-84,-74,-52,-78,-18);c.closePath()},h,8);P(()=>{c.moveTo(94,10);c.bezierCurveTo(112,-60,92,-104,62,-122);c.bezierCurveTo(68,-84,74,-52,78,-18);c.closePath()},h,8);el(0,-130,30,14,h,7);P(()=>{c.moveTo(-15,-134);c.bezierCurveTo(-20,-176,-12,-196,4,-196);c.bezierCurveTo(22,-196,20,-170,14,-134);c.closePath()},h,7);ln([[-17,-146],[16,-146]],8,'#fff')},
 bald(h){P(()=>{c.moveTo(-92,20);c.bezierCurveTo(-124,0,-116,-50,-90,-52);c.lineTo(-82,-10);c.closePath()},h,7);P(()=>{c.moveTo(92,20);c.bezierCurveTo(124,0,116,-50,90,-52);c.lineTo(82,-10);c.closePath()},h,7);cv([[20,-112],[46,-100],[58,-76]],9,'#fff')},
 fedora(h){HAIR.short(h);P(()=>{c.moveTo(-86,-76);c.bezierCurveTo(-90,-170,-54,-190,-4,-172);c.bezierCurveTo(50,-192,92,-166,86,-76);c.closePath()},'#4a3d66',8);P(()=>{c.moveTo(-88,-104);c.quadraticCurveTo(0,-76,88,-104);c.lineTo(88,-76);c.quadraticCurveTo(0,-48,-88,-76);c.closePath()},RED,7);P(()=>{c.moveTo(-150,-78);c.quadraticCurveTo(0,-36,150,-78);c.quadraticCurveTo(110,-28,0,-26);c.quadraticCurveTo(-110,-28,-150,-78)},'#4a3d66',8)},
 visor(h){HAIR.short(h);P(()=>{c.moveTo(-104,-56);c.quadraticCurveTo(0,-104,104,-56);c.quadraticCurveTo(0,-14,-104,-56)},'#3fae7a',8)},
 band(h){HAIR.mage(h);P(()=>{c.moveTo(-92,-64);c.quadraticCurveTo(0,-88,92,-64);c.lineTo(94,-38);c.quadraticCurveTo(0,-60,-94,-38);c.closePath()},'#fff',7);cv([[92,-52],[130,-76+osc(3)*8],[158,-54+osc(3)*14]],12,INK);cv([[92,-52],[130,-76+osc(3)*8],[158,-54+osc(3)*14]],6,'#fff')},
 kasa(h){HAIR.short(h);P(()=>{c.moveTo(-170,-46);c.quadraticCurveTo(-60,-150,0,-176);c.quadraticCurveTo(60,-150,170,-46);c.quadraticCurveTo(0,-14,-170,-46)},'#e5bd66',8);for(const x of[-90,-44,0,44,90])ln([[x*.1,-168],[x*1.25,-44]],4,'#8a6220')}};
function head(o){const f=o.f||{},k=o.skin||SKIN;el(-92,12,17,24,k,7);el(92,12,17,24,k,7);P(()=>{c.moveTo(-90,-36);c.bezierCurveTo(-92,40,-78,82,-34,112);c.quadraticCurveTo(0,130,34,112);c.bezierCurveTo(78,82,92,40,90,-36);c.bezierCurveTo(84,-150,-84,-150,-90,-36)},k,8);
 if(f.blue){c.save();c.beginPath();c.ellipse(0,-10,86,120,0,0,TAU);c.clip();for(let i=-5;i<6;i++)ln([[i*16,-130],[i*16,-36+(i%2)*16]],5,'#4a6fb8');c.restore()}
 if(f.blush){el(-58,44,18,10,'#ff9a94',0);el(58,44,18,10,'#ff9a94',0)}
 const m=f.m=='jaw'||f.m=='open';if(f.m=='jaw'){P(()=>{c.moveTo(-64,70);c.bezierCurveTo(-54,160,54,160,64,70)},k,8);el(0,60,70,44,k,0)}
 eye(-38,f.e,f.lx||0,f.ly||0);eye(38,f.e,f.lx||0,f.ly||0);cv([[2,30],[10,42],[0,44]],6);if(o.beard!=1)mouth(f.m);
 if(o.must){P(()=>{c.moveTo(0,50);c.quadraticCurveTo(-40,40,-62,62);c.quadraticCurveTo(-30,76,0,62);c.quadraticCurveTo(30,76,62,62);c.quadraticCurveTo(40,40,0,50)},o.must,6)}
 HAIR[o.hair||'short'](o.hc||'#2b2230');brow(-38,f.b);brow(38,f.b);
 if(o.ear)for(const s of[-1,1])gem(s*96,58,.28);
 if(o.glass){el(-38,4,34,34,0,7);el(38,4,34,34,0,7);ln([[-6,0],[6,0]],7)}
 if(f.sweat)for(const[x,y]of f.sweat>1?[[108,-60],[-112,-30],[124,10]]:[[106,-50]])at(x,y+((T*60)%26),1,x>0?-.3:.3,()=>P(()=>{c.moveTo(0,-26);c.quadraticCurveTo(20,6,0,16);c.quadraticCurveTo(-20,6,0,-26)},'#9fdcff',6));
 if(f.vein)at(66,-96,1,.2,()=>{for(let i=0;i<4;i++){c.save();c.rotate(i*Math.PI/2);cv([[8,26],[8,8],[26,8]],9,RED);c.restore()}});
 if(f.tear)for(const s of[-1,1])P(()=>{c.moveTo(s*50,30);c.bezierCurveTo(s*70,60,s*66,100,s*60,130);c.lineTo(s*34,130);c.bezierCurveTo(s*40,90,s*34,60,s*30,32);c.closePath()},'#9fdcff',5)}
function torso(o){const b=o.col||'#3b4a78';box(-30,92,60,70,o.skin||SKIN,7);P(()=>{c.moveTo(-34,138);c.bezierCurveTo(-120,146,-158,176,-168,260);c.lineTo(-150,1100);c.lineTo(150,1100);c.lineTo(168,260);c.bezierCurveTo(158,176,120,146,34,138);c.lineTo(0,176);c.closePath()},b,8);
 if(o.wear=='kimono'){P(()=>{c.moveTo(-44,134);c.lineTo(34,330);c.lineTo(6,346);c.lineTo(-76,148);c.closePath()},o.col2||'#fff',7);P(()=>{c.moveTo(44,134);c.lineTo(-46,330);c.lineTo(-18,352);c.lineTo(76,148);c.closePath()},o.col2||'#fff',7);box(-160,390,320,60,o.obi||'#3a2b3c',8)}
 else if(o.wear=='dress'){P(()=>{c.moveTo(-58,140);c.quadraticCurveTo(0,236,58,140);c.lineTo(34,136);c.quadraticCurveTo(0,190,-34,136);c.closePath()},'#fff',7)}
 else{pol([[-36,136],[0,182],[36,136],[62,160],[0,350],[-62,160]],'#fff',7);pol([[-14,190],[14,190],[24,300],[0,332],[-24,300]],o.tie||RED,6);pol([[-16,172],[16,172],[10,198],[-10,198]],o.tie||RED,6);P(()=>{c.moveTo(-40,136);c.lineTo(-92,160);c.lineTo(-74,226);c.lineTo(-100,232);c.lineTo(0,372);c.lineTo(-58,172);c.closePath()},b,7);P(()=>{c.moveTo(40,136);c.lineTo(92,160);c.lineTo(74,226);c.lineTo(100,232);c.lineTo(0,372);c.lineTo(58,172);c.closePath()},b,7)}}
// arms: [{a:[[x,y],...], p:手の形, r:手の角度}]
function arm(o,m){const b=m.col||o.sleeve||o.col||'#3b4a78',a=m.a,e=a[a.length-1];limb(a,m.w||62,b);if(o.wear!='kimono'&&o.wear!='dress'){const q=a[a.length-2],z=Math.atan2(e[1]-q[1],e[0]-q[0]);at(e[0],e[1],1,z,()=>box(10,-30,24,60,'#fff',6,6))}const q=a[a.length-2],z=Math.atan2(e[1]-q[1],e[0]-q[0]);hand(e[0]+Math.cos(z)*50,e[1]+Math.sin(z)*50,m.h||36,{p:m.p,r:m.r??z+Math.PI/2,skin:o.skin});if(m.fn)at(e[0]+Math.cos(z)*50,e[1]+Math.sin(z)*50,1,0,m.fn)}
function chara(x,y,s,o={}){at(x,y,[s*(o.flip?-1:1),s],o.lean||0,()=>{(o.back||[]).forEach(m=>arm(o,m));torso(o);at(0,(o.hy||0),1,o.tilt||0,()=>head(o));(o.arms||[]).forEach(m=>arm(o,m))})}
function shadowman(x,y,s,col=INK){at(x,y,s,0,()=>{el(0,0,70,82,col,0);P(()=>{c.moveTo(-130,260);c.bezierCurveTo(-130,110,-60,90,0,90);c.bezierCurveTo(60,90,130,110,130,260)},col,0)})}
// まだ出番でないコマ（影だけ見せて空白をなくす）
function teaser(a,x,y,s=1.3){if(T>=(a.until??1e9))return;panel(a.p,()=>{fillAll('#4a4560');c.fillStyle=tone('#5d5777',26,7);c.fillRect(0,0,X,Y);shadowman(x,y,s,'#2a2538');big('？',x,y,150*s/1.3,'#fff',{k:1+.06*osc(2)})},{at:a.at,d:.2})}
// ---- 小物 ----
function gem(x,y,s,o={}){at(x,y,s,o.r||0,()=>{cv([[0,-90],[-22,-120],[6,-132],[16,-104]],9,'#c9952a');el(0,-66,20,20,'#ffd24a',7);pol([[-60,-20],[-32,-54],[32,-54],[60,-20],[0,62]],o.col||'#7fe0ff',8);ln([[-60,-20],[60,-20]],6);ln([[-26,-20],[0,58],[26,-20],[0,-52],[-26,-20]],5);if(o.face){el(-16,-4,6,9,INK,0);el(16,-4,6,9,INK,0);o.face=='sad'?cv([[-10,22],[0,12],[10,22]],6):cv([[-10,14],[0,24],[10,14]],6)}})}
function spark(x,y,r,col='#fff'){const k=r*(.75+.25*Math.sin(T*12+x));P(()=>{for(let i=0;i<8;i++){const a=i*Math.PI/4,z=i%2?k*.18:k;c[i?'lineTo':'moveTo'](x+Math.sin(a)*z,y-Math.cos(a)*z)}c.closePath()},col,5)}
function coin(x,y,r,o={}){el(x,y+r*.12,r*(o.k??1),r,'#b67a10',7);el(x,y,r*(o.k??1),r,YEL,7);if((o.k??1)>.4){el(x,y,r*.72*(o.k??1),r*.72,0,5,0,'#c98e12');plain(o.s||'¥',x,y,r,'#8a5a00')}}
function puff(x,y,r,col='#fff'){for(const[a,b,k]of[[-.7,.1,.6],[.7,.1,.6],[0,-.4,.75],[0,.2,.8]])el(x+a*r,y+b*r,r*k,r*k,0,14);for(const[a,b,k]of[[-.7,.1,.6],[.7,.1,.6],[0,-.4,.75],[0,.2,.8]])el(x+a*r,y+b*r,r*k,r*k,col,0)}
function stamp(s,x,y,n,t0,col=RED,r=-.18){if(T<t0)return;const k=1+2.2*(1-ez(T,t0,.16));at(x,y,k,r,()=>{F(n,'Dela');const w=c.measureText(s).width+n*.6;box(-w/2,-n*.8,w,n*1.6,'#fffffff2',n*.13,n*.18,col);plain(s,0,n*.03,n,col,{f:'Dela'})})}
// ---- 群衆（170〜172で追加） ----
const CAST=[{hair:'short',hc:'#45352a',col:'#4f9a78',tie:'#e0a020'},{hair:'bob',hc:'#7a3f2c',col:'#ef7f9d',wear:'dress'},{hair:'bald',hc:'#999',must:'#aaa',col:'#8a6fb0',tie:'#ffd92e'},{hair:'bun',hc:'#333',col:'#7bbf6a',wear:'dress'},{hair:'slick',hc:'#a85a2a',col:'#c96a4a',tie:'#35508f'},{hair:'bob',hc:'#e0b040',col:'#58a8d8',wear:'dress'}];
function crowd(y,f,n=5,s=.9,hop=0,o={}){for(let i=0;i<n;i++)chara((o.x0||0)+(o.w||X)*(i+.5)/n,y-hop*Math.abs(Math.sin(T*(o.sp||11)+i*1.7)),s,{...CAST[(i+(o.seed||0))%6],f:f(i),tilt:hop?Math.sin(T*9+i)*.08:0,arms:o.arms?o.arms(i):[]})}
function backman(x,y,s,i){const m=CAST[i%6];at(x,y,s,0,()=>{P(()=>{c.moveTo(-34,110);c.bezierCurveTo(-130,130,-160,180,-168,280);c.lineTo(-160,900);c.lineTo(160,900);c.lineTo(168,280);c.bezierCurveTo(160,180,130,130,34,110);c.closePath()},m.col,8);el(-92,12,17,24,SKIN,7);el(92,12,17,24,SKIN,7);el(0,-10,96,118,m.hair=='bald'?SKIN:m.hc,8);if(m.hair=='bald')el(0,30,92,50,m.hc,6);else cv([[-50,-70],[-10,-104],[44,-88]],8,'#ffffff80');if(m.hair=='bun')el(0,-130,46,40,m.hc,8)})}
const UP=[{a:[[-150,230],[-230,140],[-210,-60]],p:'open',r:-.1},{a:[[150,230],[230,140],[210,-60]],p:'open',r:.1}];
