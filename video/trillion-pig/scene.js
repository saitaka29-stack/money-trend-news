// ブタの貯金箱が「1秒に1円」で時代をさかのぼる横スクロール
const INK='#2B1640',PNK='#FF5C8D',GAP=2300,GY=1235;
const ST=[
 {sky:'#A9E5DC',gr:'#2B8C82',am:'',el:'',cap:['','']},
 {sky:'#FFD98A',gr:'#D9793B',am:'1万円',el:'2時間47分',cap:['映画1本','観てるうちに']},
 {sky:'#C6DBFF',gr:'#F4F8FF',am:'100万円',el:'11日と14時間',cap:['冬休み','1回ぶん']},
 {sky:'#FFC2CF',gr:'#C9687F',am:'1億円',el:'3年2か月',cap:['中学に入って','卒業するまで']},
 {sky:'#FFAF7A',gr:'#8A4B7A',am:'10億円',el:'約32年',cap:['1995年から','ずっと毎秒']},
 {sky:'#FFE27A',gr:'#4E8F55',am:'100億円',el:'約317年',cap:['江戸時代から','ずっと毎秒']},
 {sky:'#A8DD90',gr:'#2F6B46',am:'1,000億円',el:'約3,169年',cap:['縄文時代から','ずっと毎秒']},
 {sky:'#BFE6FA',gr:'#FFFFFF',am:'1兆円',el:'約3万1,700年',cap:['氷河期から','ずっと毎秒']},
 {sky:'#F5793F',gr:'#7A2B2B',am:'国の予算 122兆円',el:'約388万年',cap:['まだ人類は','猿人でした']},
];
let bg=[];
function setup(){}
const box=(x,h,w,f,y=0)=>{g.fillStyle=f;g.fillRect(x,-y-h,w,h)};
function bldg(x,w,h,f,l,seed){box(x,h,w,f);for(let r=0;r<Math.floor(h/58)-1;r++)for(let q=0;q<Math.floor(w/46);q++)if(rand(q,r,seed)>.35)box(x+16+q*46,26,22,l,h-52-r*58)}
const tree=(x,h,a,b)=>{box(x-8,h*.4,16,b);el(x,-h*.65,h*.28,h*.38,a)},pine=(x,h,a,b)=>{box(x-9,h*.25,18,b);for(let i=0;i<3;i++)poly([[x-h*(.3-i*.06),-h*(.2+i*.22)],[x,-h*(.56+i*.22)],[x+h*(.3-i*.06),-h*(.2+i*.22)]],a)};
// 各時代の景色（中心x=0、地面y=0、上が負）
const SC=[
 ()=>{bldg(-560,190,420,'#2F6F8F','#FFE9A0',1);bldg(-350,150,620,'#245A7A','#FFE9A0',2);bldg(-180,210,330,'#3E86A0','#FFE9A0',3);bldg(60,150,520,'#2F6F8F','#FFE9A0',4);bldg(230,230,390,'#245A7A','#FFE9A0',5);bldg(480,150,600,'#3E86A0','#FFE9A0',6)},
 ()=>{ // 映画館
  box(-420,470,840,'#7A2E4D');box(-460,60,920,'#5E1F3A',470);box(-300,250,600,'#fff',170);box(-280,210,560,'#2B1640',190);poly([[-60,-370],[-60,-220],[80,-295]],'#FFD23F');for(let i=0;i<14;i++)el(-430+i*66,-500,13,13,i%2?'#FFD23F':'#fff');box(-60,130,120,'#2B1640');tree(-540,260,'#C75B2C','#5E1F3A');tree(530,300,'#C75B2C','#5E1F3A')},
 ()=>{ // 冬休み：雪の家と雪だるま
  poly([[-700,0],[-350,-520],[-60,0]],'#9DBBEA');poly([[-430,-400],[-350,-520],[-275,-385],[-350,-420]],'#fff');box(40,280,400,'#D9594C');poly([[-10,-270],[240,-470],[490,-270]],'#fff');box(200,170,90,INK);box(80,80,80,'#FFE9A0',130);box(330,80,80,'#FFE9A0',130);
  el(-330,-85,95,95,'#fff');el(-330,-230,65,65,'#fff');el(-350,-240,8,8,INK);el(-310,-240,8,8,INK);poly([[-330,-225],[-270,-212],[-330,-208]],'#FF8A3D');box(-380,16,100,'#D9594C',285);box(-362,50,64,'#D9594C',300);pine(560,330,'#4F8A7A','#7A5A4A')},
 ()=>{ // 学校
  box(-520,360,1040,'#FFF6E8');box(-120,480,240,'#FFF6E8');box(-540,26,1080,'#A84A63',360);box(-140,26,280,'#A84A63',480);el(0,-420,44,44,INK);el(0,-420,36,36,'#fff');g.fillStyle=INK;g.fillRect(-3,-448,6,30);g.fillRect(0,-423,20,6);
  for(let r=0;r<2;r++)for(let q=0;q<4;q++){box(-480+q*88,80,62,'#8CC4DE',220-r*140);box(150+q*88,80,62,'#8CC4DE',220-r*140)}box(-60,140,120,'#A84A63');for(const x of[-610,610]){box(x-10,150,20,'#7A3A4A');el(x,-240,110,100,'#FF8FAE');el(x+50,-190,70,60,'#FFA9C0')}},
 ()=>{ // 1995：夕焼けの東京タワーと電話ボックス
  el(0,-330,250,250,'#FFD27A');bldg(-620,210,300,'#5B2E63','#FFC36B',11);bldg(-400,170,220,'#6E3A72','#FFC36B',12);bldg(330,200,260,'#5B2E63','#FFC36B',13);bldg(540,180,340,'#6E3A72','#FFC36B',14);
  poly([[-170,0],[-45,-340],[-14,-620],[14,-620],[45,-340],[170,0],[105,0],[40,-170],[-40,-170],[-105,0]],'#E5402E');box(-60,34,120,'#fff',320);box(-28,24,56,'#fff',530);box(-5,130,10,'#E5402E',620);box(-86,14,172,'#fff',190);
  box(-330,250,130,'#7BC7B0');box(-315,170,100,'#D9FFF2',50);box(-285,70,40,'#3FA37F',100)},
 ()=>{ // 江戸：富士と城
  poly([[-760,0],[-420,-370],[-300,-440],[-210,-440],[-90,-370],[260,0]],'#6FA0C8');poly([[-420,-370],[-300,-440],[-210,-440],[-90,-370],[-150,-345],[-200,-385],[-260,-335],[-320,-385],[-360,-340]],'#fff');
  poly([[20,0],[80,-150],[480,-150],[540,0]],'#8A8F9C');const fl=[[100,360,150],[150,260,280],[200,160,400]];for(const[x,w,y]of fl){box(x,90,w,'#fff',y);for(let i=0;i<w/60-1;i++)box(x+28+i*60,34,24,INK,y+28);poly([[x-46,-y-84],[x+20,-y-134],[x+w-20,-y-134],[x+w+46,-y-84]],'#31405E')}
  pine(-560,300,'#2F6B46','#6B4A2F');pine(-440,220,'#3B7D52','#6B4A2F');pine(620,280,'#2F6B46','#6B4A2F')},
 ()=>{ // 縄文：竪穴住居と土器
  el(-420,40,520,260,'#7BC078');el(400,40,560,330,'#8CCB84');for(const[x,k]of[[-330,1],[300,1.25]]){poly([[x-210*k,0],[x,-330*k],[x+210*k,0]],'#A8763E');poly([[x-150*k,0],[x,-240*k],[x-20*k,0]],'#BD8A4C');poly([[x-50*k,0],[x-30*k,-120*k],[x+30*k,-120*k],[x+50*k,0]],INK);g.strokeStyle='#6B4522';g.lineWidth=14;g.beginPath();g.moveTo(x-30,-370*k);g.lineTo(x+20,-290*k);g.moveTo(x+30,-370*k);g.lineTo(x-20,-290*k);g.stroke()}
  tree(-600,360,'#3E8A4A','#6B4522');tree(600,420,'#3E8A4A','#6B4522');poly([[-60,0],[-85,-110],[-100,-190],[-55,-165],[-20,-205],[20,-165],[65,-190],[50,-110],[25,0]],'#C4552D');g.strokeStyle='#7A2E17';g.lineWidth=7;for(let i=0;i<3;i++){g.beginPath();for(let x=-74;x<=40;x+=6)g.lineTo(x,-50-i*36+Math.sin(x*.16)*9);g.stroke()}},
 ()=>{ // 氷河期
  poly([[-780,0],[-480,-560],[-300,-330],[-80,-690],[160,-300],[380,-590],[780,0]],'#7FB6DC');poly([[-480,-560],[-390,-445],[-450,-380],[-510,-420],[-560,-410]],'#fff');poly([[-80,-690],[30,-510],[-30,-450],[-90,-520],[-150,-450],[-195,-515]],'#fff');poly([[380,-590],[500,-415],[430,-380],[370,-430],[290,-415]],'#fff');
  poly([[-520,0],[-350,-250],[-180,0]],'#8A5A3A');poly([[-385,0],[-350,-150],[-315,0]],INK);g.strokeStyle='#5E3A22';g.lineWidth=12;g.beginPath();g.moveTo(-380,-290);g.lineTo(-330,-215);g.moveTo(-320,-290);g.lineTo(-370,-215);g.stroke();
  poly([[270,-10],[250,-90],[285,-70],[310,-160],[345,-80],[375,-100],[360,-10]],'#FF7A2E');poly([[290,-10],[300,-60],[318,-95],[335,-55],[342,-10]],'#FFD23F');box(240,16,150,'#5E3A22')},
 ()=>{ // 猿人の時代：火山とサバンナ
  el(-250,-430,170,170,'#FFD23F');poly([[-40,0],[230,-470],[350,-470],[700,0]],'#5E1F2E');poly([[230,-470],[350,-470],[330,-400],[300,-430],[280,-350],[258,-420]],'#FFD23F');for(let i=0;i<4;i++)el(300+i*55,-540-i*62,60+i*20,46+i*14,'#8A3B3B');
  for(const[x,k]of[[-480,1.1],[-120,.7]]){poly([[x-10*k,0],[x-5*k,-190*k],[x-90*k,-260*k],[x-70*k,-270*k],[x+4*k,-215*k],[x+70*k,-275*k],[x+88*k,-262*k],[x+14*k,-185*k],[x+14*k,0]],'#3A1220');el(x,-285*k,170*k,42*k,'#4E6B2E')}},
];
const X_of=t=>{ // カメラ位置（時代の番号）
  if(t>=TL.back)return 8*(1-io(seg(t,TL.back,TL.total-.1)));
  let x=0;TL.st.forEach((s,i)=>{x+=io(seg(t,s.t,s.t+.62))});return x};
function pig(x,y,ph,sq,fl){g.save();g.translate(x,y);g.scale(fl,1);g.fillStyle='rgba(43,22,64,.22)';g.beginPath();g.ellipse(0,4,190,22,0,0,7);g.fill();
  const bob=Math.abs(Math.sin(ph))*-10;
  for(const[lx,p]of[[-95,0],[-50,Math.PI],[60,Math.PI],[105,0]]){const a=Math.sin(ph+p)*.42;g.save();g.translate(lx,-70);g.rotate(a);rr(-22,0,44,72,14,'#E0386E');g.restore()}
  g.translate(0,bob);g.scale(1/sq,sq);
  g.strokeStyle='#E0386E';g.lineWidth=13;g.lineCap='round';g.beginPath();g.arc(202,-190,22,1.6,6.6);g.stroke();
  el(0,-175,190,138,PNK);g.save();g.beginPath();g.ellipse(0,-175,190,138,0,0,7);g.clip();el(-40,-255,150,70,'#FF86AB');g.restore();
  rr(-48,-318,110,20,10,INK);
  poly([[-120,-262],[-150,-352],[-60,-300]],'#E0386E');el(-172,-165,46,54,'#E0386E');el(-186,-166,9,15,INK);el(-160,-166,9,15,INK);el(-112,-212,14,17,INK);el(-108,-218,5,5,'#fff');el(-88,-158,24,15,'#FF9DBB');
  txt('¥',60,-130,130,'#fff');g.restore()}
function coin(x,y,r,a){const w=Math.max(.12,Math.abs(Math.cos(a)));g.save();g.translate(x,y);g.scale(w,1);el(0,0,r,r,INK);el(0,0,r*.92,r*.92,'#F6F8FF');el(0,0,r*.7,r*.7,'#D5DDF2');txt('1',0,r*.38,r*1.1,INK);g.restore()}
const fmt=n=>n>=1e12?Math.floor(n/1e12)+'兆円':n>=1e8?Math.floor(n/1e8).toLocaleString('en-US')+'億円':n>=1e4?Math.floor(n/1e4).toLocaleString('en-US')+'万円':Math.floor(n)+'円';
function draw(t){
  const cam=X_of(t),dv=(X_of(Math.min(TL.total,t+.004))-X_of(Math.max(0,t-.004)))/.008,v=Math.abs(dv);
  let i=0;TL.st.forEach((s,k)=>{if(t>=s.t)i=k+1});const cur=i,since=i?t-TL.st[i-1].t:0,ret=t>=TL.back;
  const f=Math.floor(cl(cam,0,8)),u=sm(cl((cam-f-.25)*2)),A=ST[f],B=ST[Math.min(8,f+1)],skyc=mixc(hex(A.sky),hex(B.sky),u),grc=mixc(hex(A.gr),hex(B.gr),u);
  g.fillStyle=rgb(skyc);g.fillRect(0,0,W,H);
  // 移動中は太陽と月がぐるぐる回る
  const spin=cam*Math.PI*6-Math.PI/2+.75;for(const[o,c1]of[[0,'#FFF6CF'],[Math.PI,'#fff']]){const a=spin+o,x=CX+Math.cos(a)*620,y=1250+Math.sin(a)*720;if(y<GY+80){g.globalAlpha=.85;el(x,y,74,74,c1);if(o){el(x+28,y-14,62,62,rgb(skyc))}g.globalAlpha=1}}
  // 夜のちらつき
  if(v>.4){g.globalAlpha=.20*cl(v/3)*(.5+.5*Math.sin(cam*Math.PI*6));g.fillStyle=INK;g.fillRect(0,0,W,H);g.globalAlpha=1}
  // 遠くの丘（視差）
  const hill=(par,base,amp,al)=>{g.globalAlpha=al;g.fillStyle=rgb(mixc(skyc,grc,.45));g.beginPath();g.moveTo(-10,GY+20);for(let x=-10;x<=W+20;x+=20){const q=(x-cam*GAP*par)*.004;g.lineTo(x,GY-base-Math.sin(q)*amp-Math.sin(q*2.3+1)*amp*.4)}g.lineTo(W+20,GY+20);g.fill();g.globalAlpha=1};
  hill(.25,170,60,.45);hill(.5,80,40,.7);
  // 各時代の景色：過去は左にあるので、画面は右へ流れる
  const drift=cur&&!ret?(since-.62)*14*(since>.62):0;
  for(let k=0;k<9;k++){const x=CX+(cam-k)*GAP+drift*(k==cur);if(x<-1100||x>W+1100)continue;const near=1-cl(Math.abs(cam-k)*4);
    g.save();g.translate(x,GY+4);const p=k&&!ret&&k==cur?back(seg(since,.3,.72)):1;g.scale(1,mix(.75,1,p));SC[k]();g.restore()}
  g.fillStyle=rgb(grc);g.fillRect(0,GY,W,H);
  // 地面の線
  g.fillStyle=rgb(mixc(grc,hex(INK),.16));for(let k=0;k<9;k++){const x=((k*190+cam*GAP*1.25+drift)%1710+1710)%1710-200;g.beginPath();g.roundRect(x,GY+34,110+v*50,14,7);g.fill()}
  // 雪
  const sn=Math.max(1-Math.abs(cam-2)*3,1-Math.abs(cam-7)*3,0);if(sn>0){g.globalAlpha=sn;g.fillStyle='#fff';for(let k=0;k<70;k++){const x=(rand(k,1)*W+t*70*(rand(k,2)+.4))%W,y=(rand(k,3)*1400+t*300*(rand(k,4)+.5))%GY;g.beginPath();g.arc(x,y,4+rand(k,5)*7,0,7);g.fill()}g.globalAlpha=1}
  // スピード線
  if(v>1){g.globalAlpha=.5*cl((v-1)/2);g.fillStyle='#fff';for(let k=0;k<16;k++){const y=560+rand(k,9)*700,x=((rand(k,8)*2000+cam*GAP*1.8)%2000+2000)%2000-460;g.fillRect(x,y,300+v*70,6)}g.globalAlpha=1}
  // ブタとコイン（0.5秒ごと）
  const P=.5,ph=t%P,PY=GY+160,sq=1-.09*Math.exp(-Math.pow((ph-.03)/.05,2))-.09*Math.exp(-Math.pow((ph-P-.03)/.05,2));
  const walk=cam*Math.PI*14+t*Math.PI*2;pig(CX+20,PY,walk,sq,ret&&t<TL.total-.12?-1:1);
  const cy=mix(PY-830,PY-330,inn(ph/P)*.55+ph/P*.45);if(cy<PY-338){g.save();g.beginPath();g.rect(0,500,W,PY-318-500);g.clip();g.globalAlpha=cl((cy-600)/60);coin(CX+27*(ret&&t<TL.total-.12?.5:1),cy,50,t*Math.PI*4);g.restore()}
  // 文字
  const hk=t<TL.hook?1-inn(seg(t,TL.hook-.3,TL.hook-.02)):out(seg(t,TL.total-.42,TL.total-.04));
  if(hk>0){const d=(1-hk)*-760;txt('1秒に1円、貯金。',CX,300+d,116,INK);txt('1兆円まで',CX,440+d,100,INK);rr(235,480+d,610,176,40,INK);txt('何年？',CX,622+d,140,'#FFD23F')}
  if(cur&&t<TL.back+.4){const S=ST[cur],e=1-inn(seg(t,TL.back,TL.back+.35)),d=(1-e)*-760,i1=back(seg(since,.42,.68)),roll=since<.45;
    const prev=cur>1?TL.st[cur-2].v:1,val=Math.exp(mix(Math.log(prev),Math.log(TL.st[cur-1].v),seg(since,0,.45)));
    const pop=roll?1:1+.14*Math.exp(-(since-.45)*13),big=cur==7;
    g.save();g.translate(CX,330+d);g.scale(pop,pop);txt(roll?fmt(val):S.am,0,0,cur==8?116:170,INK);g.restore();
    if(!roll){g.save();g.translate(CX,488+d);g.scale(i1,i1);g.font=F(108);const w=Math.min(960,g.measureText(S.el).width+90);rr(-w/2,-92,w,160,40,INK);txt(S.el,0,28,108,'#FFD23F','center',870);g.restore()}
    if(since>.6){const a=back(seg(since,.62,.88)),b=back(seg(since,.72,.98)),dark=[2,7].includes(cur)?INK:'#fff';const ex=1-seg(t,TL.back,TL.back+.2);
      g.globalAlpha=cl(a)*ex;txt(S.cap[0],CX,1500+(1-a)*50,82,dark);g.globalAlpha=cl(b)*ex;txt(S.cap[1],CX,1600+(1-b)*50,82,dark);g.globalAlpha=1}}
}
