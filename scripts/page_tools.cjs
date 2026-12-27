#!/usr/bin/env node
// Tools for a TORBO video page (templates/torbo-glass.html contract).
//   node scripts/page_tools.cjs cues  <video.html> <cues.json>           -> sound cues (window.CUES) for sound.py
//   node scripts/page_tools.cjs check <video.html> <report.json> [step]  -> safe-zone + font + timing checks on overlay text,
//                                                                        + every shot centred horizontally (content and camera)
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
      const W = 1080, H = 1920, S = (typeof SAFE !== 'undefined') ? SAFE : { top: 230, bottom: H - 380, left: 60, right: W - 130 };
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
      // ── centring (owner's rule 2026-12-17): every shot's composition sits in the exact horizontal middle ──
      // Draws each shot's scene alone (no background, no overlay text) at 45/60/75/90 % of the shot and measures the
      // left/right edges of the visible content. Layout (camera x = 0): median offset must be within ±CTOL px.
      // Camera: the sideways pan (cam.x) must stay within ±CAMTOL px at those moments (pages from the current template
      // clamp cam.x to ±PAN_X in the engine, so this only applies to older pages).
      const CTOL = 12, CAMTOL = 12, centring = [];
      if (typeof SHOTS !== 'undefined' && typeof snap === 'function') {
        const keep = window.__boxes, cv2 = document.createElement('canvas'); cv2.width = Math.round(W * SC); cv2.height = Math.round(H * SC);
        const c2 = cv2.getContext('2d', { willReadFrequently: true });
        const measure = (S, t) => { const d = S.b - S.a, lt = Math.max(0, t - S.a);
          const cam = S.cam ? S.cam(lt, d) : { x: 0, y: 0, z: 1, roll: 0 };
          c2.setTransform(1, 0, 0, 1, 0, 0); c2.clearRect(0, 0, cv2.width, cv2.height); c2.setTransform(SC, 0, 0, SC, 0, 0); c2.globalAlpha = 1; c2.filter = 'none';
          snap(c2); c2.save(); c2.translate(W / 2, H / 2); c2.scale(cam.z || 1, cam.z || 1); c2.translate(0, -(cam.y || 0)); S.draw(c2, t, lt, d); c2.restore();
          if (S.front) S.front(c2, t, lt, d);
          const im = c2.getImageData(0, 0, cv2.width, cv2.height).data; let x0 = 1e9, x1 = -1;
          for (let y = 0; y < cv2.height; y++) for (let x = 0; x < cv2.width; x++) if (im[(y * cv2.width + x) * 4 + 3] > 90) { if (x < x0) x0 = x; if (x > x1) x1 = x; }
          let y0 = -1, y1 = -1; if (x1 >= 0) { for (let y = 0; y < cv2.height && y0 < 0; y++) for (let x = x0; x <= x1; x++) if (im[(y * cv2.width + x) * 4 + 3] > 90) { y0 = y; break; }
            for (let y = cv2.height - 1; y >= 0 && y1 < 0; y--) for (let x = x0; x <= x1; x++) if (im[(y * cv2.width + x) * 4 + 3] > 90) { y1 = y; break; } }
          return { cam: cam.x || 0, dx: x1 < 0 ? null : ((x0 + x1 + 1) / 2) / SC - W / 2, L: x1 < 0 ? null : x0 / SC, R: x1 < 0 ? null : W - (x1 + 1) / SC,
                   x0: x1 < 0 ? null : x0 / SC, x1: x1 < 0 ? null : (x1 + 1) / SC, y0: y0 < 0 ? null : y0 / SC, y1: y1 < 0 ? null : (y1 + 1) / SC }; };
        SHOTS.forEach((S, i) => { const d = S.b - S.a; if (d < 0.8) return;
          const ts = [0.45, 0.6, 0.75, 0.9].map(f => S.a + Math.min(d * f, Math.max(d * 0.45, d - 0.35)));
          const ms = ts.map(t => measure(S, t)), dxs = ms.map(m => m.dx).filter(v => v !== null).sort((p, q) => p - q);
          const med = dxs.length ? dxs[Math.floor(dxs.length / 2)] : 0, camMax = Math.max(...ms.map(m => Math.abs(m.cam)));
          const mid = ms[1]; centring.push({ shot: i + 1, a: +S.a.toFixed(2), dx: Math.round(med), cam_max: Math.round(camMax), left: Math.round(mid.L ?? 0), right: Math.round(mid.R ?? 0) });
          if (Math.abs(med) > CTOL) viol.push({ t: +ts[1].toFixed(2), text: `shot ${i + 1}`, zones: [`off_center: the shot's content is ${Math.abs(Math.round(med))}px to the ${med < 0 ? 'left' : 'right'} of the middle (empty space: left ${Math.round(mid.L)}px, right ${Math.round(mid.R)}px). Place it symmetric around x=0`] });
          // danger zone (owner's tips 2026-12-17): the scene's content stays inside the safe zone, and above the subtitle band
          const med2 = k => { const v = ms.map(m => m[k]).filter(v => v !== null).sort((p, q) => p - q); return v.length ? v[Math.floor(v.length / 2)] : null; };
          const ex = { x0: med2('x0'), x1: med2('x1'), y0: med2('y0'), y1: med2('y1') }, ZT = 6, subTop = hasSubs && window.SUBS.length ? 1310 : S.bottom, bad = [];
          if (ex.x0 !== null) { if (ex.x0 < S.left - ZT) bad.push(`left edge at x=${Math.round(ex.x0)} (min ${S.left})`); if (ex.x1 > S.right + ZT) bad.push(`right edge at x=${Math.round(ex.x1)} (max ${S.right})`);
            if (ex.y0 < S.top - ZT) bad.push(`top edge at y=${Math.round(ex.y0)} (min ${S.top})`); if (ex.y1 > subTop + ZT) bad.push(`bottom edge at y=${Math.round(ex.y1)} (max ${subTop}${subTop < S.bottom ? ', the subtitle band starts below' : ''})`); }
          centring[centring.length - 1].extent = Object.fromEntries(Object.entries(ex).map(([k, v]) => [k, v === null ? null : Math.round(v)]));
          if (bad.length) viol.push({ t: +ts[1].toFixed(2), text: `shot ${i + 1}`, zones: [`danger_zone: the shot's content goes outside the safe zone: ${bad.join('; ')}. Shrink or move it inside x ${S.left}–${S.right}, y ${S.top}–${subTop}`] });
          if (typeof PAN_X === 'undefined' && camMax > CAMTOL) viol.push({ t: +ts[1].toFixed(2), text: `shot ${i + 1}`, zones: [`camera_off_center: cam.x reaches ${Math.round(camMax)}px after the intro (max ±${CAMTOL}). Keep the sideways pan small, e.g. x:lerp(10,-10,ioS(lt/d))`] }); });
        window.__boxes = keep;
      }
      const text = (typeof TEXT !== 'undefined') ? TEXT.map(x => ({ s: x.s, a: x.a, b: x.b })) : [];
      return { total: window.TOTAL, frames, fonts, violations: viol, text, centring };
    }, step);
    // owner's rule 2026-12-25: no eyes, faces or heads, not even on objects (hands are fine). A helper that draws one is caught by its name; QA's eyes are the real check.
    const src = fs.readFileSync(page, 'utf8'), HEADS = new Set('face faces eye eyes blink mouth smile nose head person people human man woman boy girl kid user avatar silhouette bust hider mascot character robot monster animal cat dog bird insect bug spider emoji skull'.split(' '));
    for (const m of src.matchAll(/(?:function\s+(\w+)\s*\(\s*c\s*[,)]|(?:const|let|var|,)\s*(\w+)\s*=\s*\(?\s*c\s*[,)=])/g)) {
      const name = m[1] || m[2], hit = name.replace(/([a-z0-9])([A-Z])/g, '$1 $2').toLowerCase().split(/[\s_]+/).map(w => w.replace(/\d+$/, '')).find(w => HEADS.has(w));
      if (hit) res.violations.push({ t: 0, text: name, zones: [`face_or_head: ${name}() draws eyes, a face or a head (CLAUDE.md rule 11: forbidden, even on objects). Replace the drawing itself, don't rename it`] }); }
    for (const m of new Set(src.match(/[\u{1F400}-\u{1F43F}\u{1F440}\u{1F441}\u{1F464}-\u{1F482}\u{1F600}-\u{1F64F}\u{1F910}-\u{1F917}\u{1F920}-\u{1F93E}\u{1F970}-\u{1F97A}\u{1F980}-\u{1F9AE}\u{1F9D0}-\u{1F9DF}]/gu) || []))
      res.violations.push({ t: 0, text: m, zones: ['face_or_head: emoji with eyes, a face, a person or an animal (CLAUDE.md rule 11)'] });
    res.page_errors = errors;
    res.pass = res.violations.length === 0 && res.fonts.Rx && res.fonts.Px && errors.length === 0;
    fs.writeFileSync(out, JSON.stringify(res, null, 1));
    const offc = res.violations.filter(v => v.zones.some(z => /off_center/.test(z))).length, dz = res.violations.filter(v => v.zones.some(z => /danger_zone/.test(z))).length;
    console.log(JSON.stringify({ pass: res.pass, violations: res.violations.length, off_center: offc, danger_zone: dz, face_or_head: res.violations.filter(v => v.zones.some(z => /face_or_head/.test(z))).length, fonts: res.fonts, errors: errors.length, total: res.total }));
  }
  await browser.close(); srv.close();
})().catch(e => { console.error('FAILED', e.message); process.exit(1); });
