// 2000万枚（3200列×6250行）を実際の枚数どおりに敷きつめ、当たり1枚から引いていく
const COLS=3200,ROWS=6250,WC=1163,WR=1702; // 当たりの位置
const S0=330,S1=960/(COLS*2),CY=985,RED=hex('#C4122F'),CRM=hex('#FFF1DC'),GOLD='#FFC400',INK='#3A0610';
const AVG=mixc(RED,CRM,.9);
// 枚数の目安：当たりを含む枠（中身の枚数＝人数）
const BOX=[{n:40,a:'40枚',b:'学校の1クラス'},{n:1000,a:'1,000枚',b:'大きな学校まるごと'},{n:55000,a:'5万5千枚',b:'満員の東京ドーム'},{n:1650000,a:'165万枚',b:'福岡市の人口'}];
let zt=[];
function setup(){
  // 枠が画面に収まる縮尺で少し減速する速度プロファイル
  const L0=Math.log(S0),L1=Math.log(S1),stops=BOX.map(b=>Math.log(620/Math.sqrt(b.n*2)));
  const N=4000;let acc=0;zt=[0];for(let i=1;i<=N;i++){const l=mix(L0,L1,i/N);let sl=1;for(const s of stops)sl+=2.6*Math.exp(-Math.pow((l-s)/.22,2));acc+=sl;zt.push(acc)}zt=zt.map(v=>v/acc);
  BOX.forEach((b,i)=>{const w=Math.sqrt(b.n*2),h=w;let x=WC*2+1-w*(.35+.3*rand(i,3)),y=WR+.5-h*(.35+.3*rand(i,5));x=cl(x,0,COLS*2-w);y=cl(y,0,ROWS-h);
    if(i==0){x=Math.round(x/2)*2;y=Math.round(y);b.r=[(WC-2)*2,WR-4,10,8]}else b.r=[Math.round(x/2)*2,Math.round(y),Math.round(w/2)*2,Math.round(h)]});
}
function zoomAt(t){ // 0..1 (1=全部)
  if(t<TL.back){let u=seg(t,TL.hook,TL.zoomEnd);u=u<.06?u*u/.12:u>.94?1-(1-u)*(1-u)/.12:u;u=cl(u<.06||u>.94?u:u);
    let lo=0,hi=zt.length-1;while(hi-lo>1){const m=lo+hi>>1;zt[m]<u?lo=m:hi=m}return u<=0?0:u>=1?1:(lo+(u-zt[lo])/(zt[hi]-zt[lo]))/(zt.length-1)}
  return 1-io(seg(t,TL.back,TL.total-.12))}
function draw(t){
  const z=zoomAt(t),s=Math.exp(mix(Math.log(S0),Math.log(S1),z));
  // 当たりの画面位置：最初は中央、全体が入るにつれて本来の位置へ
  const gw=COLS*2*s,gh=ROWS*s,fx=CX-gw/2+(WC*2+1)*s,fy=CY-gh/2+(WR+.5)*s,k=cl((S1*7-s)/(S1*6));
  const k2=sm(k),dr=sm(seg(t,TL.hook+.4,TL.hook+2))*(1-seg(t,TL.back,TL.back+1)),q0=t-TL.hook-.4,wx=mix(CX+dr*(250*Math.sin(q0*1.15)+60*Math.sin(q0*2.7)),fx,k2),wy=mix(CY+dr*(190*Math.sin(q0*.9)+50*Math.sin(q0*2.1)),fy,k2),ox=wx-(WC*2+1)*s,oy=wy-(WR+.5)*s;
  g.fillStyle=rgb(RED);g.fillRect(0,0,W,H);
  const X=u=>ox+u*s,Y=v=>oy+v*s,cw=2*s;
  const c0=Math.max(0,Math.floor((0-ox)/cw)),c1=Math.min(COLS-1,Math.floor((W-ox)/cw)),r0=Math.max(0,Math.floor((0-oy)/s)),r1=Math.min(ROWS-1,Math.floor((H-oy)/s));
  const fine=cl((cw-6)/6);
  if(fine<1){g.fillStyle=rgb(AVG);g.fillRect(X(0),Y(0),gw,gh)}
  if(fine>0){g.globalAlpha=fine;if(fine<1){g.fillStyle=rgb(RED);g.fillRect(X(0),Y(0),gw,gh)}
    const cols=['#FFF1DC','#FFE7C8','#FFDDBB','#FFF7EA'],pad=.07*s;
    if(cw>40){for(let r=r0;r<=r1;r++)for(let q=c0;q<=c1;q++){if(q==WC&&r==WR)continue;rr(X(q*2)+pad,Y(r)+pad,cw-2*pad,s-2*pad,.1*s,cols[rand(q,r)*4|0]);
        if(cw>110)txt('はずれ',X(q*2+1),Y(r+.62),s*.34,'#E9B9A2')}}
    else for(let i=0;i<4;i++){g.fillStyle=cols[i];g.beginPath();for(let r=r0;r<=r1;r++)for(let q=c0;q<=c1;q++)if((rand(q,r)*4|0)==i&&!(q==WC&&r==WR))g.rect(X(q*2)+pad,Y(r)+pad,cw-2*pad,s-2*pad);g.fill()}
    g.globalAlpha=1}
  // 遠景の束（10列・40列…）：寄っても引いても「くじの並び」に見える入れ子の区切り
  g.save();g.beginPath();g.rect(X(0),Y(0),gw,gh);g.clip();
  for(const b of[10,40,160,640]){const px=b*2*s,a=cl((px-9)/16)*(1-cl((px-420)/380))*(1-fine);if(a<=0)continue;
    const a0=Math.max(0,Math.floor(-ox/px)),a1=Math.min(Math.ceil(COLS/b)-1,Math.floor((W-ox)/px)),b0=Math.max(0,Math.floor(-oy/px)),b1=Math.min(Math.ceil(ROWS/b)-1,Math.floor((H-oy)/(px/2)));
    const lw=cl(px*.05,.8,9);
    for(let y=Math.max(0,Math.floor(-oy/(px/2)));y<=b1;y++)for(let x=a0;x<=a1;x++){const h=rand(x,y,b);if(h>.45){g.globalAlpha=a*(h>.9?.75:.4);g.fillStyle=h>.9?'#FFC9A8':h>.7?'#FFDDBB':'#FFFFFF';g.fillRect(X(x*b*2),Y(y*b),px,px/2)}}
    g.globalAlpha=a*.85;g.fillStyle='#C4122F';
    for(let x=a0;x<=a1+1;x++)g.fillRect(X(x*b*2)-lw/2,0,lw,H);for(let y=Math.max(0,Math.floor(-oy/(px/2)));y<=b1+1;y++)g.fillRect(0,Y(y*b)-lw/2,W,lw)}
  g.restore();g.globalAlpha=1;
  // 当たり（実寸のまま小さくなって消える）
  {const p=.07*s,sh=t<TL.hook?1+.035*Math.sin(t*Math.PI*2/TL.hook*2)*seg(t,0,.2):1;g.save();g.translate(wx,wy);g.scale(sh,sh);
    if(cw>30){g.shadowColor='rgba(90,0,10,.45)';g.shadowBlur=s*.12}rr(-s+p,-s/2+p,2*s-2*p,s-2*p,.1*s,GOLD);g.shadowBlur=0;
    if(cw>60){g.strokeStyle='#fff';g.lineWidth=.02*s;g.beginPath();g.roundRect(-s+p*2,-s/2+p*2,2*s-4*p,s-4*p,.06*s);g.stroke();
      txt('1等',-.5*s,.13*s,.36*s,'#C4122F');g.font=F(.36*s);txt('7億円',.36*s,.13*s,.36*s,INK)}g.restore()}
  // 目安の枠
  if(t<TL.zoomEnd+.3)for(const b of BOX){const[x,y,w,h]=b.r,px=w*s,a=cl((900-px)/120)*cl((px-150)/130)*(t<TL.hook?0:1);if(a<=0)continue;
    g.globalAlpha=a;g.strokeStyle=INK;g.lineWidth=9;g.strokeRect(X(x),Y(y),w*s,h*s);
    // 札は枠の下・画面内に固定
    const lw=560,lx=cl(X(x)+px/2-lw/2,50,W-50-lw),ly=cl(Y(y)+h*s+22,CY,1400);rr(lx,ly,lw,166,26,INK);txt(b.a,lx+lw/2,ly+72,64,GOLD);txt(b.b,lx+lw/2,ly+136,48,'#fff','center',510);g.globalAlpha=1}
  // 上の帯
  const hk=t<TL.hook?1-inn(seg(t,TL.hook-.3,TL.hook)):out(seg(t,TL.total-.42,TL.total-.05));
  const hud=out(seg(t,TL.hook,TL.hook+.25))*(1-seg(t,TL.back,TL.back+.3));
  if(hk>0){const d=(1-hk)*-760;rr(0,-40+d,W,600,0,'#C4122F');txt('当たりから',CX,300+d,128,'#fff');txt('目を離すな。',CX,456+d,148,GOLD);
    const e=(1-hk)*800;rr(90,1290+e,900,170,36,INK);txt('年末ジャンボ1等は、この1枚',CX,1398+e,72,'#fff','center',800)}
  if(hud>0){const d=(1-hud)*-520;rr(0,-40+d,W,520,0,'#C4122F');
    let vis=Math.min(COLS*ROWS,Math.max(1,(Math.min(W,X(COLS*2))-Math.max(0,X(0)))/cw*(Math.min(H,Y(ROWS))-Math.max(0,Y(0)))/s));vis=t>=TL.zoomEnd-.15?2e7:Math.min(vis,19999999);
    const yr=t>=TL.years;
    if(!yr){txt('いま見えているくじ',CX,236+d,58,'#fff');const pop=1+.12*Math.exp(-Math.pow((t-TL.zoomEnd)/.12,2));g.save();g.translate(CX,400+d);g.scale(pop,pop);const st=Math.round(vis).toLocaleString('en-US')+'枚';txt(st,0,0,150,GOLD,'center',980);g.restore()}
    else{const i=back(seg(t,TL.years,TL.years+.3));g.save();g.translate(0,d);txt('毎年10枚買って、1等は平均',CX,236,66,'#fff');g.translate(CX,410);g.scale(i,i);txt('200万年に1回。',0,0,140,GOLD);g.restore()}}
  // 全体が入ってからの問いかけ
  const capA=back(seg(t,TL.zoomEnd+.1,TL.zoomEnd+.4)),capOn=t>=TL.zoomEnd+.1&&t<TL.back+.25;
  if(capOn){const ex=1-seg(t,TL.back,TL.back+.25),f=t>=TL.find;g.globalAlpha=cl(capA)*ex;const y=1488+(1-capA)*60;rr(110,y-8,860,150,36,INK);
    txt(f?'正解は、ここ。':t<TL.still?'東京都の人口より多い':'まだ見えてる？',CX,y+94,86,f?GOLD:'#fff','center',780);g.globalAlpha=1}
  if(t>=TL.find&&t<TL.back+.5){const q=t-TL.find,i=back(seg(q,0,.3)),ex=1-seg(t,TL.back,TL.back+.35);g.globalAlpha=ex;
    for(let j=0;j<3;j++){const p=((q*.9+j/3)%1);g.globalAlpha=ex*(1-p)*(q>.1);g.strokeStyle=INK;g.lineWidth=9;g.beginPath();g.arc(wx,wy,24+p*150,0,7);g.stroke()}
    g.globalAlpha=ex;g.strokeStyle=INK;g.lineWidth=14;g.beginPath();g.arc(wx,wy,46*i,0,7);g.stroke();el(wx,wy,11,11,GOLD);g.strokeStyle=INK;g.lineWidth=4;g.stroke();g.globalAlpha=1}
}
