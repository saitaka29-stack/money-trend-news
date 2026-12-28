// チョコ：カカオは下がったのに、チョコは高いまま
function main(){ACC='#FF7A1A';ON='#111';
CAP=LANG=='ja'?[
 [[0,'[カカオ]の値段は','ピークの[半分以下]'],[.6,'なのに、[チョコ]は','[高いまま]']],
 [[0,'[お店がずるい]のかと','思いますよね']],
 [[0,'実は、メーカーは','[何か月も前]に'],[.5,'カカオを買う[約束]を','しています']],
 [[0,'いま並ぶ','[チョコの中身]は'],[.45,'[高かったころ]の','カカオかもしれません']],
 [[0,'しかも、[包装]や','[運ぶ費用]'],[.52,'[人件費]も','上がっています']],
 [[0,'[材料が下がっても]'],[.48,'値札は[すぐには]','[動きません]']],
 [[0,'[今日の値段]は'],[.4,'[昔の仕入れ]で','できているんです']]]:[
 [[0,'[Cocoa] costs less than','[half its peak]'],[.5,'So why is [chocolate]','[still expensive?]']],
 [[0,'It looks like','a [rip-off], right?']],
 [[0,'But chocolate makers'],[.38,'agree to buy cocoa','[months in advance]']],
 [[0,"So [today's bar]"],[.35,"may be made with [yesterday's]",'[expensive cocoa]']],
 [[0,'And [packaging],','[shipping], and [wages]'],[.62,'have [gone up] too']],
 [[0,'When ingredients','[get cheaper]'],[.5,'the price tag is','[slow to follow]']],
 [[0,"[Today's price]"],[.4,"is built on","[yesterday's costs]"]]];
ev(0,.5,'whoosh');ev(0,1.2,'thud');ev(0,T.dur[0]*.6,'ng');ev(1,0,'whoosh');ev(1,.4,'pop');ev(2,0,'whoosh');for(let k=0;k<5;k++)ev(2,.3+k*.22,'tick');ev(2,T.dur[2]*.6,'thud');ev(3,0,'whoosh');ev(3,.6,'thud');for(let k=0;k<4;k++)ev(3,1+k*.2,'pop');for(const k of[.02,.3,.55])ev(4,T.dur[4]*k,'pop');ev(4,T.dur[4]*.7,'ok');ev(5,0,'whoosh');for(let k=0;k<4;k++)ev(5,.4+k*.7,'thud');ev(6,0,'whoosh');ev(6,T.dur[6]*.4,'pop');ev(6,T.dur[6]*.75,'tada');
const P=L('高いまま','STILL PRICEY');
SC=[
 (u,d)=>{const f=d*.56;panel([[36,36],[1044,36],[1044,960],[36,870]],u,{pre:1},()=>{gtone(0,36,1080,900,.05,.38);c.strokeStyle='#ccc';c.lineWidth=4;for(let i=1;i<7;i++){c.beginPath();c.moveTo(0,240+i*95);c.lineTo(1080,240+i*95);c.stroke()}
   const pts=[[-20,740],[100,650],[190,540],[280,470],[380,530],[510,650],[660,730],[820,850],[1100,860]];line(pts,44,{flat:1});line(pts,26,{flat:1,stroke:ACC});
   const q=u<.35?0:(u-.35)%2.2/1.0,k=u<.35?0:Math.min(1,q),e=k*k*(3-2*k),path=smooth(pts.slice(3),false),z=path[Math.floor(e*(path.length-20))];if(k>0&&k<1)speed(0,240,1080,600,{n:16});cocoa(z[0]+30,z[1]-125,.75,k>0?'shock':'ok',{r:k>0&&k<1?.5:0,hands:[[-120,-90],[120,-90]]});
   label(L('ピーク','PEAK'),330,300,1,{k:0});if(u>1.25)G(790,330,pop(u,1.25),.08,()=>{label(L('半分以下！','LESS THAN HALF!'),-40,0,L(76,58),{bg:ACC,max:420})});sfx('ガクーン','CRASH!',290,820,120,{k:pop(u,.6),r:.14,max:430})});
  poly([[60,60],[1020,60],[1000,226],[60,232]],{fill:INK,lw:0});txt(L('カカオは半値なのに…','COCOA CRASHED, BUT...'),530,102,L(60,60),{col:'#fff',max:880});txt(L('チョコはなぜ高い!?','WHY IS CHOCOLATE SO PRICEY?!'),530,182,86,{col:ACC,max:890});
  panel([[36,900],[1044,990],[1044,1884],[36,1884]],u,{pre:1},()=>{rays(400,1220,22,'#ececec',t*.1);if(u>f)focus(400,1220,420,{n:90});choco(360,1190,1.12,'smug',{look:1});tag(L(790,790),1180,L(.72,.55),P,{r:-.06,col:INK,fill:ACC,w:L(270,400)});bubble(820,1360,['・・・'],['...'],{k:0});if(u>f)sfx('ビクとも…','NOPE.',800,1040+16,L(84,100),{k:pop(u,f),r:-.05,max:420})})},
 (u,d)=>{panel(box(36,36,1008,780,0,60),u,{from:[-300,0]},()=>{gtone(0,36,1080,860,.7,.3);shop(650,430,1.6,'smug',L('お店','SHOP'));choco(210,560,.75,'flat',{bare:1});tag(870,680,.52,L('高い！','PRICEY!'),{r:.08,col:INK,fill:ACC})
   ;sfx('ニヤリ','HEHE',240,240,105,{k:pop(u,.35),r:-.12})});
  panel([[36,910],[1044,850],[1044,1884],[36,1884]],u-.2,{from:[300,0]},()=>{gtone(0,860,1080,600,.02,.28);boy(660,1225,.98,'doubt',{look:-1});bubble(220,1170,['ずるく','ない？'],['Is that','fair?'],{k:pop(u,.45),n:L(72,66),tail:[480,1290]})})},
 (u,d)=>{panel(box(36,36,1008,560,0,-50),u,{from:[0,-300]},()=>{gtone(0,36,1080,560,.4,.05);const m=Math.min(5,Math.floor(cl((u-.2)/1.2)*5.99));const f=(u*5)%1;for(let i=2;i>=0;i--)calendar(330+i*16,330-i*12,1.35,L('カレンダー','MONTH'),L((12-m)+'月',['DEC','NOV','OCT','SEP','AUG','JUL'][m]));if(u<1.4)G(330+f*200,330-f*200,1.35*(1-f*.3),f*1.2,()=>calendar(0,0,1,'',''));arrow(740,330+6*Math.sin(t*6),1.9,3.1416);label(L('何か月も前','MONTHS AGO'),740,500,62,{bg:ACC,k:pop(u,.5)})});
  panel([[36,610],[1044,560],[1044,1884],[36,1884]],u-.25,{from:[0,400]},()=>{const h=u>d*.6;rays(540,1000,24,'#ececec',t*.1);if(h)focus(540,1050,470,{n:90});ground(1380,.2);factory(250,1080,1.05,'happy',{name:L('メーカー','MAKER')});cocoa(850,1090,1.25,'happy',{hands:[[-150,-10],[130,60]]});
   G(545,870+(h?0:14*Math.sin(t*4)),1.1,-.05,()=>{ink(rr(-140,-180,280,350,8),{fill:'#fff',lw:11});txt(L('約束','DEAL'),0,-118,64);for(let i=0;i<4;i++)line([[-100,-56+i*44],[100-(i%2)*50,-56+i*44]],8,{sm:0,flat:1});if(h)G(50,90,1+.8*(1-ez((u-d*.6)/.15)),-.2,()=>{ink(ell(0,0,78),{lw:12,stroke:ACC});txt(L('決定','OK'),0,4,62,{col:ACC})})});
   sfx('ペタン！','STAMP!',225,690,88,{k:pop(u,d*.6),r:-.14,max:320});limb([490,1090],[560,1230],{hand:1,hr:28,lw:18,by:30});limb([690,1080],[590,1225],{hand:1,hr:28,lw:18,by:30});label(L('先に買う約束','BUY AHEAD'),540,1350,60,{k:pop(u,.7),bg:'#fff'})})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[0,-300]},()=>{gtone(0,36,1080,700,.6,.25);poly([[60,560],[540,300],[1020,560],[1020,1400],[60,1400]],{fill:'#fff',tone:.12,lw:14});ground(1390,.3);ink(rr(130,620,820,780),{fill:INK,lw:12});const o=io((u-.35)/.45);
   if(o>0){c.save();c.beginPath();c.rect(540-400*o,630,800*o,764);c.clip();wash('#fff',0,600,1080,900);rays(540,1000,20,'#ececec',t*.1);[[260,1230],[540,1230],[820,1230],[395,1030],[690,1030],[540,840]].forEach((q,i)=>cocoa(q[0],q[1]+6*Math.sin(t*6+i),1.02,'smug',{bare:1,shades:i==5||i==3||i==4,look:(i%3)-1,r:.06*Math.sin(i*4)}));c.restore()}
   for(const k of[-1,1])G(540+k*(205+410*o),1010,1,0,()=>{ink(rr(-205,-385,410,770),{fill:'#fff',tone:.35,lw:11});line([[-150,-300],[150,300]],9,{sm:0});line([[150,-300],[-150,300]],9,{sm:0})});
   label(L('倉庫','WAREHOUSE'),L(540,330),480,L(80,66),{bg:'#fff'});if(o<.9)0;sfx('ガラッ','SLAM!',290,240,150,{k:pop(u,.4),r:-.12});bubble(790,L(300,260),['まだ','オレたちが','いるぞ'],["We're",'still here!'],{k:pop(u,1),n:L(58,64),tail:[590,760]});label(L('高い時に買ったカカオ','BOUGHT AT HIGH PRICES'),540,1350,62,{k:pop(u,d*.45),bg:ACC,max:800})})},
 (u,d)=>{const P3=[[36,36,1008,420],[36,476,1008,420],[36,916,1008,968]],dr=[()=>{gtone(0,36,1080,420,.02,.3);crate(300,270,1.25,L('包装','WRAP'));choco(620,270,.72,'shock',{bare:1})},()=>{speed(0,476,1080,420,{n:26});ground(810,.2);truck(400,700,1,{e:'strain'})},()=>{rays(400,1200,20,'#ececec',t*.1);worker(390,1190,1.35,'ok',{talk:1});sfx('はたらくぞ','WORK!',400,985,80,{k:0})}],nm=[L('包装代','PACKAGING'),L('運送費','SHIPPING'),L('人件費','WAGES')];
  P3.forEach((q,i)=>{const a=d*[0,.27,.52][i];panel(box(...q),u-a,{from:[i%2?500:-500,0]},()=>{dr[i]();arrow(880,(i==2?1200:q[1]+255)-14*Math.abs(Math.sin(t*5+i)),1.45*pop(u,a+.2),-1.5708)});if(u>a)label(nm[i],240,q[1]+56,62,{k:pop(u,a+.1),max:360})})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[400,0]},()=>{gtone(0,36,1080,900,.3,.02);const p=Math.max(0,Math.sin(t*4.5)),h=u>d*.48;if(h)focus(560,820,480,{n:80});ground(1330,.22);
   const x=230-20*p;for(let i=0;i<3;i++)cocoa(x+i*112-30,1170-(i%2)*24,.82,'strain',{r:-.3-.08*p,nob:1,walk:0,hands:[[110,-20],[130,10]]});line([[x+90,1150],[x+300,1130-10*p],[620,1040]],16,{flat:1});
   G(800,900,1.05,.03*p*Math.sin(t*30),()=>{poly([[-190,-270],[0,-380],[190,-270],[190,330],[-190,330]],{fill:'#fff',lw:15});ink(ell(0,-290,24),{fill:INK,lw:0});txt(L('チョコ','CHOCO'),0,-170,80);txt(L('高い','PRICEY'),0,-60,L(118,84),{col:INK,st:ACC,sw:26});face(0,90,2,h?'smug':'flat',{look:-1})});
   sfx('ズズ…','HNNGH!',300,880,130,{k:pop(u,.3),r:-.1});bubble(270,L(400,330),['動けー！'],['MOVE!'],{k:pop(u,.5),n:80,kind:'burst'});label(L('ビクともしない','WON\'T BUDGE'),760,L(350,190),66,{k:pop(u,d*.5),bg:ACC})})},
 (u,d)=>{panel(box(36,36,1008,640,0,-60),u,{from:[-300,0]},()=>{gtone(0,36,1080,640,.5,.12);for(let i=0;i<8;i++)line([[30+i*150,36],[30+i*150-60,680]],3,{sm:0,stroke:'#999'});calendar(230,370,1.15,L('むかし','PAST'),L('仕入','BUY'));for(let i=0;i<3;i++)cocoa(500+i*190,410-(i%2)*30,.95,'smug',{shades:i==1,walk:7,ph:i});label(L('昔の仕入れ',"YESTERDAY'S COSTS"),540,130,72,{bg:'#fff',max:800,k:pop(u,.15)})});
  panel([[36,690],[1044,630],[1044,1884],[36,1884]],u-.3,{from:[0,400]},()=>{rays(540,1050,24,'#ececec',t*.1);focus(540,1050,520,{n:60});arrow(540,770+12*Math.sin(t*6),1.2*pop(u,d*.3),1.5708);choco(330,1130,1.15,'ok',{hands:[[-150,40],[190,-10]]});tag(L(755,760),1040,L(.8,.58),L('今日の値段',"TODAY'S PRICE"),{r:-.05,fill:ACC,w:L(290,420)});label(L('ビジネス用語：仕入れと在庫','LESSON: COSTS LAG BEHIND'),540,1375,54,{k:pop(u,d*.65),bg:'#fff',max:880})});note(L('※時間差は会社や商品によって違います','*The delay varies by company and product'))}];
}
