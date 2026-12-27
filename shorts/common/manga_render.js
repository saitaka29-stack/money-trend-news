// 使い方: node manga_render.js 動画フォルダ 作業フォルダ [--still 秒,秒,... | 番号 総数]   W/f/0000.jpg… を書き出す
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
(async () => { const [V, W, a, b] = process.argv.slice(2), TL = JSON.parse(fs.readFileSync(W + "/timeline.json"));
  const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on("pageerror", e => { console.error("ERR", e.message); process.exit(1) });
  const ff = [["Dela", "dela"], ["Reggae", "reggae"], ["MPR", "r"]].map(([n, f]) => `@font-face{font-family:${n};src:url(data:font/ttf;base64,${fs.readFileSync(`${W}/${f}.ttf`).toString("base64")})}`).join("");
  await pg.setContent(`<style>${ff}body{margin:0}svg{display:block}</style><div id=a style="font-family:Dela">あ</div><i style="font-family:Reggae">あ</i><i style="font-family:MPR">あ</i>`);
  await pg.evaluate(() => document.fonts.ready);
  await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, "manga.js"), "utf8") + `\nconst TL=${JSON.stringify(TL)};\n` + fs.readFileSync(V + "/scene.js", "utf8") + "\nwindow.draw=t=>{document.body.innerHTML=page(frame(t),t)}" });
  const L = a == "--still" ? b.split(",").map(s => [+s, `${W}/s_${(+s).toFixed(2).padStart(5, "0")}.jpg`]) : Array.from({ length: TL.frames }, (_, i) => [i / TL.fps, `${W}/f/${String(i).padStart(4, "0")}.jpg`]).filter((_, i) => i % +b == +a);
  for (const [t, f] of L) { await pg.evaluate(t => draw(t), t); await pg.screenshot({ path: f, type: "jpeg", quality: 93 }) }
  await br.close() })();
