const BOSS={hair:'slick',hc:'#2b2230',col:'#35508f',tie:RED};
const WOMAN={hair:'bob',hc:'#7a3f2c',col:'#ef7f9d',wear:'dress',ear:1};
const MAN={hair:'short',hc:'#45352a',col:'#4f9a78',tie:'#e0a020'};
const mic=(x,y,s)=>at(x,y,s,0,()=>{cv([[0,300],[0,120],[-30,20]],14);el(-34,-10,34,46,'#50505c',8,-.3);for(const d of[-12,4])ln([[-62,d-6],[-10,d-16]],3,'#aaa')});
const podium=(x,y,s)=>at(x,y,s,0,()=>{pol([[-260,0],[260,0],[220,500],[-220,500]],'#a4683a',9);pol([[-290,-34],[290,-34],[290,16],[-290,16]],'#c98950',9);gem(0,190,1.1)});
const bill=(x,y,r,s)=>at(x,y,s,r,()=>{const f=Math.sin(T*16+x)*.5;for(const d of[-1,1])P(()=>{c.moveTo(d*50,-10);c.quadraticCurveTo(d*120,-70-f*50,d*150,-20-f*60);c.quadraticCurveTo(d*110,0,d*50,14)},'#fff',7);box(-74,-40,148,80,'#9bd6a4',7,6);el(0,0,24,24,'#fff',5);plain('£',0,2,36)});
function shop(x,y,s,o={}){at(x,y,s,0,()=>{box(-330,-360,660,700,o.wall||'#f6c85f',9);for(const d of[-1,1]){box(d*190-95,-80,190,290,o.dark?'#47405a':'#dff5ff',8);if(!o.dark)gem(d*190,80,1)}box(-70,-60,140,400,o.dark?'#2f2a3c':'#8b5a3c',8);el(46,150,10,10,YEL,5);
 for(let i=0;i<8;i++){const a=-352+i*88;P(()=>{c.moveTo(a,-170);c.lineTo(a+88,-170);c.lineTo(a+88,-100);c.arc(a+44,-100,44,0,Math.PI);c.closePath()},i%2?'#fff':RED,7)}
 if(!o.nosign){box(-250,-330,500,140,'#fff',9,14);plain(o.name||'安い宝石店',0,-256,82,INK,{f:'Dela'})}})}
function shutter(x,y,w,h,k){if(k<=0)return;box(x,y,w,h*k,'#b9bcc9',8);for(let j=0;j<h*k-10;j+=34)ln([[x,y+j],[x+w,y+j]],4,'#7a7d8c')}
function paper(x,y,s,r){at(x,y,s,r,()=>{pol([[-330,-430],[330,-430],[345,440],[-340,430]],'#f4efdf',10);plain('大ニュース',0,-350,96,INK,{f:'Dela'});ln([[-300,-285],[300,-285]],8);box(-300,-262,600,360,'#d9d3c0',7);c.save();c.beginPath();c.rect(-296,-258,592,352);c.clip();c.fillStyle=tone('#a79f88',20,5);c.fillRect(-300,-262,600,360);chara(0,-90,1.05,{...BOSS,f:{e:'laugh',b:'up',m:'open'}});c.restore();plain('「商品はガラクタ」',0,160,62,RED,{f:'Dela'});for(let i=0;i<6;i++)ln([[-300,225+i*34],[i%3==2?120:300,225+i*34]],7,'#9a937f')})}
const sand=(x,y,s,r=0)=>at(x,y,s,r,()=>{ // 力こぶのエビサンド
 limb([[-150,40],[-250,70],[-240,-50]],44,'#f7dca8');el(-244,24,34,44,'#f7dca8',7);hand(-238,-84,40,{skin:'#f7dca8'});
 limb([[150,40],[250,70],[240,-50]],44,'#f7dca8');el(244,24,34,44,'#f7dca8',7);hand(238,-84,40,{skin:'#f7dca8'});
 P(()=>{c.moveTo(-190,126);c.lineTo(190,126);c.lineTo(190,170);c.quadraticCurveTo(0,190,-190,170);c.closePath()},'#f2cf90',9);
 P(()=>{c.moveTo(-206,130);for(let i=0;i<8;i++)c.quadraticCurveTo(-206+i*52+26,170,-206+(i+1)*52,126);c.lineTo(190,96);c.lineTo(-190,96);c.closePath()},'#7ecb57',7);
 for(const d of[-110,0,110])P(()=>{c.moveTo(d-54,106);c.bezierCurveTo(d-60,40,d+60,40,d+54,106);c.closePath()},'#ff9d7a',7);
 P(()=>{c.moveTo(-190,84);c.lineTo(0,-190);c.lineTo(190,84);c.quadraticCurveTo(0,104,-190,84)},'#fbe6b8',9);
 at(0,14,.72,0,()=>{eye(-40,'angry');eye(40,'angry');brow(-40,'angry');brow(40,'angry');mouth('grin')})});
function hall(){ // 講演会場
 fillAll('#3a2550');c.fillStyle=tone('#54386f',26,7);c.fillRect(0,0,X,Y);pol([[250,-50],[830,-50],[980,900],[100,900]],'#ffe98a',0);for(const d of[0,1])for(let i=0;i<4;i++){const x=d?X-60-i*56:60+i*56;P(()=>{c.moveTo(x-40,0);c.quadraticCurveTo(x-10,500,x-36,900);c.lineTo(x+40,900);c.quadraticCurveTo(x+14,400,x+40,0)},i%2?'#c02a42':'#e0405a',7)}}
function crowd(y,f,n=5,s=.9,hop=0){const k=[MAN,WOMAN,{...MAN,hair:'bald',hc:'#999',must:'#aaa',col:'#8a6fb0'},{...WOMAN,hc:'#e0b040',col:'#58a8d8'},{...MAN,hc:'#a85a2a',col:'#c96a4a'},{...WOMAN,hair:'bun',hc:'#333',col:'#7bbf6a'}];for(let i=0;i<n;i++)chara(X*(i+.5)/n,y-hop*Math.abs(Math.sin(T*11+i*1.7)),s,{...k[i%6],f:f(i),tilt:hop?Math.sin(T*9+i)*.09:0})}
function hook(t,smirk){burst(540,820,22,'#ffcf3f','#ffb81f',t*.15);focus(540,860,470,620,80);
 const hit=at_(0,2)+1.1,dn=!smirk&&t>hit;
 chara(540,760+(dn?10:0),2.05,{...BOSS,tilt:dn?0:osc(1.2)*.04,f:dn?{e:'shock',b:'sad',m:'jaw',sweat:2,blue:1}:{e:'smug',b:'smug',m:'grin'},arms:dn?[{a:[[-150,230],[-220,200],[-165,60]],p:'open',r:-.2},{a:[[150,230],[220,200],[165,60]],p:'open',r:.2}]:[{a:[[150,230],[250,330],[210,170]],p:'point',r:.1+osc(2)*.12}]});
 if(!dn)spark(760,720,60,'#fff');podium(540,1390,1.25);mic(420,1180,1.05)}
function draw(t){
 const s1=at_(1)-.18,s2=at_(2)-.18,s2b=at_(2,2)-.08,s3=at_(3)-.15,s4=at_(4)-.15,s4b=at_(4,2)-.12,s4c=at_(4,3)-.1,s5=at_(5)-.15,s5b=at_(5,1)-.1,s5c=at_(5,2)-.1,s6=at_(6)-.15,s7=END-.75;
 if(t<s1){ // 冒頭
  const h=at_(0,2)+1.1,[a,b]=shake(t,h);c.translate(a,b);hook(t);
  big('この冗談、',540,170,150,'#fff',{r:-.04});
  if(t<h)big('1000億円',540,360,176,RED,{r:-.04,c1:'#fff',k:1+.03*osc(2)});
  else{const k=(t-h)/1.1;for(let i=0;i<9;i++){const q=i/9*TAU;bill(540+Math.cos(q)*(430+k*620),560+Math.sin(q)*(150+k*520)-k*60,Math.sin(q)*.4,1)}if(k<.25)puff(540,370,260*(1+k));sfx('パッ',540,360,260,YEL,-.1,pop(t,h,.2))}
  note('※約5億ポンド。当時の為替で計算した目安')}
 else if(t<s2){
  panel([[24,24],[1056,24],[1056,880],[24,1000]],()=>{fillAll('#bfe6ff');grad('#8fd0f7',0,520,26);c.fillStyle='#d9d2c4';c.fillRect(0,800,X,300);
   at(890,330,1,0,()=>{box(-56,-200,112,800,'#d2ab6a',8);pol([[-70,-200],[70,-200],[0,-320]],'#7c8a5a',8);el(0,-120,42,42,'#fff',8);ln([[0,-120],[0,-150]],7);ln([[0,-120],[22,-108]],7)});
   shop(470,560,1);label('1991年 イギリス',290,110,62,{bg:YEL,at:s1+.1})},{at:s1,from:[0,-300]});
  teaser({p:[[24,1030],[1056,910],[1056,1896],[24,1896]],until:at_(1,1)-.1,at:s1},540,1180,1.5);
  panel([[24,1030],[1056,910],[1056,1896],[24,1896]],()=>{fillAll('#ffe27a');focus(540,1400,420,420,60,'#ffffff',2);for(let i=0;i<14;i++){const u=(i*.0714+t*.35)%1;gem((i*197)%1000+40,880+u*1100,.6,{r:Math.sin(t*4+i)*.4,col:['#7fe0ff','#ff9db8','#b7f08a'][i%3]})}
   crowd(1240,i=>({e:i%2?'laugh':'shine',b:'up',m:'open',blush:1}),4,1.0,26);label('大人気！',210,1085,72,{bg:RED,col:'#fff',r:-.1,at:at_(1,1)+.5});label('安い！',880,1030,72,{bg:'#fff',r:.1,at:at_(1,2)})},{at:at_(1,1)-.1,from:[0,500]})}
 else if(t<s2b){ // 講演
  panel(R(24,24,1032,1872),()=>{hall();at(540,620,1+.05*ez(t,s2,2),0,()=>{chara(0,-130,.95,{...BOSS,f:{e:'smug',b:'smug',m:'talk'},arms:[{a:[[150,230],[240,260],[250,110]],p:'open',r:.3}]});podium(0,190,.66);mic(-80,90,.55)});c.fillStyle='#3a2550';c.fillRect(0,960,X,1000);
   for(let r=0;r<3;r++)for(let i=0;i<6+r;i++)r==2&&i==0&&box(0,1560,X,400,'#1d1329',0),shadowman((i+.5)*X/(6+r)+(r%2)*20,960+r*210,.85+r*.18,['#4b3566','#352449','#1d1329'][r]);label('講演で…',210,110,62,{bg:'#fff',at:s2});bubble(800,300,270,420,['なぜ','こんなに','安い？'],62,{at:at_(2,1)-.05,tail:[-60,560]})},{at:s2})}
 else if(t<s3){const[a,b]=shake(t,s2b+.1,.5,26);c.translate(a,b);
  panel(R(24,24,1032,1872),()=>{burst(540,900,24,'#ff6a5a','#ff8a6a',0);focus(540,880,430,560,110,INK,1.2);chara(480,930,2.0,{...BOSS,tilt:-.1+Math.sin(t*20)*.03,f:{e:'laugh',b:'up',m:'open',blush:1},arms:[{a:[[150,230],[270,330],[230,120]],p:'open',r:.2+Math.sin(t*14)*.15}]});mic(250,1290,1.1);
   bubble(790,380,380,640,['ガラクタ','だからです！'],92,{at:s2b,spike:1,f:'Dela',col:RED});sfx('ワハハ',270,290,125,YEL,-.2,pop(t,s2b+.45))});note('※実際のもっと荒い言葉を、やわらげて訳しています')}
 else if(t<s4){ // 対決
  const v=at_(3,2)-.1,[a,b]=shake(t,v,.4);c.translate(a,b);
  panel([[24,24],[1056,24],[1056,640],[24,860]],()=>{fillAll('#bfd6ff');c.fillStyle=tone('#9dbcf2',26,7);c.fillRect(0,0,X,900);const br=t>v;
   if(br){focus(600,380,330,260,60);at(480,400,2.1,-.35,()=>{c.beginPath();c.rect(-200,-200,196,400);c.clip();gem(0,0,1,{face:'sad'})});at(680,440,2.1,.45,()=>{c.beginPath();c.rect(4,-200,196,400);c.clip();gem(0,0,1,{face:'sad'})});sfx('パキッ',820,190,150,'#4a8cff',.1,pop(t,v))}else gem(560+osc(7)*4,410,2.3,{face:'smile'});
   label('イヤリング',230,110,62,{at:s3})},{at:s3,from:[-500,0]});
  teaser({p:[[24,890],[1056,670],[1056,1896],[24,1896]],until:at_(3,1)+.25,at:s3},540,1080,1.5);
  panel([[24,890],[1056,670],[1056,1896],[24,1896]],()=>{burst(540,1150,20,'#ffd76a','#ffc03a',t*.3);sand(540,1060+Math.abs(osc(2))*-20,1.45+.12*pop(t,v));label('エビサンド',840,800,62,{at:at_(3,2)-.3});if(t>v+.2){spark(220,960,60);spark(880,960,50)}sfx('長持ち！',560,1680,130,YEL,-.06,pop(t,v+.5))},{at:at_(3,1)+.25,from:[500,0]})}
 else if(t<s4b){ // 大笑い
  panel(R(24,24,1032,1872),()=>{burst(540,1000,26,'#ffe15a','#ffd02a',t*.2);crowd(560,()=>({e:'laugh',b:'up',m:'open',tear:0}),4,1.0,40);crowd(980,i=>({e:'laugh',b:'up',m:'open',blush:1}),3,1.45,50);
   for(const[i,a]of[[440,-.08],[640,.05]].entries())sfx('ワハハハ',a[0],150+i*150,150,i?'#fff':RED,a[1]+Math.sin(t*12+i)*.03,pop(t,s4+.1+i*.25))},{at:s4})}
 else if(t<s4c){const k=ez(t,s4b,.45);panel(R(24,24,1032,1872),()=>{fillAll('#39324a');focus(540,760,420,560,100,'#fff',1);paper(540,760,.2+1.15*k,(1-k)*9-.06)})}
 else if(t<s5){const k=t-s4c,an=k>.62,[a,b]=shake(t,s4c,.3);c.translate(a,b);
  panel(R(24,24,1032,1872),()=>{if(an){burst(540,800,24,'#c02a42','#a01c36',t*.1);focus(540,800,430,580,90)}else{fillAll('#5d6c93');grad('#39456b',0,1100,30);focus(540,820,440,600,60,'#fff',.8)}
   chara(540,800,2.25,{...WOMAN,f:an?{e:'angry',b:'angry',m:'teeth',vein:1}:{e:'white',b:'sad',m:'wavy',blue:1,sweat:1},tilt:an?Math.sin(t*50)*.02:0,arms:an?[{a:[[-150,250],[-230,330],[-180,210]],r:0},{a:[[150,250],[230,330],[180,210]],r:0}]:[]});
   an?sfx('ムカッ！',420,210,180,YEL,-.14,pop(t,s4c+.62)):sfx('ガーン',540,200,230,'#9fc4ff',-.06,pop(t,s4c))})}
 else if(t<s6){ // 店、クビ、名前
  const sh=cl((t-s5-.55)/.5);
  teaser({p:[[24,620],[1056,550],[1056,990],[24,930]],until:s5b,at:s5},330,760,.9);teaser({p:[[24,960],[1056,1020],[1056,1896],[24,1896]],until:s5c,at:s5},540,1200,1.1);
  panel([[24,24],[1056,24],[1056,520],[24,590]],()=>{fillAll('#a9b0c6');c.fillStyle=tone('#8c94b0',24,6);c.fillRect(0,0,X,800);shop(300,380,.7,{dark:1,wall:'#c9b27a'});shutter(65,310,470,310,sh);for(let i=0;i<4;i++){const u=((t-s5)*.5+i*.27)%1;at(690+u*420,480-i*22-Math.abs(Math.sin(u*14))*16,.42,0,()=>shadowman(0,0,1,'#565d7a'))}
   sfx(sh>.1?'ガラガラッ':'シーン…',790,170,92,'#fff',-.06,pop(t,sh>.1?s5+.6:s5+.1))},{at:s5,from:[0,-400]});
  panel([[24,620],[1056,550],[1056,990],[24,930]],()=>{fillAll('#4b4f78');grad('#2e3157',540,1000,26);focus(330,760,300,230,50,'#fff',.8);chara(330,760,1.0,{...BOSS,hc:'#5a5566',f:{e:'cry',b:'sad',m:'wavy',sweat:2,tear:1}});stamp('クビ',770,765,150,at_(5,1)+.45)},{at:s5b,from:[600,0]});
  panel([[24,960],[1056,1020],[1056,1896],[24,1896]],()=>{fillAll('#ffe9b8');c.fillStyle=tone('#ffd98a',26,7);c.fillRect(0,900,X,1000);const k=cl((t-at_(5,3)+.05)/.35),sw=k>.5;at(540,1210,[1,Math.abs(Math.cos(k*Math.PI))||.01],0,()=>{box(-360,-95,720,190,sw?'#dff5ff':'#fff',12,20);plain(sw?'新しい名前':'前の名前',0,4,112,sw?'#1b62c9':'#888',{f:'Dela'});if(!sw)ln([[-300,0],[300,0]],14,RED)})},{at:s5c,from:[0,500]})}
 else if(t<s7){const k2=at_(6,1)-.05;
  panel([[24,24],[1056,24],[1056,720],[24,860]],()=>{burst(360,420,20,'#ffcf3f','#ffb81f',0);chara(300,390,1.3,{...BOSS,f:{e:'laugh',b:'up',m:'open'},tilt:Math.sin(t*12)*.05,arms:[{a:[[140,240],[230,300],[300,240]],p:'point'}]});gem(850,400,1.7,{face:'sad'});label('自分の商品',810,110,62,{at:s6+.2});sfx('プッ',640,250,110,RED,-.1,pop(t,s6+.3))},{at:s6,from:[-500,0]});
  teaser({p:[[24,890],[1056,750],[1056,1896],[24,1896]],until:k2,at:s6},540,1120,1.5);
  panel([[24,890],[1056,750],[1056,1896],[24,1896]],()=>{fillAll('#7f93c4');grad('#51639a',760,1900,30);chara(600,1060,1.5,{...WOMAN,tilt:.08,f:{e:'cry',b:'sad',m:'frown',tear:t>k2+.7}});label('買ってくれた人',270,940,62,{bg:YEL,at:k2+.1});const g=cl((t-k2-.2)/.3);if(g>0)at(880,850,1.1*g,1.9,()=>pol([[-70,-34],[30,-34],[30,-74],[110,0],[30,74],[30,34],[-70,34]],RED,9))},{at:k2,from:[500,0]})}
 else{hook(t,1);big('この冗談、',540,170,150,'#fff',{r:-.04});big('1000億円',540,360,176,RED,{r:-.04,c1:'#fff',k:1+.03*osc(2)})}
}
const CAPS=[[at_(0,0),['この社長、']],[at_(0,1),['[冗談]ひとつで、']],[at_(0,2),['会社の価値を','[1000億円]も消した']],[at_(1,0),['1991年、']],[at_(1,1),['[イギリス]で大人気']],[at_(1,2),['[安い宝石店]の社長']],[at_(2,0),['講演で、']],[at_(2,1),['商品が[安い理由]は…']],[at_(2,2),['「[ガラクタ]だから」']],[at_(3,0),['さらに、']],[at_(3,1),['「イヤリングより']],[at_(3,2),['[エビサンド]のほうが','長持ちする」']],[at_(4,0),['会場は[大笑い]']],[at_(4,2),['でも、ニュースを見た','[お客さん]は…']],[at_(4,3),['[笑えなかった]']],[at_(5,0),['店から[客が離れ]、']],[at_(5,1),['社長は[クビ]']],[at_(5,2),['会社は[名前]まで','変えました']],[at_(6,0),['[商品]を笑うと、']],[at_(6,1),['[買ってくれた人]まで','笑うことになる']]];
