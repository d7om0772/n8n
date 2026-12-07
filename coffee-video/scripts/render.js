// Render the canvas animation frame-by-frame with headless Chromium.
//   node scripts/render.js stills 0.3,1.2,4.5      -> build/stills/t_XXXX.png
//   node scripts/render.js video [workers]          -> build/video.mp4 (no audio)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const TL = JSON.parse(fs.readFileSync(path.join(ROOT, 'build', 'timeline.json'), 'utf8'));
const FPS = TL.fps;
const URL = 'file://' + path.join(ROOT, 'index.html') + '?render=1';

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('pageerror:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });
  await page.goto(URL);
  await page.evaluate(() => window.ready);
  return page;
}
const grab = (page, t) => page.evaluate(t => { window.renderFrame(t); return document.getElementById('c').toDataURL('image/png'); }, t)
  .then(d => Buffer.from(d.slice(d.indexOf(',') + 1), 'base64'));

function encoder(out) {
  const args = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:flags=lanczos,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-tune', 'animation',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', String(FPS), out];
  const p = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => p.on('close', c => (c === 0 ? res() : rej(new Error('ffmpeg exit ' + c)))));
  return { p, done };
}
const write = (stream, buf) => new Promise(res => (stream.write(buf) ? res() : stream.once('drain', res)));

(async () => {
  const mode = process.argv[2] || 'video';
  const browser = await chromium.launch();
  if (mode === 'stills') {
    const dir = path.join(ROOT, 'build', 'stills'); fs.mkdirSync(dir, { recursive: true });
    const page = await openPage(browser);
    for (const ts of process.argv[3].split(',')) {
      const t = parseFloat(ts);
      fs.writeFileSync(path.join(dir, `t_${t.toFixed(2).padStart(6, '0')}.png`), await grab(page, t));
    }
    console.log('stills written to', dir);
  } else {
    const total = Math.round(TL.end * FPS);
    const workers = parseInt(process.argv[3] || '3', 10);
    const per = Math.ceil(total / workers);
    const segs = [];
    const t0 = Date.now();
    await Promise.all(Array.from({ length: workers }, async (_, w) => {
      const a = w * per, b = Math.min(total, a + per);
      if (a >= b) return;
      const out = path.join(ROOT, 'build', `seg_${w}.mp4`); segs[w] = out;
      const page = await openPage(browser);
      const enc = encoder(out);
      for (let f = a; f < b; f++) {
        await write(enc.p.stdin, await grab(page, f / FPS));
        if (w === 0 && (f - a) % 60 === 0) console.log(`worker0 ${f - a}/${b - a}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
      enc.p.stdin.end(); await enc.done;
    }));
    const list = path.join(ROOT, 'build', 'segs.txt');
    fs.writeFileSync(list, segs.filter(Boolean).map(s => `file '${s}'`).join('\n'));
    await new Promise((res, rej) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', path.join(ROOT, 'build', 'video.mp4')], { stdio: 'inherit' })
      .on('close', c => (c === 0 ? res() : rej(new Error('concat failed')))));
    console.log(`video: ${total} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s -> build/video.mp4`);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
