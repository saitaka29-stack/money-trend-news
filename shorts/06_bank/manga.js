// 銀行：なぜ預けるだけでお金がもらえるの？
function main(){ACC='#FFC400';ON='#111';
CAP=LANG=='ja'?[
 [[0,'大手銀行の[預金金利]が'],[.45,'およそ[34年ぶり]の','高さになります']],
 [[0,'その数字は…'],[.5,'[0.6パーセント]']],
 [[0,'[100万円]を','1年預けると'],[.45,'税金を引く前で','[6000円]です']],
 [[0,'でも、なぜ銀行は'],[.38,'[預けただけ]で','[お金をくれる]の？']],
 [[0,'預かったお金を','[会社や家を買う人]に'],[.6,'[もっと高い金利]で','貸しています']],
 [[0,'[その差]が'],[.35,'銀行の[もうけ]に','なります']],
 [[0,'[預金]は、銀行にとって'],[.5,'[大切な仕入れ]','なんです']]]:[
 [[0,"Japan's [biggest banks]"],[.36,'are about to pay their','[best savings rate]'],[.76,'in [34 years]']],
 [[0,'The number?'],[.38,'[0.6 percent]']],
 [[0,"Save [$10,000]"],[.42,'and you earn','[$60 a year]'],[.78,'before tax']],
 [[0,'But why would a bank','[pay you] at all?']],
 [[0,'It lends money to','[businesses] and','[home buyers]'],[.62,'at a [higher rate]']],
 [[0,'[The gap]'],[.4,'is how it','[makes money]']],
 [[0,'To a bank,'],[.36,'your savings','are its [supplies]']]];
ev(0,.02,'thud');ev(0,.5,'tada');ev(1,T.dur[1]*.48,'thud');ev(1,T.dur[1]*.48+.3,'ng');ev(2,0,'whoosh');ev(2,.4,'pop');for(let k=0;k<6;k++)ev(2,T.dur[2]*.5+k*.12,'pop');ev(2,T.dur[2]*.75,'ok');ev(3,0,'whoosh');ev(3,.6,'pop');ev(4,0,'whoosh');for(let k=0;k<8;k++)ev(4,.3+k*.3,'tick');ev(4,T.dur[4]*.62,'ok');ev(5,.2,'whoosh');ev(5,T.dur[5]*.4,'tada');ev(6,0,'whoosh');for(let k=0;k<5;k++)ev(6,.3+k*.18,'pop');ev(6,T.dur[6]*.7,'ok');
SC=[
 (u,d)=>{panel([[36,36],[1044,36],[1044,870],[36,980]],u,{pre:1},()=>{rays(540,560,26,'#ffe58a',t*.15);focus(540,560,440,{n:60,k:.7});bank(400,600,1.02,'happy',{hands:[[-270,-60],[290,-70+14*Math.sin(t*8)]]});passbook(810,570,.78+.03*Math.sin(t*6),{r:.14});for(const q of[[680,400,40],[950,400,52],[960,720,36],[120,400,40]])spark(...q)});
  poly([[60,60],[1020,60],[1000,226],[60,232]],{fill:INK,lw:0});txt(L('銀行の利息が','JAPAN BANK SAVINGS RATE'),530,102,60,{col:'#fff',max:880});txt(L('34年ぶりの高さ!!','HIGHEST IN 34 YEARS!!'),530,182,90,{col:ACC,max:890});
  panel([[36,1010],[1044,900],[1044,1884],[36,1884]],u,{pre:1},()=>{gtone(0,900,1080,600,.02,.25);boy(620,1240,.96,'spark',{talk:1,look:-1});for(const q of[[330,1080,36],[930,1080,50],[960,1330,30]])spark(...q);bubble(200,1230,['お金持ち','かも!?'],["I'll be",'rich?!'],{k:pop(u,.5),n:L(64,68),tail:[460,1330]})})},
 (u,d)=>{const h=u>d*.48;panel(box(36,36,1008,730,0,-60),u,{from:[0,-200]},()=>{h?focus(540,400,300,{n:80,k:.8}):gtone(0,36,1080,740,.45,.1);const o=io((u-d*.3)/.3);G(540,440,1.12,0,()=>{if(o>.05)poly([[0,-190],[330*o+6,-220],[330*o+6,170],[0,200]],{fill:'#fff',lw:12});if(o>.05)poly([[0,-190],[-330*o-6,-220],[-330*o-6,170],[0,200]],{fill:'#fff',lw:12});if(o>.9){for(let i=0;i<5;i++)line([[-280,-120+i*60],[-50,-108+i*60]],5,{sm:0,flat:1});for(let i=0;i<5;i++)line([[50,-108+i*60],[280,-120+i*60]],5,{sm:0,flat:1})}if(o<.5)passbook(0,0,1.2*(1-o))});if(h)G(540,440,pop(u,d*.48,.2),-.05,()=>{txt('0.6%',0,0,250,{col:ACC,st:INK,sw:44,f:'d',max:640})})});
  panel([[36,790],[1044,730],[1044,1884],[36,1884]],u,{from:[0,300],pre:h?0:0},()=>{if(!h){gtone(0,740,1080,500,.02,.25);boy(540,1180,1,'spark',{look:0});bubble(200,960,['ドキ','ドキ'],['BA-','DUM'],{k:pop(u,.1),n:60})}else{const k=ez((u-d*.48)/.35);focus(560,1150,430,{n:110});ground(1370,.2);dust(420,1370,1.4);
   G(560,1190+60*k,.82,-1.25*k,()=>{for(const m of[-1,1]){limb([m*70,430],[m*150,640-60*k],{lw:80,bx:m*50});limb([m*70,430],[m*150,640-60*k],{lw:58,bx:m*50});blob([[m*150-60,610-60*k],[m*150+40,600-60*k],[m*150+70,660-60*k],[m*150-60,670-60*k]],{fill:INK,lw:6})}boy(0,0,1,'swirl')});sfx('ズコーッ','THUD!',330,900,190,{k:pop(u,d*.48,.2),r:-.12,max:560})}})},
 (u,d)=>{panel(box(36,36,1008,560,0,50),u,{from:[-300,0]},()=>{gtone(0,36,1080,600,.02,.3);bills(270,310,1,6);label(L('100万円','$10,000'),300,520,80,{bg:'#fff'});calendar(790,330,1.25,L('預ける','SAVE'),L('1年','1 YR'),{r:.04*Math.sin(t*3)});txt('＋',555,330,90,{st:'#fff',sw:20})});
  panel([[36,670],[1044,616],[1044,1884],[36,1884]],u-.2,{from:[0,400]},()=>{rays(540,1050,26,'#ffe58a',t*.12);const g=cl((u-d*.45)/.7);txt(L('利息','INTEREST'),540,745,70,{st:'#fff',sw:16});G(540,890,1+.05*Math.sin(t*8),-.04,()=>txt(g<=0?L('＋？円','+$ ?'):L('＋'+Math.max(1,Math.round(6*g))+',000円','+$'+Math.round(60*g)),0,0,170,{col:ACC,st:INK,sw:32,f:'d',max:880}));for(let i=0;i<6;i++){const k=ez((u-d*.5-i*.12)/.3);if(k>0)coin(160+i*150,1190-(1-k)*600-(i%2)*50,.68,i%2?'happy':'ok',{hands:[[-120,-60],[120,-60]],r:.08*Math.sin(t*7+i)})}label(L('※税引前','*BEFORE TAX'),540,1350,56,{bg:'#fff',k:pop(u,d*.6)})})},
 (u,d)=>{panel(box(36,36,1008,740,0,-60),u,{from:[300,0]},()=>{gtone(0,36,1080,760,.35,.03);bank(380,440,1.05,'happy',{hands:[[-260,130],[330,60]]});coin(790,440,.95,'happy',{r:.1*Math.sin(t*5)});bubble(840,205,['はい、','どうぞ'],['Here,','for you!'],{k:pop(u,.25),n:52,tail:[610,340]})});
  panel([[36,800],[1044,740],[1044,1884],[36,1884]],u-.2,{from:[-300,0]},()=>{for(let i=0;i<9;i++)G(80+(i*311)%940,850+(i*173)%470,1+.12*Math.sin(t*4+i),.3*nz(i,2),()=>txt('?',0,0,130+60*rnd(i),{col:i%3?'#ddd':ACC,f:'d',st:i%3?null:INK,sw:18}));boy(600,1215,1,'doubt',{look:-1});bubble(200,1080,['なんで','くれるの？'],['Why','pay me?'],{k:pop(u,.45),n:62,tail:[430,1230]})})},
 (u,d)=>{panel(box(36,36,1008,660,0,40),u,{from:[-300,0]},()=>{gtone(0,36,1080,700,.02,.28);ground(600,.2);bank(250,390,.85,'ok',{});for(let i=0;i<4;i++){const x=430+((i*170+t*150)%680);coin(x,480,.62,'happy',{hat:1,walk:9,ph:i,hands:[[-120,-40+30*Math.sin(t*9+i)],[120,30]]})}bubble(700,215,['いって','きます！'],['Off to','work!'],{k:pop(u,.3),n:50,tail:[660,400]})});
  panel([[36,756],[1044,718],[1044,1884],[36,1884]],u-.35,{from:[0,400]},()=>{rays(540,1000,24,'#ececec',t*.1);ground(1300,.2);shop(290,1130,1.15,'happy');house(800,1130,1.2,'happy');for(let i=0;i<3;i++)coin(400+i*130,1220,.5,'strain',{hat:1,walk:8,ph:i*2,nob:1});label(L('貸す金利は、もっと高い','LENT AT A HIGHER RATE'),540,810,L(66,60),{k:pop(u,d*.58),bg:ACC,max:900})})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[0,300]},()=>{gtone(0,36,1080,500,.3,.02);ground(1330,.2);const a=ez((u-.05)/.35),b=ez((u-.2)/.4),g=pop(u,d*.36);ink(rr(120,1330-330*a,280,330*a),{fill:'#fff',tone:.3,lw:13});ink(rr(480,1330-820*b,280,820*b),{fill:'#fff',lw:13});
   if(g>0){ink(rr(480,510,280,490*Math.min(1,g)),{fill:ACC,lw:13});c.setLineDash([22,16]);c.strokeStyle=INK;c.lineWidth=8;c.beginPath();c.moveTo(120,1000);c.lineTo(780,1000);c.stroke();c.setLineDash([]);G(620,740,g,0,()=>{txt(L('もうけ','PROFIT'),0,0,L(80,72),{max:240})});line([[800,520],[840,540],[840,730],[870,755],[840,780],[840,970],[800,990]],11,{sm:0,flat:1})}
   label(L('あなたへの利息','PAID TO YOU'),260,930,50,{bg:'#fff',max:300});label(L('貸した利息','EARNED ON LOANS'),620,450,54,{bg:'#fff',max:320});bank(905,1215,.44,'happy');for(let i=0;i<5;i++){const k=(t*.8+i/5)%1;if(g>0)coin(850+i*26-50,380+k*560,.26,'happy',{bare:1,sym:0,r:t*3+i})}
   poly([[70,70],[1010,70],[990,236],[90,246]],{fill:INK,lw:0});txt(L('差が、もうけになる','THE GAP = PROFIT'),540,156,88,{col:'#fff',max:860});note(L('※しくみを簡単にしたイメージです','*Simplified. Bars are not to scale'))})},
 (u,d)=>{panel(box(36,36,1008,1848),u,{from:[0,-300]},()=>{rays(540,640,26,'#ffe58a',t*.12);focus(540,640,560,{n:60,k:.7});ground(1330,.22);bank(540,560,1.45,'happy',{hands:[[-270,130],[270,130]]});
   for(let i=0;i<3;i++){const k=pop(u,.25+i*.18);if(k<=0)continue;G(220+i*320,1180,k,0,()=>{coin(-50,-105,.6,'happy',{bare:1,ph:i});coin(55,-110,.6,'ok',{bare:1,ph:i+1});crate(0,30,1.12,L('仕入れ','SUPPLY'))})}
   bubble(870,L(300,270),['まいど','あり！'],['Thank','you!'],{k:pop(u,d*.6),n:62,tail:[680,490]});label(L('預金 ＝ 銀行の仕入れ',"SAVINGS = A BANK'S SUPPLIES"),500,130,74,{max:860});label(L('ビジネス用語：利ざや','BUSINESS TERM: SPREAD'),540,1365,56,{k:pop(u,d*.7),bg:'#fff'})});note(L('※しくみを簡単にしたイメージです','*Simplified explanation'))}];
}
