// 漫画ショートを描いてMP4にする。 node manga_render.js 動画フォルダ 作業フォルダ 出力.mp4 / 静止画: 最後に --still 秒,秒,...（一覧画像 sheet.jpg も作る）
const { chromium } = require("playwright"), fs = require("fs"), { spawn } = require("child_process"), path = require("path");
(async () => {
  const [V, W, OUT, flag, list] = process.argv.slice(2), TL = JSON.parse(fs.readFileSync(`${W}/timeline.json`)), FPS = 30;
  const b = await chromium.launch(), p = await b.newPage(), err = m => { console.error(String(m)); process.exit(1); }; p.on("pageerror", err);
  const F = { Dela: "DelaGothicOne-Regular", Reggae: "ReggaeOne-Regular", Rounded: "MPLUSRounded1c-Black" };
  const css = Object.entries(F).map(([n, f]) => `@font-face{font-family:${n};src:url(data:font/ttf;base64,${fs.readFileSync(`${W}/${f}.ttf`).toString("base64")})}`).join("");
  await p.setContent(`<style>${css}</style><body></body>`); await p.evaluate(ns => Promise.all(ns.map(n => document.fonts.load(`40px ${n}`, "あ"))), Object.keys(F));
  await p.addScriptTag({ content: fs.readFileSync(path.join(__dirname, "manga.js"), "utf8") + `\nconst TL=${JSON.stringify(TL)};\n` + fs.readFileSync(`${V}/scene.js`, "utf8") });
  const shot = async t => Buffer.from((await p.evaluate(t => { render(t); return cv.toDataURL("image/jpeg", .96); }, t)).split(",")[1], "base64");
  if (flag === "--still") { const ts = list.split(",").map(Number); for (const [i, t] of ts.entries()) fs.writeFileSync(`${W}/s_${String(i).padStart(3, "0")}.jpg`, await shot(t)); await b.close(); return; }
  const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", FPS, "-i", "-", "-i", `${W}/mix.wav`, "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", TL.end, OUT], { stdio: ["pipe", "inherit", "inherit"] });
  for (let n = 0; n < Math.round(TL.end * FPS); n++) if (!ff.stdin.write(await shot(n / FPS))) await new Promise(r => ff.stdin.once("drain", r));
  ff.stdin.end(); await new Promise(r => ff.on("close", r)); await b.close();
})();
