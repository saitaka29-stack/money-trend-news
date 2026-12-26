// 使い方: node render.js 動画フォルダ 作業フォルダ 出力.mp4  /  下見: node render.js 動画フォルダ 作業フォルダ --still 0,1.5,...
const { chromium } = require("playwright"), fs = require("fs"), path = require("path"), { spawn, spawnSync } = require("child_process");
const [V, W, OUT, LIST] = process.argv.slice(2), FPS = 60, N = +process.env.JOBS || 4;
(async () => {
  const tl = JSON.parse(fs.readFileSync(`${W}/timeline.json`)), font = fs.readFileSync(process.env.FONT || `${W}/../MPLUSRounded1c-Black.ttf`).toString("base64");
  const b = await chromium.launch(); const page = async () => { const p = await b.newPage(); p.on("pageerror", e => { console.error(String(e)); process.exit(1); }); await p.setContent("<body></body>");
    await p.addScriptTag({ path: path.join(__dirname, "engine.js") }); await p.evaluate(([a, f]) => boot(a, f), [tl, font]); await p.addScriptTag({ path: path.join(V, "main.js") }); return p; };
  if (OUT === "--still") { const p = await page(); fs.mkdirSync(`${W}/s`, { recursive: true }); fs.readdirSync(`${W}/s`).forEach(f => fs.unlinkSync(`${W}/s/${f}`));
    for (const t of LIST.split(",")) fs.writeFileSync(`${W}/s/${(+t).toFixed(2).padStart(5, "0")}.jpg`, Buffer.from(await p.evaluate(t => shot(t, .9), +t), "base64")); await b.close(); return; }
  const n = Math.round(tl.end * FPS), part = Math.ceil(n / N), ps = await Promise.all([...Array(N)].map(page));
  fs.writeFileSync(`${W}/sound.json`, JSON.stringify(await ps[0].evaluate(() => ({ sfx: SFX, music: MUSIC }))));
  const py = spawnSync("python3", [path.join(__dirname, "sound.py"), W], { stdio: "inherit" }); if (py.status) process.exit(1);
  if (process.env.AUDIO) { await b.close(); return mux(); }   // 音だけ作り直す
  await Promise.all(ps.map(async (p, j) => { const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", FPS, "-i", "-", "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", `${W}/p${j}.mp4`], { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = j * part; i < Math.min(n, (j + 1) * part); i++) if (!ff.stdin.write(Buffer.from(await p.evaluate(t => shot(t), i / FPS), "base64"))) await new Promise(r => ff.stdin.once("drain", r));
    ff.stdin.end(); const c = await new Promise(r => ff.on("close", r)); if (c) process.exit(1); }));
  await b.close(); mux();
  function mux() { if (!process.env.AUDIO) fs.writeFileSync(`${W}/list.txt`, ps.map((_, j) => `file 'p${j}.mp4'`).join("\n"));
  const r = spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", `${W}/list.txt`, "-i", `${W}/mix.wav`, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", tl.end, OUT], { stdio: "inherit" }); process.exit(r.status); }
})();
