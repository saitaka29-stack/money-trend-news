// 目印チャーム：場面。S=各文の開始、D=長さ
const S=T.start,D=T.dur,END=T.end,HOME=END-.62;
const at=(i,k)=>S[i]+D[i]*k;
const paper=`<rect width="1080" height="1920" fill="#fff"/>`;
const shut=pts=>`<polygon points="${pts.map(v=>v.join()).join(" ")}" fill="${G1}" stroke="${INK}" stroke-width="15"/><polygon points="${pts.map(v=>v.join()).join(" ")}" fill="url(#t1)"/>`;   // 開く前のコマ
const art=(t,s)=>`<g filter="url(#ink${boil(t)})">${s}</g>`;
const yaku=(t,t0,a=16)=>{const k=1-pr(t,t0,.3);return k<=0||t<t0?[0,0]:[Math.sin(t*95)*a*k,Math.cos(t*81)*a*k]};
function home(t,intro){                                   // 冒頭＝最後
 const b=Math.sin(t*7)*10,pw=t>=at(0,.45)&&!intro;
 let s=paper+rays(540,900,18,1700,YEL,t*.12)+`<g transform="translate(0 1920) scale(1 -1)" opacity=".9"><use href="#grad"/></g>`+focus(t,540,930,1.12);
 let a=re(60,1190,320,760,WH,12)+re(700,1230,320,720,WH,12)+re(350,1070,380,880,WH,12)+`<rect x="640" y="1076" width="84" height="860" fill="url(#t1)"/>`+tx("1",540,1235,200,{c:RED})+tx("2",205,1305,120)+tx("3",875,1330,110);
 // 2位・3位（ゲーム機とヘッドホン）が驚く
 const phone=re(-78,-250,156,250,G1,10,22)+re(-60,-228,120,190,WH,7,8)+ci(-26,-150,20,WH,6)+ci(26,-150,20,WH,6)+ci(-26,-150,5,INK,0)+ci(26,-150,5,INK,0)+ci(0,-98,14,INK,0,20);
 const seal=star(150,"#ffb3c1",12)+p("M-62 -52Q-40 -84 -14 -92","none",12,WH)+ci(-32,0,20,WH,6)+ci(32,0,20,WH,6)+ci(-32,0,5,INK,0)+ci(32,0,5,INK,0)+p("M-18 46Q0 28 18 46","none",8);   // 2位は通販アプリ、3位はシール
 a+=g(phone,205,1186,1,-7+Math.sin(t*20)*1.5)+g(seal,875,1112,1,6+Math.sin(t*19)*1.5);
 a+=g(ring({arms:"up",mouth:"open",t,blink:false}),540,872+b,1.26,Math.sin(t*5)*4);
 s+=art(t,a);
 s+=g(tx("300円の輪っか",0,0,122,{o:30,o2:22}),540,215,1,-3)+g(tx("なぜ1位!?",0,0,184,{c:RED,o:34,o2:26}),540,420,1+.025*Math.sin(t*8),-3);
 if(pw){const k=pop(t,at(0,.52));s+=g(burst(190,130,16,YEL,11,4)+tx("約300円",0,4,50),850,745,k,9)}
 return s}
function s1(t){                                           // 名のり → なぜ？
 let o=paper+shut([[40,970],[1040,830],[1040,1900],[40,1900]]); const q=at(1,.52);
 o+=panel([[40,60],[1040,60],[1040,790],[40,930]],`<rect width="1080" height="960" fill="${YEL}"/>`+focus(t,370,560,.86)+art(t,g(ring({arms:"wave",mouth:"open",t}),340,590,1.75*pop(t,S[1]),-6))+g(burst(300,190,20,WH,11,7)+tx("目印",0,-46,82)+tx("チャーム!",0,48,74,{c:RED}),725,310,pop(t,S[1]+.25),4),t,S[1]-.1,{dir:[-1100,0]});
 o+=panel([[40,970],[1040,830],[1040,1900],[40,1900]],`<use href="#grad" transform="translate(0 850)"/>`+art(t,g(hero({eye:"worry",mouth:"wave",R:[96,190],L:[-170,420],t,look:-1,sweat:1}),610,1210,1.12,3))+g(tx("?",0,0,300,{f:"Reggae",c:RED,o:26,o2:16}),215,1130,pop(t,q+.05),-14+Math.sin(t*6)*5)+g(tx("?",0,0,170,{f:"Reggae",o:22,o2:14}),930,1000,pop(t,q+.25),14),t,q-.12,{dir:[1100,0]});
 return o}
function s2(t){                                           // 同じ傘だらけ → カチッ
 const c=at(2,.58),X=[110,265,420,660,815,970];
 const stand=(on)=>X.concat([540]).map((x,i)=>g(umb(i%2?G2:"#b5b0bd"),x,1010+(i%3)*14,1.02,(i%2?1:-1)*(3+i%3))).join("")+(on?g(ring({eye:"happy",mouth:"open",arms:"up",t}),540,960,1.02*pop(t,c),Math.sin(t*10)*5):"")+re(20,1330,1040,600,WH,12)+`<rect x="26" y="1336" width="1028" height="600" fill="url(#t1)"/>`;
 let o=paper; const [dx,dy]=yaku(t,c);
 if(t<c-.05) o+=`<use href="#grad"/>`+art(t,g(hero({eye:"shock",mouth:"shout",L:[-230,40],R:[230,40],t,sweat:1,look:Math.sin(t*9)}),540,560,1.25,Math.sin(t*18)*1.6)+stand(0))+sfx("どれ!?",320,215,170,slam(t,S[2]+.12),-10,RED)+sfx("全部同じ…",540,1255,92,slam(t,S[2]+.7),6);
 else o+=g(rays(540,960,22,1800,YEL,t*.3)+focus(t,540,960,1)+art(t,g(hero({eye:"spark",mouth:"smile",L:[-260,-20],R:[260,-20],t,blush:1}),540,430,1.05)+stand(1))+sfx("カチッ!",765,730,135,slam(t,c),-10,RED),dx,dy);
 return o}
function s3(t){                                           // 1個で足りる… 出番なし
 let o=paper+shut([[40,800],[1040,940],[1040,1900],[40,1900]]); const q=at(3,.5);
 o+=panel([[40,60],[1040,60],[1040,900],[40,760]],`<rect width="1080" height="930" fill="url(#t1)" opacity=".35"/>`+art(t,g(umb("#b5b0bd"),300,430,1.05,-10)+g(ring({eye:"happy",t}),270,370,.92,-8)+g(hero({eye:"happy",mouth:"smile",L:[-250,60],R:[140,360],t}),700,440,1.05))+g(bubble(210,96,-60,175)+tx("これで安心!",0,4,60,{f:"Round"}),800,165,pop(t,S[3]+.1)),t,S[3]-.1,{dir:[0,-900]});
 const L=[[250,1290,"cat",WH],[540,1250,"",YEL],[830,1290,"bear",WH]];
 o+=panel([[40,800],[1040,940],[1040,1900],[40,1900]],`<rect y="780" width="1080" height="1140" fill="${INK}"/><g transform="translate(0 1900) scale(1 -1)" fill="#fff"><rect width="1080" height="420" fill="#4a4552"/></g>`+art(t,L.map(([x,y,e,c],i)=>g(ring({ear:"",c:i==1?YEL:G1,eye:"sad",mouth:"sad",arms:"droop",t:t+i*.7}),x,y+Math.abs(Math.sin(t*2+i))*6,1.02,(i-1)*5)).join(""))+g(tx("1個で足りる…",0,0,120,{f:"Reggae",c:WH}),540,1045,slam(t,q+.25),4)+[230,520,810].map((x,i)=>`<path d="M${x} ${1130}v90M${x+30} ${1120}v70M${x+60} ${1130}v80" stroke="#8f8a98" stroke-width="6"/>`).join(""),t,q,{dir:[0,1100],bg:INK});
 return o}
const bottle=re(-34,-230,68,50,WH,9,8)+p("M-32 -180L32 -180C40 -130 88 -120 88 -60L88 230Q88 256 62 256L-62 256Q-88 256 -88 230L-88 -60C-88 -120 -40 -130 -32 -180Z",WH,10)+`<path d="M30 -170C40 -130 88 -120 88 -60L88 256L40 256Z" fill="url(#t1)"/>`+re(-88,10,176,120,G1,9)+p("M-60 -60L-60 -10","none",12,G2);
const lip=re(-62,20,124,220,INK,9,10)+re(-50,-60,100,84,G1,9)+p("M-40 -60L-40 -170Q30 -220 40 -160L40 -60Z",RED,9)+p("M-34 50L-34 210","none",10,WH);
const bag=p("M-90 -60C-90 -220 90 -220 90 -60","none",30)+p("M-90 -60C-90 -220 90 -220 90 -60","none",12,WH)+p("M-170 -60L170 -60L200 210L-200 210Z",G1,11)+`<path d="M60 -60L170 -60L200 210L80 210Z" fill="url(#t2)"/>`+p("M-180 10L180 10","none",8);
function s4(t){                                           // 推し化 → 広がる
 const a=at(4,.36),b=at(4,.56),c=at(4,.8); let o=paper;
 if(t<a){const k=S[4]+.28,on=t>k,[dx,dy]=yaku(t,k);
  o+=g(rays(540,800,20,1800,YEL,t*.4)+focus(t,540,800,1.05)+art(t,[[215,900,"bear",WH],[865,900,"bun","#ffb3c1"],[540,740,"cat",YEL]].map(([x,y,e,cc],i)=>g(ring({ear:on?e:"",c:on?cc:YEL,eye:on?"happy":"n",mouth:on?"open":"smile",arms:"up",t:t+i*.4}),x,y-Math.abs(Math.sin(t*9+i))*34,i==2?1.55:1.15,Math.sin(t*6+i)*6)).join("")+[[150,560],[930,560],[540,1130]].map(([x,y],i)=>g(heart(52),x,y,pop(t,k+.06*i),i*12-12)).join(""))+sfx("推し!!",540,300,260,slam(t,k),-6,RED),dx,dy);return o}
 o+=shut([[40,600],[1040,470],[1040,960],[40,860]])+shut([[40,900],[1040,1000],[1040,1900],[40,1900]]);
 const it=(d,x,y,k,r,e,cc,rx,ry,rk)=>art(t,g(d,x,y,k,r)+g(ring({ear:e,c:cc,eye:"happy",mouth:"open",arms:"up",t}),rx,ry+Math.sin(t*8)*5,rk,Math.sin(t*7)*6));
 o+=panel([[40,60],[1040,60],[1040,430],[40,560]],focus(t,330,310,.62,.8)+it(bottle,300,320,.95,-12,"cat",YEL,262,165,.5)+sfx("飲み物に!",735,250,104,slam(t,a+.08),-6),t,a,{dir:[-1100,0]});
 o+=panel([[40,600],[1040,470],[1040,960],[40,860]],`<rect width="1080" height="1000" fill="${YEL}"/><rect width="1080" height="1000" fill="url(#t1)" opacity=".16"/>`+it(lip,800,745,1.05,12,"bun","#ffb3c1",690,790,.56)+sfx("コスメに!",330,735,108,slam(t,b+.08),-6),t,b,{dir:[1100,0]});
 o+=panel([[40,900],[1040,1000],[1040,1900],[40,1900]],`<use href="#grad" transform="translate(0 900)"/>`+it(bag,360,1190,1.02,-4,"bear",WH,250,1200,.68)+sfx("バッグに!",780,1130,96,slam(t,c+.05),6),t,c,{dir:[0,1100]});
 return o}
const RAIN=(()=>{const R=rnd(5);return[...Array(46)].map((_,i)=>({x:40+R()*1000,y:R()*2300,v:900+R()*700,k:.34+R()*.5,r:R()*360,w:(R()-.5)*300,e:["cat","bear","bun",""][i%4],c:[YEL,WH,"#ffb3c1",YEL][i%4]}))})();
function s5(t){                                           // 2億個
 const hit=at(5,.62),[dx,dy]=yaku(t,hit,24),n=t<hit?Math.floor(eo(pr(t,at(5,.1),hit-at(5,.1)))*9900)+"万":"2億";
 let o=`<rect width="1080" height="1920" fill="#fff"/>`+speed(t);
 const E=p("M-250 -120C-180 -170 -120 -90 -40 -130C20 -90 -60 -20 -120 10C-150 90 -230 40 -290 20M60 -240C120 -180 200 -230 260 -130C200 -60 120 -110 80 -50C20 -80 90 -160 60 -240M20 60C100 20 180 80 150 160C110 250 40 230 30 160Z",G2,8);
 o+=art(t,g(ci(0,0,330,WH,14)+`<clipPath id="ea"><circle r="323"/></clipPath><g clip-path="url(#ea)">${E}<circle cx="-90" cy="-60" r="420" fill="none" stroke="url(#t2)" stroke-width="190"/></g>`,540,1010,1,Math.sin(t)*6));
 const u=t-S[5]+.3;o+=art(t,RAIN.map(q=>g(ring({ear:q.e,c:q.c,arms:"up",mouth:"open",blink:false,t}),q.x,((q.y+q.v*u)%2300)-190,q.k,q.r+q.w*u)).join(""));
 o+=g(burst(500,250,26,t<hit?WH:YEL,14,3)+tx("世界累計",0,-118,66)+tx(n+"個",0,0,t<hit?140:165,{c:RED})+(t>=hit?tx("突破!!",0,122,62):""),540,560,t<hit?pop(t,S[5]):slam(t,hit),-3);
 o+=sfx("ドドド",170,1270,130,pop(t,S[5]+.3),-16);
 return g(o,dx,dy)}
function s6(t){                                           // 便利 × 好き
 const a=at(6,.26),q=at(6,.6); if(t>=HOME)return home(t,true);
 let o=paper+shut([[600,60],[1040,60],[1040,890],[530,890]]);
 o+=panel([[40,60],[560,60],[490,890],[40,890]],`<rect width="600" height="900" fill="url(#t1)" opacity=".4"/>`+art(t,g(umb("#b5b0bd"),255,480,.9,-6)+g(ring({eye:"happy",t}),270,440,.98))+g(tx("便利で",0,0,92,{o:24,o2:14}),270,150)+g(tx("1個",0,0,150,{c:RED,o:26,o2:16}),250,775,pop(t,S[6]+.35),-5),t,S[6]-.1,{dir:[-600,0]});
 o+=panel([[600,60],[1040,60],[1040,890],[530,890]],`<rect x="500" width="600" height="900" fill="${YEL}"/>`+focus(t,800,460,.55)+art(t,g(heart(150),800,470,1+.06*Math.sin(t*12))+[["cat",YEL,700,440],["bun","#ffb3c1",905,400],["bear",WH,810,600]].map(([e,c,x,y],i)=>g(ring({ear:e,c,eye:"happy",mouth:"open",arms:"up",t:t+i*.3}),x,y,.7*pop(t,a+.1+i*.13),(i-1)*7)).join(""))+g(tx("好きで",0,0,92,{o:24,o2:14}),815,150)+g(tx("もう1個!",0,0,108,{c:RED,o:26,o2:16}),800,775,pop(t,a+.2),-5),t,a,{dir:[600,0]});
 const w=t>=q;
 o+=panel([[40,930],[1040,930],[1040,1900],[40,1900]],w?`<rect y="900" width="1080" height="1020" fill="${RED}"/>`+rays(540,1330,20,1300,"#c4142c",t*.3):`<use href="#grad" transform="translate(0 930)"/>`,t,S[6]+.1,{dir:[0,1000]});
 o+=art(t,g(hero({eye:w?"spark":"n",mouth:w?"smile":"o",L:w?[-250,-10]:[-150,330],R:w?[250,-10]:[96,190],t,blush:w,look:-.6}),540,w?1232:1215,.8*pop(t,S[6]+.25)));
 if(w)o+=g(re(-450,-84,900,168,WH,13)+tx("便利 × [好き]＝ヒット",0,2,78),540,1005,slam(t,q));
 return o}
const CAP=[[0,0,.44,["今年のヒット商品","[第1位]"]],[0,.44,1.08,["[300円]ほどの","小さな輪っか"]],[1,0,.5,["その名も","[目印チャーム]"]],[1,.5,1.1,["なぜ[売れた]のか？"]],
 [2,0,.56,["もともとは","[自分の傘]を見分ける"]],[2,.56,1.12,["[目印]でした"]],[3,0,.5,["でも、傘の目印だけなら"]],[3,.5,1.1,["[1個]あれば足りる"]],
 [4,0,.36,["そこに[推しのキャラ]"]],[4,.36,1.08,["ペットボトルや","コスメにも[広がった]"]],[5,0,.5,["代表的なシリーズは","世界で[累計]"]],[5,.5,1.1,["[2億個]を突破"]],
 [6,0,.58,["便利で1個","[好き]でもう1個"]],[6,.58,1.02,["これが","[ヒットの仕組み]"]]];
function scene(t){
 const i=S.findLastIndex((s,k)=>t>=s-(k?.1:9)); let o=[home,s1,s2,s3,s4,s5,s6][i](t);
 if(t<HOME)for(const [k,a,b,l] of CAP){const x=k||a?at(k,a):-1,y=at(k,b);if(t>=x&&t<y)o+=caption(l,1530,.86+.14*pop(t,x,.14))}
 if(i==5&&t>at(5,.5))o+=re(100,1352,880,62,WH,6)+tx("※バンダイ「めじるしアクセサリー」2026年9月時点",540,1384,34,{f:"Round"});
 return o}
