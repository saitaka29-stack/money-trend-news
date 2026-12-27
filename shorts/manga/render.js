// 使い方: node render.js 動画フォルダ 作業フォルダ --still 秒,秒,...   （下見：W/sheet_*.jpg）
//         node render.js 動画フォルダ 作業フォルダ --video            （本番：W/video.mp4、4並列）
const { chromium } = require('playwright'), fs = require('fs'), P = require('path'), { spawn, execFileSync } = require('child_process');
const [, , V, W, mode, arg] = process.argv, FPS = 24, T = JSON.parse(fs.readFileSync(W + '/timeline.json'));
const files = { '/': [__dirname + '/page.html', 'text/html'], '/manga.js': [__dirname + '/manga.js', 'text/javascript'], '/scenes.js': [V + '/scenes.js', 'text/javascript'] };
async function open(b) { const p = await b.newPage(); p.on('pageerror', e => { console.error('JS', e.message); process.exitCode = 1; });
  await p.route('**/*', r => { const u = new URL(r.request().url()).pathname, f = files[u] || (u.startsWith('/fonts/') ? [P.join(W, '..', u), 'font/ttf'] : null); return f ? r.fulfill({ body: fs.readFileSync(f[0]), contentType: f[1] }) : r.abort(); });
  await p.goto('http://manga.local/'); await p.evaluate(T => setup(document.getElementById('k'), T), T); return p; }
const shot = (p, t, q) => p.evaluate(([t, q]) => { render(t); return document.getElementById('k').toDataURL('image/jpeg', q); }, [t, q]).then(s => Buffer.from(s.split(',')[1], 'base64'));
(async () => { const b = await chromium.launch();
  if (mode == '--still') { const p = await open(b); const L = arg.split(',').map(Number); fs.rmSync(W + '/still', { recursive: true, force: true }); fs.mkdirSync(W + '/still'); for (let i = 0; i < L.length; i++) fs.writeFileSync(`${W}/still/${String(i).padStart(3, '0')}.jpg`, await shot(p, L[i], .9));
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', W + '/still/%03d.jpg', '-vf', 'scale=480:-1,tile=4x' + Math.ceil(L.length / 4) + ':padding=8', '-frames:v', '1', W + '/sheet.jpg']); }
  else { const N = Math.round(T.end * FPS), K = 4, parts = []; await Promise.all([...Array(K).keys()].map(async k => { const p = await open(b), a = Math.floor(N * k / K), z = Math.floor(N * (k + 1) / K), o = `${W}/part${k}.mp4`; parts[k] = o;
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-g', '48', '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', o], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let n = a; n < z; n++) if (!ff.stdin.write(await shot(p, n / FPS, .95))) await new Promise(r => ff.stdin.once('drain', r)); ff.stdin.end(); await new Promise(r => ff.on('close', r)); }));
    fs.writeFileSync(W + '/parts.txt', parts.map(f => `file '${f}'`).join('\n')); execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', W + '/parts.txt', '-c', 'copy', W + '/video.mp4']); console.log('video', N); }
  await b.close(); })();
