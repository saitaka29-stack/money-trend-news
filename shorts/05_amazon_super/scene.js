// Amazonとスーパーの別れ話：場面。S=各文の開始、D=長さ
const S=T.start,D=T.dur,END=T.end,HOME=END-.7;
const at=(i,k)=>S[i]+D[i]*k,PK="#ffc2d1",GR="#5cc46a",SKY="#cfe8ff";
const COL=["#ff6b6b","#5cc46a","#6bb8ff","#ffb02e","#ff9ac0","#9d8bff","#4fd0c0","#ffe066"];
const paper=`<rect width="1080" height="1920" fill="#fff"/>`;
const shut=pts=>`<polygon points="${pts.map(v=>v.join()).join(" ")}" fill="${G1}" stroke="${INK}" stroke-width="15"/><polygon points="${pts.map(v=>v.join()).join(" ")}" fill="url(#t1)"/>`;
const art=(t,s)=>`<g filter="url(#ink${boil(t)})">${s}</g>`;
const yaku=(t,t0,a=16)=>{const k=1-pr(t,t0,.3);return k<=0||t<t0?[0,0]:[Math.sin(t*95)*a*k,Math.cos(t*81)*a*k]};
const petals=(t,n=22,c=PK)=>{const R=rnd(7);let s="";for(let i=0;i<n;i++){const x=R()*1160,y=(R()*2000+t*(120+R()*140))%2000-40,k=.6+R()*.8;s+=g(p("M0 -22C20 -14 20 14 0 22C-20 14 -20 -14 0 -22Z",c,5),x+Math.sin(t*2+i)*30,y,k,t*90*(R()-.5)+i*40)}return s};
const crack=(y)=>p(`M-20 ${y}L150 ${y-60}L230 ${y+40}L400 ${y-50}L500 ${y+50}L660 ${y-40}L760 ${y+44}L920 ${y-50}L1100 ${y+10}`,"none",40)+p(`M-20 ${y}L150 ${y-60}L230 ${y+40}L400 ${y-50}L500 ${y+50}L660 ${y-40}L760 ${y+44}L920 ${y-50}L1100 ${y+10}`,"none",18,WH);
function home(t,intro){                                   // 冒頭＝最後：別れの宣言
 const b=Math.sin(t*4)*8,sh=Math.sin(t*40)*3;
 let s=paper+`<rect width="1080" height="960" fill="${PK}"/>`+rays(540,700,20,1500,"#ffdbe4",t*.1)+`<rect y="940" width="1080" height="980" fill="#3a3550"/><g transform="translate(0 1920) scale(1 -1)"><use href="#grad"/></g>`;
 s+=art(t,crack(960)+g(box({eye:"sad",mouth:"smile",tear:1,A:[[-190,100],[196,-70+Math.sin(t*9)*22]],t}),470,700+b*.5,1.2,-4));
 s+=art(t,[0,1,2,3,4,5,6,7].map(i=>g(bask({c:COL[i],eye:"shock",mouth:"shock",tear:i%3==0}),150+(i%4)*260+sh*(i%2?1:-1),1160+Math.floor(i/4)*190,.86,(i%3-1)*5)).join(""))+petals(t,14);
 s+=g(tx("Amazonが8社と",0,0,112,{o:30,o2:22}),540,190,1,-3)+g(tx("お別れ!?",0,0,190,{c:RED,o:34,o2:26}),540,385,1+.025*Math.sin(t*8),-3);
 if(t>.35||intro)s+=g(bubble(190,92,-120,130)+tx("今までありがとう",0,2,41,{f:"Round"}),845,590,intro?1:pop(t,.35));
 if(t>at(0,.5)&&!intro)s+=sfx("ガーン!!",800,1010,120,slam(t,at(0,.5)),-8);
 return s}
function s1(t){                                           // 出会いの回想 → なぜ？
 const q=at(1,.62);let o=paper+shut([[40,950],[1040,830],[1040,1900],[40,1900]]);
 o+=panel([[40,60],[1040,60],[1040,790],[40,910]],`<rect width="1080" height="960" fill="${PK}"/><rect width="1080" height="960" fill="url(#t1)" opacity=".12"/>`+rays(540,520,16,1200,"#ffdbe4",t*.2)+art(t,g(heart(300,WH,10),540,470,1+.03*Math.sin(t*8))+g(box({eye:"happy",mouth:"open",A:[[-180,60],[190,60]],t}),330,560,1.02,4)+g(bask({c:COL[0],eye:"love",mouth:"open",item:0,A:[[-180,46],[170,10]],t}),750,580,1.12,-4))+petals(t,12,WH)+sfx("7年前…",330,190,130,pop(t,S[1]),-6)+g(tx("2019年 出会い",0,0,56,{o:20,o2:12}),790,250,1,4),t,S[1]-.1,{dir:[-1100,0]});
 o+=panel([[40,950],[1040,830],[1040,1900],[40,1900]],`<use href="#grad" transform="translate(0 830)"/>`+art(t,g(p("M-20 60L-44 6L0 -30L-30 -84C-130 -200 -290 -60 -190 70C-150 130 -60 190 -10 236L24 160L-26 110Z",RED,10),410-pr(t,q,.3)*50,1190,1,-10)+g(p("M20 60L-4 6L40 -30L10 -84C110 -200 290 -60 190 70C150 130 60 190 -10 236L24 160L-26 110Z",RED,10),620+pr(t,q,.3)*50,1190,1,10))+sfx("なぜ!?",540,1010,200,slam(t,q),-6,RED),t,q-.12,{dir:[0,1100]});
 return o}
function s2(t){                                           // 今まで：借りた売り場
 const c=at(2,.5);let o=`<rect width="1080" height="1920" fill="${SKY}"/><rect y="1240" width="1080" height="680" fill="${G1}"/><rect y="1240" width="1080" height="680" fill="url(#t1)" opacity=".5"/>`;
 o+=art(t,g(box({eye:"happy",mouth:"smile",A:[[-150,150],[150,150]],t}),540,375,1.05)+g(stall(940,560,"Amazonの売り場"),540,690)+re(80,1110,920,150,"#e8c79a",11));
 o+=art(t,[0,1,2].map(i=>{const k=eo(pr(t,S[2]+.15+i*.18,.35));return g(bask({c:COL[i],item:i,eye:"happy",mouth:"open",t:t+i*.4,A:[[-160,-20+Math.sin(t*8+i)*14],[160,-20-Math.sin(t*8+i)*14]]}),250+i*290,lerp(1900,1010,k)+Math.sin(t*7+i*2)*5,.98)}).join("")+re(80,1130,920,130,"#e8c79a",11))+tx("スーパーの商品",540,1196,72);
 if(t>c)o+=art(t,[0,1,2,3,4].map(i=>{const u=((t-c)*.75+i*.2)%1;return g(coin(44),850+Math.sin(u*5+i)*30-u*150,lerp(980,400,u),1-.35*u,u*200)}).join(""))+sfx("チャリン♪",850,190,80,pop(t,c),8);
 o+=g(re(-160,-56,320,112,RED,11,14)+tx("今まで",0,2,76,{c:WH}),225,140,pop(t,S[2]),-5);
 return o}
function s3(t){                                           // これから：自前
 const a=at(3,.3),b=at(3,.62);let o=paper+shut([[40,560],[1040,470],[1040,1010],[40,1100]])+shut([[40,1140],[1040,1050],[1040,1900],[40,1900]]);
 const [dx,dy]=yaku(t,b+.1);
 o+=panel([[40,60],[1040,60],[1040,430],[40,520]],`<rect width="1080" height="560" fill="${YEL}"/>`+focus(t,300,330,.65)+art(t,g(box({eye:"smug",mouth:"smile",A:[[-190,-10],[190,-10]],t}),285,335,.95,-3))+g(tx("これからは",0,0,72,{o:22,o2:14}),745,180,1,-4)+g(tx("全部自分で!",0,0,88,{c:RED,o:26,o2:16}),735,320,slam(t,S[3]+.35),-4),t,S[3]-.1,{dir:[0,-600]});
 const vx=lerp(-500,0,eo(pr(t,a,.7)));
 o+=panel([[40,560],[1040,470],[1040,1010],[40,1100]],speed(t,90).replace("translate(0 0)","translate(1100 480)")+art(t,g([0,1,2,3].map(i=>g(FR[i](),-250+i*78,-40,1.25,(i-1.5)*6)).join("")+re(-310,-50,370,170,KR,11)+p("M70 -80L180 -80L240 10L240 120L70 120Z",WH,11)+p("M100 -50L168 -50L206 8L100 8Z",SKY,8)+[-210,150].map(x=>ci(x,130,50,INK,0)+ci(x,130,22,WH,0)).join("")+g(face({eye:"smug",mouth:"smile",d:40}),-125,24),470+vx,830+Math.sin(t*30)*4,1.15))+sfx("仕入れる!",800,600,100,slam(t,a+.15),-6),t,a,{dir:[-1100,0]});
 o+=panel([[40,1140],[1040,1050],[1040,1900],[40,1900]],`<rect y="1040" width="1080" height="880" fill="${PK}"/>`+focus(t,480,1330,.85)+art(t,g(stall(560,300,"自分の店"),345,1275,.8)+g(box({eye:"happy",mouth:"open",A:[[-180,-60],[180,-60]],t}),800,1340,.82,3))+sfx("売る!",800,1140,130,slam(t,b+.1),-6,RED),t,b,{dir:[1100,0]});
 return g(o,dx,dy)}
function s4(t){                                           // 手数料 < 商品の利益
 const k=eo(pr(t,at(4,.3),.45)),r=lerp(-7,11,k),[dx,dy]=yaku(t,at(4,.3)+.35);
 let o=paper+`<rect width="1080" height="1920" fill="${YEL}"/>`+rays(540,820,20,1800,"#ffe45c",t*.15)+focus(t,540,860,1.2);
 const R=r*Math.PI/180,L=330,px=[-1,1].map(e=>[540+e*L*Math.cos(R),640+e*L*Math.sin(R)]);
 const pan=(x,y,s)=>p(`M${x} ${y}L${x-120} ${y+230}M${x} ${y}L${x+120} ${y+230}`,"none",8)+s+p(`M${x-150} ${y+230}L${x+150} ${y+230}Q${x+110} ${y+300} ${x} ${y+300}Q${x-110} ${y+300} ${x-150} ${y+230}Z`,WH,10);
 o+=art(t,p("M540 600L540 1200","none",44)+p("M540 600L540 1200","none",24,G1)+p("M380 1240L420 1180L660 1180L700 1240Z",G2,10)+g(p("M-345 0L345 0","none",44)+p("M-345 0L345 0","none",24,G1),540,640,1,r)+ci(540,640,36,RED,10)
  +pan(px[0][0],px[0][1],g(coin(38),px[0][0]-30,px[0][1]+188)+g(coin(38),px[0][0]+42,px[0][1]+190))
  +(k>0?pan(px[1][0],px[1][1],g(p("M-60 -150L60 -150L36 -112C150 -60 150 90 90 104L-90 104C-150 90 -150 -60 -36 -112Z","#e8c79a",11)+tx("¥",0,-6,130),px[1][0],lerp(100,px[1][1]+128,k),1.05)):pan(px[1][0],px[1][1],"")));
 o+=g(tx("手数料",0,0,92,{o:26,o2:16}),px[0][0]+10,px[0][1]+385,1,-3)+(k>0?g(tx("商品の",0,0,76,{o:24,o2:14})+tx("利益",0,112,130,{c:RED,o:28,o2:18}),px[1][0]-10,px[1][1]+395,pop(t,at(4,.34)),-3):"");
 o+=g(tx("どっちが",0,-70,110,{o:28,o2:18})+tx("もうかる?",0,72,130,{c:RED,o:30,o2:20}),540,270,slam(t,S[4]),-3);
 o+=art(t,g(box({eye:"smug",mouth:"smile",t,A:[[-150,40],[150,40]]}),540,1370,.62));
 return g(o,dx,dy)}
function s5(t){                                           // シャッターが閉まる
 const k=cl(pr(t,S[5]+.15,.5)),hit=S[5]+.65,[dx,dy]=yaku(t,hit,22),b=k<1?0:1;
 let rain="";const R=rnd(4);for(let i=0;i<60;i++){const x=R()*1200,y=(R()*2000+t*1900)%2000;rain+=`M${x} ${y}l-14 70`}
 let o=`<rect width="1080" height="1920" fill="#4b4763"/><use href="#grad"/><rect y="1230" width="1080" height="690" fill="#2b2740"/>`;
 o+=art(t,g(stall(940,560,"Amazonの売り場",G2),540,470)+`<rect x="100" y="560" width="880" height="${460*k}" fill="${G1}" stroke="${INK}" stroke-width="11"/>`+[...Array(9)].map((_,i)=>i*52<460*k?p(`M104 ${566+i*52}L976 ${566+i*52}`,"none",6,G2):"").join("")+(b?g(re(-250,-68,500,136,WH,11)+tx("提携終了",0,4,104,{c:RED}),540,750,slam(t,hit),-6):""));
 o+=art(t,[0,1,2,3].map(i=>g(bask({c:COL[i],item:i,eye:b?"sad":"n",mouth:b?"sad":"smile",tear:b,t}),165+i*250,1240+(i%2)*46,.92,(i-1.5)*4)).join(""))+`<path d="${rain}" stroke="#cfe8ff" stroke-width="6" stroke-linecap="round" opacity=".7"/>`;
 o+=sfx("ガラガラ…",400,190,130,pop(t,S[5]+.1),-6)+(b?sfx("ピシャッ!!",735,985,120,slam(t,hit),-6,RED):"");
 return g(o,dx,dy)}
function s6(t){                                           // 借りた売り場は返す日が来る → 自分の売り場を育てる
 if(t>=HOME)return home(t,true);
 const a=at(6,.48),f=at(6,.7),q=[[40,740],[1040,640],[1040,1900],[40,1900]];let o=paper+shut(q);
 o+=panel([[40,60],[1040,60],[1040,600],[40,700]],`<rect width="1080" height="720" fill="${G1}"/><rect width="1080" height="720" fill="url(#t1)" opacity=".6"/>`+art(t,g(box({eye:"n",mouth:"flat",t,A:[[-150,90],[210,-10]]}),265,390,1,-2)+g(bask({c:COL[0],eye:"sad",mouth:"sad",tear:1,A:[[-190,-20],[170,60]],t}),800,440,1.05,3)+g(ci(-60,0,40,YEL,9)+ci(-60,0,14,WH,7)+p("M-20 0L80 0M50 0L50 28M74 0L74 28","none",15),530,390+Math.sin(t*6)*8,1.15,-8))+g(tx("借りた売り場は",0,0,72,{o:22,o2:14}),390,165,1,-3)+g(tx("いつか返す",0,0,92,{c:RED,o:26,o2:16}),700,250,slam(t,at(6,.18)),-3),t,S[6]-.1,{dir:[-1100,0]});
 const cal=at(6,.2),kk=pr(t,cal,.3);
 if(t<a)o+=panel(q,`<rect y="600" width="1080" height="1320" fill="#fff"/><use href="#grad" transform="translate(0 640)"/>`+art(t,g(re(-210,-190,420,430,WH,12,16)+re(-210,-190,420,110,RED,12,16)+[-110,110].map(x=>re(x-13,-226,26,72,WH,8,10)).join("")+(kk>.5?tx("返却日",0,85,118,{c:RED}):tx("契約中",0,85,118)),540,1130,1+.12*Math.sin(kk*3.14),Math.sin(t*22)*2*(1-kk))),t,S[6]+.15,{dir:[0,1100]});
 const gr=pop(t,f,.35);
 o+=panel(q,`<rect y="600" width="1080" height="1320" fill="${SKY}"/>`+rays(540,1080,20,1400,"#e6f4ff",t*.2)+`<rect y="1290" width="1080" height="640" fill="${GR}"/><rect y="1290" width="1080" height="640" fill="url(#t1)" opacity=".25"/>`+art(t,p("M0 1290L1080 1290","none",11)
  +(t<f?g(p("M0 0L0 -90","none",22)+p("M0 0L0 -90","none",9,GR)+p("M0 -80C-20 -140 -90 -140 -110 -120C-90 -70 -40 -60 0 -80ZM0 -80C20 -140 90 -140 110 -120C90 -70 40 -60 0 -80Z",GR,9),540,1290,(1+pr(t,a,f-a)*.7)*(1+.05*Math.sin(t*18))):g(stall(600,330,"自分の売り場"),540,960+330*(1-gr),gr))
  +g(bask({c:COL[0],item:0,eye:"happy",mouth:"open",A:[[-160,-30],[190,-50]],t}),190,1230,.95,4)+g(bask({c:COL[2],item:2,eye:"happy",mouth:"open",A:[[-190,-50],[160,-30]],t}),890,1230,.95,-4)
  +(t<f?[0,1,2,3,4,5].map(i=>{const u=(t*1.8+i/6)%1;return g(p("M0 -16C12 0 12 14 0 16C-12 14 -12 0 0 -16Z","#6bb8ff",5),(i%2?400:680)+(i%2?1:-1)*u*110,1140+u*u*130)}).join(""):[[250,850],[850,840],[540,760]].map(([x,y],i)=>g(star(42),x,y,pop(t,f+.1*i),t*60)).join("")))
  +(t<f?sfx("育てる…",540,860,120,pop(t,a+.1),-5):""),t,a,{dir:[1100,0]});
 return o}
const CAP=[[0,0,.52,["Amazonが","[スーパー8社]と"]],[0,.52,1.06,["ネットスーパーの","提携を[終了]"]],[1,0,.6,["[7年前]から続く","関係もあるのに"]],[1,.6,1.1,["[なぜ]でしょう？"]],
 [2,0,.5,["今までは","[スーパーの商品]を"]],[2,.5,1.08,["[Amazonの売り場]で","売っていた"]],[3,0,.3,["これからは"]],[3,.3,.62,["[自分で]仕入れて"]],[3,.62,1.08,["[自分で]売る"]],
 [4,0,.3,["[手数料]より"]],[4,.3,.7,["[商品の利益]を","取りにいく狙い"]],[4,.7,1.07,["…とも","見られています"]],[5,0,.55,["困るのは","その売り場に"]],[5,.55,1.1,["[頼っていた]お店"]],
 [6,0,.46,["[借りた売り場]は","いつか返す日が来る"]],[6,.48,1.03,["だから[自分の売り場]も","育てておく"]]];
function scene(t){
 const i=S.findLastIndex((s,k)=>t>=s-(k?.1:9));let o=[home,s1,s2,s3,s4,s5,s6][i](t);
 if(t<HOME)for(const [k,a,b,l] of CAP){const x=k||a?at(k,a):-1,y=at(k,b);if(t>=x&&t<y)o+=caption(l,1580,.86+.14*pop(t,x,.14))}
 if(i==4)o+=re(210,1690,660,58,WH,6)+tx("※専門メディアの分析のひとつです",540,1720,34,{f:"Round"});
 return o}
