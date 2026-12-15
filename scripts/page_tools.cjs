#!/usr/bin/env node
// Tools for a TORBO video page (templates/torbo-glass.html contract).
//   node scripts/page_tools.cjs cues  <video.html> <cues.json>           -> sound cues (window.CUES) for sound.py
//   node scripts/page_tools.cjs check <video.html> <report.json> [step]  -> safe-zone + font + timing checks on overlay text
// Uses the pre-installed Playwright Chromium.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const [mode, pageArg, out, stepArg] = process.argv.slice(2);
if (!mode || !pageArg || !out) { console.log('usage: page_tools.cjs cues|check page.html out.json [step]'); process.exit(1); }
const page = path.resolve(pageArg), root = path.dirname(page);
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p)); });

(async () => {
  await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const url = `http://127.0.0.1:${srv.address().port}/${path.basename(page)}?t=0&scale=0.25`;
  const browser = await chromium.launch();
  const pg = await browser.newPage();
  const errors = []; pg.on('pageerror', e => errors.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await pg.goto(url); await pg.waitForFunction('typeof window.renderAt==="function"'); await pg.evaluate('Promise.resolve(window.ready)');
  if (mode === 'cues') {
    const cues = await pg.evaluate('window.CUES');
    fs.writeFileSync(out, JSON.stringify(cues, null, 1)); const total = await pg.evaluate('window.TOTAL');
    console.log(JSON.stringify({ cues: out, count: cues.length, total }));
  } else if (mode === 'check') {
    const step = parseFloat(stepArg || '0.25');
    const res = await pg.evaluate(async (step) => {
      const W = 1080, H = 1920, S = { top: 230, bottom: H - 380, left: 60, right: W - 130 };
      const fonts = { Rx: document.fonts.check('700 80px Rx', 'تيربو'), Px: document.fonts.check('600 60px Px', 'تيربو') };
      const viol = []; let frames = 0;
      // pages from the subtitle template (window.SUBS defined) must have subtitles and no retired 'sub' cards
      const hasSubs = Array.isArray(window.SUBS);
      if (hasSubs && window.SUBS.length === 0) viol.push({ t: 0, text: '(no subtitles)', zones: ['subs_missing: run scripts/make_subs.py'] });
      if (hasSubs && typeof TEXT !== 'undefined') for (const x of TEXT) if (x.kind === 'sub') viol.push({ t: x.a, text: x.s, zones: ["sub_retired: the bottom band is for subtitles; use 'title' or 'big'"] });
      const over = (p, q) => p.x < q.x + q.w && q.x < p.x + p.w && p.y < q.y + q.h && q.y < p.y + p.h;
      for (let t = 0; t <= window.TOTAL; t += step) {
        window.renderAt(t); frames++;
        const bx = window.__boxes || [];
        for (const b of bx) {
          const bad = [];
          if (b.y < S.top - 1) bad.push('top'); if (b.y + b.h > S.bottom + 1) bad.push('bottom');
          if (b.x + b.w > S.right + 1) bad.push('right'); if (b.x < S.left - 1) bad.push('left');
          if (bad.length) viol.push({ t: +t.toFixed(2), text: b.s, zones: bad, box: [b.x, b.y, b.w, b.h].map(v => Math.round(v)) });
        }
        for (let i = 0; i < bx.length; i++) for (let k = i + 1; k < bx.length; k++)
          if ((bx[i].sub || bx[k].sub) && over(bx[i], bx[k])) viol.push({ t: +t.toFixed(2), text: bx[i].s + ' / ' + bx[k].s, zones: ['overlaps_subtitle'] });
      }
      const text = (typeof TEXT !== 'undefined') ? TEXT.map(x => ({ s: x.s, a: x.a, b: x.b })) : [];
      return { total: window.TOTAL, frames, fonts, violations: viol, text };
    }, step);
    res.page_errors = errors;
    res.pass = res.violations.length === 0 && res.fonts.Rx && res.fonts.Px && errors.length === 0;
    fs.writeFileSync(out, JSON.stringify(res, null, 1));
    console.log(JSON.stringify({ pass: res.pass, violations: res.violations.length, fonts: res.fonts, errors: errors.length, total: res.total }));
  }
  await browser.close(); srv.close();
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
