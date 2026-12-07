/* Arabica vs Robusta — flat motion graphic, 1080x1920 @30fps.
   Everything is drawn procedurally; renderFrame(t) is deterministic so the
   renderer can step frame by frame. Timing comes from window.TL (built from
   the real voice-over by scripts/build_audio.py). */
'use strict';
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const W = 1080, H = 1920, TAU = Math.PI * 2;
const TL = window.TL;
const L = TL.lines, TR = TL.tr;

// ------------------------------------------------------------------ palette
const C = {
  cream: '#FFF8EE', latte: '#F3E3CF', sage: '#CFE3C8', caramel: '#D9B48F',
  cherry: '#E9A39B', sky: '#DCEFF7', brown: '#6B4A35',
};
// light tints / shades derived from the palette (kept soft)
const D = {
  latteDeep: '#E9D3BA', latteShade: '#E2C9AC', sageDeep: '#B9D6AF', sageLeaf: '#A6C99B',
  sageShade: '#BED9B5', caramelDeep: '#CCA47E', caramelLight: '#E8CCAB', cherryDeep: '#DF9189',
  skyDeep: '#C6E3EE', sun: '#F6D9AC', warmHill: '#EDCFAB', warmHillShade: '#E4C29C',
  coffee: '#C39A75', mocha: '#AD8A70', mochaLight: '#BE9C82', honey: '#E6C18C', white: '#FFFFFF',
  trunk: '#A0795D',
};

// ------------------------------------------------------------------ math helpers
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
const eio = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const eo = x => 1 - Math.pow(1 - x, 3);
const ei = x => x * x * x;
const sstep = x => x * x * (3 - 2 * x);
const eob = (x, s = 1.6) => { const c3 = s + 1; return 1 + c3 * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2); };
const bump = x => Math.sin(Math.PI * clamp(x));
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ------------------------------------------------------------------ path helpers
function rrect(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function polyRound(pts, r) {
  ctx.beginPath();
  const n = pts.length;
  const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  const s = mid(pts[n - 1], pts[0]);
  ctx.moveTo(s[0], s[1]);
  for (let i = 0; i < n; i++) { const p = pts[i], q = pts[(i + 1) % n]; ctx.arcTo(p[0], p[1], q[0], q[1], r); }
  ctx.closePath();
}
function pathPts(pts, close = true) {
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  if (close) ctx.closePath();
}
function resample(pts, N, closed = true) {
  const P = closed ? pts.concat([pts[0]]) : pts;
  const d = [0];
  for (let i = 1; i < P.length; i++) d.push(d[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
  const total = d[d.length - 1], out = [];
  let j = 1;
  for (let i = 0; i < N; i++) {
    const target = (total * i) / (closed ? N : N - 1);
    while (j < d.length - 1 && d[j] < target) j++;
    const seg = d[j] - d[j - 1] || 1, k = (target - d[j - 1]) / seg;
    out.push([lerp(P[j - 1][0], P[j][0], k), lerp(P[j - 1][1], P[j][1], k)]);
  }
  return out;
}
// rounded polygon -> dense point list (quadratic corners)
function roundedPolyPoints(verts, radii) {
  const out = [], n = verts.length;
  for (let i = 0; i < n; i++) {
    const p0 = verts[(i - 1 + n) % n], p1 = verts[i], p2 = verts[(i + 1) % n], r = radii[i];
    if (!r) { out.push(p1); continue; }
    const d1 = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]), d2 = Math.hypot(p2[0] - p1[0], p2[1] - p1[1]);
    const a = [p1[0] + (p0[0] - p1[0]) * r / d1, p1[1] + (p0[1] - p1[1]) * r / d1];
    const b = [p1[0] + (p2[0] - p1[0]) * r / d2, p1[1] + (p2[1] - p1[1]) * r / d2];
    for (let k = 0; k <= 20; k++) {
      const u = k / 20;
      out.push([(1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * p1[0] + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * p1[1] + u * u * b[1]]);
    }
  }
  return out;
}
function softShadow(x, y, rx, ry, a) {
  if (a <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(1, ry / rx);
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, rx);
  g.addColorStop(0, `rgba(107,74,53,${a})`); g.addColorStop(0.55, `rgba(107,74,53,${a * 0.45})`); g.addColorStop(1, 'rgba(107,74,53,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, rx, 0, TAU); ctx.fill(); ctx.restore();
}

// ------------------------------------------------------------------ text
const FONT = '"Baloo", sans-serif';
function setFont(w, s) { ctx.font = `${w} ${s}px ${FONT}`; }
function fitSize(lines, w, size, maxW) {
  let s = size;
  setFont(w, size);
  for (const l of lines) { const m = ctx.measureText(l).width; if (m > maxW) s = Math.min(s, size * maxW / m); }
  return s;
}
function textAnim(t, tIn, tOut) {
  const a = eio(prog(t, tIn, tIn + 0.38));
  let alpha = a, dy = (1 - a) * 10;
  if (tOut != null) { const o = eio(prog(t, tOut, tOut + 0.24)); alpha *= 1 - o; dy -= o * 14; }
  return { alpha, dy };
}
function headline(lines, y0, size, t, tIn, tOut, lh = 1.18, w = 800) {
  const { alpha, dy } = textAnim(t, tIn, tOut);
  if (alpha <= 0.001) return;
  const s = fitSize(lines, w, size, 960);
  ctx.save(); ctx.globalAlpha *= alpha; ctx.fillStyle = C.brown; ctx.direction = 'rtl';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; setFont(w, s);
  lines.forEach((l, i) => ctx.fillText(l, W / 2, y0 + i * s * lh + dy));
  ctx.restore();
}
function label(text, x, y, size, alpha, bg = 'rgba(255,248,238,0.92)', w = 700) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; setFont(w, size); ctx.direction = 'rtl';
  const m = ctx.measureText(text).width, pw = m + size * 1.1, ph = size * 1.45;
  if (bg) { ctx.fillStyle = bg; rrect(x - pw / 2, y - ph / 2, pw, ph, ph / 2); ctx.fill(); }
  ctx.fillStyle = C.brown; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, x, y + size * 0.04);
  ctx.restore();
}

// ------------------------------------------------------------------ background (always alive)
const BLOBS = [
  { x: 110, y: 250, r: 250, c: C.latte, a: 0.55, p: 0.0 },
  { x: 985, y: 560, r: 190, c: C.sky, a: 0.65, p: 1.3 },
  { x: 960, y: 1730, r: 300, c: C.sage, a: 0.42, p: 2.1 },
  { x: 70, y: 1520, r: 175, c: C.cherry, a: 0.18, p: 3.4 },
];
const DOTS = (() => { const r = rng(11), cs = [C.sage, C.sky, C.caramel, C.cherry], out = [];
  for (let i = 0; i < 16; i++) out.push({ x: r() * W, y: r() * H, r: 5 + r() * 9, c: cs[i % 4], v: 10 + r() * 18, p: r() * TAU, ring: r() < 0.35 });
  return out; })();
function drawBackground(t, zoom) {
  ctx.fillStyle = C.cream; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-W / 2, -H / 2);
  for (const b of BLOBS) {
    ctx.globalAlpha = b.a; ctx.fillStyle = b.c; ctx.beginPath();
    ctx.ellipse(b.x + 34 * Math.sin(t * 0.33 + b.p), b.y + 26 * Math.cos(t * 0.29 + b.p), b.r * (1 + 0.05 * Math.sin(t * 0.5 + b.p)), b.r * (0.92 + 0.05 * Math.cos(t * 0.45 + b.p)), 0.3 * Math.sin(t * 0.2 + b.p), 0, TAU);
    ctx.fill();
  }
  for (const d of DOTS) {
    const y = ((d.y - t * d.v) % H + H) % H, x = d.x + 14 * Math.sin(t * 0.8 + d.p);
    ctx.globalAlpha = 0.55; ctx.beginPath(); ctx.arc(x, y, d.r, 0, TAU);
    if (d.ring) { ctx.strokeStyle = d.c; ctx.lineWidth = 4; ctx.stroke(); } else { ctx.fillStyle = d.c; ctx.fill(); }
  }
  ctx.restore(); ctx.globalAlpha = 1;
}
let GRAIN = null;
function makeGrain() {
  const g = document.createElement('canvas'); g.width = W; g.height = H;
  const gx = g.getContext('2d'), id = gx.createImageData(W, H), r = rng(99);
  for (let i = 0; i < id.data.length; i += 4) {
    const v = r();
    id.data[i] = 107; id.data[i + 1] = 74; id.data[i + 2] = 53; id.data[i + 3] = v < 0.5 ? Math.floor(v * 22) : 0;
  }
  gx.putImageData(id, 0, 0);
  // a few lighter specks
  const id2 = gx.getImageData(0, 0, W, H);
  for (let i = 0; i < 9000; i++) { const p = (Math.floor(r() * W) + Math.floor(r() * H) * W) * 4; id2.data[p] = 255; id2.data[p + 1] = 255; id2.data[p + 2] = 255; id2.data[p + 3] = 40; }
  gx.putImageData(id2, 0, 0);
  return g;
}

// ------------------------------------------------------------------ coffee bean
const BEAN = { A: { rx: 100, ry: 150 }, R: { rx: 126, ry: 136 } };
function creasePts(type) {
  const { ry, rx } = BEAN[type], pts = [];
  for (let i = 0; i <= 40; i++) {
    const u = i / 40, y = lerp(-ry * 0.76, ry * 0.76, u);
    const x = type === 'A' ? rx * 0.17 * Math.sin(u * TAU * 1.25 + 0.3) * Math.sin(Math.PI * u) : 0;
    pts.push([x, y]);
  }
  return pts;
}
const CREASE = { A: creasePts('A'), R: creasePts('R') };
function drawBean(type, P, alpha = 1) {
  if (alpha <= 0.001) return;
  const { rx, ry } = BEAN[type];
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(P.x, P.y); ctx.rotate(P.rot || 0);
  ctx.scale(P.s * (P.sx || 1), P.s * (P.sy || 1));
  ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.fillStyle = D.caramelDeep; ctx.fill();
  ctx.save(); ctx.clip();
  ctx.beginPath(); ctx.ellipse(rx * 0.1, -ry * 0.06, rx * 0.95, ry * 0.96, 0, 0, TAU); ctx.fillStyle = C.caramel; ctx.fill();
  ctx.beginPath(); ctx.ellipse(rx * 0.45, -ry * 0.42, rx * 0.16, ry * 0.24, 0.35, 0, TAU); ctx.fillStyle = D.caramelLight; ctx.globalAlpha *= 0.9; ctx.fill();
  ctx.restore();
  // crease (groove + soft highlight)
  const cp = CREASE[type];
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.save(); ctx.translate(7, 2); pathPts(cp, false); ctx.strokeStyle = D.caramelLight; ctx.lineWidth = 6; ctx.stroke(); ctx.restore();
  pathPts(cp, false); ctx.strokeStyle = 'rgba(107,74,53,0.78)'; ctx.lineWidth = 11; ctx.stroke();
  ctx.restore();
}
function beanOutline(type, P, off, N) {
  const { rx, ry } = BEAN[type], dense = [];
  for (let i = 0; i < 720; i++) { const th = Math.PI / 2 + TAU * i / 720; dense.push([(rx + off) * Math.cos(th), (ry + off) * Math.sin(th)]); }
  const c = Math.cos(P.rot || 0), s = Math.sin(P.rot || 0);
  return resample(dense, N).map(([x, y]) => [P.x + P.s * (x * c - y * s), P.y + P.s * (x * s + y * c)]);
}
function creaseWorld(type, P) {
  const c = Math.cos(P.rot || 0), s = Math.sin(P.rot || 0);
  return CREASE[type].map(([x, y]) => [P.x + P.s * (x * c - y * s), P.y + P.s * (x * s + y * c)]);
}
function partialStroke(pts, k, closed) {
  if (k <= 0) return;
  const P = closed ? pts.concat([pts[0]]) : pts;
  const n = Math.max(2, Math.floor(k * (P.length - 1)) + 1);
  ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]);
  for (let i = 1; i < n; i++) ctx.lineTo(P[i][0], P[i][1]);
  const f = k * (P.length - 1) - (n - 1);
  if (n < P.length && f > 0) ctx.lineTo(lerp(P[n - 1][0], P[n][0], f), lerp(P[n - 1][1], P[n][1], f));
  ctx.stroke();
}

// ------------------------------------------------------------------ scene 1 & 2 bean poses
function pose1(t) {
  const ti = TL.impact;
  const A = { x: 0, y: 1000, s: 1, rot: 0, sx: 1, sy: 1 }, R = { x: 0, y: 1000, s: 1, rot: 0, sx: 1, sy: 1 };
  const restA = 730, restR = 350, conA = 646, conR = 420;
  if (t < ti) {
    const u = t / ti, e = 0.3 * u + 0.7 * u * u;
    A.x = lerp(1125, conA, e); R.x = lerp(-45, conR, e);
    A.rot = 0.5 * (1 - e); R.rot = -0.5 * (1 - e);
    A.sx = R.sx = 1 + 0.05 * u; A.sy = R.sy = 1 - 0.04 * u;
  } else {
    const tau = t - ti, dmp = Math.exp(-7 * tau) * Math.cos(11 * tau);
    A.x = restA + (conA - restA) * dmp; R.x = restR + (conR - restR) * dmp;
    const sq = Math.exp(-9 * tau) * Math.cos(16 * tau);
    A.sx = R.sx = 1 - 0.14 * sq; A.sy = R.sy = 1 + 0.1 * sq;
    const hop = tau < 0.34 ? 36 * Math.sin(Math.PI * tau / 0.34) : 0;
    A.y -= hop; R.y -= hop * 0.85;
    A.rot = 0.13 * Math.exp(-5 * tau) * Math.sin(9 * tau); R.rot = -0.13 * Math.exp(-5 * tau) * Math.sin(9 * tau);
    const w = sstep(prog(tau, 0.25, 1.0));
    A.y += w * 10 * Math.sin(1.7 * t + 0.3); R.y += w * 10 * Math.sin(1.7 * t + 2.2);
    A.rot += w * 0.045 * Math.sin(1.25 * t); R.rot += w * 0.045 * Math.sin(1.1 * t + 1);
  }
  return { A, R };
}
function pose2(t) {
  return {
    A: { x: 770, y: 1065 + 12 * Math.sin(1.5 * t + 0.3), s: 1.5, rot: 0.05 * Math.sin(1.2 * t), sx: 1, sy: 1 },
    R: { x: 318, y: 1065 + 12 * Math.sin(1.5 * t + 2.0), s: 1.5, rot: 0.05 * Math.sin(1.0 * t + 1), sx: 1, sy: 1 },
  };
}
function mixPose(a, b, k) { const o = {}; for (const key of ['x', 'y', 's', 'rot', 'sx', 'sy']) o[key] = lerp(a[key] ?? 1, b[key] ?? 1, k); return o; }

// ------------------------------------------------------------------ scene 3 geometry
const NP = 180;
const MOUNT_A = resample(roundedPolyPoints([[805, 1525], [420, 1525], [805, 760], [1190, 1525]], [0, 30, 95, 30]), NP);
const MOUNT_R = resample(roundedPolyPoints([[265, 1525], [-130, 1525], [265, 1240], [660, 1525]], [0, 30, 230, 30]), NP);
const TREES_A = [[690, 1190, 0.58, 0.2], [880, 1050, 0.52, 1.1], [935, 1255, 0.6, 2.0], [770, 1355, 0.66, 2.9], [1010, 1415, 0.64, 3.7], [600, 1420, 0.6, 4.4]];
const TREES_R = [[95, 1458, 0.9, 0.6], [290, 1400, 0.95, 1.7], [485, 1470, 0.88, 2.6]];
const CLOUDS = [{ x: 650, y: 835, s: 1.0, p: 0.4, to: 320 }, { x: 965, y: 790, s: 0.92, p: 2.2, to: 760 }];

function drawTree(x, y, s, t, ph, kind, alpha = 1) {
  if (alpha <= 0.001 || s <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.scale(s, s);
  ctx.rotate(0.06 * Math.sin(1.8 * t + ph));
  ctx.strokeStyle = D.trunk; ctx.lineCap = 'round'; ctx.lineWidth = 13;
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(4, -40, 0, -80); ctx.stroke();
  const big = kind === 'R';
  const leaf = big ? D.sageLeaf : '#98C08D', light = big ? '#BCD9B1' : '#ADCFA2';
  const blobs = big ? [[0, -128, 62], [-52, -96, 46], [52, -96, 46], [-28, -160, 40], [30, -158, 40]] : [[0, -120, 52], [-42, -92, 38], [42, -92, 38]];
  ctx.fillStyle = leaf; for (const [bx, by, br] of blobs) { ctx.beginPath(); ctx.arc(bx + 3 * Math.sin(2.2 * t + ph + bx), by, br, 0, TAU); ctx.fill(); }
  ctx.fillStyle = light; ctx.beginPath(); ctx.ellipse(-14, big ? -146 : -134, big ? 30 : 24, big ? 18 : 14, -0.4, 0, TAU); ctx.fill();
  const cherries = big ? [[-30, -100], [24, -92], [40, -122], [-8, -78], [-48, -130]] : [[-22, -96], [20, -90], [30, -118]];
  for (const [cx, cy] of cherries) {
    ctx.fillStyle = C.cherry; ctx.beginPath(); ctx.arc(cx, cy, 9, 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.6)'; ctx.beginPath(); ctx.arc(cx + 3, cy - 3, 2.6, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function drawCloud(x, y, s, alpha) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#EAF6FA';
  ctx.beginPath(); ctx.arc(-62, 8, 46, 0, TAU); ctx.arc(0, -22, 62, 0, TAU); ctx.arc(64, 4, 46, 0, TAU); ctx.fill();
  rrect(-108, 0, 216, 52, 26); ctx.fill();
  ctx.fillStyle = D.white;
  ctx.beginPath(); ctx.arc(-62, 2, 42, 0, TAU); ctx.arc(0, -28, 57, 0, TAU); ctx.arc(64, -2, 42, 0, TAU); ctx.fill();
  rrect(-104, -6, 208, 46, 23); ctx.fill();
  ctx.restore();
}
function drawSun(x, y, t, alpha, pulse) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y);
  const sc = 1 + 0.06 * pulse + 0.02 * Math.sin(t * 1.4);
  ctx.scale(sc, sc);
  ctx.globalAlpha *= 0.35; ctx.fillStyle = D.sun; ctx.beginPath(); ctx.arc(0, 0, 118 + 6 * Math.sin(t * 1.8), 0, TAU); ctx.fill();
  ctx.globalAlpha /= 0.35;
  ctx.rotate(t * 0.25); ctx.strokeStyle = C.caramel; ctx.lineWidth = 12; ctx.lineCap = 'round';
  for (let i = 0; i < 10; i++) { const a = i * TAU / 10; ctx.beginPath(); ctx.moveTo(Math.cos(a) * 140, Math.sin(a) * 140); ctx.lineTo(Math.cos(a) * 168, Math.sin(a) * 168); ctx.stroke(); }
  ctx.rotate(-t * 0.25);
  ctx.fillStyle = D.sun; ctx.beginPath(); ctx.arc(0, 0, 84, 0, TAU); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.45)'; ctx.beginPath(); ctx.ellipse(-26, -28, 26, 16, -0.6, 0, TAU); ctx.fill();
  ctx.restore();
}
function landscapeOffset(t) { return 7 * Math.sin(0.45 * t); }
function drawMountainFill(pts, base, shade, alpha, t, peak, breathe, shadeA = 1) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha;
  const sy = 1 + breathe;
  ctx.translate(0, 1525); ctx.scale(1, sy); ctx.translate(0, -1525);
  pathPts(pts); ctx.fillStyle = base; ctx.fill();
  ctx.save(); ctx.clip();
  ctx.globalAlpha *= shadeA; ctx.fillStyle = shade; ctx.beginPath(); ctx.moveTo(peak[0], peak[1] - 40); ctx.lineTo(peak[0] + 520, 1560); ctx.lineTo(peak[0] + 10, 1560); ctx.closePath(); ctx.fill();
  ctx.restore(); ctx.restore();
}
function drawScene3Back(t, a) {
  const dx = landscapeOffset(t);
  if (a > 0.001) {
    ctx.save(); ctx.globalAlpha *= a;
    const g = ctx.createLinearGradient(0, 0, 0, 1500);
    g.addColorStop(0, C.sky); g.addColorStop(0.75, 'rgba(220,239,247,0.55)'); g.addColorStop(1, 'rgba(220,239,247,0)');
    ctx.fillStyle = g; ctx.fillRect(-120, -120, W + 240, 1620); ctx.restore();
  }
  drawSun(215 + dx * 0.4, 840, t, a, bump(prog(t, TL.beats.r3 - 0.05, TL.beats.r3 + 0.55)));
}
function drawScene3Front(t, a, o) {
  // a = alpha of scene-3 extras; o.mountAlpha: mountains (after the morph), o.settle: ramps in breathing/shade
  const dx = landscapeOffset(t);
  const pulseR = bump(prog(t, TL.beats.r3 - 0.05, TL.beats.r3 + 0.55));
  const pulseA = bump(prog(t, L[2].s + 0.35, L[2].s + 0.95));
  ctx.save(); ctx.translate(dx, 0);
  if (o.mountAlpha > 0) {
    drawMountainFill(MOUNT_A, C.sage, D.sageShade, o.mountAlpha, t, [805, 760], o.settle * (0.006 * Math.sin(t * 0.9) + 0.02 * pulseA), o.settle);
    drawMountainFill(MOUNT_R, D.warmHill, D.warmHillShade, o.mountAlpha, t, [265, 1240], o.settle * (0.006 * Math.sin(t * 0.9 + 1) + 0.03 * pulseR), o.settle);
  }
  // ground
  if (a > 0.001) {
    ctx.save(); ctx.globalAlpha *= a;
    ctx.fillStyle = C.latte; ctx.beginPath(); ctx.moveTo(-120, 1540);
    for (let x = -120; x <= W + 120; x += 20) ctx.lineTo(x, 1512 + 10 * Math.sin(x * 0.012 + t * 0.6));
    ctx.lineTo(W + 120, H + 120); ctx.lineTo(-120, H + 120); ctx.closePath(); ctx.fill();
    ctx.fillStyle = D.latteDeep; ctx.beginPath(); ctx.moveTo(-120, 1600);
    for (let x = -120; x <= W + 120; x += 20) ctx.lineTo(x, 1585 + 8 * Math.sin(x * 0.01 - t * 0.5));
    ctx.lineTo(W + 120, H + 120); ctx.lineTo(-120, H + 120); ctx.closePath(); ctx.globalAlpha *= 0.6; ctx.fill();
    ctx.restore();
  }
  // trees grow in, then sway
  const grow = o.treeGrow;
  TREES_A.forEach(([x, y, s, ph], i) => drawTree(x, y, s * eob(clamp(grow * 1.4 - i * 0.07)), t, ph, 'A', a));
  TREES_R.forEach(([x, y, s, ph], i) => drawTree(x, y, s * eob(clamp(grow * 1.4 - i * 0.1 - 0.05)), t, ph, 'R', a));
  ctx.restore();
  // labels
  label('أرابيكا', 805 + dx, 655, 52, a * o.labelA, 'rgba(255,248,238,0.92)');
  label('روبوستا', 265 + dx, 1125, 52, a * o.labelA, 'rgba(255,248,238,0.92)');
}
function cloudPos(c, t) { return [c.x + 18 * Math.sin(t * 0.6 + c.p) + landscapeOffset(t), c.y + 6 * Math.sin(t * 0.9 + c.p)]; }

// ------------------------------------------------------------------ scene 4: cups + caffeine meters
const CUP_Y = 1112, CUPS = [{ x: 760, band: C.sage, n: 4, ph: 0.2, col: D.sageDeep }, { x: 320, band: C.cherry, n: 8, ph: 1.6, col: C.cherry }];
const MTR = { top: 520, h: 440, w: 112, slots: 10 };
function blockRect(i) { const pad = 14, gap = 8, bh = (MTR.h - 2 * pad - (MTR.slots - 1) * gap) / MTR.slots; const y = MTR.top + MTR.h - pad - (i + 1) * bh - i * gap; return { y, h: bh }; }
function drawCup(x, y, alpha, band) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y);
  softShadow(0, 205, 175, 26, 0.16);
  ctx.fillStyle = D.latteShade; ctx.beginPath(); ctx.ellipse(0, 190, 168, 30, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = C.latte; ctx.beginPath(); ctx.ellipse(0, 182, 168, 27, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = D.latteDeep; ctx.beginPath(); ctx.ellipse(0, 178, 96, 14, 0, 0, TAU); ctx.fill();
  // handle
  ctx.strokeStyle = D.latteShade; ctx.lineWidth = 24; ctx.beginPath(); ctx.arc(116, 66, 40, -1.25, 1.35); ctx.stroke();
  ctx.strokeStyle = C.latte; ctx.lineWidth = 15; ctx.beginPath(); ctx.arc(116, 66, 40, -1.2, 1.3); ctx.stroke();
  // body
  ctx.beginPath(); ctx.moveTo(-118, 0); ctx.lineTo(118, 0); ctx.lineTo(96, 132); ctx.quadraticCurveTo(88, 172, 46, 172);
  ctx.lineTo(-46, 172); ctx.quadraticCurveTo(-88, 172, -96, 132); ctx.closePath(); ctx.fillStyle = C.latte; ctx.fill();
  ctx.save(); ctx.clip();
  ctx.fillStyle = D.latteDeep; ctx.fillRect(40, -10, 100, 200);
  ctx.fillStyle = band; ctx.fillRect(-140, 58, 280, 38);
  ctx.fillStyle = 'rgba(255,255,255,0.45)'; ctx.fillRect(-82, 12, 16, 120);
  ctx.restore();
  // rim + coffee
  ctx.fillStyle = D.latteShade; ctx.beginPath(); ctx.ellipse(0, 0, 118, 26, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = D.coffee; ctx.beginPath(); ctx.ellipse(0, 2, 102, 19, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.28)'; ctx.beginPath(); ctx.ellipse(-34, -1, 30, 6, 0, 0, TAU); ctx.fill();
  ctx.restore();
}
function drawSteam(x, y, t, alpha, hgt = 120) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.lineCap = 'round';
  [[-42, 0.0], [0, 1.9], [42, 3.7]].forEach(([dx, ph]) => {
    const cyc = ((t * 0.55 + ph * 0.17) % 1 + 1) % 1;
    const life = Math.sin(Math.PI * cyc);
    const g = ctx.createLinearGradient(0, y, 0, y - hgt);
    g.addColorStop(0, 'rgba(198,227,238,0.0)'); g.addColorStop(0.2, 'rgba(198,227,238,0.95)'); g.addColorStop(1, 'rgba(198,227,238,0)');
    ctx.strokeStyle = g; ctx.lineWidth = 13;
    ctx.beginPath();
    for (let i = 0; i <= 24; i++) {
      const v = i / 24, yy = y - v * hgt * (0.75 + 0.25 * life) - cyc * 12;
      const xx = x + dx + 14 * Math.sin(v * 5.5 - t * 3.2 + ph) * (0.3 + v);
      i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy);
    }
    ctx.stroke();
  });
  ctx.restore();
}
function drawMeterFrame(x, alpha, t) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha;
  softShadow(x, MTR.top + MTR.h + 16, 70, 12, 0.10);
  ctx.fillStyle = 'rgba(255,255,255,0.9)'; rrect(x - MTR.w / 2, MTR.top, MTR.w, MTR.h, MTR.w / 2); ctx.fill();
  ctx.strokeStyle = D.latteDeep; ctx.lineWidth = 6; ctx.stroke();
  ctx.restore();
}
function blockAppear(t, side, i) { const t0 = L[3].s + 0.25 + i * 0.15; return clamp((t - t0) / 0.32); }
function drawBlock(x, y, w, h, col, sc, rot, alpha) {
  if (alpha <= 0.001 || sc <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc);
  ctx.fillStyle = col; rrect(-w / 2, -h / 2, w, h, 12); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.35)'; rrect(-w / 2 + 8, -h / 2 + 6, w * 0.35, 6, 3); ctx.fill();
  ctx.restore();
}
function cupFloat(c, t) { return 7 * Math.sin(1.4 * t + c.ph); }
function blockWorld(c, i, t) { const r = blockRect(i), fy = 4 * Math.sin(1.4 * t + c.ph); return { x: c.x, y: r.y + r.h / 2 + fy, w: 84, h: r.h }; }
function drawScene4(t, a, enterY, o) {
  ctx.save(); ctx.translate(0, enterY);
  for (const c of CUPS) {
    const fy = cupFloat(c, t);
    drawMeterFrame(c.x, a, t);
    if (!o.flying) for (let i = 0; i < c.n; i++) {
      const p = blockAppear(t, c, i); const b = blockWorld(c, i, t);
      drawBlock(b.x, b.y, b.w, b.h, c.col, 0.55 + 0.45 * eob(p), 0, a * clamp(p * 2.5) * (1 + 0.0 * i));
    }
    drawSteam(c.x, CUP_Y - 22 + fy, t, a * o.steam);
    drawCup(c.x, CUP_Y + fy, a, c.band);
  }
  label('أرابيكا', 760, 1405, 54, a * o.labels, null, 800);
  label('روبوستا', 320, 1405, 54, a * o.labels, null, 800);
  ctx.restore();
}

// ------------------------------------------------------------------ scene 5: flavour icons
const ICON_Y = [835, 1060, 1285];
const ICONS = [
  { side: 'A', kind: 'berry', x: 780, y: ICON_Y[0], ph: 0.3 }, { side: 'A', kind: 'flower', x: 780, y: ICON_Y[1], ph: 1.4 }, { side: 'A', kind: 'honey', x: 780, y: ICON_Y[2], ph: 2.5 },
  { side: 'R', kind: 'cocoa', x: 300, y: ICON_Y[0], ph: 0.9 }, { side: 'R', kind: 'choc', x: 300, y: ICON_Y[1], ph: 2.0 }, { side: 'R', kind: 'drop', x: 300, y: ICON_Y[2], ph: 3.1 },
];
function dropPath(r) {
  ctx.beginPath(); ctx.moveTo(0, -r * 1.75);
  ctx.bezierCurveTo(r * 0.35, -r * 1.1, r, -r * 0.55, r, 0.05 * r);
  ctx.arc(0, 0.05 * r, r, 0, Math.PI, false);
  ctx.bezierCurveTo(-r, -r * 0.55, -r * 0.35, -r * 1.1, 0, -r * 1.75); ctx.closePath();
}
function drawIcon(kind, x, y, s, rot, alpha, t) {
  if (alpha <= 0.001 || s <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  softShadow(0, 82, 64, 11, 0.10);
  if (kind === 'berry') {
    ctx.strokeStyle = D.trunk; ctx.lineWidth = 7; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(0, -44); ctx.quadraticCurveTo(8, -70, 26, -78); ctx.stroke();
    ctx.fillStyle = D.sageLeaf; ctx.beginPath(); ctx.moveTo(22, -76); ctx.quadraticCurveTo(52, -108, 78, -84); ctx.quadraticCurveTo(52, -62, 22, -76); ctx.fill();
    for (const [bx, by] of [[-32, 14], [32, 14], [0, -30]]) {
      ctx.fillStyle = D.cherryDeep; ctx.beginPath(); ctx.arc(bx, by, 38, 0, TAU); ctx.fill();
      ctx.fillStyle = C.cherry; ctx.beginPath(); ctx.arc(bx + 4, by - 4, 34, 0, TAU); ctx.fill();
      ctx.fillStyle = 'rgba(255,255,255,0.6)'; ctx.beginPath(); ctx.ellipse(bx + 14, by - 15, 9, 6, -0.6, 0, TAU); ctx.fill();
    }
  } else if (kind === 'flower') {
    ctx.rotate(0.25 * Math.sin(t * 0.8));
    for (let i = 0; i < 5; i++) { ctx.save(); ctx.rotate(i * TAU / 5); ctx.fillStyle = i % 2 ? '#FFFFFF' : '#FBE3DF'; ctx.beginPath(); ctx.ellipse(0, -46, 28, 44, 0, 0, TAU); ctx.fill(); ctx.restore(); }
    ctx.fillStyle = C.caramel; ctx.beginPath(); ctx.arc(0, 0, 26, 0, TAU); ctx.fill();
    ctx.fillStyle = D.caramelDeep; for (let i = 0; i < 6; i++) { const a = i * TAU / 6; ctx.beginPath(); ctx.arc(Math.cos(a) * 12, Math.sin(a) * 12, 3.5, 0, TAU); ctx.fill(); }
  } else if (kind === 'honey') {
    ctx.translate(0, 22); dropPath(52); ctx.fillStyle = D.honey; ctx.fill();
    ctx.save(); ctx.clip(); ctx.fillStyle = '#DDB178'; ctx.beginPath(); ctx.ellipse(-30, 30, 50, 60, 0, 0, TAU); ctx.fill(); ctx.restore();
    ctx.fillStyle = 'rgba(255,255,255,0.6)'; ctx.beginPath(); ctx.ellipse(18, -6, 10, 18, 0.3, 0, TAU); ctx.fill();
  } else if (kind === 'cocoa') {
    ctx.rotate(0.45);
    ctx.fillStyle = D.caramelDeep; ctx.beginPath(); ctx.ellipse(0, 0, 50, 84, 0, 0, TAU); ctx.fill();
    ctx.fillStyle = C.caramel; ctx.beginPath(); ctx.ellipse(6, -4, 44, 78, 0, 0, TAU); ctx.fill();
    ctx.strokeStyle = 'rgba(107,74,53,0.35)'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    for (const dx of [-18, 6, 28]) { ctx.beginPath(); ctx.moveTo(dx * 0.6, -66); ctx.quadraticCurveTo(dx, 0, dx * 0.6, 66); ctx.stroke(); }
    ctx.strokeStyle = D.trunk; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(0, -80); ctx.lineTo(0, -100); ctx.stroke();
  } else if (kind === 'choc') {
    ctx.rotate(-0.12);
    ctx.fillStyle = D.mocha; rrect(-66, -66, 132, 132, 20); ctx.fill();
    ctx.fillStyle = D.mochaLight;
    for (const [cx, cy] of [[-30, -30], [30, -30], [-30, 30], [30, 30]]) { rrect(cx - 24, cy - 24, 48, 48, 10); ctx.fill(); }
    ctx.fillStyle = 'rgba(255,255,255,0.22)';
    for (const [cx, cy] of [[-30, -30], [30, -30], [-30, 30], [30, 30]]) { rrect(cx - 18, cy - 20, 22, 7, 3.5); ctx.fill(); }
  } else if (kind === 'drop') {
    ctx.translate(0, 6);
    ctx.fillStyle = D.coffee; ctx.beginPath(); ctx.ellipse(0, 70, 64, 13, 0, 0, TAU); ctx.fill();
    ctx.save(); ctx.translate(0, 2); dropPath(48); ctx.fillStyle = '#B48C6C'; ctx.fill(); ctx.restore();
    ctx.save(); ctx.translate(0, -2); dropPath(44); ctx.fillStyle = D.coffee; ctx.fill(); ctx.restore();
    const dd = 6 * Math.sin(t * 2.2);
    ctx.fillStyle = D.coffee; ctx.beginPath(); ctx.arc(46, 34 + dd, 11, 0, TAU); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.45)'; ctx.beginPath(); ctx.ellipse(14, -10, 8, 15, 0.3, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function iconPose(ic, t) { return { x: ic.x + 6 * Math.sin(1.1 * t + ic.ph), y: ic.y + 11 * Math.sin(1.6 * t + ic.ph), rot: 0.07 * Math.sin(1.3 * t + ic.ph) }; }
function iconActive(ic, t) { const t0 = ic.side === 'A' ? L[4].s + 0.12 : TL.beats.r5 - 0.04; const j = ICONS.filter(q => q.side === ic.side).indexOf(ic); return clamp((t - t0 - j * 0.16) / 0.4); }
function drawPanels(t, a, sc = 1) {
  if (a <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= a;
  [[780, 'rgba(207,227,200,0.62)', 'أرابيكا', 0.2], [300, 'rgba(217,180,143,0.30)', 'روبوستا', 1.4]].forEach(([x, col, name, ph]) => {
    ctx.save(); ctx.translate(x, 1005 + 5 * Math.sin(0.9 * t + ph)); ctx.scale(sc, sc);
    ctx.fillStyle = col; rrect(-215, -445, 430, 890, 64); ctx.fill();
    ctx.restore();
    label(name, x, 620 + 5 * Math.sin(0.9 * t + ph), 56, 1, 'rgba(255,248,238,0.9)', 800);
  });
  ctx.restore();
}

// ------------------------------------------------------------------ scene 6: coffee bags
const BAGS = [
  { x: 262, y: 1150, w: 268, h: 378, rot: -0.11, col: C.cherry, deep: D.cherryDeep, ph: 1.2, d: 0.08 },
  { x: 818, y: 1150, w: 268, h: 378, rot: 0.11, col: C.sky, deep: D.skyDeep, ph: 2.4, d: 0.12 },
  { x: 540, y: 1070, w: 336, h: 470, rot: 0, col: C.sage, deep: D.sageDeep, ph: 0.2, d: 0.0 },
];
const SPRINKLES = [
  { k: 'bean', x: 150, y: 760, s: 0.3, p: 0.1 }, { k: 'leaf', x: 935, y: 740, s: 1.0, p: 1.2 }, { k: 'bean', x: 120, y: 1470, s: 0.26, p: 2.3 },
  { k: 'leaf', x: 985, y: 1480, s: 0.9, p: 3.1 }, { k: 'bean', x: 400, y: 1545, s: 0.24, p: 4.2 }, { k: 'bean', x: 700, y: 1560, s: 0.28, p: 5.0 },
  { k: 'leaf', x: 300, y: 640, s: 0.8, p: 0.7 }, { k: 'bean', x: 790, y: 630, s: 0.22, p: 2.8 },
];
function drawLeaf(x, y, s, rot, alpha) {
  if (alpha <= 0.001) return;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  ctx.fillStyle = D.sageLeaf; ctx.beginPath(); ctx.moveTo(0, -48); ctx.quadraticCurveTo(38, -10, 0, 48); ctx.quadraticCurveTo(-38, -10, 0, -48); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, -34); ctx.lineTo(0, 38); ctx.stroke();
  ctx.restore();
}
function drawBag(b, x, y, s, rot, alpha) {
  if (alpha <= 0.001 || s <= 0.001) return;
  const { w, h } = b;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  softShadow(0, h / 2 + 22, w * 0.55, 20, 0.16);
  const top = -h / 2, bot = h / 2, wt = w * 0.88;
  polyRound([[-wt / 2, top], [wt / 2, top], [w / 2, bot], [-w / 2, bot]], 26);
  ctx.fillStyle = b.col; ctx.fill();
  ctx.save(); ctx.clip();
  ctx.fillStyle = b.deep; ctx.globalAlpha *= 0.75; ctx.fillRect(-w / 2, top, w * 0.13, h); ctx.globalAlpha /= 0.75;
  ctx.fillStyle = 'rgba(255,255,255,0.22)'; ctx.fillRect(w * 0.3, top, w * 0.07, h);
  ctx.fillStyle = b.deep; ctx.fillRect(-w / 2, top, w, h * 0.15);
  ctx.strokeStyle = 'rgba(255,255,255,0.45)'; ctx.lineWidth = 3;
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-w / 2, top + 14 + i * 13); ctx.lineTo(w / 2, top + 14 + i * 13); ctx.stroke(); }
  ctx.restore();
  // valve
  ctx.fillStyle = 'rgba(255,255,255,0.55)'; ctx.beginPath(); ctx.arc(wt * 0.3, top + h * 0.25, 13, 0, TAU); ctx.fill();
  ctx.strokeStyle = b.deep; ctx.lineWidth = 4; ctx.stroke();
  // label
  const lw = w * 0.74, lh = h * 0.44, ly = -h * 0.06;
  ctx.fillStyle = C.cream; rrect(-lw / 2, ly, lw, lh, 24); ctx.fill();
  drawBean('A', { x: 0, y: ly + lh * 0.2, s: w / 336 * 0.2, rot: 0.5 }, 1);
  ctx.fillStyle = C.brown; ctx.direction = 'rtl'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  setFont(800, w * 0.165); ctx.fillText('أرابيكا', 0, ly + lh * 0.52);
  setFont(700, w * 0.125); ctx.fillText('مختصة', 0, ly + lh * 0.79);
  ctx.restore();
}
function drawLogo(t, a) {
  if (a <= 0.001) return;
  const { alpha, dy } = { alpha: a, dy: (1 - a) * 10 };
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(W / 2, 255 + dy + 5 * Math.sin(t * 1.2));
  setFont(700, 50); ctx.direction = 'rtl';
  const txt = 'شعار المتجر', m = ctx.measureText(txt).width, pw = m + 170, ph = 118;
  ctx.fillStyle = 'rgba(255,255,255,0.75)'; rrect(-pw / 2, -ph / 2, pw, ph, ph / 2); ctx.fill();
  ctx.setLineDash([16, 12]); ctx.lineDashOffset = -t * 18; ctx.strokeStyle = 'rgba(107,74,53,0.45)'; ctx.lineWidth = 4; ctx.stroke(); ctx.setLineDash([]);
  drawBean('A', { x: pw / 2 - 62, y: 0, s: 0.24, rot: 0.5 + 0.15 * Math.sin(t * 1.5) }, 1);
  ctx.fillStyle = C.brown; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, -26, 4);
  ctx.restore();
}

// ------------------------------------------------------------------ frame composition
function renderFrame(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.setLineDash([]);
  const tr1 = TR[0], tr2 = TR[1], tr3 = TR[2], tr4 = TR[3], tr5 = TR[4];
  const k1 = eio(prog(t, tr1.a, tr1.b)), k2 = eio(prog(t, tr2.a, tr2.b)), k3 = eio(prog(t, tr3.a, tr3.b)), k4 = eio(prog(t, tr4.a, tr4.b)), k5 = eio(prog(t, tr5.a, tr5.b));
  const zoom = 1 + 0.22 * bump(prog(t, tr1.a, tr1.b)) + 0.06 * bump(prog(t, tr3.a, tr3.b)) + 0.06 * bump(prog(t, tr5.a, tr5.b));
  drawBackground(t, zoom);

  // ---------------- scene 3 back layer (sky + sun) sits behind the morphing outlines
  const s3exit = (fn) => { ctx.save(); if (k3 > 0) { ctx.translate(540, 1400); ctx.scale(1 - 0.05 * k3, 1 - 0.05 * k3); ctx.translate(-540, -1400 + 40 * k3); } fn(); ctx.restore(); };
  if (t > tr2.a && t < tr3.b) s3exit(() => drawScene3Back(t, k2 * (1 - k3)));

  // ---------------- scene 1 + 2 (beans)
  if (t < tr2.b) {
    const p1 = pose1(t), p2 = pose2(t);
    const A = k1 > 0 ? mixPose(p1.A, p2.A, k1) : p1.A, R = k1 > 0 ? mixPose(p1.R, p2.R, k1) : p1.R;
    const beanA = 1 - clamp(k2 * 2.2);
    if (k1 < 1) {
      // scene-1 extras zoom through and away
      ctx.save(); const z = 1 + 0.7 * k1; ctx.translate(540, 1000); ctx.scale(z, z); ctx.translate(-540, -1000); ctx.globalAlpha = Math.pow(1 - k1, 2.2);
      headline(['أرابيكا أو روبوستا؟'], 520, 112, t, TL.title1, tr1.a);
      const la = eio(prog(t, TL.title1 + 0.25, TL.title1 + 0.6));
      label('أرابيكا', 730, 1245, 52, la, null, 800); label('روبوستا', 350, 1245, 52, la, null, 800);
      ctx.restore();
    }
    // bean shadows
    for (const [P, ty] of [[R, 'R'], [A, 'A']]) {
      const g = P.y < 1000 ? clamp(1 - (1000 - P.y) / 120) : 1;
      softShadow(P.x, P.y + BEAN[ty].ry * P.s + 34 * P.s, BEAN[ty].rx * P.s * 0.95, 18 * P.s, 0.15 * g * beanA * (t < 0.05 ? t / 0.05 : 1));
    }
    if (t > tr2.a) {
      // morph: dashed outlines -> mountain silhouettes
      const oA = beanOutline('A', A, 17, NP), oR = beanOutline('R', R, 17, NP);
      for (const [src, dst, col] of [[oR, MOUNT_R, D.warmHill], [oA, MOUNT_A, C.sage]]) {
        const ox = landscapeOffset(t);
        const pts = src.map((p, i) => [lerp(p[0], dst[i][0] + ox, k2), lerp(p[1], dst[i][1], k2)]);
        ctx.save(); pathPts(pts); ctx.globalAlpha = Math.pow(k2, 1.6); ctx.fillStyle = col; ctx.fill();
        ctx.globalAlpha = 0.6 * (1 - k2); ctx.setLineDash([16, 13]); ctx.strokeStyle = C.brown; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.stroke(); ctx.restore();
      }
    }
    drawBean('R', R, beanA); drawBean('A', A, beanA);
    if (k1 >= 1 || t > tr1.a + 0.2) {
      // scene 2: dashed outlines drawn on the spoken beats
      const dA = eio(prog(t, TL.beats.a2, TL.beats.a2 + 0.9)), dR = eio(prog(t, TL.beats.r2, TL.beats.r2 + 0.9));
      const cA = eio(prog(t, TL.beats.a2 + 0.8, TL.beats.a2 + 1.4)), cR = eio(prog(t, TL.beats.r2 + 0.8, TL.beats.r2 + 1.3));
      ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      if (t < tr2.a) {
        ctx.setLineDash([16, 13]); ctx.lineDashOffset = -t * 22; ctx.strokeStyle = 'rgba(107,74,53,0.6)'; ctx.lineWidth = 5;
        partialStroke(beanOutline('A', A, 17, NP), dA, true); partialStroke(beanOutline('R', R, 17, NP), dR, true);
      }
      ctx.setLineDash([]); ctx.strokeStyle = C.cherry; ctx.lineWidth = 8; ctx.globalAlpha = beanA;
      partialStroke(creaseWorld('A', A), cA, false); partialStroke(creaseWorld('R', R), cR, false);
      ctx.restore();
      const lab2 = eio(prog(t, L[1].s, L[1].s + 0.4)) * (1 - clamp(k2 * 2));
      label('أرابيكا', 770, 1400, 56, lab2, null, 800); label('روبوستا', 318, 1400, 56, lab2, null, 800);
      headline(['أرابيكا بيضاوية…', 'روبوستا مدوّرة'], 400, 104, t, L[1].s, tr2.a);
    }
  }

  // ---------------- scene 1 badge (between beans)
  if (t < tr1.b) {
    const tau = t - TL.badge;
    if (tau > 0) {
      const s = eob(clamp(tau / 0.3), 2.2) * (1 - k1), hop = 95 * Math.sin(Math.PI * clamp(tau / 0.42)) * (1 - clamp(tau / 0.42) * 0.0);
      const fy = 8 * Math.sin(2 * t) * sstep(prog(tau, 0.4, 0.9));
      if (s > 0.001) {
        ctx.save(); ctx.translate(540, 1000 - hop + fy); ctx.scale(s, s); ctx.rotate(0.08 * Math.sin(2.2 * t));
        softShadow(0, 82, 56, 10, 0.12 * (1 - clamp(hop / 95)));
        ctx.fillStyle = D.cherryDeep; ctx.beginPath(); ctx.arc(0, 4, 72, 0, TAU); ctx.fill();
        ctx.fillStyle = C.cherry; ctx.beginPath(); ctx.arc(0, 0, 70, 0, TAU); ctx.fill();
        ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 5; ctx.setLineDash([10, 9]); ctx.beginPath(); ctx.arc(0, 0, 56, 0, TAU); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = C.brown; setFont(800, 58); ctx.direction = 'rtl'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('ضد', 0, 4);
        ctx.restore();
      }
    }
  }

  // ---------------- scene 3: landscape
  if (t > tr2.a && t < tr3.b) {
    const enter = k2, exit = k3;
    const a = enter * (1 - exit);
    s3exit(() => drawScene3Front(t, a, { mountAlpha: t >= tr2.b ? 1 - exit : 0, settle: sstep(prog(t, tr2.b, tr2.b + 0.5)), treeGrow: prog(t, tr2.a + 0.15, tr2.b + 0.6), labelA: eio(prog(t, L[2].s + 0.1, L[2].s + 0.5)) }));
    // clouds (become steam in the next transition)
    CLOUDS.forEach((c, i) => {
      const [cx, cy] = cloudPos(c, t);
      const ap = eio(prog(t, tr2.a + 0.1 + i * 0.08, tr2.b + 0.15 + i * 0.08));
      if (exit <= 0) drawCloud(cx, cy + (1 - ap) * 20, c.s * (0.8 + 0.2 * ap), ap);
      else {
        const tx = c.to, ty = CUP_Y - 60 + cupFloat(CUPS[i === 0 ? 1 : 0], t);
        drawCloud(lerp(cx, tx, exit), lerp(cy, ty, exit), c.s * lerp(1, 0.22, exit), 1 - Math.pow(exit, 2.2));
      }
    });
    headline(['أرابيكا في المرتفعات…', 'روبوستا في الأراضي المنخفضة'], 340, 86, t, L[2].s, tr3.a);
  }

  // ---------------- scene 4: cups + meters
  if (t > tr3.a && t < tr4.b) {
    const a = k3 * (1 - k4);
    drawScene4(t, a, (1 - k3) * 40 + k4 * 30, { steam: clamp((t - tr3.a) / 0.35), labels: eio(prog(t, L[3].s, L[3].s + 0.4)), flying: t > tr4.a });
    if (t > tr4.a) {
      // meter blocks break apart and fly to become flavour icons
      CUPS.forEach((c, ci) => {
        for (let i = 0; i < c.n; i++) {
          const b = blockWorld(c, i, t), side = ci === 0 ? 'A' : 'R';
          const targets = ICONS.filter(q => q.side === side), tg = iconPose(targets[i % 3], t);
          const u = eio(clamp((t - tr4.a - i * 0.012) / (tr4.b - tr4.a)));
          const cx = (b.x + tg.x) / 2 + (side === 'A' ? 140 : -140), cy = Math.min(b.y, tg.y) - 120;
          const x = (1 - u) * (1 - u) * b.x + 2 * (1 - u) * u * cx + u * u * tg.x, y = (1 - u) * (1 - u) * b.y + 2 * (1 - u) * u * cy + u * u * tg.y;
          drawBlock(x, y + k4 * 30 * (1 - u), b.w, b.h, c.col, lerp(1, 0.45, u), (side === 'A' ? 1 : -1) * 2.2 * u * (0.6 + 0.1 * i), 1 - Math.pow(u, 3));
        }
      });
    }
    headline(['الكافيين في روبوستا', 'تقريبًا الضعف'], 335, 98, t, L[3].s, tr4.a);
  }

  // ---------------- scene 5: flavour icons
  if (t > tr4.a && t < tr5.b) {
    const a = k4;
    const gather = k5;
    drawPanels(t, a * (1 - gather), lerp(0.94, 1, k4) * (1 - 0.25 * gather));
    for (const ic of ICONS) {
      const P = iconPose(ic, t), act = iconActive(ic, t);
      const ghost = 0.32 + 0.68 * clamp(act * 1.6), sc = (0.78 + 0.22 * eob(act, 2.4)) * lerp(0.6, 1, eo(prog(t, tr4.a + 0.15, tr4.b + 0.1)));
      const x = lerp(P.x, 540, ei(gather)), y = lerp(P.y, 1070, ei(gather));
      drawIcon(ic.kind, x, y, 1.22 * sc * (1 - 0.8 * gather), P.rot + gather * (ic.side === 'A' ? 2 : -2), a * ghost * (1 - Math.pow(gather, 3)), t);
    }
    headline(['أرابيكا: حلاوة وحموضة لطيفة', 'روبوستا: قوة ومرارة وقوام ثقيل'], 335, 80, t, L[4].s, tr5.a);
  }

  // ---------------- scene 6: bags + store
  if (t > tr5.a + 0.1) {
    const fadeEnd = 1 - eio(prog(t, TL.fadeOut[0], TL.fadeOut[1]));
    const t0 = tr5.a + 0.16;
    for (const sp of SPRINKLES) {
      const ap = eio(prog(t, t0 + 0.25 + sp.p * 0.05, t0 + 0.75 + sp.p * 0.05));
      const x = sp.x + 10 * Math.sin(t * 0.9 + sp.p), y = sp.y + 14 * Math.sin(t * 1.3 + sp.p) + (1 - ap) * 30, r = sp.p + 0.4 * Math.sin(t * 0.8 + sp.p);
      if (sp.k === 'bean') drawBean(sp.p > 2 ? 'R' : 'A', { x, y, s: sp.s, rot: r }, ap);
      else drawLeaf(x, y, sp.s, r, ap);
    }
    for (const b of BAGS) {
      const p = clamp((t - t0 - b.d) / 0.6), s = eob(p, 1.9);
      const x = lerp(540, b.x, eo(p)), y = lerp(1070, b.y, eo(p)) + 12 * Math.sin(1.3 * t + b.ph) * sstep(prog(t, t0 + 0.5, t0 + 1.2));
      drawBag(b, x, y, s, b.rot * eo(p) + 0.03 * Math.sin(1.1 * t + b.ph), clamp(p * 4));
    }
    drawLogo(t, eio(prog(t, tr5.b - 0.15, tr5.b + 0.3)));
    headline(['اكتشف محاصيلنا المختصة'], 445, 92, t, L[5].s, null);
    if (fadeEnd < 1) { ctx.globalAlpha = 1 - fadeEnd; ctx.fillStyle = C.cream; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
  }

  // paper grain (very subtle)
  if (!GRAIN) GRAIN = makeGrain();
  ctx.globalAlpha = 1; ctx.drawImage(GRAIN, 0, 0);
}

window.renderFrame = renderFrame;
window.ready = (async () => {
  await Promise.all([500, 700, 800].map(w => document.fonts.load(`${w} 60px "Baloo"`, 'أرابيكا روبوستا…؟')));
  await document.fonts.ready;
  GRAIN = makeGrain();
  return true;
})();

// interactive preview when opened directly in a browser (no ?render)
if (!/render/.test(location.search)) {
  document.body.classList.add('preview');
  const q = new URLSearchParams(location.search);
  window.ready.then(() => {
    if (q.has('t')) { renderFrame(parseFloat(q.get('t'))); return; }
    const t0 = performance.now();
    const loop = now => { renderFrame(((now - t0) / 1000) % TL.end); requestAnimationFrame(loop); };
    requestAnimationFrame(loop);
  });
}
