// 声の句に合わせる部品。timeline.json の ph（文ごとの句の開始・終了）を使う
const P=(i,j=0,f=0)=>T.ph[i][j][0]+(T.ph[i][j][1]-T.ph[i][j][0])*f+.06;          // 場面内の時刻 u（声より少しだけ先に絵を出す）
const cap=(i,...a)=>a.map(q=>[q[0]?(T.ph[i][q[0]][0]-.06)/T.dur[i]:-9,...q.slice(1)]);  // 字幕：[句の番号, 行, 行]
function stars(n=70,s=1){for(let i=0;i<n;i++){const r=3+5*rnd(i+s);c.fillStyle='#fff';c.globalAlpha=.4+.6*Math.abs(Math.sin(t*2+i));c.beginPath();c.arc(rnd(i*3+s)*1080,rnd(i*7+s)*1920,r,0,7);c.fill()}c.globalAlpha=1}
const full=(u,f,o={})=>panel(box(30,30,1020,1860),u,{pre:1,...o},f);              // 全画面のコマ
const up=(u,h,f,o={})=>panel(box(36,36,1008,h,0,44),u,{from:[-500,0],...o},f);    // 上のコマ
const lo=(u,h,f,o={})=>panel([[36,h+100],[1044,h+56],[1044,1884],[36,1884]],u,{from:[0,500],...o},f); // 下のコマ
function flash(u,a,d=.14){const k=1-(u-a)/d;if(u>=a&&k>0){c.globalAlpha=k;wash('#fff');c.globalAlpha=1}}
