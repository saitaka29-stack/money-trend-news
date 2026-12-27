// 漫画の部品（SVG文字列を返す）。白黒＋黄色と赤の差し色。scene.js から使う
const INK="#17131c",YEL="#FFD60A",RED="#E8213B",G1="#d9d6de",G2="#8f8a98",WH="#fff";
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), pr=(t,a,d)=>cl((t-a)/d), eo=x=>1-(1-x)**3, lerp=(a,b,k)=>a+(b-a)*k;
const pop=(t,a,d=.24)=>{const x=(t-a)/d;return x<=0?0:x>=1?1:1+2.7*(x-1)**3+1.7*(x-1)**2};
const slam=(t,a,d=.18)=>{const x=(t-a)/d;return x<=0?0:x>=1?1:1+1.1*(1-x)**2};   // 大きい所から叩きつける
const rnd=s=>{let a=s*9301+49297;return()=>(a=(a*9301+49297)%233280)/233280};
const g=(s,x=0,y=0,k=1,r=0,ex="")=>k<=0.001?"":`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})" ${ex}>${s}</g>`;
const p=(d,f="none",w=9,c=INK,ex="")=>`<path d="${d}" fill="${f}" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${ex}/>`;
const ci=(x,y,r,f=WH,w=9,ry=r)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry}" fill="${f}" stroke="${INK}" stroke-width="${w}"/>`;
const re=(x,y,w,h,f=WH,s=9,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${INK}" stroke-width="${s}"/>`;
const tube=(d,w,f=WH,o=9)=>p(d,"none",w+o*2)+p(d,"none",w,f);
// 文字。[ ]内は赤
const tx=(s,x,y,z,{f="Dela",c=INK,o=0,oc=WH,a="middle",hi=RED,o2=0,ex=""}={})=>{const sp=s.replace(/\[/g,`<tspan fill="${hi}">`).replace(/\]/g,"</tspan>");
 const b=`x="${x}" y="${y}" font-family="${f}" font-size="${z}" text-anchor="${a}" dominant-baseline="central" stroke-linejoin="round" ${ex}`, pl=s.replace(/[\[\]]/g,"");
 return (o2?`<text ${b} fill="${INK}" stroke="${INK}" stroke-width="${o+o2}">${pl}</text>`:"")+(o?`<text ${b} fill="${oc}" stroke="${oc}" stroke-width="${o}">${pl}</text>`:"")+`<text ${b} fill="${c}">${sp}</text>`};
const sfx=(s,x,y,z,k,r=-8,c=INK)=>g(tx(s,0,0,z,{f:"Reggae",c,o:26,o2:16}),x,y,k,r);     // 描き文字
// 固定の模様（defs に1度だけ置く）
function defs(){let o="";
 for(const [id,s,r] of [["t1",16,3.2],["t2",16,5.4],["t3",16,7.6]]) o+=`<pattern id="${id}" width="${s}" height="${s}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="${s/2}" cy="${s/2}" r="${r}" fill="${INK}"/></pattern>`;
 o+=`<pattern id="ty" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="13" cy="13" r="7.5" fill="${YEL}"/></pattern>`;
 let d="";for(let j=0;j<46;j++)for(let i=-1;i<56;i++){const r=11.5*(1-j/45);if(r>.8)d+=`<circle cx="${i*20+(j%2)*10}" cy="${j*17}" r="${r.toFixed(1)}"/>`}
 o+=`<g id="grad" fill="${INK}">${d}</g>`;
 for(let v=0;v<3;v++){const R=rnd(v+3);let q="";for(let i=0;i<150;i++){const a=i/150*6.283+R()*.03,w=.004+R()*.014,r0=430+R()*230,r=1700;
  q+=`M${Math.cos(a)*r0} ${Math.sin(a)*r0}L${Math.cos(a-w)*r} ${Math.sin(a-w)*r}L${Math.cos(a+w)*r} ${Math.sin(a+w)*r}Z`} o+=`<path id="fl${v}" d="${q}" fill="${INK}"/>`}
 for(let v=0;v<3;v++){const R=rnd(v+9);let q="";for(let i=0;i<60;i++){const x=R()*1100,h=300+R()*900,w=2+R()*8,y=R()*1900-300;q+=`M${x} ${y}l${w} ${h/2}l${-w} ${h/2}l${-w} ${-h/2}Z`} o+=`<path id="sl${v}" d="${q}" fill="${INK}"/>`}
 for(let v=0;v<3;v++) o+=`<filter id="ink${v}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="${v+2}"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>`;
 return o}
const boil=(t,n=6)=>Math.floor(t*n)%3;
const focus=(t,x,y,k=1,o=1)=>`<g opacity="${o}">${g(`<use href="#fl${boil(t,10)}"/>`,x,y,k)}</g>`;
const speed=(t,r=0)=>g(`<use href="#sl${boil(t,12)}"/>`,0,0,1,r);
const rays=(x,y,n,r,c,rot=0)=>{let q="";for(let i=0;i<n;i++){const a=(i/n)*6.283+rot,b=a+3.1416/n;q+=`M${x} ${y}L${x+Math.cos(a)*r} ${y+Math.sin(a)*r}L${x+Math.cos(b)*r} ${y+Math.sin(b)*r}Z`}return `<path d="${q}" fill="${c}"/>`};
const burst=(rx,ry,n=18,f=WH,w=10,seed=1,dep=.74)=>{const R=rnd(seed);let q="";for(let i=0;i<n*2;i++){const a=i/n*3.1416,k=i%2?dep:1+R()*.16;q+=(i?"L":"M")+Math.cos(a)*rx*k+" "+Math.sin(a)*ry*k}return p(q+"Z",f,w)};
const star=(r,f=YEL,w=8)=>{let q="";for(let i=0;i<10;i++){const a=i*.6283-1.5708,k=i%2?.46*r:r;q+=(i?"L":"M")+Math.cos(a)*k+" "+Math.sin(a)*k}return p(q+"Z",f,w)};
const heart=(s,f=RED,w=8)=>p(`M0 ${.8*s}C${-1.5*s} ${-.2*s} ${-.8*s} ${-1.1*s} 0 ${-.4*s}C${.8*s} ${-1.1*s} ${1.5*s} ${-.2*s} 0 ${.8*s}Z`,f,w);
const bubble=(w,h,tailx,taily,f=WH)=>{const a=tailx<0?-1:1;return p(`M${a*w*.15} ${h*.4*Math.sign(taily)}L${tailx} ${taily}L${a*w*.5} ${h*.3*Math.sign(taily)}`,f,9)+ci(0,0,w,f,9,h)+p(`M${a*w*.17} ${h*.4*Math.sign(taily)}L${lerp(a*w*.3,tailx,.6)} ${lerp(h*.4*Math.sign(taily),taily,.6)}L${a*w*.47} ${h*.3*Math.sign(taily)}Z`,f,0,f)};
// コマ：多角形で切り抜き、太枠。k=0..1.x 出現
let _id=0;
const panel=(pts,inner,t,at,{dir=[0,0],bg=WH}={})=>{if(t<at)return"";const k=1-eo(pr(t,at,.2)),id="c"+(_id++),q=pts.map(v=>v.join()).join(" ");
 return `<g transform="translate(${dir[0]*k} ${dir[1]*k})"><clipPath id="${id}"><polygon points="${q}"/></clipPath><g clip-path="url(#${id})"><polygon points="${q}" fill="${bg}"/>${inner}</g><polygon points="${q}" fill="none" stroke="${INK}" stroke-width="15" stroke-linejoin="miter"/></g>`};
// 目印チャーム：穴の中心が原点の上側(0,-46)。体は半径112
function ring(o={}){const {c=YEL,eye="n",mouth="smile",ear="",arms="down",t=0,blink=true}=o;let s="";
 if(ear=="cat")s+=p("M-98 -52L-104 -146L-34 -106Z",c)+p("M98 -52L104 -146L34 -106Z",c);
 if(ear=="bear")s+=ci(-80,-88,36,c)+ci(80,-88,36,c);
 if(ear=="bun")s+=p("M-66 -84C-110 -210 -40 -240 -24 -106Z",c)+p("M66 -84C110 -210 40 -240 24 -106Z",c);
 const w=Math.sin(t*9)*14, A={down:[[-104,30,-146,72],[104,30,146,72]],up:[[-100,10,-160,-70+w],[100,10,160,-70-w]],hip:[[-104,30,-150,40],[104,30,150,40]],wave:[[-104,30,-146,72],[100,10,164,-66+w*2]],droop:[[-100,40,-112,104],[100,40,112,104]]}[arms];
 if(A)for(const a of A)s+=tube(`M${a[0]} ${a[1]}L${a[2]} ${a[3]}`,16,c,7);
 s+=tube("M-40 98L-44 146L-62 148",16,c,7)+tube("M40 98L44 146L62 148",16,c,7);
 s+=`<path fill-rule="evenodd" d="M0 -112A112 112 0 1 0 .1 -112ZM0 -88A40 40 0 1 1 -.1 -88Z" fill="${c}" stroke="${INK}" stroke-width="10"/>`;
 s+=p("M-88 -36C-80 -66 -64 -80 -52 -86","none",11,WH);
 const bl=blink&&(t%2.3)<.1;
 if(eye=="x"||bl)s+=p("M-54 34L-26 34","none",9)+p("M26 34L54 34","none",9);
 else if(eye=="happy")s+=p("M-58 40Q-40 12 -22 40","none",10)+p("M22 40Q40 12 58 40","none",10);
 else if(eye=="sad")s+=ci(-40,38,15,INK,0,17)+ci(40,38,15,INK,0,17)+ci(-44,32,5,WH,0)+ci(36,32,5,WH,0)+p("M-62 18L-28 6","none",8)+p("M62 18L28 6","none",8);
 else s+=ci(-40,34,17,INK,0,21)+ci(40,34,17,INK,0,21)+ci(-46,26,7,WH,0)+ci(34,26,7,WH,0);
 if(mouth=="smile")s+=p("M-17 54Q0 72 17 54","none",8);
 if(mouth=="open")s+=p("M-22 52Q0 48 22 52Q16 88 0 88Q-16 88 -22 52Z",RED,7);
 if(mouth=="sad")s+=p("M-16 70Q0 54 16 70","none",8);
 s+=`<ellipse cx="-72" cy="58" rx="13" ry="8" fill="${RED}" opacity=".55"/><ellipse cx="72" cy="58" rx="13" ry="8" fill="${RED}" opacity=".55"/>`;
 return s}
// 主人公：頭の中心が原点。手は [x,y] で指定
function hero(o={}){const {eye="n",mouth="n",L=[-150,330],R=[150,330],t=0,sweat=0,blush=0,look=0}=o;let s="";
 s+=p("M-160 1100L-150 560C-168 330 -150 220 -70 190L70 190C150 220 168 330 150 560L160 1100Z",G1)+`<path d="M-160 1100L-150 560C-168 330 -150 220 -70 190L-40 190C-90 300 -90 450 -80 1100Z" fill="url(#t1)"/>`;
 s+=p("M-84 184C-60 250 60 250 84 184","none",9)+p("M-26 236L-30 300M26 236L30 300","none",8)+re(-46,138,92,70,WH);
 const arm=(x,h)=>tube(`M${x} 250Q${x*1.5+h[0]*.12} ${(250+h[1])/2+30} ${h[0]} ${h[1]}`,56,G1)+ci(h[0],h[1],36,WH);
 s+=`<path d="M-176 20C-200 -210 200 -210 176 20L150 90L-150 90Z" fill="${INK}"/>`;
 s+=ci(-158,30,28)+ci(158,30,28)+p("M-152 -40C-160 90 -110 168 0 176C110 168 160 90 152 -40C120 -130 -120 -130 -152 -40Z",WH);
 // 髪
 s+=p("M-172 28C-214 -60 -190 -150 -138 -168C-150 -190 -132 -206 -112 -196C-60 -236 40 -240 84 -206C110 -222 136 -206 132 -184C190 -150 212 -60 172 28C166 -8 158 -28 146 -48C140 -20 128 -6 112 4C112 -28 104 -50 90 -70C80 -36 58 -12 30 0C36 -28 32 -52 20 -72C0 -34 -34 -10 -70 -4C-58 -24 -54 -46 -58 -66C-84 -30 -108 -14 -130 -8C-134 -22 -140 -34 -146 -44C-158 -26 -166 -4 -172 28Z",INK,8);
 s+=p("M-96 -152C-50 -186 20 -190 66 -168","none",12,WH)+p("M88 -156L100 -148","none",12,WH);
 // 目とメガネ
 const Y=48,bl=(t%2.7)<.1;
 for(const e of [-1,1]){const x=e*70;s+=ci(x,Y,56,WH,10);
  if(eye=="shock")s+=ci(x+look*8,Y,9,INK,0);
  else if(eye=="spark")s+=ci(x,Y,36,INK,0,40)+g(star(20,WH,0),x-8,Y-12)+ci(x+14,Y+18,8,WH,0);
  else if(eye=="happy")s+=p(`M${x-30} ${Y+12}Q${x} ${Y-32} ${x+30} ${Y+12}`,"none",12);
  else if(bl)s+=p(`M${x-26} ${Y+6}L${x+26} ${Y+6}`,"none",11);
  else s+=ci(x+look*16,Y+4,24,INK,0,30)+ci(x+look*16-8,Y-8,9,WH,0);
  const b={shock:[-46,-30],n:[-22,-20],spark:[-34,-28],happy:[-30,-24],worry:[-24,-42]}[eye]||[-20,-20];
  if(eye!="happy")s+=p(`M${x-e*-34} ${Y-52+b[0]+14}L${x-e*30} ${Y-52+b[1]+(eye=="worry"?-2:8)}`,"none",13)}
 s+=p(`M-14 ${Y-4}Q0 ${Y-14} 14 ${Y-4}`,"none",10);
 if(mouth=="n")s+=p("M-20 128Q0 138 20 128","none",9);
 if(mouth=="o")s+=ci(0,132,20,INK,0,26);
 if(mouth=="shout")s+=p("M-52 114Q0 96 52 114Q46 168 0 168Q-46 168 -52 114Z",INK,8)+p("M-26 154Q0 132 26 154Q14 164 0 164Q-14 164 -26 154Z",RED,0);
 if(mouth=="smile")s+=p("M-46 116Q0 128 46 116Q34 164 0 164Q-34 164 -46 116Z",RED,8);
 if(mouth=="wave")s+=p("M-36 134Q-24 120 -12 134T12 134T36 134","none",9);
 if(eye=="shock"||eye=="worry")s+=`<path d="M-120 -30L120 -30L110 0L-110 0Z" fill="none"/>`+[-1,1].map(e=>p(`M${e*118} 92L${e*108} 122M${e*100} 100L${e*92} 126`,"none",5)).join("");
 if(blush)s+=`<ellipse cx="-112" cy="112" rx="20" ry="11" fill="${RED}" opacity=".5"/><ellipse cx="112" cy="112" rx="20" ry="11" fill="${RED}" opacity=".5"/>`;
 if(sweat)for(const [x,y,k] of [[196,-70,1],[-206,-30,.8],[214,30,.7]])s+=g(p("M0 -34C22 0 24 24 0 28C-24 24 -22 0 0 -34Z",WH,7),x,y+((t*70)%26),k,x>0?14:-14);
 return s+arm(-128,L)+arm(128,R)}
// 閉じた傘：持ち手の先が上。原点は持ち手のすぐ下
const umb=(f=G2,tone=1)=>tube("M0 40L0 -120C0 -190 86 -190 86 -126",20,WH,8)+p("M-22 40L22 40L58 150L34 470L0 520L-34 470L-58 150Z",f)+(tone?`<path d="M0 40L22 40L58 150L34 470L0 520Z" fill="url(#t2)"/>`:"")+p("M-12 50L-14 460M14 50L16 460","none",6)+re(-54,170,108,30,f,8,10);
const caption=(lines,y,k,z=70)=>{const n=Math.max(...lines.map(l=>[...l.replace(/[\[\]]/g,"")].length)),w=Math.min(1000,n*z+84),h=lines.length*z*1.36+44;
 return g(re(-w/2+13,-h/2+13,w,h,INK,0)+re(-w/2,-h/2,w,h,WH,10)+lines.map((l,i)=>tx(l,0,(i-(lines.length-1)/2)*z*1.36,z)).join(""),540,y,k)};
// 顔：eye= n/happy/sad/shock/love/smug/x  mouth= smile/open/sad/shock/flat   目の間隔 d
const face=({eye="n",mouth="smile",t=0,d=44,tear=0}={})=>{let s="";const bl=(t%2.5)<.1&&eye=="n";
 for(const e of [-1,1]){const x=e*d;
  if(bl)s+=p(`M${x-15} 0L${x+15} 0`,"none",9);
  else if(eye=="happy")s+=p(`M${x-18} 7Q${x} -20 ${x+18} 7`,"none",10);
  else if(eye=="shock")s+=ci(x,0,24,WH,8)+ci(x,0,5,INK,0);
  else if(eye=="love")s+=g(heart(22,RED,6),x,0);
  else if(eye=="x")s+=p(`M${x-14} -12L${x+14} 12M${x+14} -12L${x-14} 12`,"none",9);
  else s+=ci(x,0,16,INK,0,21)+ci(x-5,-8,6,WH,0)+(eye=="sad"?p(`M${x+e*20} -26L${x-e*14} -40`,"none",9):"")+(eye=="smug"?p(`M${x+e*20} -38L${x-e*18} -24`,"none",10):"");
  if(tear)s+=p(`M${x+e*8} 22C${x+e*24} 40 ${x+e*22} 58 ${x+e*8} 58C${x-e*4} 58 ${x-e*2} 40 ${x+e*8} 22Z`,"#9fd8ff",5)}
 const M={smile:p("M-17 24Q0 42 17 24","none",8),open:p("M-24 22Q0 16 24 22Q18 60 0 60Q-18 60 -24 22Z",RED,7),sad:p("M-17 42Q0 24 17 42","none",8),shock:ci(0,42,14,INK,0,20),flat:p("M-14 32L14 32","none",8)};
 return s+M[mouth]+[-1,1].map(e=>`<ellipse cx="${e*(d+32)}" cy="26" rx="14" ry="8" fill="${RED}" opacity=".5"/>`).join("")};
const arms=(A,x,y,c=INK,w=20)=>A.map((h,i)=>{const e=i?1:-1;return tube(`M${e*x} ${y}Q${e*(x+34)} ${(y+h[1])/2+12} ${h[0]} ${h[1]}`,w,WH,8)}).join("");
const legs=(x,y)=>[-1,1].map(e=>tube(`M${e*x} ${y}L${e*x} ${y+44}L${e*(x+18)} ${y+46}`,18,WH,8)).join("");
// 段ボール（原点は中心、幅260）
const KR="#DDA662";
const box=(o={})=>legs(56,118)+p("M-130 -92L-168 -150L-26 -132L0 -92Z","#c98f49",10)+p("M130 -92L168 -150L26 -132L0 -92Z","#c98f49",10)+re(-130,-92,260,214,KR,11,6)+`<rect x="74" y="-86" width="50" height="202" fill="url(#t1)" opacity=".7"/>`+re(-26,-92,52,56,"#f3dcb0",7)+g(face(o),0,6)+arms(o.A||[[-184,90],[184,90]],128,34);
// 買い物カゴ（幅220）。item= 中身を見せる
const FR=[()=>p("M-14 0L14 0L4 -96L-4 -96Z","#ff8a2b",7)+p("M0 -96L-18 -128M0 -96L0 -134M0 -96L18 -128","none",9,"#3fa34d"),()=>ci(0,-46,36,RED,8)+p("M0 -80Q4 -98 18 -102","none",8),()=>re(-13,-120,26,120,WH,7,8)+p("M0 -110L-26 -164M0 -110L0 -172M0 -110L26 -164","none",13,"#3fa34d"),()=>re(-28,-96,56,96,WH,8,6)+re(-28,-62,56,30,"#6bb8ff",5)];
const bask=(o={})=>{const c=o.c||"#ff6b6b";return legs(46,86)+p("M-88 -40C-88 -168 88 -168 88 -40","none",26)+p("M-88 -40C-88 -168 88 -168 88 -40","none",10,WH)+(o.item===undefined?"":g(FR[o.item%4](),-42,-34,1,-10)+g(FR[(o.item+1)%4](),36,-34,1,9))+p("M-116 -44L116 -44L94 92L-94 92Z",c,10)+p("M-60 -40L-52 88M0 -40L0 88M60 -40L52 88M-110 0L110 0M-104 46L104 46","none",4,INK,'opacity=".28"')+re(-126,-62,252,34,c,9,12)+g(face(o),0,14,.92)+(o.A?arms(o.A,108,20):"")};
const coin=(r=40)=>ci(0,0,r,YEL,8)+ci(0,0,r*.68,"none",5)+tx("¥",0,2,r*.95);
// 屋台：幅 w、屋根つき。上の中央が原点
const stall=(w,h,label,c=RED,open=1)=>{let s=re(-w/2+20,0,w-40,h,WH,11)+(open?"":"");const n=8,u=w/n;s+=`<rect x="${-w/2+26}" y="60" width="${w-52}" height="60" fill="url(#t2)"/>`;
 for(let i=0;i<n;i++)s+=p(`M${-w/2+i*u} -20L${-w/2+i*u} 60A${u/2} ${u/2} 0 0 0 ${-w/2+(i+1)*u} 60L${-w/2+(i+1)*u} -20Z`,i%2?WH:c,8);
 return s+re(-w/2+30,-130,w-60,116,WH,11,10)+tx(label,0,-70,Math.min(72,(w-110)/[...label].length))};
