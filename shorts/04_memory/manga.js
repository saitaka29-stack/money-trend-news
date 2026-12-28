// メモリ：ゲーム機が高くなった理由
function main(){ACC='#E8242C';ON='#fff';
const pr=(u,a)=>cl((u-a)/.18);
CAP=LANG=='ja'?[
 [[0,'人気の[ゲーム機]が'],[.33,'[1万円も値上がり]'],[.72,'なぜでしょう？']],
 [[0,'カギは、中に入っている','[小さな部品]'],[.7,'[メモリ]です']],
 [[0,'いま、[AIの巨大な施設]が'],[.5,'このメモリを','[大量に]買っています']],
 [[0,'工場は、高く売れる','[AI向けを優先]']],
 [[0,'ゲーム機やスマホに','回る分が[足りなくなり]'],[.72,'[取り合い]に！']],
 [[0,'[AIを使わない人]の','買い物まで'],[.62,'[高くなる]んです']],
 [[0,'値段は、','[作る費用]だけでなく'],[.48,'[欲しい人の数]で','決まります']]]:[
 [[0,'This [game console]'],[.36,'got [$50] more','expensive'],[.84,'[Why?]']],
 [[0,'Blame a [tiny part]','inside'],[.56,'the [memory chip]']],
 [[0,'Giant [AI data centers]'],[.52,'are buying them','[by the truckload]']],
 [[0,'So factories serve','[AI first]'],[.55,'because it [pays more]']],
 [[0,'That leaves [fewer chips]','for consoles and phones'],[.66,'and [everyone fights]','over them']],
 [[0,'Even if you','[never use AI]'],[.56,'you [still pay] for it']],
 [[0,"Price isn't just what it",'[costs to make]'],[.5,"It's [how many people]",'[want it]']]];
ev(0,.02,'thud');ev(0,1.25,'thud');ev(0,1.3,'ng');ev(1,0,'whoosh');ev(1,.7,'pop');ev(1,T.dur[1]*.7,'tada');ev(2,0,'thud');for(let k=0;k<9;k++)ev(2,.5+k*.35,'pop');ev(3,0,'whoosh');for(let k=0;k<6;k++)ev(3,.4+k*.25,'tick');ev(3,T.dur[3]*.5,'ok');ev(4,0,'whoosh');for(let k=0;k<4;k++)ev(4,T.dur[4]*.66+k*.22,'thud');ev(5,0,'whoosh');for(let k=0;k<3;k++)ev(5,.5+k*.35,'pop');ev(5,T.dur[5]*.6,'ng');ev(6,0,'whoosh');for(let k=0;k<8;k++)ev(6,T.dur[6]*.35+k*.13,'pop');ev(6,T.dur[6]-.4,'tada');
const A=L('49,980円','$449'),B=L('59,980円','$499');
const top=(u)=>{G(540,480,1+.02*Math.sin(t),0,()=>{});rays(540,560,22,'#eee',t*.12);focus(540,560,u<1.2?430:400,{n:u<1.2?70:130,k:u<1.2?.7:1.1});
 const hit=u>1.25&&u<1.6?(1.6-u)*40:0,z=u<1.25?1:1+.16*(1-ez((u-1.25)/.35));
 G(540+nz(t*30,1)*hit,560+nz(t*30,2)*hit,z,0,()=>{consoleBox(-120,40,1.02);pad(250,150,.95,u<1.25?'ok':'shock',{r:.12});tag(60,-170,1.12,B,{old:A,roll:pr(u,1.25),col:u>1.25?ACC:INK,r:-.05})})};
SC=[
 (u,d)=>{panel([[36,36],[1044,36],[1044,850],[36,960]],u,{pre:1},()=>{top(u);
   if(u>1.25)sfx('ドン！','BAM!',250,770,180,{k:pop(u,1.25,.2),r:-.12})});
  G(0,0,1,0,()=>{poly([[60,60],[760,60],[740,232],[60,232]],{fill:INK,lw:0});txt(L('ゲーム機','GAME CONSOLE'),400,100,L(64,58),{col:'#fff',max:620});txt(L('1万円アップ!?','NOW $50 MORE?!'),400,182,L(84,92),{col:'#fff',st:ACC,sw:10,max:630})});
  panel([[36,990],[1044,880],[1044,1884],[36,1884]],u,{pre:1},()=>{u>1.25?focus(560,1220,390,{n:120,k:1.2}):gtone(0,900,1080,700,.35,.02);boy(620,1225+(u>1.25?0:10),.98,u>1.25?'shock':'ok',{r:u>1.25&&u<1.7?nz(t*20,5)*.03:0,look:-1})
   ;bubble(210,1190,['なんで!?'],['WHY?!'],{k:pop(u,1.45),n:L(74,56),kind:'burst'})})},
 (u,d)=>{panel(box(36,36,1008,760,0,-60),u,{from:[-300,0]},()=>{gtone(0,0,1080,800,.02,.3);const q=io((u-.25)/.5);speed(0,60,1080,700,{n:18});consoleBox(540,530,1.4);G(560,404-q*95,1.4,-q*.2,()=>poly([[-250,-10],[210,-10],[256,-60],[-200,-60]],{fill:'#fff',tone:.22,lw:10}));sfx('パカッ','POP!',250,190,120,{k:pop(u,.4),r:-.15})});
  panel([[36,770],[1044,830],[1044,1884],[36,1884]],u-.35,{from:[0,400]},()=>{wash('#fff');gtone(0,800,1080,1100,.4,.12);for(let i=0;i<9;i++){line([[i*140-60,1884],[i*140-60,1650-60*(i%3)],[i*140+50,1560-60*(i%3)],[i*140+50,1300]],8,{sm:0,flat:1,stroke:'#bbb'})}
   for(const q of[[150,1130,1],[930,1180,1.2],[190,1360,.8],[900,1390,.8]])G(q[0],q[1],q[2],0,()=>{ink(rr(-70,-60,140,120,8),{fill:'#fff',tone:.5,lw:9});for(let i=-2;i<3;i++){line([[i*26,-60],[i*26,-84]],7,{flat:1,sm:0});line([[i*26,60],[i*26,84]],7,{flat:1,sm:0})}});
   ink(ell(540,1120,300),{fill:'#fff',lw:26});c.save();c.beginPath();c.arc(540,1120,286,0,7);c.clip();rays(540,1120,18,'#eee',t*.3);chip(540,1110,1.45*pop(u,.55,.35),'happy',{talk:u<2,hands:[[-140,50],[142,-70+24*Math.sin(t*14)]]});c.restore();line([[750,1332],[850,1440],[930,1540]],58,{flat:1});line([[752,1334],[850,1438],[928,1536]],30,{flat:1,stroke:'#fff'});
   label(L('メモリ','MEMORY'),540,1344,84,{k:pop(u,d*.7),bg:'#fff',r:-.04});bubble(230,960,['ボクです'],["It's me!"],{k:pop(u,.95),n:54,tail:[420,1060]})})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[0,-400]},()=>{gtone(0,36,1080,1000,.62,.08,INK,24);city(1330,560,3);rays(540,800,26,'rgba(255,255,255,.55)',t*.1);ground(1330,.18);
   const z=1.12+.05*u;robot(560,850+8*Math.sin(t*3),z,'smug',{open:1,hands:[[-330,120+20*Math.sin(t*5)],[330,90]]});
   G(935,900,.62,0,()=>{for(let i=0;i<3;i++)bills(0,-i*70,1,3)});
   for(let i=0;i<11;i++){const k=((t*.55+i/11)%1),a=i*2.4,x0=540+Math.cos(a)*760,y0=1200+Math.sin(a)*420;const e=k*k;chip(lerp(x0,560,e),lerp(y0,745,e)-Math.sin(k*3.14)*160,lerp(.62,.12,e),'shock',{r:t*4+i,bare:k>.8,hands:[[-130,-90],[130,-90]]})}
   sfx('ゴゴゴゴ','VROOOM',300,200,170,{k:pop(u,.1),r:-.08,max:520});bubble(860,240,['もっと','くれ！'],['MORE!','MORE!'],{k:pop(u,.8),n:66,tail:[700,480]});label(L('AI用の巨大な施設','AI DATA CENTER'),540,1290,58,{k:pop(u,.4),max:700})})},
 (u,d)=>{panel(box(36,36,1008,620,0,50),u,{from:[-300,0]},()=>{gtone(0,36,1080,700,.02,.35);factory(330,430,1.05,'happy',{look:1});limb([540,470],[700,420],{hand:1,hr:26,lw:18});bubble(820,230,['AIさん','お先に','どうぞ'],['AI first,','please!'],{k:pop(u,.35),n:58,tail:[520,380]})});
  panel([[36,680],[1044,730],[1044,1230],[36,1190]],u-.15,{from:[400,0]},()=>{rays(860,940,20,'#eee',t*.2);belt(-20,1110,820,260);for(let i=0;i<7;i++){const x=((i*150+t*260)%1050)-100;if(x<760)chip(x,1010,.72,'ok',{bare:1,nob:1})}robot(880,1040,.62,'happy',{open:1,hands:[[-300,40],[300,-60+30*Math.sin(t*12)]]});label(L('AI用','FOR AI'),190,790,60,{bg:'#fff'});for(let i=0;i<4;i++)G(560+i*60,800+10*Math.sin(t*8+i),.8,0,()=>txt(L('¥','$'),0,0,90,{f:'d',col:ACC,st:'#fff',sw:16}))});
  panel([[36,1220],[1044,1262],[1044,1884],[36,1884]],u-.3,{from:[0,300]},()=>{gtone(0,1240,1080,420,.3,.05);belt(-20,1600,1100,60);const x=120+u*70;chip(x,1322,.6,'sad',{bare:1});label(L('ゲーム・スマホ用','FOR CONSOLES & PHONES'),660,1325,50,{bg:'#fff',max:560});belt(-20,1396,1100,60)})},
 (u,d)=>{const f=u>d*.62;panel(box(36,36,1008,600,0,-40),u,{from:[300,0]},()=>{gtone(0,36,1080,640,.02,.3);ground(560,.2);pad(250,420,1,'sad',{legs:1});phone(560,385,.95,'sad',{legs:1});pc(850,395,.86,'sad',{legs:1});ink(ell(560,170,150,70),{fill:'#fff',lw:0});for(let i=0;i<3;i++)G(250+i*310,170,1,0,()=>{c.setLineDash([16,12]);c.strokeStyle=INK;c.lineWidth=7;c.strokeRect(-56,-56,112,112);c.setLineDash([]);txt('?',0,6,80)})});
  panel([[36,650],[1044,610],[1044,1884],[36,1884]],u-(f?0:.25),{from:[0,400]},()=>{focus(540,1000,330,{n:f?140:70,k:f?1.2:.7});const j=f?14:5,sx=Math.sin(t*(f?22:9))*j;ground(1330,.2);dust(540,1290,1.6+.2*Math.sin(t*9));
   pad(225+sx,1110,1.12,'strain',{r:-.28,legs:1,nob:1});phone(870+sx,1160,1.05,'strain',{r:.25,legs:1,nob:1});pc(540+sx,1210,.8,'strain',{legs:1,nob:1});limb([340+sx,1040],[455+sx,950],{hand:1,hr:24,lw:18});limb([790+sx,1070],[640+sx,945],{hand:1,hr:24,lw:18});limb([540+sx,1110],[545+sx,1030],{hand:1,hr:24,lw:18});
   chip(545+sx*1.6,915,.95,'cry',{bare:1,r:Math.sin(t*20)*.09});sfx('グイグイ','GRRR!',330,790,125,{k:pop(u,d*.35),r:-.12});bubble(850,810,['よこせ！'],['MINE!'],{k:pop(u,d*.66),n:54,kind:'burst'})})},
 (u,d)=>{panel(box(36,36,1008,820,0,50),u,{from:[0,-300]},()=>{gtone(0,36,1080,840,.3,.02);line([[0,690],[1080,690]],12,{sm:0,flat:1});ink(rr(0,696,1080,200),{fill:'#fff',tone:.35,lw:0});[[pad,200,560,.9],[phone,540,530,.98],[pc,860,560,.82]].forEach((q,i)=>{const k=pop(u,.45+i*.32);q[0](q[1],q[2],q[3],k>0?'shock':'ok');if(k>0)G(q[1],270,k,0,()=>{arrow(0,8*Math.sin(t*8+i),1.35,-1.5708);})})});
  panel([[36,880],[1044,930],[1044,1884],[36,1884]],u-.25,{from:[0,300]},()=>{gtone(0,900,1080,500,.55,.1);for(let i=0;i<16;i++)line([[40+i*68,900],[40+i*68,980+120*rnd(i)]],5,{sm:0});boy(670,1215,.92,'sad',{look:-1});bubble(230,1160,['AI、','使って','ないのに…'],["But I don't",'even use','AI...'],{k:pop(u,.5),n:L(60,54),tail:[520,1290]})})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[0,400]},()=>{const g=io((u-d*.3)/(d*.5));rays(540,720,24,'#ececec',t*.12);focus(540,720,520,{n:60,k:.8});
   poly([[330,960],[750,960],[800,1160],[280,1160]],{fill:'#fff',tone:.3,lw:12});ink(rr(300,920,480,56,8),{fill:'#fff',lw:12});chip(540,770,1.35,'happy',{hands:[[-140,-60],[140,-60]]});
   tag(560,L(400,400),1+.32*g+.03*Math.sin(t*10)*g,g<.12?A:g<.85?L('↑'.repeat(1+Math.floor(g*5)),'↑'.repeat(1+Math.floor(g*5))):B,{col:g>.2?ACC:INK,r:-.05});
   const n=12;for(let i=0;i<n;i++){const k=pop(u,d*.34+i*.11,.25);if(k<=0&&i>1)continue;const kk=i<2?1:k,x=80+(i*397%1000)*.96,b=i%2,yy=1400-(b?120:0)+18*Math.sin(t*9+i*2);G(x,yy+(1-kk)*300,1,0,()=>{limb([0,260],[nz(i,4)*26,-60],{lw:46});limb([0,260],[nz(i,4)*26,-60],{lw:28});c.save();ink(ell(nz(i,4)*26,-86,38,42),{fill:'#fff',lw:9});for(let q=-1;q<2;q++)ink(rr(nz(i,4)*26+q*22-10,-150,20,54,10),{fill:'#fff',lw:7});c.restore()})}
   poly([[70,70],[1010,70],[990,226],[90,236]],{fill:INK,lw:0});txt(L('値段 ＝ 欲しい人の数','PRICE = HOW MANY WANT IT'),540,150,80,{col:'#fff',max:840});label(L('ビジネス用語：需要と供給','SUPPLY & DEMAND'),540,1215,50,{k:pop(u,d*.6),bg:'#fff'})});note(L('※値上げの理由の一つです','*One of several reasons for the price rise'))}];
}
