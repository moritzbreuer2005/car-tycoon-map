// Shared drawing kit: palette, fitted text, chamfered panels, symbols, icons and the race-track backdrop.
const fs = require('fs'), path = require('path'), opentype = require('opentype.js');
const { mix, INK, carSVG } = require('./cars.js');
const ROOT = path.join(__dirname, '..');
const DATA = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/design-data.json')));
const TEXTS = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/texts.json')));

const C = {
  ink: INK, blue: '#1F5BFF', blueLight: '#4C83FF', blueDark: '#123BC2', navy: '#14296B', well: '#0E1E4D',
  gold: '#FFC21A', goldLight: '#FFE47A', goldDark: '#EE8E00', white: '#FFFFFF', paper: '#EAF2FF',
  red: '#F2363F', green: '#2FC75B', greenLight: '#6BE58A', greenDark: '#149345', steel: '#5A6B8F', steelDark: '#3A4768',
  ice: '#C9F6FF', iceMid: '#74DBFF', iceDark: '#2FA6E6', orange: '#FF8A1F'
};
const load = f => { const b = fs.readFileSync(path.join(ROOT, 'fonts', f)); return opentype.parse(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)); };
const FONTS = { display: { f: load('Kanit-BlackItalic.ttf'), css: 'font-family="Kanit" font-weight="900" font-style="italic"', over: .13 }, text: { f: load('Kanit-ExtraBold.ttf'), css: 'font-family="Kanit" font-weight="800"', over: .03 } };
for (const k in FONTS) FONTS[k].cap = FONTS[k].f.tables.os2.sCapHeight / FONTS[k].f.unitsPerEm;
const width = (s, font) => FONTS[font].f.getAdvanceWidth(s, 1000) / 1000;

let uid = 0; const reset = () => { uid = 0; };
const n1 = v => +v.toFixed(1), esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const t = k => { if (!(k in TEXTS)) throw Error('missing text key ' + k); return TEXTS[k].text; };

// Text that always stays inside its box {x,y,w,h}. h is the cap height available.
function T(str, b, o = {}) {
  str = String(str); const font = o.font || 'display', F = FONTS[font], sw = o.sw ?? .17, a = o.align || 'm';
  const size = Math.min(o.size || 1e4, b.h / (F.cap + (o.stroke === null ? 0 : sw)), b.w / (width(str, font) + F.over + (o.stroke === null ? 0 : sw)));
  const x = a === 'm' ? b.x + b.w / 2 : a === 'l' ? b.x + size * (sw / 2 + .02) : b.x + b.w - size * (sw / 2 + F.over), y = b.y + b.h / 2 + size * F.cap / 2;
  const st = o.stroke === null ? '' : ` stroke="${o.stroke || INK}" stroke-width="${n1(size * sw)}" stroke-linejoin="round" paint-order="stroke"`;
  const anchor = { m: 'middle', l: 'start', r: 'end' }[a], base = `${F.css} font-size="${n1(size)}" text-anchor="${anchor}"`;
  let s = '';
  if (o.drop) s += `<text x="${n1(x)}" y="${n1(y + size * o.drop)}" ${base} fill="${INK}"${st} aria-hidden="true">${esc(str)}</text>`;
  return s + `<text x="${n1(x)}" y="${n1(y)}" ${base} fill="${o.fill || C.white}"${st} data-fit="${[b.x, b.y, b.w, b.h].map(n1).join(' ')}"${o.ok ? ' data-ok="1"' : ''}>${esc(str)}</text>`;
}
const same = (strs, b, font = 'display', sw = .17) => Math.min(b.h / (FONTS[font].cap + sw), ...strs.map(s => b.w / (width(s, font) + FONTS[font].over + sw)));

const poly = (pts, fill, extra = '') => `<polygon points="${pts.map(p => p.map(n1).join(',')).join(' ')}" fill="${fill}" ${extra}/>`;
const rect = (x, y, w, h, fill, extra = '') => `<rect x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(h)}" fill="${fill}" ${extra}/>`;
const P = (d, fill, extra = '') => `<path d="${d}" fill="${fill}" ${extra}/>`;
const chamfer = (x, y, w, h, c) => [[x + c, y], [x + w - c, y], [x + w, y + c], [x + w, y + h - c], [x + w - c, y + h], [x + c, y + h], [x, y + h - c], [x, y + c]];
const clip = (pts, inner) => { const id = 'c' + ++uid; return `<clipPath id="${id}">${poly(pts, '#000')}</clipPath><g clip-path="url(#${id})">${inner}</g>`; };
const kerb = (x, y, w, h, n = Math.max(4, Math.round(w / h / 1.7))) => { let s = rect(x, y, w, h, C.white); const k = w / n, sl = h * .55; for (let i = 0; i <= n; i += 2) s += poly([[x + i * k + sl, y], [x + (i + 1) * k + sl, y], [x + (i + 1) * k - sl, y + h], [x + i * k - sl, y + h]], C.red); return s; };
const checker = (x, y, w, h, q, a = C.white, b = INK) => { let s = rect(x, y, w, h, a); for (let i = 0; i * q < w; i++) for (let j = 0; j * q < h; j++) if ((i + j) % 2) s += rect(x + i * q, y + j * q, Math.min(q, w - i * q), Math.min(q, h - j * q), b); return s; };

// Signature shape: low-poly "pit board" – chamfered corners, two facet planes, optional kerb strip
function board(x, y, w, h, o = {}) {
  const c = o.c ?? Math.min(w, h) * .12, ol = o.ol ?? Math.max(5, Math.min(w, h) * .028), f = o.fill || C.blue, k = o.kerb ? (o.kerb === true ? h * .075 : o.kerb) : 0;
  const pts = chamfer(x, y, w, h, c), lift = o.lift ?? ol * 1.1;
  let inner = poly([[x, y], [x + w * .62, y], [x + w * .34, y + h], [x, y + h]], mix(f, C.white, o.facet ?? .1)) + poly([[x + w, y + h * .38], [x + w, y + h], [x + w * .5, y + h]], mix(f, INK, o.facet ?? .14));
  if (o.pattern) inner += o.pattern;
  if (k) inner += rect(x, y + h - k - ol * .8, w, ol * .8, INK) + kerb(x, y + h - k, w, k);
  let s = '';
  if (lift) s += poly(chamfer(x, y + lift, w, h, c), INK, `stroke="${INK}" stroke-width="${n1(ol * 2)}" stroke-linejoin="round"`);
  s += poly(pts, f, `stroke="${INK}" stroke-width="${n1(ol * 2)}" stroke-linejoin="round" paint-order="stroke"`) + clip(pts, inner);
  if (o.rim) s += poly(chamfer(x + ol * .5, y + ol * .5, w - ol, h - ol, c * .92), 'none', `stroke="${o.rim}" stroke-width="${n1(ol)}" stroke-linejoin="round"`);
  return s;
}
const well = (x, y, w, h, o = {}) => poly(chamfer(x, y, w, h, o.c ?? Math.min(w, h) * .16), o.fill || C.well, `stroke="${o.line || INK}" stroke-width="${o.sw ?? 6}" stroke-linejoin="round"`);

// Fields = places where the game writes live values. Blank export leaves them empty, example export fills them.
const ctx = { fields: [], fill: true };
function field(id, sample, b, o = {}) {
  ctx.fields.push({ id, sample: String(sample), x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.w), h: Math.round(b.h), align: { m: 'center', l: 'left', r: 'right' }[o.align || 'm'], color: o.fill || C.white });
  return ctx.fill ? T(sample, b, o) : '';
}

// Rarity = shape + 1..5 pips, so it never depends on colour alone
function shapePts(kind, cx, cy, r) {
  const ring = (n, rr, ph = 0) => Array.from({ length: n }, (_, i) => { const a = (i / n) * 2 * Math.PI - Math.PI / 2 + ph, q = Array.isArray(rr) ? rr[i % rr.length] : rr; return [cx + q * Math.cos(a), cy + q * Math.sin(a)]; });
  return { circle: () => ring(24, r * .86), diamond: () => ring(4, r * 1.04), hexagon: () => ring(6, r * .95), star: () => ring(10, [r * 1.08, r * .52]), burst: () => ring(16, [r * 1.08, r * .72]) }[kind]();
}
function gem(kind, cx, cy, r, color, o = {}) {
  const p = shapePts(kind, cx, cy, r), ol = o.ol ?? r * .15;
  return poly(p, color, `stroke="${INK}" stroke-width="${n1(ol * 2)}" stroke-linejoin="round" paint-order="stroke"`) + clip(p, poly([[cx - 2 * r, cy - 2 * r], [cx + r * .5, cy - 2 * r], [cx - r * .5, cy + 2 * r], [cx - 2 * r, cy + 2 * r]], mix(color, C.white, .28)) + poly([[cx + r * 2, cy], [cx + 2 * r, cy + 2 * r], [cx - r * .4, cy + 2 * r]], mix(color, INK, .18)));
}
const pips = (n, cx, cy, r, color, gap = 2.7, total = 5) => { let s = ''; for (let i = 0; i < total; i++) { const x = cx + (i - (total - 1) / 2) * r * gap; s += poly([[x - r * .75, cy + r], [x - r * .15, cy - r], [x + r * 1.05, cy - r], [x + r * .45, cy + r]], i < n ? color : C.well, `stroke="${INK}" stroke-width="${n1(r * .5)}" stroke-linejoin="round" paint-order="stroke"`); } return s; };

// Series symbols, drawn in a 100 x 100 box around the centre
function seriesSym(kind, cx, cy, r, fill = C.white, o = {}) {
  const k = r / 50, ol = o.ol ?? 7;
  const S = {
    road: [['M-17,-44 L17,-44 L44,44 L-44,44 Z', fill], ['M-4,-36 L4,-36 L5.5,-16 L-5.5,-16 Z M-6.5,-6 L6.5,-6 L8,16 L-8,16 Z M-9,25 L9,25 L10,40 L-10,40 Z', INK]],
swirl: [['M-46,44 C-46,6 -8,4 -8,-44 L12,-44 C12,14 -26,14 -26,44 Z', fill], ['M-10,44 C-10,6 26,4 26,-44 L46,-44 C46,14 10,14 10,44 Z', fill]],
    bolt: [['M10,-46 L-34,8 L-6,8 L-14,46 L34,-12 L6,-12 L22,-46 Z', fill]]
  }[kind];
  return `<g transform="translate(${n1(cx)} ${n1(cy)}) scale(${+k.toFixed(4)})">` + (o.stroke === null ? '' : S.filter(q => q[1] === fill).map(q => P(q[0], INK, `stroke="${INK}" stroke-width="${ol * 2}" stroke-linejoin="round"`)).join('')) + S.map(q => P(q[0], q[1])).join('') + '</g>';
}

// Icons in a 100 x 100 box. [path, fill]; everything shares one thick ink outline.
const G = C.gold, GL = C.goldLight, GD = C.goldDark, W = C.white, B1 = C.blue, B2 = C.blueLight, B3 = C.blueDark;
const wheel = (x, y, r) => [[`M${x - r},${y} a${r},${r} 0 1 0 ${2 * r},0 a${r},${r} 0 1 0 ${-2 * r},0`, '#26324F'], [`M${x - r * .45},${y} a${r * .45},${r * .45} 0 1 0 ${r * .9},0 a${r * .45},${r * .45} 0 1 0 ${-r * .9},0`, W]];
const leaf = a => { const d = 'M50,50 C36,44 24,34 26,20 C28,9 42,8 50,19 C58,8 72,9 74,20 C76,34 64,44 50,50 Z'; return `R${a}|${d}`; };
const ICONS = {
  cash: [['M12,40 L70,18 L92,48 L34,72 Z', C.greenDark], ['M10,50 L68,28 L90,58 L32,82 Z', C.greenDark], ['M8,32 L66,10 L90,40 L32,62 Z', C.greenLight], ['M66,10 L90,40 L32,62 L49,36 Z', C.green], ['M32,62 L90,40 L90,58 L32,82 Z', C.greenDark], ['M30,32 L58,21 L72,38 L42,50 Z', W], ['TXT$|50|35.5|24', C.greenDark], ['M32,69.5 L90,47.5 L90,51 L32,73 Z', C.greenLight]],
  luck: [['M50,50 C52,66 58,80 70,92 L61,96 C49,84 45,68 45,52 Z', C.greenDark], [leaf(45), C.green], [leaf(135), C.greenDark], [leaf(225), C.green], [leaf(315), C.greenLight], ['M46,46 L54,46 L54,54 L46,54 Z', G]],
  truck: [['M4,22 L62,22 L62,70 L4,70 Z', G], ['M4,22 L34,22 L22,70 L4,70 Z', GL], ['M16,30 h5 v32 h-5 Z M29,30 h5 v32 h-5 Z M42,30 h5 v32 h-5 Z', GD], ['M62,36 L80,36 L96,54 L96,74 L62,74 Z', B1], ['M69,42 L78,42 L88,54 L69,54 Z', C.ice], ['M2,70 L96,70 L96,77 L2,77 Z', '#26324F'], ...wheel(22, 79, 11), ...wheel(78, 79, 11)],
  garage: [['M4,40 L50,10 L96,40 L96,52 L4,52 Z', B1], ['M4,40 L50,10 L50,26 L4,52 Z', B2], ['M12,48 L88,48 L88,92 L12,92 Z', W], ['M24,56 L76,56 L76,92 L24,92 Z', C.steel], ['M24,56 h52 v6 h-52 Z M24,68 h52 v6 h-52 Z M24,80 h52 v6 h-52 Z', '#A9B7D6']],
  track: [['M30,16 L72,16 L94,38 L94,62 L72,84 L30,84 L6,62 L6,38 Z', '#46557C'], ['M35,38 L65,38 L72,46 L72,54 L65,62 L35,62 L28,54 L28,46 Z', C.green], ['M30,16 h10 v-0 l0,6 h-8 Z M52,16 h10 v6 h-10 Z', C.red], ['M33,24 h12 v5 h-12 Z M53,24 h12 v5 h-12 Z M33,71 h12 v5 h-12 Z M53,71 h12 v5 h-12 Z', W], ['M72,44 h7.5 v6 h-7.5 Z M79.5,50 h7.5 v6 h-7.5 Z M87,44 h7 v6 h-7 Z', W], ['M72,50 h7.5 v6 h-7.5 Z M79.5,44 h7.5 v6 h-7.5 Z M87,50 h7 v6 h-7 Z', INK]],
  seats: [['M30,8 L58,8 L64,18 L66,58 L30,62 L22,22 Z', C.red], ['M30,8 L44,8 L42,60 L30,62 L22,22 Z', '#FF6A6A'], ['M24,58 L66,54 L88,62 L88,78 L30,82 Z', C.red], ['M30,68 L88,64 L88,78 L30,82 Z', '#B3172B'], ['M34,18 h18 v7 h-18 Z', INK], ['M24,84 L88,82 L88,90 L24,92 Z', C.steelDark], ['M37,28 h5 v28 l-5,1 Z M50,28 h5 v26 l-5,1 Z', W]],
  rebirth: [['M50,8 C70,8 86,20 91,38 L99,36 L87,58 L68,44 L77,42 C73,30 63,22 50,22 C40,22 32,26 26,34 L14,26 C22,14 35,8 50,8 Z', G], ['M50,92 C30,92 14,80 9,62 L1,64 L13,42 L32,56 L23,58 C27,70 37,78 50,78 C60,78 68,74 74,66 L86,74 C78,86 65,92 50,92 Z', GD], ['M50,32 L55.5,43.5 L68,45 L59,54 L61,67 L50,60.5 L39,67 L41,54 L32,45 L44.5,43.5 Z', W]],
  collection: [['M8,28 L38,16 L58,72 L28,84 Z', C.red], ['M36,12 L68,14 L64,76 L32,74 Z', B2], ['M56,18 L90,32 L68,90 L34,76 Z', G], ['M58,27 L82,37 L72,63 L48,53 Z', W], ['M46,60 L68,69 L66,75 L43,66 Z', GD]],
  merge: [['M18,4 L34,14 L34,30 L18,40 L2,30 L2,14 Z', B2], ['M50,4 L66,14 L66,30 L50,40 L34,30 L34,14 Z', B1], ['M82,4 L98,14 L98,30 L82,40 L66,30 L66,14 Z', B2], ['M30,42 L70,42 L70,50 L80,50 L50,68 L20,50 L30,50 Z', W], ['M50,60 L72,68 L72,86 L50,98 L28,86 L28,68 Z', G], ['M50,60 L50,98 L28,86 L28,68 Z', GL]],
  parking: [['M18,8 L82,8 L92,18 L92,82 L82,92 L18,92 L8,82 L8,18 Z', B1], ['M18,8 L60,8 L34,92 L18,92 L8,82 L8,18 Z', B2], ['M30,22 L56,22 C76,22 80,34 80,42 C80,54 72,62 56,62 L46,62 L46,80 L30,80 Z M46,35 L46,49 L56,49 C62,49 64,46 64,42 C64,38 62,35 56,35 Z', W, 'eo']],
  gift: [['M12,42 L88,42 L88,92 L12,92 Z', C.red], ['M12,42 L46,42 L34,92 L12,92 Z', '#FF6A6A'], ['M6,28 L94,28 L94,46 L6,46 Z', '#FF6A6A'], ['M42,28 L58,28 L58,92 L42,92 Z', G], ['M50,28 C36,28 20,24 22,12 C24,2 42,4 50,28 Z M50,28 C64,28 80,24 78,12 C76,2 58,4 50,28 Z', G]],
  convoy: [['M26,8 L30,8 L30,30 L26,30 Z', W], ['M30,8 L48,13 L30,19 Z', C.red], ['M2,28 L60,28 L60,70 L2,70 Z', G], ['M2,28 L34,28 L22,70 L2,70 Z', GL], ['M31,35 L35,44 L45,45 L37.5,51.500 L40,61 L31,56 L22,61 L24.500,51.500 L17,45 L27,44 Z', W], ['M60,36 L79,36 L97,54 L97,74 L60,74 Z', GD], ['M67,42 L77,42 L88,54 L67,54 Z', C.ice], ['M2,70 L97,70 L97,77 L2,77 Z', '#26324F'], ...wheel(20, 79, 11), ...wheel(78, 79, 11)],
  race: [['M12,6 L22,6 L30,96 L20,96 Z', G], ['M22,10 L92,10 L96,58 L26,62 Z', W], ['M22,10 h17.500 l1,12.500 h-17.500 Z M57,10 h17.500 l1,12.250 h-17.500 Z M40.500,22.700 h17.500 l1,12.300 h-17.500 Z M75.500,22.300 h17.500 l1,12.200 h-17.500 Z M24.200,35.600 h17.300 l1,12.600 l-17.300,.8 Z M59,35 h17.300 l1,12 l-17.300,.8 Z M42.600,48 l17.300,-.8 l1,12.800 l-17.300,.9 Z M77.300,47 l17.700,-.6 l1,11.600 l-17.700,1 Z', INK]],
  trophy: [['M24,14 L8,14 L10,36 L30,48 L32,40 L18,32 L17,22 L24,22 Z M76,14 L92,14 L90,36 L70,48 L68,40 L82,32 L83,22 L76,22 Z', GD], ['M22,8 L78,8 L74,44 L58,60 L42,60 L26,44 Z', G], ['M22,8 L48,8 L46,60 L42,60 L26,44 Z', GL], ['M43,58 L57,58 L60,76 L40,76 Z', GD], ['M26,76 L74,76 L78,92 L22,92 Z', B1], ['M50,17 L54,26 L63,27 L56,33 L58,42 L50,37.500 L42,42 L44,33 L37,27 L46,26 Z', W]],
  lock: [['M26,46 L26,30 L36,12 L64,12 L74,30 L74,46 L60,46 L60,33 L55,26 L45,26 L40,33 L40,46 Z', '#C6D2EC'], ['M14,42 L86,42 L86,86 L78,94 L22,94 L14,86 Z', G], ['M14,42 L52,42 L38,94 L22,94 L14,86 Z', GL], ['M50,54 L58,60 L55,68 L58,82 L42,82 L45,68 L42,60 Z', INK]],
  check: [['M8,52 L22,38 L42,56 L78,16 L94,30 L43,88 Z', C.green]],
  checkGold: [['M8,52 L22,38 L42,56 L78,16 L94,30 L43,88 Z', G]],
  cross: [['M24,10 L50,36 L76,10 L90,24 L64,50 L90,76 L76,90 L50,64 L24,90 L10,76 L36,50 L10,24 Z', C.red]],
  clock: [['M50,6 L81,19 L94,50 L81,81 L50,94 L19,81 L6,50 L19,19 Z', G], ['M50,18 L73,27 L82,50 L73,73 L50,82 L27,73 L18,50 L27,27 Z', W], ['M46,28 h8 v20 l14,10 l-5,7 l-17,-12 Z', INK]],
  pad: [['M50,30 L96,52 L50,76 L4,52 Z', C.green], ['M4,52 L50,76 L50,90 L4,66 Z', C.greenDark], ['M96,52 L50,76 L50,90 L96,66 Z', '#0F7A38'], ['M41,4 h18 v20 h14 L50,48 L27,24 h14 Z', W], ['M50,60 L74,52 L62,48 L50,53 L38,48 L26,52 Z', C.greenLight]],
  bot: [['M46,4 h8 v14 h-8 Z', C.steel], ['M42,2 h16 v9 h-16 Z', C.red], ['M16,18 L84,18 L92,28 L92,74 L80,86 L20,86 L8,74 L8,28 Z', '#A9B7D6'], ['M16,18 L56,18 L36,86 L20,86 L8,74 L8,28 Z', '#D5DEF2'], ['M20,32 h60 v22 h-60 Z', INK], ['M28,37 h14 v12 h-14 Z M58,37 h14 v12 h-14 Z', '#5FF0FF'], ['M30,64 h40 v9 h-40 Z', INK], ['M37,64 h4 v9 h-4 Z M48,64 h4 v9 h-4 Z M59,64 h4 v9 h-4 Z', W]],
  player: [['M50,6 L80,20 L88,48 L84,72 L62,90 L34,90 L14,72 L12,44 L22,18 Z', B1], ['M50,6 L56,7 L38,90 L34,90 L14,72 L12,44 L22,18 Z', B2], ['M30,40 L88,40 L88,62 L36,66 L26,54 Z', INK], ['M52,45 L84,45 L84,54 L48,56 Z', C.iceMid], ['M44,6 L56,7 L51,32 L38,32 Z', G]]
};
function icon(name, x, y, size, o = {}) {
  const items = ICONS[name], ol = o.ol ?? 5, k = (size - 0) / (100 + ol * 2 + 2), out = [], under = [];
  for (const [d, fill, eo] of items) {
    if (d.startsWith('TXT')) { const [s, tx, ty, h] = d.slice(3).split('|'); out.push(`<g transform="translate(${tx} ${ty}) skewY(-20)">${T(s, { x: -20, y: -h / 2, w: 40, h: +h }, { fill, stroke: null, font: 'text', ok: true })}</g>`); continue; }
    let tr = '', q = d; if (d[0] === 'R') { const [a, rest] = d.slice(1).split('|'); tr = ` transform="rotate(${a} 50 50)"`; q = rest; }
    out.push(P(q, fill, (eo ? 'fill-rule="evenodd"' : '') + tr)); under.push(P(q, INK, tr));
  }
  return `<g transform="translate(${n1(x + (ol + 1) * k)} ${n1(y + (ol + 1) * k)}) scale(${+k.toFixed(4)})"><g stroke="${INK}" stroke-width="${ol * 2}" stroke-linejoin="round">${under.join('')}</g>${out.join('')}</g>`;
}

// Bright motorsport backdrop: rays, clouds, grandstand, kerb, asphalt
const cloud = (x, y, k) => poly([[0, 40], [14, 18], [38, 14], [54, 0], [86, 2], [104, 16], [130, 16], [150, 40]].map(p => [x + p[0] * k, y + p[1] * k]), C.white) + poly([[0, 40], [40, 30], [104, 32], [150, 40]].map(p => [x + p[0] * k, y + p[1] * k]), '#CFEBFF');
function stand(x, y, w, h) {
  let s = poly([[x, y + h], [x + w * .06, y + h * .3], [x + w * .94, y + h * .3], [x + w, y + h]], '#3553A8');
  for (const q of [.1, .37, .63, .9]) s += rect(x + w * q - w * .008, y + h * .2, w * .016, h * .2, '#223B85');
  const cols = ['#FFC21A', '#F2363F', '#FFFFFF', '#5CC8FF', '#6BE58A', '#FF9AD6'];
  for (let r = 0; r < 4; r++) { const yy = y + h * (.4 + r * .155), q = h * .1, n = Math.floor(w * .84 / (q * 1.5)); s += rect(x + w * .05, yy + q, w * .9, h * .05, '#223B85'); for (let i = 0; i < n; i++) { if ((i * 7 + r * 5) % 9 === 0) continue; s += rect(x + w * .08 + i * q * 1.5, yy, q, q * 1.1, cols[(i * 5 + r * 3 + (i >> 2)) % 6]); } }
  s += poly([[x - w * .02, y + h * .24], [x + w * .04, y], [x + w * .96, y], [x + w * 1.02, y + h * .24]], C.white) + poly([[x - w * .02, y + h * .24], [x + w * .04, y], [x + w * .5, y], [x + w * .44, y + h * .24]], C.red);
  return s;
}
function scene(x, y, w, h, o = {}) {
  const hz = y + h * (o.horizon ?? .62), a = o.sky || '#46B8FF', b = o.ray || '#74CCFF', cx = x + w * (o.cx ?? .5), cy = hz, R = Math.hypot(w, h);
  let s = rect(x, y, w, h, a); const full = [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  for (let i = 0; i < 18; i += 1) { const q = Math.PI * i / 9, e = q + Math.PI / 18; s += poly([[cx, cy], [cx + R * Math.cos(q), cy + R * Math.sin(q)], [cx + R * Math.cos(e), cy + R * Math.sin(e)]], b); }
  if (o.clouds !== false) s += cloud(x + w * .03, y + h * .1, w / 620) + cloud(x + w * .68, y + h * .05, w / 560) + (w > h * 1.3 ? cloud(x + w * .38, y + h * .03, w / 900) : '');
  s += poly([[x, hz], [x, hz - h * .08], [x + w * .2, hz - h * .15], [x + w * .42, hz - h * .06], [x + w * .66, hz - h * .16], [x + w * .86, hz - h * .08], [x + w, hz - h * .13], [x + w, hz]], '#5DC466');
  if (o.stands !== false) s += w > h * 1.3 ? stand(x + w * .05, hz - h * .27, w * .36, h * .27) + stand(x + w * .59, hz - h * .27, w * .36, h * .27) : stand(x + w * .12, hz - h * .2, w * .76, h * .2);
  const kh = h * .035;
  s += rect(x, hz, w, y + h - hz, '#53628A') + poly([[x, y + h], [x, hz], [x + w * .45, hz], [x + w * .1, y + h]], '#5F6F99') + rect(x, hz - 2, w, kh * .3, INK) + kerb(x, hz, w, kh, Math.round(w / kh / 2)) + rect(x, hz + kh, w, kh * .25, INK);
  return clip(full, s);
}
const carArt = (car, rarity, box, o = {}) => carSVG(car, rarity.color, box, { rust: Math.max(0, 5 - DATA.rarities.indexOf(rarity) * 1.25 | 0), ...o });

const money = v => { const r = Math.round(v); return DATA.currency + r.toLocaleString('en-US'); };
module.exports = { fs, path, ROOT, DATA, TEXTS, C, FONTS, T, t, same, width, poly, rect, P, chamfer, clip, kerb, checker, board, well, field, ctx, gem, pips, shapePts, seriesSym, icon, ICONS, scene, stand, cloud, carArt, carSVG, money, mix, INK, reset, esc, n1 };
