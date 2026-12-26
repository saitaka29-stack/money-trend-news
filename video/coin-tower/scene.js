// 1円玉タワー：すべて実寸（メートル）で配置し、カメラの縮尺だけを動かす
const W=1080,H=1920,CX=540,T=0.0015,D=0.02,RE=6371000;
const c=document.getElementById('c'),g=c.getContext('2d');
const COL={ink:'#0A1440',white:'#fff',red:'#FF4B33',yel:'#FFD60A',sky:[38,92,255]};
const F=(s)=>`800 ${s}px "LINE Seed JP"`;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>cl((t-a)/(b-a)),out=x=>1-Math.pow(1-x,3),inn=x=>x*x*x,io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const rgb=a=>`rgb(${a.map(Math.round)})`,mixc=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
let TL,starts=[],END,TOTAL,cam=[],stars=[];
const HOOK_COIN={y:1010,r:205};
const GY=1330,TH=650;                 // 地面のy、タワーの標準の高さ(px)
const yen=d=>2**(d-1);

const CAP={10:['10日目で、','まだ512円。'],15:['半分すぎても','1万6384円。'],19:['東京タワー','超え'],20:['スカイツリー','超え'],21:['100万円を、','逆転。'],23:['富士山','超え'],24:['飛行機が飛ぶ','高さを超えた'],27:['ついに','宇宙。'],29:['宇宙ステーション','に到達'],30:['5億3687万円。','積むと約805km。']};

function setup(tl){
  TL=tl;let t=tl.hook;for(const d of tl.days){starts.push(t);t+=d}END=t;TOTAL=t+tl.outro;
  // カメラ：対数スケールの臨界減衰ばね
  const dt=1/240;let x=Math.log(hmin()),v=0;
  for(let i=0;i<TOTAL/dt+5;i++){const tt=i*dt,target=Math.log(Math.max(hmin(),T*yen(Math.max(1,dayAt(tt+.14)))));
    const w=15;v+=(w*w*(target-x)-2*w*v)*dt;x+=v*dt;cam.push(x)}
  let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<260;i++)stars.push([r()*W,r()*H,r()*2.2+.6,r()]);
}
const hmin=()=>TH/(410/D);           // 最初はコイン直径410px
function dayAt(t){let d=0;for(let i=0;i<30;i++)if(t>=starts[i])d=i+1;return d}

function txt(s,x,y,size,fill,al='center',maxw){g.font=F(size);if(maxw){const w=g.measureText(s).width;if(w>maxw)g.font=F(size*maxw/w)}
  g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=fill;g.fillText(s,x,y)}
function rr(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill()}

function coinFace(x,y,r,sq,th){          // sq=縦のつぶれ(1=正面)
  if(th>0){g.fillStyle='#8E9BC4';g.beginPath();g.ellipse(x,y+th,r,r*sq,0,0,Math.PI);g.lineTo(x-r,y);g.lineTo(x+r,y);g.closePath();g.fill();
    g.fillStyle='#C9D2EC';g.fillRect(x-r*.55,y+r*sq*.75,r*.25,th)}
  g.save();g.translate(x,y);g.scale(1,sq);
  g.fillStyle='#F4F7FF';g.beginPath();g.arc(0,0,r,0,7);g.fill();
  g.strokeStyle='#AEB9DC';g.lineWidth=r*.035;g.beginPath();g.arc(0,0,r*.9,0,7);g.stroke();
  g.save();g.beginPath();g.arc(0,0,r*.88,0,7);g.clip();g.fillStyle='#DDE4F7';g.beginPath();g.moveTo(-r,r);g.lineTo(r*.15,-r);g.lineTo(r,-r);g.lineTo(r,r*.1);g.lineTo(r*.1,r);g.fill();g.restore();
  g.strokeStyle='#8E9BC4';g.lineWidth=r*.03;g.beginPath();g.arc(0,0,r*.62,0,7);g.stroke();
  g.fillStyle=COL.ink;g.font=F(r*.95);g.textAlign='center';g.textBaseline='alphabetic';g.fillText('1',0,r*.34);
  g.restore();
}

/* ---- ランドマーク（高さh・横位置はhの倍数・実寸） ---- */
const P=(pts,f)=>{g.fillStyle=f;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,-y):g.moveTo(x,-y));g.closePath();g.fill()};
const B=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,-y-h,w,h)};
const LM=[
 {n:'スマホ',v:'15cm',h:.15,x:-.62,d(){g.fillStyle=COL.ink;g.beginPath();g.roundRect(-.24,-1,.48,1,.07);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(-.21,-.965,.42,.93,.05);g.fill();B(-.15,.62,.3,.2,COL.red);B(-.15,.5,.3,.05,COL.ink);B(-.15,.41,.2,.05,COL.ink)}},
 {n:'人',v:'1.7m',h:1.7,x:.42,d(){g.fillStyle=COL.ink;g.beginPath();g.arc(0,-.92,.08,0,7);g.fill();g.fillStyle=COL.red;g.beginPath();g.roundRect(-.13,-.82,.26,.38,.07);g.fill();B(-.115,0,.1,.47,COL.ink);B(.015,0,.1,.47,COL.ink)}},
 {n:'家',v:'8m',h:8,x:-.85,d(){B(-.5,0,1,.62,'#fff');P([[-.62,.6],[0,1],[.62,.6]],COL.red);B(-.12,0,.24,.36,COL.ink);B(-.4,.24,.18,.18,COL.sky2);B(.22,.24,.18,.18,COL.sky2)}},
 {n:'10階建てビル',v:'31m',h:31,x:.62,d(){B(-.3,0,.6,1,COL.ink);for(let i=0;i<9;i++)for(let j=0;j<4;j++)B(-.24+j*.13,.1+i*.097,.085,.05,(i*3+j*5)%4?COL.yel:'#3B4A8C')}},
 {n:'牛久大仏',v:'120m',h:120,x:-.55,d(){const f='#fff';B(-.17,0,.34,.1,COL.ink);P([[-.14,.1],[-.17,.55],[-.12,.76],[.12,.76],[.17,.55],[.14,.1]],f);g.fillStyle=f;g.beginPath();g.ellipse(0,-.87,.062,.09,0,0,7);g.fill();g.fillStyle=COL.ink;g.beginPath();g.ellipse(0,-.935,.066,.05,0,0,7);g.fill();P([[-.05,.7],[.03,.2],[.07,.2],[.05,.7]],'#C9D2EC')}},
 {n:'東京タワー',v:'333m',h:333,x:.5,d(){P([[-.2,0],[-.055,.45],[-.02,.8],[.02,.8],[.055,.45],[.2,0],[.13,0],[.05,.2],[-.05,.2],[-.13,0]],COL.red);B(-.075,.42,.15,.05,'#fff');B(-.035,.7,.07,.035,'#fff');B(-.007,.8,.014,.2,COL.red);B(-.1,.24,.2,.02,'#fff')}},
 {n:'スカイツリー',v:'634m',h:634,x:-.42,d(){P([[-.055,0],[-.028,.72],[.028,.72],[.055,0]],'#fff');P([[-.03,.53],[-.052,.58],[.052,.58],[.03,.53]],COL.ink);P([[-.028,.69],[-.04,.73],[.04,.73],[.028,.69]],COL.ink);B(-.009,.73,.018,.27,'#fff')}},
 {n:'富士山',v:'3,776m',h:3776,x:1.02,lx:.72,d(){P([[-2.4,0],[-1.2,.32],[-.55,.68],[-.14,1],[-.03,.97],[.06,1],[.15,.98],[.55,.68],[1.2,.32],[2.4,0]],'#12246E');P([[-.36,.83],[-.14,1],[-.03,.97],[.06,1],[.15,.98],[.35,.83],[.24,.77],[.15,.83],[.05,.73],[-.05,.83],[-.17,.75],[-.25,.83]],'#fff')}},
];
COL.sky2='#7FA6FF';
const AIR=[ // 高度だけ実寸、絵は見やすく拡大
 {n:'飛行機',v:'高度1万m',a:10000,side:-1,d(){g.fillStyle='#fff';g.beginPath();g.ellipse(0,0,88,14,0,0,7);g.fill();P([[-84,4],[-108,42],[-88,42],[-56,6]],COL.red);P([[-14,0],[-52,-42],[-28,-42],[26,0]],'#C9D2EC');g.fillStyle=COL.ink;for(let i=0;i<7;i++)g.fillRect(-42+i*15,-6,7,6)}},
 {n:'ここから宇宙',v:'100km',a:100000,side:1,line:1,d(){}},
 {n:'宇宙ステーション',v:'約400km',a:400000,side:-1,d(){B(-104,-4,208,8,'#fff');for(const x of[-104,-66,46,84])for(const y of[8,-50]){B(x,y,28,42,COL.yel);B(x+13,y,2,42,'#B88F00')}g.fillStyle='#fff';g.beginPath();g.roundRect(-26,-15,52,30,9);g.fill();B(-9,-32,18,64,'#C9D2EC')}},
];

function skyAt(alt){ // 高度→色
  const st=[[0,[74,134,255]],[1500,[38,92,255]],[12000,[22,56,205]],[45000,[14,26,110]],[100000,[8,12,52]],[250000,[4,6,28]]];
  if(alt<=0)return st[0][1];for(let i=1;i<st.length;i++)if(alt<st[i][0])return mixc(st[i-1][1],st[i][1],(alt-st[i-1][0])/(st[i][0]-st[i-1][0]));return st[5][1]}

function label(n,v,x,y,al,a){g.globalAlpha=a;g.font=F(34);const w=Math.max(g.measureText(n).width,(g.font=F(28),g.measureText(v).width))+36;
  let x0=al=='center'?x-w/2:al=='left'?x:x-w;x0=cl(x0,40,W-w-40);rr(x0,y-88,w,88,14,COL.white);txt(n,x0+18,y-50,34,COL.ink,'left');txt(v,x0+18,y-16,28,COL.red,'left');g.globalAlpha=1}

function draw(t){
  t=((t%TOTAL)+TOTAL)%TOTAL;
  const d=dayAt(t),o=seg(t,END,TOTAL),zoom=io(seg(t,END,END+1.0)),land=io(seg(t,END+.88,TOTAL)); // land: 地球→1円玉
  const since=d?t-starts[d-1]:0;
  let Hc=Math.exp(cam[Math.min(cam.length-1,Math.floor(t*240))]);
  let s=TH/Hc,gy=GY;
  const sEnd=HOOK_COIN.r/RE;
  if(o>0){s=Math.exp(mix(Math.log(s),Math.log(sEnd),zoom));gy=mix(GY,HOOK_COIN.y-HOOK_COIN.r,zoom)}
  const flip=seg(t,TL.hook-.42,TL.hook-.02),gin=io(flip);
  // 着地の揺れ
  let shx=0,shy=0;if(d&&o==0){const big=TL.big.includes(d),A=(big?20:5)*Math.exp(-since*(big?9:16));shx=Math.sin(since*95)*A*.5;shy=Math.cos(since*80)*A}
  /* 空 */
  const gr=g.createLinearGradient(0,0,0,gy);const blue=COL.sky,topk=land;
  for(let i=0;i<=16;i++){const y=gy*i/16,col=mixc(mixc(skyAt((gy-y)/s),[4,6,28],cl(zoom*2.2)),blue,Math.max(topk,1-gin));gr.addColorStop(i/16,rgb(t<TL.hook-.42?blue:col))}
  g.fillStyle=gr;g.fillRect(0,0,W,H);
  // 星
  const topAlt=(gy-0)/s,sa=cl(Math.log10(Math.max(1,topAlt)/60000)/.6)*(1-land);
  if(sa>0)for(const[x,y,r,p]of stars){const alt=(gy-y)/s,k=o>0&&zoom>.4?1:cl(Math.log10(Math.max(1,alt)/70000)/.35);if(k>0){g.globalAlpha=sa*k*(.35+.65*Math.abs(Math.sin(t*2+p*9)));g.fillStyle='#fff';g.fillRect(x,y,r*1.5,r*1.5)}}
  g.globalAlpha=1;
  g.save();g.translate(shx,shy);

  const inS=t>=TL.hook-.42; // 本編
  if(inS){
    /* 後ろの集中線：節目だけ */
    if(d&&TL.big.includes(d)&&since<.5&&o==0){g.globalAlpha=.22*(1-since/.5);g.fillStyle='#fff';for(let i=0;i<22;i++){const a=i/22*6.283+.1,r1=300+since*900;g.beginPath();g.moveTo(CX+Math.cos(a)*r1,720+Math.sin(a)*r1);g.lineTo(CX+Math.cos(a-.02)*1700,720+Math.sin(a-.02)*1700);g.lineTo(CX+Math.cos(a+.02)*1700,720+Math.sin(a+.02)*1700);g.fill()}g.globalAlpha=1}
    const R=RE*s,flat=R>4e5;
    const curve=y=>y;
    // 富士山は地面の奥
    const objs=LM.map(m=>({m,px:m.h*s})).filter(q=>q.px>5&&q.px<5200&&zoom<.6);
    const drawO=q=>{g.save();g.translate(CX+q.m.x*q.px,gy+2);g.scale(q.px,q.px);g.globalAlpha=cl((q.px-5)/12)*(q.m.lx?1-cl((q.px-3200)/2000):1-cl((q.px-760)/330));q.m.d();g.restore();g.globalAlpha=1};
    objs.slice().reverse().forEach(drawO);
    /* 地面・地球 */
    const ek=cl(Math.log10(1/s/60)/1.2); // 広域になるほど地球の色へ
    const gcol=rgb(ek<.5?mixc([255,214,10],[150,222,70],ek*2):mixc([150,222,70],[36,176,130],ek*2-1));
    const gyy=mix(H+200,gy,gin);
    if(flat){g.fillStyle=gcol;g.fillRect(-60,gyy,W+120,H)}
    else{const ga=cl(1.25-R/4000);
      if(R<3000){g.save();g.globalAlpha=.35*(1-land);g.strokeStyle='#7FC8FF';g.lineWidth=14;g.beginPath();g.arc(CX,gy+R,R+7,0,7);g.stroke();g.restore()}
      g.save();g.beginPath();g.arc(CX,gy+R,R,0,7);g.fillStyle=gcol;g.fill();g.clip();
      if(ga>0){g.globalAlpha=ga;g.fillStyle='#1E6BFF';g.fillRect(CX-R,gy,2*R,2*R);g.globalAlpha=1}
      if(R<40000){g.fillStyle='rgb(40,176,130)';g.globalAlpha=cl(1.6-R/9000);
        g.translate(CX,gy+R);g.scale(R,R);
        for(const b of[[0,-.93,.17,.1,.3],[-.5,-.45,.42,.27,-.4],[-.2,-.2,.2,.24,.5],[.5,.35,.26,.18,.3],[-.62,.4,.16,.28,.2],[.62,-.42,.13,.2,.5],[.05,.93,.5,.08,0]]){g.beginPath();g.ellipse(b[0],b[1],b[2],b[3],b[4],0,7);g.fill()}}
      g.restore();g.globalAlpha=1}
    /* 高度のもの */
    for(const a of AIR){const y=gy-a.a*s,h=a.a*s;if(h<70||y<-200||o>0)continue;const al=cl((h-70)/110)*cl((y-540)/70);
      g.globalAlpha=al;if(a.line){g.setLineDash([26,18]);g.strokeStyle=COL.yel;g.lineWidth=5;g.beginPath();g.moveTo(-60,y);g.lineTo(W+60,y);g.stroke();g.setLineDash([])}
      const k=mix(.6,1,cl(h/500));g.save();g.translate(CX+a.side*235+Math.sin(t*1.4)*8,y);g.scale(k,k);a.d();g.restore();g.globalAlpha=1;
      if(h>230&&y>590){a.line?label(a.n,a.v,W-40,y-14,'right',al*cl((h-230)/60)):label(a.n,a.v,CX+a.side*235,y+158,'center',al*cl((h-230)/60))}}
    /* ラベル：いちばん新しい2つだけ */
    if(o==0)for(const q of objs){const a=cl((q.px-170)/60)*(1-cl((q.px-700)/120));if(a<=0)continue;const m=q.m,_=(g.font=F(34)),w=Math.max(g.measureText(m.n).width,120)+36,off=Math.max(Math.abs((m.lx??m.x)*q.px),w/2+34),lx=CX+Math.sign(m.x)*off;label(m.n,m.v,lx,gy-q.px-18,'center',a)}
    /* タワー */
    if(d>=1||flip>0){
      const n=Math.max(1,yen(Math.max(d,1))),wpx=Math.max(D*s,mix(12,5,zoom)),r=wpx/2,sq=mix(1,.2,gin);
      const y0=mix(HOOK_COIN.y,gy-T*s-r*.2,io(flip));
      if(d<=1){coinFace(CX,y0,205,sq,T*s*gin)}
      else{
        const half=n/2*T*s, grow=.17;
        let k=cl(since/grow), full=n*T*s;
        const discrete=T*s>5;
        const stack=(yb,cnt)=>{for(let i=0;i<cnt;i++)coinFace(CX,yb-(i+1)*T*s-r*.2,r,.2,T*s)};
        if(discrete){stack(gy,n/2);const fall=(1-inn(k))*520;stack(gy-half-fall,n/2)}
        else{
          const hh=mix(half,full,back(k));const top=gy-hh;
          const grd=g.createLinearGradient(CX-r,0,CX+r,0);grd.addColorStop(0,'#fff');grd.addColorStop(.3,'#fff');grd.addColorStop(1,'#AEBBE4');
          if(wpx<30){g.save();g.globalAlpha=.35*(1-land);g.shadowColor='#fff';g.shadowBlur=34;g.fillStyle='#fff';g.fillRect(CX-r,top,wpx,hh);g.restore()}
          g.fillStyle=grd;g.globalAlpha=1-land;g.fillRect(CX-r,top,wpx,hh+(o?4:0));
          if(T*s>1.6){g.fillStyle='rgba(90,105,160,.55)';for(let y=gy;y>top;y-=T*s)g.fillRect(CX-r,y,wpx,Math.max(.6,T*s*.22))}
          if(r>14)coinFace(CX,top,r,.2,0);
          g.globalAlpha=1;
          // 先端の火花
          if(o==0&&since<.45){const p=since/.45;g.fillStyle=COL.yel;for(let i=0;i<12;i++){const a=-Math.PI/2+(i-5.5)*.27,q=out(p)*(TL.big.includes(d)?210:110);g.beginPath();g.arc(CX+Math.cos(a)*q,top+Math.sin(a)*q+p*p*70,13*(1-p)+.1,0,7);g.fill()}}
        }
      }
    }
  }
  g.restore();

  /* 地球 → 1円玉 */
  if(land>0){g.globalAlpha=land;coinFace(CX,HOOK_COIN.y,HOOK_COIN.r,1,0);g.globalAlpha=1}
  if(!inS)coinFace(CX,HOOK_COIN.y+Math.sin(t/(TL.hook-.42)*Math.PI*4)*7,HOOK_COIN.r,1,0);

  /* 文字：フック */
  const hk=t<TL.hook?1-inn(seg(t,TL.hook-.45,TL.hook-.12)):back(seg(t,TOTAL-.5,TOTAL-.08));
  if(hk>0.001&&(t<TL.hook||t>TOTAL-.5)){
    const dy=(1-hk)*-900,dy2=(1-hk)*1000;
    txt('お年玉、',CX,300+dy,120,'#fff');txt('どっちをもらう？',CX,440+dy,120,'#fff','center',940);
    const wob=t<TL.hook?1+.05*Math.exp(-Math.pow((t-.9)/.12,2)):1,wob2=t<TL.hook?1+.07*Math.exp(-Math.pow((t-1.5)/.12,2)):1;
    g.save();g.translate(CX,650+dy);g.scale(wob,wob);rr(-430,-110,860,220,36,COL.white);txt('今すぐ',-385,-28,48,COL.ink,'left');txt('100万円',385,62,150,COL.ink,'right',610);g.restore();
    g.save();g.translate(CX,1335+dy2);g.scale(wob2,wob2);rr(-430,-90,860,250,36,COL.yel);txt('1円が毎日2倍',0,20,112,COL.ink,'center',780);txt('を30日間',0,120,72,COL.ink);g.restore();
  }
  /* 文字：HUD */
  if(d>=1){const e=out(seg(t,TL.hook,TL.hook+.25))*(1-inn(seg(t,END+.15,END+.6)));
    const dy=(1-e)*-620;
    if(e>0){
      const pop=1+.10*Math.exp(-since*14)*(d>1);
      const prev=d>1?yen(d-1):1,val=Math.round(mix(prev,yen(d),out(cl(since/.16))));
      rr(CX-150,186+dy,300,84,42,COL.white);txt(d+'日目',CX,248+dy,54,COL.ink);
      const str=val.toLocaleString('en-US')+'円';g.font=F(190);const w0=g.measureText(yen(d).toLocaleString('en-US')+'円').width,sz=Math.min(190,190*960/w0);
      g.save();g.translate(CX,450+dy);g.scale(pop,pop);txt(str,0,0,sz,d>=21?COL.yel:'#fff');g.restore();
      for(let i=0;i<30;i++){const x=CX+(i-14.5)*29;g.fillStyle=i<d?(i==20?COL.yel:'#fff'):'rgba(255,255,255,.28)';g.beginPath();g.arc(x,505+dy,i==d-1?11:7,0,7);g.fill()}
    }}
  /* 文字：節目のひとこと（地面の帯の上） */
  if(CAP[d]&&(o<.25)){const[a,b]=CAP[d],i1=back(seg(since,.05,.28)),i2=back(seg(since,.14,.37)),ex=1-seg(t,END,END+.25);
    const colr=COL.ink;g.save();
    g.globalAlpha=cl(i1)*ex;txt(a,CX,1440+(1-i1)*70,88,colr,'center',900);g.globalAlpha=cl(i2)*ex;txt(b,CX,1550+(1-i2)*70,104,colr,'center',900);g.restore();g.globalAlpha=1}
  /* 逆転フラッシュ */
  if(d==21&&since<.18){g.globalAlpha=.75*(1-since/.18);g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}
}
window.ready=(async()=>{const tl=await(await fetch('timeline.json')).json();setup(tl);
  await document.fonts.load(F(50),'お年玉、どっちをもらう？今すぐ100万円が毎日2倍を30日間目で、まだ512円。半分すぎても東京タワー超えスカイツリー逆転富士山飛行機が飛ぶ高さを超えたついに宇宙に到達ステーションの高さ積むと約8053687km億スマホ人家10階建てビル牛久大仏,度ここからcm');
  await document.fonts.ready;window.TOTAL_=TOTAL;return{total:TOTAL,starts,end:END}})();
window.draw=draw;
if(!navigator.webdriver)ready.then(()=>{const t0=performance.now();(function f(){draw((performance.now()-t0)/1000);requestAnimationFrame(f)})()});
