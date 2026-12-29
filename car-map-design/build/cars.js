// Low-poly car illustrator: small parametric 3D meshes, flat shaded, written out as plain SVG polygons.
// x = forward, y = towards the viewer side, z = up. Units are roughly metres.
const INK = '#0B1A3C';
const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
const toHex = a => '#' + a.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
const mix = (a, b, t) => { const A = hex(a), B = hex(b); return toHex(A.map((v, i) => v + (B[i] - v) * t)); };
const sub = (a, b) => a.map((v, i) => v - b[i]), dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const norm = a => { const l = Math.hypot(...a) || 1; return a.map(v => v / l); };
const lerp = (a, b, t) => a + (b - a) * t, lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));

const LIGHT = norm([0.12, 0.46, 1.0]);
function shade(base, n) {
  const t = dot(n, LIGHT), white = Math.min(...hex(base)) > 215;
  const dark = Math.max(...hex(base)) < 100;
  if (t > 0.55) return mix(base, '#FFFFFF', Math.min(1, (t - 0.55) * (white ? 1.7 : dark ? 0.2 : 0.7)));
  const k = Math.min(1, (0.55 - t) / 1.1);
  const [R, G, B] = hex(base), deep = R > 200 && G > 130 && B < 130 ? '#B84A00' : G > 170 && R < 200 && B < 200 ? '#005B7A' : null;
  return mix(base, white ? '#7F92C4' : deep || mix(base, '#1A1464', 0.78), k * (white ? 0.95 : 0.9));
}

function camera(view) {
  const c = view === 'side' ? { az: 90, el: 4, dist: 30 } : { az: 40, el: 17, dist: 9.5 };
  const az = c.az * Math.PI / 180, el = c.el * Math.PI / 180, T = [0, 0, 0.6];
  const eye = [T[0] + c.dist * Math.cos(el) * Math.cos(az), T[1] + c.dist * Math.cos(el) * Math.sin(az), T[2] + c.dist * Math.sin(el)];
  const f = norm(sub(T, eye)), r = norm(cross(f, [0, 0, 1])), u = cross(r, f);
  return { eye, project: p => { const d = sub(p, eye), z = dot(d, f); return [dot(d, r) / z * c.dist, -dot(d, u) / z * c.dist, z]; } };
}

// ---- car definitions: stations [x, zBottom, halfWidthBottom, halfWidthMid, zMid, halfWidthTop, zTop, crown]
const S = (x, zb, wb, wm, zm, wt, zt, cr = .04) => ({ x, zb, wb, wm, zm, wt, zt, cr });
const SHAPES = {
  hatch: { // upright two-box
    hull: [S(1.72, .3, .66, .72, .5, .68, .76), S(1.6, .22, .78, .84, .52, .78, .88), S(.86, .2, .82, .88, .55, .82, 1.0), S(-.5, .2, .82, .88, .55, .83, 1.04), S(-1.5, .22, .8, .87, .56, .8, 1.06), S(-1.66, .32, .7, .8, .56, .74, 1.0)],
    cab: { x: [.92, .34, -1.22, -1.6], h: .6, in: .17, rear: .1, pillars: [.47] }, wheels: [1.1, -1.08], R: .33,
    lamp: [.42, .92, .3, .8], accent: '#5B6478', rust: true, bumper: true, flare: .02
  },
  rally: { // three-box with scoop, wing, mud flaps
    hull: [S(1.95, .28, .7, .76, .48, .72, .7), S(1.8, .18, .84, .88, .5, .8, .82), S(.82, .18, .86, .9, .52, .84, .96), S(-.9, .2, .86, .9, .54, .84, 1.0), S(-1.05, .2, .86, .9, .54, .84, 1.0), S(-1.86, .22, .84, .88, .56, .8, 1.0), S(-1.98, .34, .74, .8, .56, .74, .92)],
    cab: { x: [.86, .16, -.78, -1.34], h: .5, in: .19, pillars: [.5] }, wheels: [1.2, -1.2], R: .35,
    lamp: [.36, .92, .35, .8], accent: '#FFD23F', scoop: [.95, 1.45, .22, .1], wing: { x: -1.72, z: 1.42, w: .84, c: .34 }, stripe: 'side', flaps: true, splitter: true, flare: .05, foglamps: true
  },
  estate: { // the brick
    hull: [S(2.02, .3, .78, .82, .5, .8, .84, .01), S(1.92, .24, .82, .86, .52, .82, .92, .01), S(.8, .22, .84, .87, .54, .83, .98, .01), S(-1.9, .22, .84, .87, .54, .83, 1.02, .01), S(-2.04, .3, .8, .85, .54, .81, 1.0, .01)],
    cab: { x: [.84, .4, -1.82, -1.98], h: .54, in: .1, pillars: [.36, .68] }, wheels: [1.24, -1.22], R: .33,
    lamp: [.5, .95, .34, .84], square: true, bumper: true, accent: '#8A5A33', rack: true, stripe: 'trim', flare: .015
  },
  muscle: { // long bonnet, short fastback tail, twin stripes
    hull: [S(2.12, .34, .74, .8, .52, .76, .8, .02), S(1.98, .22, .84, .9, .54, .82, .92, .05), S(.42, .2, .86, .91, .54, .85, 1.0, .06), S(-1.0, .22, .86, .94, .58, .87, 1.06, .02), S(-1.92, .26, .84, .9, .6, .82, 1.04, .02), S(-2.04, .36, .76, .84, .6, .78, .94, .02)],
    cab: { x: [.46, -.12, -.72, -1.62], h: .42, in: .22, pillars: [.56] }, wheels: [1.34, -1.28], R: .37,
    lamp: [.52, .9, .34, .78], accent: '#14224A', stripe: 'top', scoop: [.75, 1.3, .24, .1], flare: .03
  },
  compact: { // tiny lift-back with roof spoiler and big flares
    hull: [S(1.7, .26, .62, .7, .46, .66, .6), S(1.54, .16, .76, .84, .48, .76, .74), S(.66, .16, .8, .86, .5, .8, .9), S(-.9, .18, .8, .86, .52, .8, .96), S(-1.54, .2, .78, .84, .54, .76, .96), S(-1.68, .32, .66, .76, .54, .7, .84)],
    cab: { x: [.72, .06, -.66, -1.42], h: .48, in: .2, pillars: [.62] }, wheels: [1.04, -1.04], R: .34,
    lamp: [.3, .94, .36, .74], accent: '#22D3C5', roofSpoiler: true, flare: .09, splitter: true, stripe: 'slash'
  },
  slick: { // low, rounded coupé
    hull: [S(1.92, .24, .6, .68, .38, .6, .5, .05), S(1.7, .16, .78, .86, .44, .76, .66, .07), S(1.1, .16, .82, .9, .48, .83, .84, .04), S(.45, .16, .82, .88, .48, .8, .86, .05), S(-.5, .16, .82, .88, .5, .8, .88, .05), S(-1.15, .18, .84, .92, .52, .84, .96, .03), S(-1.76, .22, .78, .86, .54, .74, .86, .04), S(-1.9, .34, .64, .74, .54, .64, .74, .04)],
    cab: { x: [.6, -.1, -.62, -1.32], h: .4, in: .24, pillars: [.72] }, wheels: [1.16, -1.16], R: .35,
    hoodlamp: true, lamp: [.2, .82, .3, .9], accent: '#FFE24A', duck: true, flare: .04, splitter: true, stripe: 'center'
  },
  tuner: { // chunky coupé, tall wing
    hull: [S(1.98, .26, .72, .8, .46, .76, .68, .02), S(1.84, .16, .86, .92, .5, .84, .82, .04), S(.74, .16, .88, .93, .52, .86, .94, .06), S(-1.0, .18, .88, .94, .54, .87, 1.0, .02), S(-1.86, .2, .86, .92, .56, .84, 1.0, .02), S(-1.98, .34, .76, .84, .56, .78, .9, .02)],
    cab: { x: [.8, .06, -.72, -1.36], h: .44, in: .2, pillars: [.62] }, wheels: [1.26, -1.2], R: .37,
    lamp: [.34, .94, .4, .76], accent: '#B8F23C', wing: { x: -1.74, z: 1.52, w: .92, c: .36, tall: true }, vents: true, splitter: true, skirt: true, flare: .06, stripe: 'low'
  },
  fastback: { // rear-heavy, one falling line from roof to tail
    hull: [S(1.86, .26, .62, .7, .42, .64, .56, .02), S(1.66, .16, .78, .85, .46, .76, .74, .0), S(1.1, .16, .82, .88, .48, .8, .86, -.05), S(.62, .16, .82, .86, .5, .79, .9, -.02), S(-.5, .16, .84, .9, .52, .82, .94, .04), S(-1.2, .18, .88, .97, .54, .88, .98, .06), S(-1.78, .22, .84, .92, .54, .78, .82, .06), S(-1.92, .34, .7, .78, .5, .66, .68, .04)],
    cab: { x: [.72, .06, -.52, -1.66], h: .42, in: .23, pillars: [.5] }, wheels: [1.16, -1.16], R: .36,
    lamp: [.4, .92, .5, .96], hexlamp: true, accent: '#14224A', flare: .04, stripe: 'low', engineSlots: true, duck: true
  },
  wedge: { // cab-forward supercar
    hull: [S(2.08, .2, .66, .74, .32, .7, .4, .01), S(1.9, .13, .84, .9, .38, .8, .5, .02), S(1.05, .13, .88, .95, .44, .86, .74, .0), S(.1, .13, .86, .9, .46, .82, .8, .03), S(-.5, .13, .88, .96, .5, .88, .88, .03), S(-1.25, .15, .9, 1.0, .54, .9, .94, .03), S(-1.86, .2, .86, .94, .56, .82, .88, .03), S(-1.98, .34, .74, .84, .56, .74, .78, .03)],
    cab: { x: [1.02, -.02, -.5, -1.5], h: .36, in: .26, pillars: [.6] }, wheels: [1.28, -1.22], R: .37,
    hoodlamp: true, lamp: [.2, .94, .3, .86], accent: '#12D6A0', intake: true, splitter: true, wing: { x: -1.7, z: 1.2, w: .94, c: .32 }, flare: .04, skirt: true
  },
  longtail: { // low mid-engine car with long flowing tail and hoop wing
    hull: [S(2.0, .2, .6, .68, .32, .58, .42, .04), S(1.78, .13, .8, .87, .4, .74, .58, .02), S(1.2, .13, .86, .95, .46, .86, .8, -.08), S(.6, .13, .84, .88, .46, .79, .76, .02), S(-.3, .13, .84, .88, .48, .8, .82, .03), S(-1.1, .15, .9, 1.0, .54, .9, .96, -.02), S(-1.9, .2, .88, .96, .56, .8, .86, .0), S(-2.2, .32, .74, .84, .54, .7, .72, .02)],
    cab: { x: [.82, .08, -.42, -1.72], h: .38, in: .27, pillars: [.42] }, wheels: [1.24, -1.2], R: .37,
    hoodlamp: true, lamp: [.35, .85, .35, 1], accent: '#FFD23F', hoop: true, splitter: true, scoopRoof: true, flare: .05, stripe: 'center'
  }
};

function build(shape, paint, opt = {}) {
  const d = SHAPES[shape], cam = camera(opt.view || 'front'), side = opt.view === 'side';
  const layers = [];
  const face = (pts, color, o = {}) => ({ pts, color, ...o });
  const acc = d.accent, GLASS = '#1D3E78', RUB = '#1B2438', DARK = '#1A2747';

  const emit = (faces, o = {}) => {
    const out = [];
    for (const f of faces) {
      let n = f.pts.length > 2 ? norm(cross(sub(f.pts[1], f.pts[0]), sub(f.pts[2], f.pts[0]))) : [0, 0, 1];
      const c = f.pts.reduce((s, p) => s.map((v, i) => v + p[i] / f.pts.length), [0, 0, 0]);
      if (f.out && dot(n, sub(c, f.out)) < 0) n = n.map(v => -v);
      if (!f.two && dot(n, sub(cam.eye, c)) <= 0) continue;
      if (f.two && dot(n, sub(cam.eye, c)) < 0) n = n.map(v => -v);
      const P = f.pts.map(cam.project);
      out.push({ P, z: P.reduce((s, p) => s + p[2], 0) / P.length, fill: f.flat ? f.color : shade(f.color, n), line: f.line, sw: f.sw });
    }
    if (o.sort !== false) out.sort((a, b) => b.z - a.z);
    layers.push(...out);
  };
  const box = (x0, x1, y0, y1, z0, z1, col, o = {}) => {
    const c = [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2], dz = o.tilt || 0;
    const v = (x, y, z) => [x, y, z + (x === x1 ? -dz : 0)];
    return [[[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], [[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]], [[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]], [[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]]]
      .map(q => face(q.map(p => v(...p)), col, { out: c }));
  };

  // hull rings
  const ring = s => [[s.x, 0, s.zb], [s.x, s.wb, s.zb], [s.x, s.wm, s.zm], [s.x, s.wt, s.zt], [s.x, 0, s.zt + s.cr]];
  const H = d.hull, R = H.map(ring), mir = p => [p[0], -p[1], p[2]];
  const at = (x, k) => { let i = 0; while (i < H.length - 2 && x < H[i + 1].x) i++; const t = (x - H[i].x) / (H[i + 1].x - H[i].x); return lerp(H[i][k], H[i + 1][k], t); };
  // point on hull surface: i station index (fraction), seg 1..3, v along the segment
  const surf = (x, seg, v, m = 1) => { let i = 0; while (i < R.length - 2 && x < R[i + 1][0][0]) i++; const t = (x - R[i][0][0]) / (R[i + 1][0][0] - R[i][0][0]); const a = lerp3(R[i][seg], R[i + 1][seg], t), b = lerp3(R[i][seg + 1], R[i + 1][seg + 1], t), p = lerp3(a, b, v); const c = [p[0], 0, .5]; const n = norm(sub(p, c)); return [p[0], (p[1] + n[1] * .004) * m, p[2] + .004]; };
  const paint2 = paint;

  // wheels (near ones first as tyres that show below the hull)
  const circle = (x, y, r, n = 14, z = d.R, ph = 0) => Array.from({ length: n }, (_, i) => { const a = (i + ph) / n * 2 * Math.PI; return [x + r * Math.cos(a), y, z + r * Math.sin(a)]; });
  const wm = x => at(x, 'wm') + (d.flare || 0);
  const tyre = (x, y0, y1) => { const a = circle(x, y0, d.R), b = circle(x, y1, d.R); return [...a.map((p, i) => { const j = (i + 1) % a.length; return face([p, a[j], b[j], b[i]], RUB, { out: [x, (y0 + y1) / 2, d.R] }); }), face(a, RUB, { two: true }), face(b, RUB, { two: true })]; };
  for (const x of d.wheels) emit(tyre(x, -wm(x) + .02, -wm(x) + .3).map(f => ({ ...f, pts: f.pts.map(p => [p[0], p[1], Math.min(p[2], .42)]) })));
  for (const x of d.wheels) emit(tyre(x, wm(x) - .3, wm(x) - .01));
  emit([face([[H[0].x - .15, -.6, .14], [H[0].x - .15, .6, .14], [H.at(-1).x + .15, .6, .14], [H.at(-1).x + .15, -.6, .14]], DARK, { flat: true, two: true })]);

  if (d.splitter) emit(box(H[0].x - .5, H[0].x + .07, -H[1].wb - .02, H[1].wb + .02, H[0].zb - .09, H[0].zb - .02, acc));
  // hull
  const hull = [];
  for (let i = 0; i < R.length - 1; i++) for (let s = 0; s < 4; s++) for (const m of [p => p, mir]) {
    const q = [R[i][s], R[i + 1][s], R[i + 1][s + 1], R[i][s + 1]].map(m), c = [(H[i].x + H[i + 1].x) / 2, 0, (H[i].zb + H[i].zt + H[i + 1].zb + H[i + 1].zt) / 4];
    const col = s === 0 ? DARK : paint2;
    if (s === 3) { hull.push(face([q[0], q[1], q[2]], col, { out: c }), face([q[0], q[2], q[3]], col, { out: c })); }
    else hull.push(face(q, col, { out: c }));
  }
  const cap = (r, o) => { const pts = [r[1], r[2], r[3], r[4], mir(r[3]), mir(r[2]), mir(r[1])]; hull.push(face(pts, paint2, { out: o })); };
  cap(R[0], [0, 0, .5]); cap(R.at(-1), [0, 0, .5]);
  emit(hull);

  // --- surface details
  const det = [], X0 = H[0].x, N = H[0];
  const capPt = (y, v) => [X0 + .006, y, lerp(N.zb, N.zt, v)];
  const wAt = v => { const z = lerp(N.zb, N.zt, v); return z < N.zm ? lerp(N.wb, N.wm, (z - N.zb) / (N.zm - N.zb)) : lerp(N.wm, N.wt, (z - N.zm) / (N.zt - N.zm)); };
  // lower air opening: plain trapezoid, no grille signature
  det.push(face([capPt(-.44, .1), capPt(.44, .1), capPt(.52, .36), capPt(-.52, .36)], DARK, { flat: true, two: true }));
  if (d.bumper) det.push(face([capPt(-N.wb, 0), capPt(N.wb, 0), capPt(wAt(.4), .4), capPt(-wAt(.4), .4)], '#5B6478', { two: true }), face([surf(X0 - .001, 1, 0), surf(X0 - .3, 1, 0), surf(X0 - .3, 1, .8), surf(X0 - .001, 1, .8)], '#5B6478', { two: true }));
  if (d.bumper) det.push(face([capPt(-.4, .1), capPt(.4, .1), capPt(.4, .28), capPt(-.4, .28)], DARK, { flat: true, two: true }));
  const [la, lb, lc, le] = d.lamp;
  if (d.hoodlamp) for (const m of [1, -1]) {
    const L = [[.06, .12], [.1, .46], [.3, .42], [.56, .1]].map(([a, v]) => [X0 - a, v]), c = [X0 - .24, .27];
    det.push(face(L.map(([x, v]) => surf(x, 3, v, m)), INK, { flat: true, two: true, line: 1 }), face(L.map(([x, v]) => surf(c[0] + (x - c[0]) * .74, 3, c[1] + (v - c[1]) * .7, m)), '#FFF6C9', { flat: true, two: true }));
  }
  else for (const m of [1, -1]) {
    const yo = v => wAt(v) * .97;
    let pts = [[yo(lc) * la + .02, lc + (d.square ? 0 : .1)], [yo(lc) * lb, lc], [yo(le) * lb, le], [yo(le) * (la + .06), le]];
    pts = pts.map(([y, v]) => [y, lerp(.42, .97, (v - .3) / .7)]);
    if (d.hexlamp) { const cy = N.wt * .7, r = .17; pts = [[-r, 0], [-r * .5, -.28], [r * .5, -.28], [r, 0], [r * .5, .28], [-r * .5, .28]].map(([a, b]) => [cy + a, .68 + b]); }
    det.push(face(pts.map(([y, v]) => capPt(y * m, v)), INK, { flat: true, two: true }));
    const cy = pts.reduce((s, p) => s + p[0], 0) / pts.length, cv = pts.reduce((s, p) => s + p[1], 0) / pts.length;
    det.push(face(pts.map(([y, v]) => { const p = capPt((cy + (y - cy) * .8) * m, cv + (v - cv) * .72); p[0] += .004; return p; }), '#FFF6C9', { flat: true, two: true }));
    if (d.foglamps) det.push(face([[.2, .44], [.36, .44], [.36, .62], [.2, .62]].map(([y, v]) => { const p = capPt(y * m, v); p[0] += .004; return p; }), '#FFE24A', { flat: true, two: true, line: 1 }));
  }
  const rear = H.at(-1);
  for (const m of [1]) { // side sliver of the tail lamp
    det.push(face([surf(rear.x + .02, 2, .35, m), surf(rear.x + .26, 2, .4, m), surf(rear.x + .26, 2, .85, m), surf(rear.x + .02, 2, .85, m)], '#E3202E', { flat: true, two: true, line: 1 }));
    det.push(face([surf(X0 - .02, 2, .3, m), surf(X0 - .13, 2, .35, m), surf(X0 - .13, 2, .8, m), surf(X0 - .02, 2, .8, m)], '#FFB02E', { flat: true, two: true }));
  }
  // paint accents
  const strip = (x0, x1, seg, v0, v1, col, m = 1, n = 6) => { for (let i = 0; i < n; i++) { const a = lerp(x0, x1, i / n), b = lerp(x0, x1, (i + 1) / n); det.push(face([surf(a, seg, v0, m), surf(b, seg, v0, m), surf(b, seg, v1, m), surf(a, seg, v1, m)], col, { two: true })); } };
  const cx = d.cab.x, topStripe = (y0, y1, col, xs) => { for (let i = 0; i < H.length - 1; i++) { const a = Math.min(xs[0], H[i].x), b = Math.max(xs[1], H[i + 1].x); if (a <= b) continue; for (const m of [1, -1]) { const p = (x, y) => surf(x, 3, 1 - y / at(x, 'wt'), m); det.push(face([p(a, y0), p(b, y0), p(b, y1), p(a, y1)], col, { two: true })); } } };
  if (d.stripe === 'top') topStripe(.07, .26, acc, [X0, cx[0]]);
  if (d.stripe === 'center') topStripe(0, .15, acc, [X0, cx[0]]);
  if (d.stripe === 'side') { strip(1.7, -1.7, 1, .62, .98, acc); strip(1.7, -1.7, 2, .02, .2, '#E3202E'); }
  if (d.stripe === 'trim') strip(1.9, -1.9, 1, .72, 1, DARK);
  if (d.stripe === 'low') strip(1.75, -1.75, 1, .12, .5, acc);
  if (d.stripe === 'slash') det.push(face([surf(.1, 1, .1), surf(-.25, 1, .1), surf(-.62, 2, .9), surf(-.27, 2, .9)], acc, { flat: true, two: true }), face([surf(-.36, 1, .1), surf(-.5, 1, .1), surf(-.87, 2, .9), surf(-.73, 2, .9)], acc, { flat: true, two: true }));
  if (d.vents) for (const m of [1, -1]) det.push(face([surf(1.42, 3, .35, m), surf(1.12, 3, .35, m), surf(1.12, 3, .72, m), surf(1.3, 3, .72, m)], DARK, { flat: true, two: true }));
  // doors
  const dA = lerp(cx[0], cx[1], .3), dB = shape === 'estate' ? -.5 : lerp(cx[1], cx[2], .95);
  if (d.intake) det.push(face([surf(-.12, 1, .3), surf(-.78, 1, .75), surf(-.78, 2, .75), surf(-.35, 2, .5)], DARK, { flat: true, two: true }));
  emit(det, { sort: false });
  const line = (pts, w = 1) => layers.push({ P: pts.map(cam.project), stroke: INK, sw: w });
  line([surf(dA, 2, .96), surf(dA - .02, 2, .1), surf(dA - .04, 1, .3), surf(dB, 1, .3), surf(dB - .06, 2, .1), surf(dB - .03, 2, .96)], .8);
  line([surf(dB + .3, 2, .55), surf(dB + .1, 2, .55)], 1.5);
  if (d.rust && opt.rust > 0) {
    const spots = [[.62, 1, .8, .2, .8], [-1.28, 1, .5, .26, 1.1], [.02, 1, .2, .3, .7], [-.52, 2, .5, .16, .8], [1.25, 3, .35, .22, .5]];
    const f = [];
    spots.slice(0, opt.rust).forEach(([x, s, v, r, k], i) => {
      const o = (rr, ph) => Array.from({ length: 7 }, (_, j) => { const a = (j + ph) / 7 * 2 * Math.PI, q = rr * (j % 2 ? .72 : 1); return surf(x + q * Math.cos(a), s, Math.max(0.02, Math.min(.98, v + q * k * 1.6 * Math.sin(a)))); });
      f.push(face(o(r, 0), '#8E4A1F', { flat: true, two: true }), face(o(r * .6, .4), '#C8702B', { flat: true, two: true }));
    });
    emit(f, { sort: false });
  }
  // arches + flares + wheels on the near side
  const arches = [];
  for (const x of d.wheels) {
    const y = at(x, 'wm') + .006, r = d.R * 1.2, zc = d.R + .02, arc = (rr, yy, n = 9) => Array.from({ length: n }, (_, i) => { const a = Math.PI * i / (n - 1); return [x + rr * Math.cos(a), yy, zc + rr * Math.sin(a)]; });
    const foot = (rr, yy) => [[x - rr, yy, Math.min(zc, .2)], ...[...arc(rr, yy)].reverse(), [x + rr, yy, Math.min(zc, .2)]];
    if (d.flare) { const A = foot(r + .11, at(x, 'wm') - .05), B = foot(r + .03, y + d.flare); for (let i = 0; i < A.length - 1; i++) arches.push(face([A[i], A[i + 1], B[i + 1], B[i]], paint2, { two: true, out: undefined })); }
    arches.push(face(foot(r + .03, y + d.flare), '#101A33', { flat: true, two: true }));
  }
  emit(arches, { sort: false });
  if (d.skirt) emit(box(d.wheels[1] + .5, d.wheels[0] - .5, at(0, 'wb') - .1, at(0, 'wm') + .05, .1, .2, acc));
  if (d.flaps) emit([face([[d.wheels[0] - .46, at(0, 'wm') - .2, .42], [d.wheels[0] - .46, at(0, 'wm') + .06, .42], [d.wheels[0] - .5, at(0, 'wm') + .06, .1], [d.wheels[0] - .5, at(0, 'wm') - .2, .1]], '#E3202E', { two: true })]);
  for (const x of d.wheels) {
    const y = wm(x) + .012, W = [];
    W.push(face(circle(x, y, d.R, 16), RUB, { flat: true, two: true, line: 1 }));
    W.push(face(circle(x, y + .004, d.R * .7, 12), '#8FA0C0', { flat: true, two: true }));
    W.push(face(circle(x, y + .006, d.R * .6, 12), '#26324F', { flat: true, two: true }));
    const rim = d.rust && opt.rust > 2 ? '#A9B2C4' : (d.accent === '#14224A' || d.rust || d.rack ? '#E9EEF8' : acc);
    for (let k = 0; k < 5; k++) { const a = k / 5 * 2 * Math.PI + .3, q = (r, da) => [x + r * Math.cos(a + da), y + .008, d.R + r * Math.sin(a + da)]; W.push(face([q(d.R * .12, -1), q(d.R * .66, -.24), q(d.R * .66, .24), q(d.R * .12, 1)], rim, { flat: true, two: true })); }
    W.push(face(circle(x, y + .01, d.R * .2, 8), INK, { flat: true, two: true }));
    emit(W, { sort: false });
  }

  // rear wing goes behind the cabin
  const post = (x, z0, z1, y) => box(x - .05, x + .06, y - .035, y + .035, z0, z1, DARK);
  if (d.wing) { const w = d.wing, z0 = at(w.x, 'zt'); emit([...post(w.x, z0, w.z, -.5), ...post(w.x, z0, w.z, .5)]); emit(box(w.x - w.c / 2, w.x + w.c / 2, -w.w, w.w, w.z, w.z + .05, paint, { tilt: .05 })); emit(box(w.x - w.c / 2 - .02, w.x + w.c / 2 + .03, w.w, w.w + .05, w.z - .14, w.z + .14, acc)); emit(box(w.x - w.c / 2 - .02, w.x + w.c / 2 + .03, -w.w - .05, -w.w, w.z - .14, w.z + .14, acc)); }
  if (d.duck) { const x = rear.x + .16, z = at(x, 'zt'), w = at(x, 'wt'); emit(box(x - .16, x + .1, -w, w, z, z + .12, paint, { tilt: .1 })); }
  if (d.hoop) { const x = rear.x + .3, w = .9, z = 1.12; emit([...box(x - .16, x + .2, -w - .06, -w, .8, z, acc), ...box(x - .16, x + .2, w, w + .06, .8, z, acc)]); emit(box(x - .16, x + .2, -w, w, z - .04, z + .03, paint, { tilt: .04 })); }

  // cabin
  const C = d.cab, zr = Math.max(at(cx[1], 'zt'), at(cx[2], 'zt')) + C.h - .06;
  const wB = x => at(x, 'wt') * .97, wR = wB(cx[1]) - C.in;
  const bz = x => at(x, 'zt') - .005;
  const A = [cx[0], wB(cx[0]) * .93, bz(cx[0])], B = [cx[1], wR, zr], D = [cx[2], wR * .97, zr - .02], E = [cx[3], wB(cx[3]) * .9, bz(cx[3])];
  const cc = [(cx[0] + cx[3]) / 2, 0, zr - .3], cr = .05, mid = p => [p[0], 0, p[2] + cr];
  const cab = [];
  for (const m of [p => p, mir]) {
    cab.push(face([A, B, D, E].map(m), paint, { out: cc }));
    cab.push(face([B, D, mid(D), mid(B)].map(m), paint, { out: cc }));
    cab.push(face([D, E, [E[0], 0, E[2] + .02], mid(D)].map(m), paint, { out: cc }));
    cab.push(face([A, B, mid(B), [A[0], 0, A[2] + .02]].map(m), paint, { out: cc }));
  }
  emit(cab);
  const gl = [];
  // windscreen, one piece with a light sweep
  const ws = (u, v) => { const a = lerp3(A, B, v), m = lerp3([A[0], 0, A[2] + .02], mid(B), v); const y = Math.abs(u); const p = lerp3(m, a, y); return [p[0] + .006, p[1] * Math.sign(u || 1), p[2] + .006]; };
  if (!side) {
    gl.push(face([ws(-.9, .07), ws(0, .07), ws(.9, .07), ws(.88, .9), ws(0, .92), ws(-.88, .9)], GLASS, { flat: true, two: true, line: 1 }));
    gl.push(face([ws(-.62, .1), ws(-.18, .1), ws(.2, .88), ws(-.2, .88)], '#5FA8EE', { flat: true, two: true }), face([ws(.02, .1), ws(.16, .1), ws(.52, .88), ws(.38, .88)], '#5FA8EE', { flat: true, two: true }));
  }
  const sw = (u, v) => { const bot = lerp3(A, E, u), xT = lerp(B[0], D[0], Math.max(0, Math.min(1, (bot[0] - B[0]) / (D[0] - B[0])))); // vertical lines on the side glass
    const p = lerp3(bot, lerp3(B, D, u), v); return [p[0], p[1] + .006, p[2] + .004]; };
  const P = [0, ...C.pillars, 1];
  for (let i = 0; i < P.length - 1; i++) {
    const g = .028, u0 = P[i] + (i ? g : .075), u1 = P[i + 1] - (i < P.length - 2 ? g : (d.cab.x[3] < d.cab.x[2] - .6 ? .16 : .08));
    gl.push(face([sw(u0, .1), sw(u1, .1), sw(u1, .86), sw(u0 + (i ? 0 : .02), .86)], GLASS, { flat: true, two: true, line: 1 }));
    const k = lerp(u0, u1, .25), k2 = lerp(u0, u1, .55);
    gl.push(face([sw(k, .12), sw(k2, .12), sw(k2 - .02, .84), sw(k - .02, .84)], '#5FA8EE', { flat: true, two: true }));
  }
  emit(gl, { sort: false });
  const top = [];
  const roofP = (t, y, o = .006) => { const a = lerp3(B, D, t); return [a[0], y * a[1], a[2] + cr * (1 - Math.abs(y)) + o]; };
  if (d.stripe === 'top') for (const m of [1, -1]) top.push(face([roofP(0, .1 * m), roofP(1, .1 * m), roofP(1, .42 * m), roofP(0, .42 * m)], acc, { two: true }));
  if (d.stripe === 'center') for (const m of [1, -1]) top.push(face([roofP(0, 0), roofP(1, 0), roofP(1, .24 * m), roofP(0, .24 * m)], acc, { two: true }));
  emit(top, { sort: false });
  if (d.scoop) { const [x0, x1, w, h] = d.scoop, z = at(x0, 'zt') + .01; emit(box(x0, x1, -w, w, z, z + h, paint, { tilt: .02 })); emit([face([[x1 + .005, -w * .82, z + .015], [x1 + .005, w * .82, z + .015], [x1 + .005, w * .82, z + h - .035], [x1 + .005, -w * .82, z + h - .035]], DARK, { flat: true, two: true })]); }
  if (d.scoopRoof) { emit(box(cx[2] - .1, cx[1] - .1, -.16, .16, zr + .02, zr + .15, paint)); emit([face([[cx[1] - .095, -.12, zr + .05], [cx[1] - .095, .12, zr + .05], [cx[1] - .095, .12, zr + .13], [cx[1] - .095, -.12, zr + .13]], DARK, { flat: true, two: true })]); }
  if (d.roofSpoiler) emit(box(cx[2] - .42, cx[2] + .06, -wR - .02, wR + .02, zr + .0, zr + .07, acc, { tilt: -.02 }));
  if (d.rack) { emit([...box(cx[2] + .1, cx[1] - .1, -wR + .02, -wR + .07, zr + .06, zr + .11, DARK), ...box(cx[2] + .1, cx[1] - .1, wR - .07, wR - .02, zr + .06, zr + .11, DARK)]); emit(box(-1.3, -.55, -.5, .5, zr + .1, zr + .4, '#C98B4B')); emit(box(-.5, .02, -.42, .36, zr + .1, zr + .3, '#E3202E')); emit(box(-1, -.86, -.51, .51, zr + .1, zr + .41, '#FFD23F')); }
  // mirror
  { const x = lerp(cx[0], cx[1], .35), y = wB(x); emit(box(x - .06, x + .08, y - .02, y + .17, bz(x) + .1, bz(x) + .23, paint)); if (!side) emit(box(x - .06, x + .08, -y - .17, -y + .02, bz(x) + .1, bz(x) + .23, paint)); }

  return { layers, shadow: [[X0 + .1, -.95, 0], [X0 + .1, .85, 0], [X0 - .2, 1.12, 0], [rear.x + .2, 1.12, 0], [rear.x - .1, .85, 0], [rear.x - .1, -.95, 0]].map(cam.project) };
}

// returns an SVG group fitted into the box x,y,w,h (bottom aligned). scale is shared by all cars unless fit is set
function carSVG(car, paint, box, opt = {}) {
  const { layers, shadow } = build(car.shape, paint, opt);
  if (opt.view === 'side') for (const l of layers) l.P = l.P.map(p => [-p[0], p[1], p[2]]); // side views drive to the right
  const drawShadow = opt.shadow !== false && opt.view !== 'side', all = [...layers.flatMap(l => l.P), ...(drawShadow ? shadow : [])], xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const ol = opt.outline ?? 1, pad = box.w * .012 * ol;
  const k = Math.min((box.w - 2 * pad) / (x1 - x0), (box.h - 2 * pad) / (y1 - y0));
  const ox = box.x + (box.w - (x1 - x0) * k) / 2 - x0 * k, oy = box.y + box.h - pad - y1 * k;
  const f = v => +v.toFixed(1), pt = P => P.map(p => f(ox + p[0] * k) + ',' + f(oy + p[1] * k)).join(' ');
  const u = box.w / 1000, thick = 22 * u * ol;
  let s = '';
  if (drawShadow) s += `<polygon points="${pt(shadow)}" fill="${INK}" opacity=".28"/>`;
  if (opt.silhouette) return s + `<g fill="${opt.silhouette}" stroke="${opt.silhouette}" stroke-width="${f(6 * u)}" stroke-linejoin="round">${layers.filter(l => l.fill).map(l => `<polygon points="${pt(l.P)}"/>`).join('')}</g>`;
  s += `<g fill="${INK}" stroke="${INK}" stroke-width="${f(thick)}" stroke-linejoin="round">${layers.filter(l => l.fill).map(l => `<polygon points="${pt(l.P)}"/>`).join('')}</g>`;
  s += `<g stroke-linejoin="round" stroke-linecap="round">${layers.map(l => l.fill
    ? `<polygon points="${pt(l.P)}" fill="${l.fill}" stroke="${l.line ? INK : l.fill}" stroke-width="${f((l.line ? 7 * l.line : 1.6) * u)}"/>`
    : `<polyline points="${pt(l.P)}" fill="none" stroke="${l.stroke}" stroke-width="${f(5 * l.sw * u)}"/>`).join('')}</g>`;
  return s;
}
module.exports = { carSVG, mix, INK, hex, SHAPES };
