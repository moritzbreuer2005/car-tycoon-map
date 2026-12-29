// All designs. Every add() call becomes one SVG + PNG (and a filled example if it has live fields).
const L = require('./lib.js');
const { DATA, C, T, t, same, poly, rect, P, chamfer, clip, kerb, checker, board, well, field, ctx, gem, pips, seriesSym, icon, scene, carArt, money, mix, INK, n1 } = L;
const items = [];
const add = (file, w, h, draw, o) => items.push({ file, w, h, draw, scale: 1, ...o });
const RAR = DATA.rarities, SER = DATA.series, serOf = c => SER.find(s => s.id === c.series);
const ps = v => money(v) + DATA.perSecond;
const inc = (c, r, f = 1) => c.income * r.factor * f;
const BG = { common: ['#2F9BEA', '#55B4F5'], rare: ['#FFC94D', '#FFDB80'], epic: ['#FFD25C', '#FFE28F'], legendary: ['#3D8BFF', '#66A6FF'], mythic: ['#43C6F2', '#78DAF8'] };
const tagText = c => (c === '#FFFFFF' ? '#FFFFFF' : mix(c, '#FFFFFF', { '#A349FF': .42, '#FF3B3B': .22, '#3FA9FF': .2 }[c] ?? .1));

/* ---------- 1 logo ---------- */
function goldText(str, b, size) { // two-tone gold, thick outline, extrusion
  const id = 'g' + str.replace(/\W/g, ''), fs = size, F = L.FONTS.display, x = b.x + b.w / 2, y = b.y + b.h / 2 + fs * F.cap / 2;
  const a = `font-family="Kanit" font-weight="900" font-style="italic" font-size="${n1(fs)}" text-anchor="middle" stroke-linejoin="round"`;
  let s = `<linearGradient id="${id}" x1="0" y1="${n1(y - fs * F.cap)}" x2="0" y2="${n1(y)}" gradientUnits="userSpaceOnUse"><stop offset=".5" stop-color="${C.goldLight}"/><stop offset=".5" stop-color="${C.gold}"/></linearGradient>`;
  for (let i = 5; i >= 0; i--) s += `<text x="${n1(x)}" y="${n1(y + fs * .018 * i)}" ${a} fill="${INK}" stroke="${INK}" stroke-width="${n1(fs * .22)}" aria-hidden="true">${str}</text>`;
  s += `<text x="${n1(x)}" y="${n1(y + fs * .035)}" ${a} fill="${C.goldDark}" stroke="${C.goldDark}" stroke-width="${n1(fs * .05)}" aria-hidden="true">${str}</text>`;
  return s + `<text x="${n1(x)}" y="${n1(y)}" ${a} fill="url(#${id})" stroke="#FFF7D6" stroke-width="${n1(fs * .02)}" paint-order="stroke" data-fit="${[b.x, b.y, b.w, b.h].map(n1).join(' ')}">${str}</text>`;
}
const bigWheel = (cx, cy, r) => {
  const ring = (n, q, ph = 0) => Array.from({ length: n }, (_, i) => [cx + q * Math.cos((i + ph) / n * 2 * Math.PI), cy + q * Math.sin((i + ph) / n * 2 * Math.PI)]);
  let s = poly(ring(20, r), '#2B3A63', `stroke="${INK}" stroke-width="${r * .2}" stroke-linejoin="round" paint-order="stroke"`) + poly(ring(20, r * .72), C.white) + poly(ring(20, r * .62), INK);
  for (let k = 0; k < 5; k++) { const a = k / 5 * 2 * Math.PI - Math.PI / 2, q = (rr, d) => [cx + rr * Math.cos(a + d), cy + rr * Math.sin(a + d)]; s += poly([q(r * .1, -1.2), q(r * .66, -.26), q(r * .66, .26), q(r * .1, 1.2)], C.gold) + poly([q(r * .1, -1.2), q(r * .66, -.26), q(r * .66, 0), q(0, 0)], C.goldLight); }
  return s + poly(ring(8, r * .17), C.blue, `stroke="${INK}" stroke-width="${r * .07}"`);
};
const crown = (x, y, w, h) => { const p = [[0, .2], [.26, .52], [.5, 0], [.74, .52], [1, .2], [.9, 1], [.1, 1]].map(a => [x + a[0] * w, y + a[1] * h]); return poly(p, C.gold, `stroke="${INK}" stroke-width="${h * .17}" stroke-linejoin="round" paint-order="stroke"`) + clip(p, poly([[x, y], [x + w * .5, y], [x + w * .5, y + h], [x, y + h]], C.goldLight) + rect(x, y + h * .72, w, h * .06, INK) + kerb(x, y + h * .78, w, h * .22, 9)) + [[0, .2], [.5, 0], [1, .2]].map(a => gem('hexagon', x + a[0] * w, y + a[1] * h, h * .12, C.blueLight)).join(''); };
function logo(p, x = 0, y = 0, k = 1) { // 2048 x 1024 artboard
  let s = '';
  const plate = (px, py, pw, ph) => board(px, py, pw, ph, { fill: C.blue, c: 90, ol: 22, rim: C.white, lift: 26, facet: .16 });
  const sub = (cx, yy) => board(cx - 430, yy, 860, 150, { fill: C.red, c: 34, ol: 16, lift: 14 }) + T(DATA.map.tagline, { x: cx - 385, y: yy + 28, w: 770, h: 94 }, { sw: .14 });
  if (p.id === 'lap-barons') {
    s += plate(120, 150, 1808, 690) + clip(chamfer(142, 172, 1764, 646, 80), checker(142, 172, 1764, 90, 45, '#2F6BFF', '#1748D8'));
    s += goldText(p.line1, { x: 200, y: 110, w: 1000, h: 330 }, 480) + goldText(p.line2, { x: 90, y: 440, w: 1868, h: 380 }, same([p.line2], { w: 1770, h: 420 })) + bigWheel(1500, 285, 205) + sub(1024, 838);
  } else if (p.id === 'kerb-kings') {
    s += plate(214, 220, 1620, 640) + crown(724, 40, 600, 230);
    s += goldText(p.line1, { x: 220, y: 236, w: 1608, h: 264 }, 375) + goldText(p.line2, { x: 90, y: 538, w: 1868, h: 330 }, 470) + sub(1024, 836);
  } else {
    const roof = [[1024, 30], [1960, 300], [1960, 400], [88, 400], [88, 300]];
    s += plate(150, 280, 1748, 570) + poly(roof, C.gold, `stroke="${INK}" stroke-width="44" stroke-linejoin="round" paint-order="stroke"`) + clip(roof, poly([[1024, 0], [1024, 400], [0, 400], [0, 0]], C.goldLight) + poly([[1024, 95], [1800, 320], [248, 320]], C.blueDark) + rect(0, 335, 2048, 20, INK) + kerb(60, 355, 1930, 50, 24)) + icon('trophy', 909, 90, 230);
    s += goldText(p.line1, { x: 200, y: 332, w: 1648, h: 250 }, 328) + goldText(p.line2, { x: 130, y: 590, w: 1788, h: 260 }, same([p.line2], { w: 1740, h: 300 })) + sub(1024, 838);
  }
  return `<g transform="translate(${x} ${y}) scale(${k})">${s}</g>`;
}
DATA.map.nameProposals.forEach((p, i) => add(`logo/logo_${p.id}`, 2048, 1024, () => logo(p, 0, 0, 1), { purpose: `Logo, name proposal ${i + 1}: ${p.line1} ${p.line2}`, colors: [C.gold, C.goldLight, C.blue, C.red] }));
const car = id => DATA.cars.find(c => c.id === id), rar = id => RAR.find(r => r.id === id);
DATA.map.nameProposals.forEach((p, i) => add(`logo/thumbnail_${p.id}`, 1920, 1080, () => scene(0, 0, 1920, 1080, { horizon: .66 }) + carArt(car('huracoon'), rar('mythic'), { x: 1130, y: 560, w: 760, h: 490 }) + carArt(car('gulf'), rar('common'), { x: 40, y: 610, w: 520, h: 420 }) + carArt(car('skylime'), rar('legendary'), { x: 540, y: 590, w: 670, h: 460 }) + logo(p, 330, 6, .62), { purpose: `Key picture with logo ${i + 1}, for the island thumbnail`, colors: ['#46B8FF', C.gold, C.blue] }));

/* ---------- 3 cars ---------- */
for (const c of DATA.cars) for (const r of RAR) add(`cars/car_${c.id}_${r.id}`, 1024, 768, () => carArt(c, r, { x: 24, y: 24, w: 976, h: 720 }), { purpose: `Car picture ${c.make} ${c.model}, ${r.name}`, colors: [r.color], group: 'car' });
for (const c of DATA.cars) add(`cars/side/side_${c.id}`, 512, 256, () => carArt(c, rar('common'), { x: 12, y: 12, w: 488, h: 232 }, { view: 'side', outline: 1.4 }), { purpose: `Side view ${c.make} ${c.model}`, colors: ['#FFFFFF'] });

/* ---------- 2 cards ---------- */
const CW = 1024, CH = 1536, PIC = { x: 88, y: 226, w: 848, h: 650 }, INCB = { x: 88, y: 1206, w: 848, h: 170 };
const frameBase = (fill, a, b) => board(30, 24, 964, 1478, { fill, c: 96, ol: 20, lift: 6, facet: 0, pattern: poly([[30, 24], [700, 24], [30, 900]], a) + poly([[994, 500], [994, 1502], [420, 1502]], b) + poly([[994, 24], [994, 300], [820, 24]], b) + poly([[30, 1502], [30, 1240], [230, 1502]], a) });
const incomeTag = () => board(INCB.x, INCB.y, INCB.w, INCB.h, { fill: C.greenDark, c: 40, ol: 11, lift: 0, facet: .1 }) + icon('cash', INCB.x + 26, INCB.y + 14, 146);
const INCT = { x: INCB.x + 186, y: INCB.y + 34, w: INCB.w - 226, h: 102 };
function cardBody(c, r, o = {}) {
  const s = serOf(c), white = r.id === 'common', [bg, ray] = BG[r.id];
  let q = frameBase(r.color, white ? '#FFFFFF' : mix(r.color, '#FFFFFF', .35), white ? '#C3D0EA' : mix(r.color, INK, .28));
  q += poly(chamfer(76, 70, 872, 1386, 66), C.navy, `stroke="${INK}" stroke-width="18" stroke-linejoin="round" paint-order="stroke"`);
  // rarity header
  q += gem(r.shape, 162, 148, 56, r.color) + T(r.name, { x: 236, y: 104, w: 418, h: 88 }, { fill: tagText(r.color), align: 'l', size: 118 }) + pips(RAR.indexOf(r) + 1, 796, 148, 24, r.color, 2.1);
  // picture
  const pp = chamfer(PIC.x, PIC.y, PIC.w, PIC.h, 44);
  q += poly(pp, bg, `stroke="${INK}" stroke-width="18" stroke-linejoin="round" paint-order="stroke"`) + clip(pp, scene(PIC.x, PIC.y, PIC.w, PIC.h, { sky: bg, ray, horizon: .58, stands: true, clouds: true }));
  if (!o.blank) q += carArt(c, r, { x: PIC.x + 22, y: PIC.y + 60, w: PIC.w - 44, h: PIC.h - 130 });
  // name plate
  q += board(88, 916, 848, 270, { fill: C.blueDark, c: 44, ol: 11, lift: 0 });
  if (!o.blank) q += T(c.make.toUpperCase(), { x: 124, y: 966, w: 776, h: 62 }, { size: 96, fill: C.goldLight }) + T(c.model.toUpperCase(), { x: 124, y: 1048, w: 776, h: 112 }, { size: 176 });
  // series tab straddles picture and plate
  q += board(290, 846, 444, 100, { fill: s.color, c: 26, ol: 11, lift: 0, facet: .12 }) + seriesSym(s.symbol, 356, 896, 36, C.white, { ol: 9 }) + T(s.name, { x: 408, y: 866, w: 300, h: 60 }, { size: 80 });
  q += incomeTag(); if (!o.blank && !o.noIncome) q += T(ps(inc(c, r)), INCT, { size: 158 });
  return q + clip(chamfer(166, 1398, 692, 40, 18), kerb(166, 1398, 692, 40, 17));
}
const ov = {
  new: () => `<g transform="rotate(-7 250 320)">${board(70, 250, 350, 150, { fill: C.red, c: 34, ol: 14, rim: C.white, lift: 8 })}${T(t('card_new'), { x: 100, y: 280, w: 290, h: 90 }, { size: 150 })}</g>`,
  count: () => gem('hexagon', 850, 320, 100, C.gold, { ol: 14 }) + field('count', 'x2', { x: 776, y: 274, w: 148, h: 92 }, { size: 130 }),
  parked: () => clip(chamfer(PIC.x, PIC.y, PIC.w, PIC.h, 44), rect(PIC.x, PIC.y, PIC.w, PIC.h, INK, 'opacity=".5"')) + board(60, 656, 904, 170, { fill: C.steel, c: 34, ol: 14, rim: C.white, lift: 8 }) + icon('parking', 96, 674, 134) + T(t('card_parked'), { x: 250, y: 690, w: 670, h: 104 }, { size: 165 }),
  golden: () => mergeFrame('golden'), diamond: () => mergeFrame('diamond')
};
function mergeFrame(id) {
  const g = id === 'golden', m = DATA.merge.find(x => x.id === id), [a, b, d] = g ? [C.goldLight, C.gold, '#C96F00'] : ['#F2FEFF', C.iceMid, '#2688D9'];
  const O = chamfer(30, 24, 964, 1478, 96), I = chamfer(76, 70, 872, 1386, 66), ring = `M${O.map(p => p.join(',')).join(' L')} Z M${[...I].reverse().map(p => p.join(',')).join(' L')} Z`;
  let s = P(ring, b, `fill-rule="evenodd" stroke="${INK}" stroke-width="40" stroke-linejoin="round" paint-order="stroke"`), f = '';
  const N = 11; for (let i = 0; i < N; i++) { const y = 24 + i * 1478 / N, h = 1478 / N; f += poly([[30, y], [90, y + h / 2], [30, y + h]], i % 2 ? a : d) + poly([[994, y], [934, y + h / 2], [994, y + h]], i % 2 ? d : a); }
  for (let i = 0; i < 7; i++) { const x = 30 + i * 964 / 7, w = 964 / 7; f += poly([[x, 24], [x + w / 2, 84], [x + w, 24]], i % 2 ? a : d) + poly([[x, 1502], [x + w / 2, 1442], [x + w, 1502]], i % 2 ? d : a); }
  const id2 = 'ring' + id; s += `<clipPath id="${id2}"><path d="${ring}" clip-rule="evenodd"/></clipPath><g clip-path="url(#${id2})">${f}</g>`;
  for (const [x, y] of [[62, 58], [962, 58], [62, 1466], [962, 1466]]) s += g ? gem('star', x, y, 46, C.gold) : gem('diamond', x, y, 46, C.ice);
  s += incomeTag() + field('income', ps(inc(car('huracoon'), rar('mythic'), m.factor)), INCT, { size: 158, fill: g ? C.goldLight : C.ice });
  const w = 748, x0 = 512 - w / 2;
  return s + board(x0, 1392, w, 104, { fill: g ? '#D97A00' : '#1D78CC', c: 30, ol: 14, rim: a, lift: 6 }) + T(`${m.name} x${m.factor}`, { x: x0 + 40, y: 1414, w: w - 80, h: 60 }, { size: 86 });
}
for (const c of DATA.cars) for (const r of RAR) add(`cards/card_${c.id}_${r.id}`, CW, CH, () => cardBody(c, r), { purpose: `Card ${c.make} ${c.model}, ${r.name}, ${ps(inc(c, r))}`, colors: [r.color, serOf(c).color], group: 'card' });
const OVP = { new: 'Overlay NEW', count: 'Overlay count, number is live', parked: 'Overlay PARKED', golden: 'Overlay GOLDEN frame, covers the income so the game writes the new value', diamond: 'Overlay DIAMOND frame, covers the income so the game writes the new value' };
for (const k in ov) add(`cards/overlays/overlay_${k}`, CW, CH, ov[k], { purpose: OVP[k] + ' (same size as the card, lay it on top)', colors: { new: [C.red], count: [C.gold], parked: [C.steel], golden: [C.gold, C.goldLight, '#C96F00'], diamond: [C.iceMid, '#F2FEFF', '#2688D9'] }[k], noExample: true });
for (const r of RAR) for (const s of SER) add(`cards/blank/card_blank_${s.id}_${r.id}`, CW, CH, () => { const c = DATA.cars.find(x => x.series === s.id); return cardBody(c, r, { blank: true }) + field('make', '', { x: 124, y: 966, w: 776, h: 62 }, { fill: C.goldLight }) + field('model', '', { x: 124, y: 1048, w: 776, h: 112 }) + field('income', '', INCT); }, { purpose: `Empty card ${s.name} ${r.name}, for new cars`, colors: [r.color, s.color], noExample: true, group: 'card' });
const lockedCard = () => { let q = frameBase('#4A5C8C', '#7488BC', '#2C3B66') + poly(chamfer(76, 70, 872, 1386, 66), C.navy, `stroke="${INK}" stroke-width="18" stroke-linejoin="round" paint-order="stroke"`);
  const p = chamfer(88, 82, 848, 1362, 58); q += clip(p, rect(88, 82, 848, 1362, '#1B3790') + checker(88, 82, 848, 212, 106, '#1B3790', '#16307F') + checker(88, 1232, 848, 212, 106, '#1B3790', '#16307F') + poly([[88, 294], [936, 294], [88, 1232]], '#2145AB'));
  return q + icon('lock', 262, 350, 500) + T(t('card_locked'), { x: 130, y: 920, w: 764, h: 160 }, { size: 250 }) + T(t('card_locked_sub'), { x: 130, y: 1120, w: 764, h: 70 }, { fill: C.goldLight }); };
add('cards/card_locked', CW, CH, lockedCard, { purpose: 'Card back for a car the player does not own yet', colors: ['#4A5C8C', '#1B3790', C.gold] });
for (const [n, id, r, list] of [['new', 'skylime', 'epic', ['new']], ['count', 'slideways', 'rare', ['count']], ['parked', 'brick-240', 'common', ['parked']], ['golden', 'huracoon', 'mythic', ['golden']], ['diamond', 'huracoon', 'mythic', ['diamond']], ['new_golden_count', 'huracoon', 'mythic', ['golden', 'new', 'count']]])
  add(`cards/examples/example_${n}`, CW, CH, () => cardBody(car(id), rar(r), { noIncome: list.some(k => k === 'golden' || k === 'diamond') }) + list.map(k => ov[k]()).join(''), { purpose: `Example: card with overlay ${list.join(' + ')}`, colors: [rar(r).color], example: true });

/* ---------- 4 containers ---------- */
function container(s, r) {
  const W = 1024, d = s.color, lo = mix(d, INK, .32), hi = mix(d, '#FFFFFF', .22), white = r.id === 'common', trim = r.color, trimD = white ? '#B9C7E6' : mix(trim, INK, .3), trimL = mix(trim, '#FFFFFF', .4), lv = RAR.indexOf(r);
  let q = rect(0, 0, W, W, INK) + rect(14, 14, W - 28, W - 28, trim) + poly([[14, 14], [1010, 14], [940, 84], [84, 84], [84, 940], [14, 1010]], trimL) + poly([[1010, 14], [1010, 1010], [14, 1010], [84, 940], [940, 940], [940, 84]], trimD) + rect(72, 72, 880, 880, INK);
  for (const x0 of [84, 518]) { q += rect(x0, 84, 422, 856, d); for (let i = 0; i < 6; i++) q += rect(x0 + 14 + i * 70, 84, 22, 856, lo) + rect(x0 + 36 + i * 70, 84, 10, 856, hi); }
  q += rect(505, 84, 14, 856, INK);
  for (const x of [128, 414, 588, 874]) q += rect(x - 6, 84, 36, 856, INK) + rect(x, 84, 24, 856, '#C6D2EC') + rect(x, 84, 9, 856, '#FFFFFF') + [150, 860].map(y => rect(x - 18, y, 60, 34, INK) + rect(x - 10, y + 7, 44, 20, '#8FA0C8')).join('');
  if (lv >= 3) for (let i = 0; i < 4; i++) { const X = i % 2, Y = i >> 1, f = (a, b) => [X ? 1010 - a : 14 + a, Y ? 1010 - b : 14 + b]; q += poly([f(0, 0), f(170, 0), f(0, 170)], trim, `stroke="${INK}" stroke-width="12" stroke-linejoin="round"`) + poly([f(10, 10), f(80, 10), f(10, 80)], trimL); }
  // series plate
  q += board(170, 104, 684, 150, { fill: C.navy, c: 34, ol: 12, rim: C.white, lift: 0 }) + seriesSym(s.symbol, 262, 179, 52, d === '#5FBF3F' ? '#7BE055' : d === '#2F7BFF' ? '#5E9BFF' : d, { ol: 5 }) + T(s.name, { x: 340, y: 132, w: 480, h: 96 }, { size: 150 });
  // emblem = rarity shape with series symbol
  q += gem(r.shape, 512, 512, ['star', 'burst'].includes(r.shape) ? 236 : 222, trim, { ol: 22 });
  q += seriesSym(s.symbol, 512, r.shape === 'star' ? 524 : 512, r.shape === 'star' ? 92 : 118, white ? C.navy : C.white, { ol: white ? 0 : 8 });
  // rarity plate
  q += board(130, 772, 764, 156, { fill: C.navy, c: 34, ol: 12, rim: trim, lift: 0 }) + T(r.name, { x: 160, y: 790, w: 704, h: 76 }, { fill: tagText(trim), size: 118 }) + pips(lv + 1, 512, 896, 15, trim, 3);
  return q;
}
for (const s of SER) for (const r of RAR) add(`containers/container_${s.id}_${r.id}`, 1024, 1024, () => container(s, r), { purpose: `Container front ${s.name} ${r.name} (full texture, not transparent)`, colors: [s.color, r.color] });

/* ---------- 5 world signs ---------- */
const SW = 1920, SH = 1080, SG = (fill, rim = C.white, pattern) => board(48, 40, 1824, 976, { fill, c: 120, ol: 26, rim, kerb: 78, lift: 22, pattern });
const priceTag = (x, y, w, h, sample = '$25,000') => board(x, y, w, h, { fill: C.greenDark, c: 40, ol: 12, lift: 8 }) + icon('cash', x + 24, y + (h - h * .86) / 2, h * .86) + field('price', sample, { x: x + h * .98 + 20, y: y + h * .22, w: w - h * .98 - 70, h: h * .56 }, { size: 260 });
const plateBig = (x, y, w, h, fill = C.navy) => poly(chamfer(x, y, w, h, 60), fill, `stroke="${INK}" stroke-width="28" stroke-linejoin="round" paint-order="stroke"`);
function garageSign(kind) {
  const col = { empty: C.steel, countdown: '#F08A00', ready: C.green, locked: '#2A3760', price: C.blue }[kind];
  let q = SG(col) + plateBig(130, 130, 520, 740, C.white) + clip(chamfer(144, 144, 492, 712, 54), rect(144, 144, 492, 140, C.blueDark) + rect(144, 284, 492, 14, INK)) + T(t('garage'), { x: 170, y: 172, w: 440, h: 84 }, { size: 120 }) + field('number', '3', { x: 170, y: 325, w: 440, h: 490 }, { fill: C.blue, sw: .1 });
  const R = { x: 725, w: 1050 };
  if (kind === 'empty') q += icon('garage', 1095, 125, 320) + T(t('empty'), { ...R, y: 470, h: 230 }) + T(t('empty_sub'), { ...R, y: 752, h: 96 }, { fill: C.goldLight, size: 140 });
  if (kind === 'countdown') q += icon('clock', 720, 130, 230) + T(t('opens_in'), { x: 975, y: 180, w: 800, h: 130 }, { size: 190 }) + plateBig(724, 400, 1062, 450, C.well) + field('timer', '0:19', { x: 780, y: 455, w: 950, h: 340 }, { fill: C.goldLight, sw: .1 });
  if (kind === 'ready') q += icon('checkGold', 1095, 125, 320) + T(t('ready'), { ...R, y: 470, h: 230 }) + T(t('ready_sub'), { ...R, y: 745, h: 110 }, { fill: C.goldLight, size: 160 });
  if (kind === 'locked') q += icon('lock', 1090, 110, 340) + T(t('locked'), { ...R, y: 480, h: 220 }) + T(t('locked_sub'), { ...R, y: 755, h: 90 }, { fill: C.goldLight, size: 130 });
  if (kind === 'price') q += icon('garage', 1095, 115, 320) + T(t('buy_garage'), { ...R, y: 470, h: 110 }, { size: 160 }) + priceTag(720, 625, 1060, 230);
  return q;
}
const GP = { empty: 'EMPTY', countdown: 'countdown', ready: 'READY', locked: 'LOCKED', price: 'for sale' }, GC = { empty: C.steel, countdown: '#F08A00', ready: C.green, locked: '#2A3760', price: C.blue };
for (const k in GP) add(`signs/sign_garage_${k}`, SW, SH, () => garageSign(k), { purpose: `Garage sign: ${GP[k]}`, colors: [GC[k], C.white] });
for (let i = 1; i <= 6; i++) add(`signs/numbers/garage_number_${i}`, 512, 512, () => board(24, 20, 464, 462, { fill: C.white, c: 56, ol: 16, rim: C.blue, lift: 10, facet: .06 }) + T(i, { x: 80, y: 90, w: 352, h: 322 }, { fill: C.blue, sw: .1 }), { purpose: `Garage number plate ${i}`, colors: [C.white, C.blue] });
function upgrade(ic, l1, l2, sub, o = {}) {
  let q = SG(o.fill || C.blue) + plateBig(130, 130, 500, 500, o.ip || C.blueDark) + icon(ic, 155, 155, 450);
  const R = { x: 695, w: 1080 };
  if (l2) q += T(l1, { ...R, y: 120, h: 165 }, { size: 260 }) + T(l2, { ...R, y: 310, h: 200 }, { size: 310, fill: C.goldLight }); else q += T(l1, { ...R, y: 150, h: 230 });
  q += T(sub, { ...R, y: l2 ? 545 : 415, h: 82 }, { size: 122 }); if (o.sub2) q += T(o.sub2, { ...R, y: 530, h: 82 }, { size: 122, fill: C.goldLight });
  q += plateBig(130, 688, 500, 190, C.well) + T(o.lv || t('level'), { x: 160, y: 740, w: 230, h: 86 }, { size: 120, align: 'l', fill: C.paper }) + field('level', o.lvs || '3', { x: 405, y: 718, w: 200, h: 130 }, { fill: C.goldLight, size: 210 });
  return q + priceTag(690, 682, 1090, 200, o.price || '$25,000');
}
const up = (n, purpose, colors, f) => add('signs/sign_' + n, SW, SH, f, { purpose, colors });
up('truck_luck', 'Upgrade sign truck luck', [C.blue, C.goldLight, C.greenDark], () => upgrade('luck', t('truck_1'), t('truck_2'), t('truck_sub')));
up('bigger_track', 'Upgrade sign bigger track', [C.blue, C.goldLight, C.greenDark], () => upgrade('track', t('track_1'), t('track_2'), t('track_sub'), { lvs: '2', price: '$80,000' }));
up('seats', 'Upgrade sign seats', [C.blue, C.goldLight, C.greenDark], () => upgrade('seats', t('seats_1'), t('seats_2'), t('seats_sub'), { lvs: '7', price: '$4,500' }));
up('rebirth', 'Rebirth sign, 5 rebirths', ['#7A35E0', C.goldLight, C.greenDark], () => upgrade('rebirth', t('rebirth'), null, t('rebirth_sub'), { fill: '#7A35E0', ip: '#4E1BA6', sub2: t('rebirth_sub2'), lv: t('done'), lvs: '2/5', price: '$1,000,000' }));
up('car_counter', 'Car counter on the plot', [C.blue, C.well], () => SG(C.blue) + icon('collection', 120, 150, 330) + T(t('cars'), { x: 490, y: 170, w: 1300, h: 250 }, { size: 400 }) + plateBig(130, 520, 1660, 360, C.well) + field('count', '14/20', { x: 200, y: 565, w: 1520, h: 270 }, { fill: C.goldLight, sw: .12 }));
up('parking', 'Parking area', [C.blue, C.steel], () => SG(C.steel) + icon('parking', 120, 150, 700) + T(t('parking'), { x: 860, y: 290, w: 900, h: 230 }) + T(t('parking_sub'), { x: 860, y: 590, w: 900, h: 110 }, { fill: C.goldLight }));
for (const on of [true, false]) up('auto_pull_' + (on ? 'on' : 'off'), 'Auto pull switch, ' + (on ? 'ON' : 'OFF'), [on ? C.green : '#2A3760', C.white], () => {
  let q = SG(on ? C.green : '#2A3760') + icon('truck', 110, 110, 440) + T(t('auto_1'), { x: 600, y: 130, w: 1190, h: 180 }, { size: 270 }) + T(t('auto_2'), { x: 600, y: 340, w: 1190, h: 180 }, { size: 270 });
  q += plateBig(300, 600, 1320, 290, on ? C.greenDark : C.well); const kx = on ? 1300 : 320;
  return q + board(kx, 620, 300, 246, { fill: C.white, c: 50, ol: 12, lift: 0 }) + icon(on ? 'check' : 'cross', kx + 60, 652, 180) + T(on ? t('on') : t('off'), { x: on ? 380 : 700, y: 645, w: 860, h: 200 }, { size: 300, fill: on ? C.white : '#B9C7E6' }); });
up('cash_pad', 'Sign at the cash pad', [C.green, C.well, C.goldLight], () => SG(C.greenDark) + icon('pad', 110, 110, 420) + T(t('cash'), { x: 570, y: 200, w: 1230, h: 220 }, { size: 300 }) + plateBig(130, 540, 1660, 220, C.well) + field('cash', '$128,450', { x: 200, y: 565, w: 1520, h: 170 }, { fill: C.goldLight }) + T(t('cash_sub'), { x: 200, y: 795, w: 1520, h: 90 }, { size: 125 }));
add('signs/floor_cash_pad', 1024, 1024, () => { const g = L.shapePts; let q = board(30, 30, 964, 964, { fill: C.green, c: 200, ol: 26, rim: C.greenLight, lift: 0, facet: .14 }) + poly(chamfer(150, 150, 724, 724, 150), C.greenDark, `stroke="${INK}" stroke-width="16"`) + poly(chamfer(176, 176, 672, 672, 138), '#0F7A38'); return q + icon('cash', 272, 210, 480) + T(t('cash_floor'), { x: 240, y: 700, w: 544, h: 110 }, { size: 170 }); }, { purpose: 'Floor picture of the cash pad, seen from above', colors: [C.green, C.greenDark, C.greenLight] });
for (const [n, r, k] of [['legendary_in', 'legendary', 'legendary_in'], ['mythic_in', 'mythic', 'mythic_in']]) up(n, `Counter ${rar(r).name} IN N`, [rar(r).color, C.navy], () => SG(C.navy, rar(r).color) + gem(rar(r).shape, 440, r === 'mythic' ? 445 : 465, r === 'mythic' ? 265 : 280, rar(r).color, { ol: 26 }) + pips(RAR.indexOf(rar(r)) + 1, 440, 850, 26, rar(r).color, 2.8) + T(t(k), { x: 800, y: 150, w: 970, h: 170 }, { fill: tagText(rar(r).color) }) + plateBig(840, 380, 900, 490, C.well) + field('pulls', '7', { x: 890, y: 425, w: 800, h: 400 }, { sw: .1 }));
up('free_gift', 'Free gift', ['#0C8FB3', C.goldLight], () => SG('#0C8FB3') + icon('gift', 110, 130, 660) + T(t('gift_1'), { x: 830, y: 130, w: 970, h: 210 }, { size: 330 }) + T(t('gift_2'), { x: 830, y: 370, w: 970, h: 210 }, { size: 330, fill: C.goldLight }) + plateBig(850, 650, 920, 230, C.well) + field('timer', '4:59', { x: 900, y: 680, w: 820, h: 170 }, { size: 260 }));
up('luck_x2', 'Luck x2 event', ['#5236E0', C.goldLight], () => SG('#5236E0') + icon('luck', 110, 130, 640) + T(t('luck'), { x: 800, y: 125, w: 980, h: 200 }) + T(t('luck_x2'), { x: 800, y: 350, w: 980, h: 330 }, { fill: C.goldLight, sw: .11 }) + plateBig(850, 740, 920, 150, C.well) + T(t('time_left'), { x: 885, y: 782, w: 460, h: 68 }, { align: 'l', fill: C.paper }) + field('timer', '1:30', { x: 1370, y: 765, w: 370, h: 100 }, { fill: C.goldLight }));
const CB = { x: 150, y: 690, w: 1620, h: 170 };
const barFill = (x, y, w, h) => clip(chamfer(x, y, w, h, 40), rect(x, y, w, h, C.gold) + rect(x, y, w, h * .42, C.goldLight) + Array.from({ length: 14 }, (_, i) => poly([[x + i * 130 + 50, y], [x + i * 130 + 95, y], [x + i * 130 + 45, y + h], [x + i * 130, y + h]], '#FFF3BF', 'opacity=".6"')).join(''));
up('golden_convoy', 'Golden convoy with shared progress; lay convoy_bar_fill on the bar', [C.blueDark, C.gold, C.goldLight], () => SG(C.blueDark, C.gold) + icon('convoy', 100, 90, 560) + T(t('convoy_1'), { x: 700, y: 120, w: 1070, h: 165 }, { size: 260, fill: C.goldLight }) + T(t('convoy_2'), { x: 700, y: 310, w: 1070, h: 165 }, { size: 260 }) + T(t('convoy_sub'), { x: 700, y: 520, w: 1070, h: 100 }, { size: 140 }) + plateBig(CB.x, CB.y, CB.w, CB.h, C.well) + (ctx.fill ? clip([[CB.x + 14, 0], [CB.x + 14 + 1592 * .68, 0], [CB.x + 14 + 1592 * .68, 1080], [CB.x + 14, 1080]], barFill(CB.x + 14, CB.y + 14, 1592, 142)) : '') + field('progress', '340/500', { x: 560, y: 722, w: 800, h: 106 }));
add('signs/convoy_bar_fill', 1592, 142, () => barFill(0, 0, 1592, 142), { purpose: 'Fill of the convoy bar; crop or scale its width with the progress. Position on the sign: x 164, y 704', colors: [C.gold, C.goldLight] });
up('drag_race', 'Drag race start', [C.red, C.white, INK], () => SG(C.red, C.white, checker(48, 40, 1824, 114, 57, C.white, INK)) + icon('race', 120, 220, 560) + T(t('drag_1'), { x: 730, y: 220, w: 1070, h: 220 }, { size: 340 }) + T(t('drag_2'), { x: 730, y: 470, w: 1070, h: 220 }, { size: 340, fill: C.goldLight }) + T(t('drag_sub'), { x: 150, y: 775, w: 1620, h: 105 }, { size: 150 }));

/* ---------- 6 HUD (drawn at 1080p size, exported at 2x) ---------- */
const HUD = {
  money: { x: 40, y: 36, w: 440, h: 112, p: 'Money', c: [C.navy, C.greenLight], d: () => board(8, 6, 424, 94, { fill: C.navy, c: 20, ol: 6, rim: C.white, lift: 5 }) + icon('cash', 14, 6, 94) + field('money', '$128,450', { x: 116, y: 26, w: 296, h: 54 }, { size: 78, align: 'l' }) },
  income: { x: 40, y: 152, w: 350, h: 80, p: 'Income per second', c: [C.greenDark], d: () => board(8, 6, 334, 64, { fill: C.greenDark, c: 16, ol: 5, lift: 4 }) + P('M24,48 L44,20 L64,48 Z', C.goldLight, `stroke="${INK}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"`) + field('income', '+$1,512/s', { x: 80, y: 20, w: 246, h: 36 }, { size: 52, align: 'l' }) },
  luck: { x: 40, y: 236, w: 270, h: 80, p: 'Luck', c: [C.blue], d: () => board(8, 6, 254, 64, { fill: C.blueDark, c: 16, ol: 5, lift: 4 }) + icon('luck', 14, 4, 68) + T(t('hud_luck'), { x: 86, y: 23, w: 90, h: 30 }, { align: 'l' }) + field('luck', 'x2', { x: 182, y: 19, w: 70, h: 38 }, { fill: C.goldLight, size: 54 }) },
  hint: { x: 560, y: 36, w: 800, h: 92, p: 'Hint line, text is live', c: [C.navy, C.gold], d: () => board(8, 6, 784, 74, { fill: C.navy, c: 18, ol: 6, lift: 5 }) + clip(chamfer(8, 6, 784, 74, 18), rect(8, 6, 70, 74, C.gold) + poly([[8, 6], [60, 6], [30, 80], [8, 80]], C.goldLight)) + P('M32,24 L56,43 L32,62 Z', INK, `stroke="${INK}" stroke-width="6" stroke-linejoin="round"`) + field('hint', t('hint_garage'), { x: 96, y: 24, w: 676, h: 38 }, { font: 'text', size: 48, stroke: null }) }
};
const popup = r => board(10, 8, 520, 304, { fill: C.navy, c: 34, ol: 9, rim: r.id === 'common' ? '#FFFFFF' : r.color, lift: 7 }) + clip(chamfer(14, 12, 512, 296, 32), rect(14, 12, 512, 70, r.id === 'common' ? '#8FA0C8' : r.color) + rect(14, 80, 512, 7, INK)) + gem(r.shape, 54, 47, 24, r.color) + T(t('new_car'), { x: 90, y: 24, w: 240, h: 46 }, { align: 'l' }) + pips(RAR.indexOf(r) + 1, 438, 47, 11, C.white, 2.7) + well(26, 100, 230, 192, { fill: BG[r.id][1], c: 20, sw: 8 });
for (const r of RAR) HUD['popup_car_' + r.id] = { x: 1340, y: 390, w: 540, h: 326, p: `Popup new car, ${r.name}; put the car picture at x 38, y 118, 218 x 164`, c: [r.color, C.navy], d: () => popup(r) + (ctx.fill ? carArt(car('huracoon'), r, { x: 32, y: 112, w: 218, h: 164 }) : '') + field('make', 'LAMBOGREENY', { x: 270, y: 108, w: 246, h: 40 }, { fill: C.goldLight, size: 48 }) + field('model', 'HURACOON', { x: 270, y: 160, w: 246, h: 48 }, { size: 62 }) + field('income', ps(inc(car('huracoon'), r)), { x: 270, y: 232, w: 246, h: 44 }, { fill: C.greenLight, size: 58 }) };
HUD.popup_reward = { x: 1340, y: 724, w: 540, h: 168, p: 'Popup reward', c: [C.gold, C.navy], d: () => board(10, 8, 520, 142, { fill: '#D97A00', c: 28, ol: 9, rim: C.goldLight, lift: 7 }) + icon('gift', 22, 14, 128) + T(t('reward'), { x: 160, y: 26, w: 350, h: 38 }, { align: 'l', size: 54 }) + field('reward', '+$25,000', { x: 160, y: 78, w: 350, h: 52 }, { align: 'l', fill: C.goldLight, size: 74 }) };
const PAD = 6, padded = d => () => { const q = d(); ctx.fields.forEach(f => { f.x += PAD; f.y += PAD; }); return `<g transform="translate(${PAD} ${PAD})">${q}</g>`; }; // free rim so that no outline is cut off
const addPart = (dir, n, d) => add(`${dir}/${n}`, d.w + 2 * PAD, d.h + 2 * PAD, padded(d.d), { purpose: d.p, colors: d.c, scale: 2, pos: d.x === undefined ? undefined : [d.x - PAD, d.y - PAD] });
for (const n in HUD) addPart('hud', 'hud_' + n, HUD[n]);
const put = (d, dx = 0, dy = 0) => `<g transform="translate(${d.x + dx} ${d.y + dy})">${d.d()}</g>`;
const zone = (x, y, w, h, name) => rect(x, y, w, h, INK, `opacity=".38" rx="14"`) + `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 10"/>` + T(name, { x: x + 12, y: y + h / 2 - 14, w: w - 24, h: 28 }, { font: 'text', size: 30, stroke: null });
const zones = () => zone(1580, 30, 310, 310, 'MINIMAP') + zone(30, 920, 480, 130, 'HEALTH + SHIELD') + zone(1370, 920, 520, 130, 'HOTBAR') + zone(30, 640, 400, 250, 'ELIMINATION FEED');
const world = () => scene(0, 0, 1920, 1080, { horizon: .56 }) + carArt(car('testarosti'), rar('mythic'), { x: 620, y: 430, w: 640, h: 440 });
add('hud/examples/hud_overview', 1920, 1080, () => world() + zones() + ['money', 'income', 'luck', 'hint', 'popup_car_mythic', 'popup_reward'].map(k => put(HUD[k])).join(''), { purpose: 'HUD layout with the zones Fortnite needs', colors: [C.navy], example: true });

/* ---------- 7 menus ---------- */
const btn = (label, ic, fill, w, h, st) => { const f = st === 'disabled' ? '#6B7894' : st === 'pressed' ? mix(fill, INK, .25) : fill, dy = st === 'pressed' ? 5 : 0, tx = ic ? h + 4 : 26; return board(8, 6 + dy, w - 16, h - 22, { fill: f, c: 18, ol: 6, rim: st === 'disabled' ? '#A9B4CC' : C.white, lift: st === 'pressed' ? 2 : 7 }) + (ic ? icon(ic, 18, 9 + dy, h - 28) : '') + T(label, { x: tx, y: 6 + dy + (h - 22) * .25, w: w - tx - 28, h: (h - 22) * .5 }, { fill: st === 'disabled' ? '#D5DCEA' : C.white, size: 60 }); };
const BT = { merge_all: ['merge', C.goldDark, 420], sell_parked: ['cash', C.red, 560], close: [null, C.blue, 300], race_bot: ['bot', C.blue, 420], race_player: ['player', C.red, 480], change_car: ['collection', C.goldDark, 420] };
for (const k in BT) for (const st of ['normal', 'pressed', 'disabled']) add(`menus/buttons/btn_${k}_${st}`, BT[k][2] + 2 * PAD, 100 + 2 * PAD, padded(() => btn(t(k), BT[k][0], BT[k][1], BT[k][2], 100, st)), { purpose: `Button ${t(k)}, ${st}`, colors: [st === 'disabled' ? '#6B7894' : BT[k][1]], scale: 2 });
const b1 = (k, x, y, st = 'normal') => `<g transform="translate(${x} ${y})">${btn(t(k), BT[k][0], BT[k][1], BT[k][2], 100, st)}</g>`;
const TW = 118, TH = 138;
function tile(state, r, c, count) { // 118 x 138
  const lock = state === 'locked', fr = state === 'golden' ? C.gold : state === 'diamond' ? C.ice : lock ? '#3C4E82' : r.color, bg = lock ? '#22346C' : BG[r.id][1];
  let q = poly(chamfer(6, 6, TW - 12, TH - 12, 16), fr, `stroke="${INK}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"`) + poly(chamfer(14, 14, TW - 28, TH - 28, 11), bg);
  if (c) q += lock ? carArt(c, r, { x: 17, y: 30, w: 84, h: 68 }, { silhouette: '#3E5499', shadow: false }) : carArt(c, r, { x: 14, y: 30, w: 90, h: 72 }, { outline: 1.7, shadow: false });
  if (lock) return q + icon('lock', 41, 84, 36, { ol: 7 }) + (r ? gem(r.shape, 26, 26, 11, r.color, { ol: 3.5 }) : '');
  q += gem(r.shape, 26, 26, 13, r.color, { ol: 4 });
  if (state !== 'owned') q += gem(state === 'golden' ? 'star' : 'diamond', 92, 26, 16, state === 'golden' ? C.gold : C.iceMid, { ol: 4 });
  return q + (count > 1 ? board(58, 98, 52, 32, { fill: C.navy, c: 9, ol: 3.5, lift: 0 }) + field('count', 'x' + count, { x: 62, y: 103, w: 44, h: 22 }) : '');
}
for (const r of RAR) for (const st of ['owned', 'locked', 'golden', 'diamond']) add(`menus/tiles/tile_${r.id}_${st}`, TW, TH, () => tile(st, r, null, 0), { purpose: `Collection tile ${r.name}, ${st}; put the car picture on top at x 14, y 30, 90 x 72`, colors: [st === 'golden' ? C.gold : st === 'diamond' ? C.ice : st === 'locked' ? '#3C4E82' : r.color], scale: 2 });
const sBtn = [[48, 'merge_all'], [488, 'sell_parked'], [1572, 'close']];
function collection(full) {
  let q = board(16, 12, 1888, 1050, { fill: '#1C46C4', c: 50, ol: 10, rim: C.white, lift: 6, pattern: rect(16, 12, 1888, 120, C.navy) + rect(16, 130, 1888, 8, INK) });
  q += icon('collection', 52, 24, 104) + T(t('collection'), { x: 172, y: 44, w: 700, h: 66 }, { align: 'l', size: 96 });
  RAR.forEach((r, i) => { const x = 730 + [0, 190, 324, 448, 676][i]; q += gem(r.shape, x + 16, 76, 17, r.color, { ol: 5 }) + T(r.name, { x: x + 42, y: 60, w: [140, 86, 76, 178, 118][i], h: 32 }, { align: 'l', fill: tagText(r.color), size: 33, font: 'text', sw: .2 }); });
  q += field('count', '31/50', { x: 1630, y: 46, w: 230, h: 64 }, { fill: C.goldLight, size: 76 });
  const demo = (i, j) => { const v = (i * 3 + j * 5 + (i * j) % 4) % 9; return j <= 1 && v > 6 ? ['golden', 1] : i === 1 && j === 0 ? ['diamond', 1] : v < 5 - (j > 2 ? 2 : 0) ? ['owned', 1 + (v * 2 + i) % 3] : ['locked', 0]; };
  DATA.cars.forEach((c, i) => {
    const x = i < 5 ? 40 : 968, y = 150 + (i % 5) * 162, s = serOf(c);
    q += board(x, y, 912, 150, { fill: C.navy, c: 20, ol: 5, lift: 0, facet: .05 }) + clip(chamfer(x, y, 912, 150, 20), rect(x, y, 62, 150, s.color) + rect(x + 60, y, 5, 150, INK)) + seriesSym(s.symbol, x + 31, y + 75, 23, C.white, { ol: 9 });
    q += T(c.make.toUpperCase(), { x: x + 78, y: y + 34, w: 212, h: 30 }, { align: 'l', fill: C.goldLight, size: 40 }) + T(c.model.toUpperCase(), { x: x + 78, y: y + 78, w: 212, h: 38 }, { align: 'l', size: 52 });
    RAR.forEach((r, j) => { const [st, n] = full ? demo(i, j) : ['locked', 0]; q += `<g transform="translate(${x + 300 + j * 121} ${y + 6})">${full ? tile(st, r, c, n) : ''}</g>`; if (!full) q += poly(chamfer(x + 306 + j * 121, y + 12, TW - 12, TH - 12, 16), C.well); });
  });
  if (full) q += sBtn.map(([x, k]) => b1(k, x, 958)).join('');
  return q;
}
add('menus/menu_collection', 1920, 1080, () => collection(false), { purpose: 'Collection page without tiles and buttons', colors: ['#1C46C4', C.navy], noExample: true });
add('menus/examples/menu_collection_example', 1920, 1080, () => collection(true), { purpose: 'Collection page, filled example', colors: ['#1C46C4', C.navy], example: true });
function lobby(full) {
  let q = board(230, 70, 1460, 930, { fill: C.blue, c: 80, ol: 14, rim: C.white, kerb: 48, lift: 12, pattern: rect(230, 70, 1460, 150, C.red) + checker(230, 70, 300, 150, 50, C.white, INK) + checker(1390, 70, 300, 150, 50, INK, C.white) + rect(230, 218, 1460, 10, INK) });
  q += T(t('lobby'), { x: 540, y: 104, w: 840, h: 96 }, { size: 150 });
  const slot = (x, k) => T(t(k), { x: x, y: 246, w: 330, h: 42 }, { size: 58, fill: C.goldLight }) + well(x + 8, 306, 314, 456, { c: 28, sw: 12 });
  q += slot(300, 'your_car') + slot(1290, 'rival') + T(t('vs'), { x: 800, y: 300, w: 320, h: 160 }) + T(t('win_cash'), { x: 690, y: 512, w: 540, h: 52 }, { size: 70 }) + board(690, 586, 540, 110, { fill: C.greenDark, c: 26, ol: 8, lift: 5 }) + icon('trophy', 706, 592, 96) + field('prize', '$5,000', { x: 812, y: 612, w: 394, h: 60 }, { size: 88 }) + T(t('no_loss'), { x: 690, y: 722, w: 540, h: 36 }, { fill: C.goldLight });
  if (full) q += `<g transform="translate(316 316) scale(.2916)">${cardBody(car('skylime'), rar('epic'))}</g>` + icon('bot', 1322, 400, 270) + b1('race_bot', 290, 800) + b1('race_player', 720, 800) + b1('change_car', 1210, 800) + b1('close', 810, 960);
  return `<g transform="translate(0 -44)">${q}</g>`;
}
add('menus/menu_drag_lobby', 1920, 1080, () => lobby(false), { purpose: 'Drag race lobby without cards and buttons', colors: [C.blue, C.red], noExample: true });
add('menus/examples/menu_drag_lobby_example', 1920, 1080, () => lobby(true), { purpose: 'Drag race lobby, filled example', colors: [C.blue, C.red], example: true });
// drag race HUD parts
const REV = { x: 620, y: 690, w: 880, h: 196 }, seg = 28;
const revBars = (x0, x1, col) => { let s = ''; for (let i = 0; i < seg; i++) { const x = 32 + i * 28.5; if (x < x0 || x >= x1) continue; const h = 44 + 88 * Math.pow(i / (seg - 1), 1.2); s += poly([[x + h * .14, 158 - h], [x + 21 + h * .14, 158 - h], [x + 21, 158], [x, 158]], col(i), `stroke="${INK}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"`); } return s; };
const DR = {
  progress: { x: 420, y: 26, w: 1080, h: 150, p: 'Race progress of both cars; slide the two markers from x 150 to x 930', c: [C.navy, '#53628A'], d: () => board(8, 6, 1064, 132, { fill: C.navy, c: 26, ol: 7, rim: C.white, lift: 5 }) + rect(136, 24, 910, 44, '#53628A') + rect(136, 78, 910, 44, '#53628A') + checker(1002, 24, 44, 98, 14.7) + T(t('you'), { x: 24, y: 32, w: 104, h: 28 }, { fill: C.iceMid }) + T(t('rival_short'), { x: 24, y: 86, w: 104, h: 28 }, { fill: '#FF9A9A' }) },
  marker_you: { w: 116, h: 60, p: 'Marker for the player', c: [C.blue], d: () => L.carSVG(car('skylime'), C.blueLight, { x: 4, y: 4, w: 108, h: 52 }, { view: 'side', outline: 2.4 }) },
  marker_rival: { w: 116, h: 60, p: 'Marker for the rival', c: [C.red], d: () => L.carSVG(car('mustard'), C.red, { x: 4, y: 4, w: 108, h: 52 }, { view: 'side', outline: 2.4 }) },
  gear: { x: 430, y: 690, w: 184, h: 196, p: 'Gear', c: [C.navy, C.goldLight], d: () => board(8, 6, 168, 178, { fill: C.navy, c: 28, ol: 7, rim: C.white, lift: 5 }) + T(t('gear'), { x: 28, y: 24, w: 128, h: 32 }, { size: 42 }) + field('gear', '3', { x: 34, y: 72, w: 116, h: 94 }, { fill: C.goldLight }) },
  rev_meter: { ...REV, p: 'Rev meter; slide rev_needle from x 20 to x 830 and lay rev_green_zone on the shift zone', c: [C.navy, C.blueLight, C.red], d: () => board(8, 6, 864, 178, { fill: C.navy, c: 28, ol: 7, rim: C.white, lift: 5 }) + revBars(0, 900, i => i > 23 ? C.red : C.blueLight) },
  rev_green_zone: { w: 192, h: 196, p: 'Green shift zone; default position on the meter: x 555, y 0', c: [C.greenLight, C.green], d: () => P('M28,22 L184,22 L164,166 L8,166 Z', C.green, `stroke="${C.white}" stroke-width="8" stroke-linejoin="round" opacity=".92"`) + `<g transform="translate(-555 0)">${revBars(570, 700, () => C.greenLight)}</g>` },
  rev_needle: { w: 52, h: 196, p: 'Needle of the rev meter', c: [C.goldLight], d: () => poly([[8, 12], [44, 12], [32, 48], [30, 178], [22, 178], [20, 48]], C.goldLight, `stroke="${INK}" stroke-width="14" stroke-linejoin="round" paint-order="stroke"`) }
};
for (const [i, st] of ['off', 'red', 'yellow', 'green'].entries()) DR['light_' + st] = { x: 790, y: 188, w: 340, h: 128, p: `Traffic light, ${st}`, c: [[C.navy], [C.red], [C.gold], [C.green]][i], d: () => { let q = board(8, 6, 324, 108, { fill: '#26324F', c: 26, ol: 7, rim: C.white, lift: 5 }); ['red', 'yellow', 'green'].forEach((c, j) => { const on = st === c, col = [C.red, C.gold, C.greenLight][j], cx = 66 + j * 104; q += gem('circle', cx, 60, 46, on ? col : '#3E4C70', { ol: 5 }) + (on ? T([t('light_1'), t('light_2'), t('go')][j], { x: cx - 32, y: 40, w: 64, h: 40 }) : ''); }); return q; } };
for (const [st, f] of [['normal', C.blue], ['ready', C.green], ['pressed', C.greenDark]]) DR['shift_' + st] = { x: 690, y: 896, w: 540, h: 150, p: `SHIFT button, ${st}`, c: [f], d: () => { const dy = st === 'pressed' ? 8 : 0; return board(10, 8 + dy, 520, 118, { fill: f, c: 34, ol: 9, rim: st === 'ready' ? C.goldLight : C.white, lift: st === 'pressed' ? 3 : 12 }) + P(`M50,${88 + dy} L86,${42 + dy} L122,${88 + dy} Z M418,${88 + dy} L454,${42 + dy} L490,${88 + dy} Z`, C.goldLight, `stroke="${INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke"`) + T(t('shift'), { x: 140, y: 32 + dy, w: 260, h: 70 }); } };
for (const [k, f, ic] of [['early', '#2F9BEA', 'M26,60 L74,24 L74,96 Z'], ['perfect', C.green, null], ['late', C.red, 'M74,60 L26,24 L26,96 Z']]) DR['result_' + k] = { x: 670, y: 530, w: 580, h: 140, p: `Shift result ${t(k)}`, c: [f], d: () => `<g transform="translate(290 66) skewX(-8) translate(-290 -66)">${board(26, 10, 528, 108, { fill: f, c: 30, ol: 9, rim: C.white, lift: 7 })}</g>` + (ic ? `<g transform="translate(34 5)">${P(ic, C.white, `stroke="${INK}" stroke-width="12" stroke-linejoin="round" paint-order="stroke"`)}</g>` : gem('star', 92, 64, 38, C.gold)) + T(t(k), { x: 146, y: 32, w: 370, h: 64 }) };
for (const n in DR) addPart('menus/drag', 'drag_' + n, DR[n]);
add('menus/examples/drag_hud_example', 1920, 1080, () => {
  const lane = (y, c) => poly([[0, y], [1920, y], [1920, y + 6], [0, y + 6]], c);
  let q = scene(0, 0, 1920, 1080, { horizon: .4 }) + carArt(car('mustard'), rar('mythic'), { x: 1090, y: 330, w: 460, h: 300 }) + carArt(car('skylime'), rar('rare'), { x: 380, y: 340, w: 480, h: 320 }) + zone(1580, 30, 310, 310, 'MINIMAP') + zone(30, 920, 480, 130, 'HEALTH + SHIELD') + zone(1370, 920, 520, 130, 'HOTBAR');
  q += ['progress', 'gear', 'rev_meter', 'light_green', 'shift_ready', 'result_perfect'].map(k => put(DR[k])).join('');
  const at = (d, x, y) => `<g transform="translate(${x} ${y})">${d.d()}</g>`;
  return q + at(DR.rev_green_zone, REV.x + 555, REV.y) + at(DR.rev_needle, REV.x + 620, REV.y) + at(DR.marker_you, 420 + 640, 26 + 14) + at(DR.marker_rival, 420 + 560, 26 + 68);
}, { purpose: 'Drag race HUD, filled example', colors: [C.navy], example: true });

/* ---------- 8 icons + digits ---------- */
const IP = { cash: 'Cash', luck: 'Luck clover', truck: 'Truck', garage: 'Garage', track: 'Track', seats: 'Seats', rebirth: 'Rebirth', collection: 'Collection', merge: 'Merge', parking: 'Parking', gift: 'Gift', convoy: 'Convoy', race: 'Race flag', trophy: 'Trophy', lock: 'Lock', check: 'Ready (extra)', clock: 'Countdown (extra)', pad: 'Cash pad (extra)', bot: 'Bot (extra)', player: 'Player (extra)' };
for (const k in IP) add(`icons/icon_${k}`, 512, 512, () => icon(k, 16, 16, 480), { purpose: `Icon: ${IP[k]}`, colors: [...new Set(L.ICONS[k].map(a => a[1]).filter(c => c !== INK && c !== C.white))].slice(0, 3) });
for (const r of RAR) add(`icons/rarity_${r.id}`, 256, 256, () => gem(r.shape, 128, r.shape === 'star' ? 134 : 128, 98, r.color, { ol: 14 }), { purpose: `Rarity symbol ${r.name}`, colors: [r.color] });
for (const s of SER) add(`icons/series_${s.id}`, 256, 256, () => seriesSym(s.symbol, 128, 128, 100, s.color, { ol: 7 }), { purpose: `Series symbol ${s.name}`, colors: [s.color] });
const GLY = { ...Object.fromEntries('0123456789'.split('').map(d => [d, d])), '$': 'dollar', ',': 'comma', '.': 'dot', ':': 'colon', '/': 'slash', '+': 'plus', '%': 'percent', x: 'x', s: 's', K: 'K', M: 'M', B: 'B' };
for (const g in GLY) add(`digits/digit_${GLY[g]}`, 128, 128, () => `<text x="60" y="${n1(64 + 104 * L.FONTS.display.cap / 2)}" font-family="Kanit" font-weight="900" font-style="italic" font-size="104" text-anchor="middle" fill="#FFFFFF" stroke="${INK}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">${g}</text>`, { purpose: `Character ${g} for live numbers`, colors: ['#FFFFFF', INK] });
module.exports = { items, ctx, inc, ps };
