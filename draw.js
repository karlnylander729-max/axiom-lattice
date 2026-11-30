// Drawing: the land (territories, cached paths), the debate hexes (fog and lamps), the claims on
// their shelves (close level), the rings, and the labels of each zoom level.

function line(map, p, q, style) {
  const a = map.screen(p), b = map.screen(q), ctx = map.ctx;
  ctx.strokeStyle = style.color;
  ctx.lineWidth = (style.width || 1) * map.dpr;
  ctx.setLineDash(style.dash ? style.dash.map(x => x * map.dpr) : []);
  ctx.beginPath();
  ctx.moveTo(a.x, a.y);
  ctx.lineTo(b.x, b.y);
  ctx.stroke();
  ctx.setLineDash([]);
}

function circle(map, p, r, style) {
  const a = map.screen(p), ctx = map.ctx;
  ctx.globalAlpha = style.alpha ?? 1;
  ctx.beginPath();
  ctx.arc(a.x, a.y, Math.max(0, r), 0, 2 * Math.PI);
  if (style.ring) {
    ctx.strokeStyle = style.color;
    ctx.lineWidth = 1.5 * map.dpr;
    ctx.stroke();
  } else {
    ctx.fillStyle = style.color;
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

// A hex of radius rad (canvas pixels) around the canvas point a: filled (style.fill, style.alpha)
// and outlined (style.ring, style.width in canvas pixels; the alpha is the fill's only).
function hex(map, a, rad, style) {
  const ctx = map.ctx, path = new Path2D();
  addHex(path, a, rad);
  ctx.globalAlpha = (style.alpha ?? 1) * (map.fade ?? 1);
  if (style.fill) { ctx.fillStyle = style.fill; ctx.fill(path); }
  ctx.globalAlpha = map.fade ?? 1;
  if (style.ring) { ctx.strokeStyle = style.ring; ctx.lineWidth = style.width; ctx.setLineDash(style.dash || []); ctx.stroke(path); ctx.setLineDash([]); }
  ctx.globalAlpha = 1;
}

const overlaps = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;

// Writes text centred at p (moved by style.dx, style.dy) and records its box (with style.id), so a click can hit it.
// A text whose box overlaps a box in style.avoid is skipped; style.inside keeps the text inside the
// canvas; style.keepIn does so while p is on the canvas, and skips a text that an edge would
// still cut. style.spacing: letter spacing in pixels; style.plate: a colour under the text. A '\n'
// starts a new line. Returns the box, or null when skipped.
const EDGE = 8;  // CSS pixels between a kept-in label and the canvas edge
const PLATE_PAD = 3;  // CSS pixels of a name plate around its text
const NAME_GAP = 4;  // CSS pixels at least between two name plates (round 33: names touched)

function text(map, p, s, style) {
  const a = map.screen(p), ctx = map.ctx, size = style.size * INK.scale * map.dpr, dy = (style.dy || 0) * map.dpr;
  ctx.font = `${style.weight || 400} ${size}px ${SERIF}`;
  ctx.letterSpacing = `${(style.spacing || 0) * map.dpr}px`;
  const lines = s.split('\n'), lh = 1.15 * size, more = (lines.length - 1) * lh, w = Math.max(...lines.map(t => ctx.measureText(t).width));
  a.x += (style.dx || 0) * map.dpr;
  const m = EDGE * map.dpr;  // round 32: a margin in CSS pixels (phones: 4 canvas pixels were near the screen's edge)
  if (style.inside || style.keepIn && map.onScreen(p)) a.x = Math.min(Math.max(a.x, w / 2 + m), map.W - w / 2 - m);
  if (style.inside) a.y = Math.min(Math.max(a.y, size + m - dy), map.H - 2 * m - dy - more);
  const y = a.y + dy, box = { x0: a.x - w / 2, x1: a.x + w / 2, y0: y - size, y1: y + 4 + more };
  if (style.avoid?.some(b => overlaps(box, b)) || style.keepIn && (box.x0 < 0 || box.x1 > map.W || box.y0 < 0 || box.y1 > map.H)) {
    ctx.letterSpacing = '0px';
    return null;  // skipped: it would touch another label or be cut at the edge
  }
  if (style.plate) plate(map, padBox(box, PLATE_PAD * map.dpr), style.plate);
  ctx.fillStyle = style.color;
  ctx.textAlign = 'center';
  lines.forEach((t, i) => ctx.fillText(t, a.x, y + i * lh));
  ctx.letterSpacing = '0px';
  if (style.onClick) map.hits.push({ ...box, onClick: style.onClick, id: style.id });
  map.boxes?.push(box);
  return box;
}

// A rounded box in colour, a little transparent: the plate under a debate name, so the name reads
// on its lamp and on lines.
function plate(map, b, colour) {
  const ctx = map.ctx;
  ctx.globalAlpha = 0.78;
  ctx.fillStyle = colour;
  ctx.beginPath();
  ctx.roundRect(b.x0, b.y0, b.x1 - b.x0, b.y1 - b.y0, 4 * map.dpr);
  ctx.fill();
  ctx.globalAlpha = 1;
}

// ---- The land: the field territories (static paths in map units, drawn with the camera) ----

function drawLand(map) {
  const { ctx, cam, land, atlas } = map, k = cam.s * map.dpr;
  ctx.setTransform(k, 0, 0, k, map.W / 2 - cam.x * k, map.H / 2 - cam.y * k);
  ctx.globalAlpha = PAL.cell;
  atlas.fields.forEach((f, i) => {
    ctx.fillStyle = PAL.fields[i % PAL.fields.length];
    ctx.fill(land.fills[f]);
  });
  ctx.globalAlpha = 1;
  ctx.strokeStyle = inkA(PAL.border);
  ctx.lineWidth = (cam.s < MID ? 1 : 1.5) * map.dpr / k;  // soft borders: the tint carries the field
  ctx.lineCap = 'round';
  ctx.stroke(land.borders);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
}

// ---- The debate hexes: fog, lamps, the friend's rings, the Crimson Hexagon, the start ----

// The hex radius on the canvas (canvas pixels).
const hexRadius = map => HEX * map.cam.s * map.dpr;

function drawHexes(map, t) {
  const L = map.lamps(t), rad = hexRadius(map);
  for (const d of map.atlas.debates) {
    const a = map.screen(map.pos.debate[d.id]);
    if (a.x < -rad || a.y < -rad || a.x > map.W + rad || a.y > map.H + rad) continue;
    map.fade = L.overlay && !L.friend.has(d.id) ? 0.4 : 1;  // a party overlay: the other debates fade, so its hexes stand out
    debateHex(map, d, a, L);
    map.fade = 1;
    if (map.ui.debate === d) hex(map, a, rad, { ring: inkA(0.9), width: 2 * map.dpr });  // the open debate
    glowRing(map, d, a, t);
  }
}

const GLOW_MS = 6000;

// The ring of a glowing debate (map.glow): it pulses and fades out over GLOW_MS.
function glowRing(map, d, a, t) {
  const g = map.glows, k = g ? (t - g.t) / GLOW_MS : 1;
  if (k >= 1 || !g.ids.has(d.id)) return;
  hex(map, a, hexRadius(map) * (1.02 + 0.06 * Math.sin(t / 180)), { ring: inkA(0.95 * (1 - k * k)), width: 3 * map.dpr });
}

// One debate's hex at the canvas point a, by its lamp state L (map.lamps).
function debateHex(map, d, a, L) {
  const rad = hexRadius(map), state = L.state[d.id], lit = state === 'lit', friend = L.friend.has(d.id), w = Math.min(Math.max(2, rad / map.dpr * 0.12), 6) * map.dpr;
  if (L.split.has(d.id)) hex(map, a, rad, { fill: PAL.crimson, alpha: 0.22 });  // the Crimson Hexagon: a tint, and a ring on top
  if (L.agree?.has(d.id)) hex(map, a, rad, { fill: PAL.agree, alpha: 0.3 });  // a party overlay: agreed, a calm tint (party.js); the ring on top
  const close = map.level() === 'close';  // close in, the lamp is a tint, so the claim dots show on it
  if (lit && close) hex(map, a, rad * 0.8, { fill: PAL.me, alpha: 0.12, ring: PAL.me, width: w / 3 });
  else if (lit) {
    hex(map, a, rad * 0.94, { fill: PAL.me, alpha: 0.25 });  // the lamp's soft glow
    hex(map, a, rad * 0.8, { fill: PAL.me });
  } else if (state === 'shared') {  // half-lit (round 34): answers only through claims shared with other debates
    hex(map, a, rad * 0.8, { fill: PAL.me, alpha: close ? 0.12 : 0.35, ring: PAL.me, width: w / 2, dash: [3 * map.dpr, 3 * map.dpr] });
  } else if (state === 'opened') hex(map, a, rad * 0.8, { fill: PAL.me, alpha: close ? 0.12 : 0.35 });
  if (friend && !lit) hex(map, a, rad * 0.8, { fill: PAL.friend, alpha: 0.14 });
  const met = L.split.has(d.id) || L.agree?.has(d.id);  // one ring per hex: split or agree implies answered
  if (friend && !met) hex(map, a, rad * (lit ? 0.9 : 0.8), { ring: PAL.friend, width: w });  // the friend: an outlined hex
  const edge = Math.min(Math.max(2.5, rad / map.dpr * 0.1), 6) * map.dpr;  // the outer rings: split (crimson), agreed (round 38: the tint alone hid under the lamp)
  if (L.split.has(d.id)) hex(map, a, rad * 0.97, { ring: PAL.crimson, width: edge });
  if (L.agree?.has(d.id)) hex(map, a, rad * 0.97, { ring: PAL.agree, width: edge });
  if (lit || friend || state === 'opened' || state === 'shared') return;
  hex(map, a, rad * 0.55, { fill: PAL.fog, ring: inkA(0.3), width: map.dpr });
}

// ---- The close level: a debate's claims on shelves along its walls ----

// The radius of a claim dot (CSS pixels).
const dotRadius = map => Math.max(1.5, Math.min(7, 5 * map.cam.s));

function compareStyle(a, b, c) {
  if (a.accepted.has(c) && b.accepted.has(c)) return { color: INK.now };
  if (a.accepted.has(c)) return { color: COLORS.gold };
  if (b.accepted.has(c)) return { color: COLORS.blue };
  return { color: COLORS.dim };
}

function dotStyle(route, c, other) {
  if (other) return compareStyle(route, other, c);
  // Accepted: this view's colour, more opaque as p rises (55% -> 0.3, 100% -> 1). Rejected: a dark ring. 50%: grey ring.
  if (route.accepted.has(c)) return { color: COLORS.gold, alpha: 0.3 + 1.4 * (route.p[c] - 0.5) };
  if (route.rejected.has(c)) return { color: COLORS.red, ring: true };
  if (route.decided(c)) return { color: COLORS.grey, ring: true };
  if (route.excluded[c]) return { color: COLORS.excluded, ring: true };
  return { color: COLORS.dim };
}

// The debates whose hex shows on the canvas.
const debatesOnScreen = map => map.atlas.debates.filter(d => map.onScreen(map.pos.debate[d.id]));

// The conflict lines (dashed) of debate d: pairs inside one small conflict of its own, and from each
// of its claims that the answers rule out to the other members of the conflict that rules it out.
function conflictLines(map, d) {
  const { pos, route } = map, both = (a, b) => map.onScreen(pos.claim[a]) && map.onScreen(pos.claim[b]);
  const out = [...map.pairs[d.id] || []];
  for (const c of d.claims.filter(c => route.excluded[c] && map.atlas.claims[c].home === d.id)) {
    route.excluded[c].filter(x => x !== c && pos.claim[x]).forEach(x => out.push([c, x]));
  }
  for (const [a, b] of out.filter(([a, b]) => both(a, b))) line(map, pos.claim[a], pos.claim[b], { color: inkA(0.45), dash: [5, 4] });
}

function drawClaims(map) {
  const { pos, route, ui } = map, r = dotRadius(map) * map.dpr, shown = debatesOnScreen(map);
  for (const d of shown) hex(map, map.screen(pos.debate[d.id]), hexRadius(map) * 0.7, { ring: PAL.line, width: map.dpr });  // the shelf
  const focus = ui.debate || shown[0];
  if (focus && !ui.clash) conflictLines(map, focus);
  for (const d of shown) {
    for (const c of d.claims.filter(c => map.atlas.claims[c].home === d.id)) {
      circle(map, pos.claim[c], r, dotStyle(route, c, ui.other));
      if (!ui.other && route.accepted.has(c)) circle(map, pos.claim[c], r * 2.4, { color: COLORS.gold, alpha: 0.3 * (route.p[c] - 0.5) });
    }
  }
}

// The rings at every zoom but the farthest: the claim asked, the claim open, marks, disputed
// claims of a comparison (crimson), clashes (dashed lines) and ripples.
function drawRings(map, t) {
  const { pos, ui } = map, r = dotRadius(map) * map.dpr;
  if (map.level() === 'out') return;
  if (ui.clash) drawClash(map, ui.clash, t);
  for (const c of ui.crux || []) circle(map, pos.claim[c], r * (2.2 + 0.4 * Math.sin(t / 200)), { color: COLORS.crimson, ring: true });
  if (ui.question) circle(map, pos.claim[ui.question], r * (2 + Math.sin(t / 200)), { color: INK.now, ring: true });
  if (ui.selected) circle(map, pos.claim[ui.selected], r * 2.4, { color: COLORS.blue, ring: true });
  for (const c in ui.marks || {}) circle(map, pos.claim[c], r * 2.2, { color: ui.marks[c], ring: true });
  map.ripples = map.ripples.filter(x => t - x.t < 900);
  for (const x of map.ripples) {
    const k = Math.max(0, (t - x.t) / 900);
    circle(map, pos.claim[x.c], r + 40 * k * map.dpr, { color: x.color, ring: true, alpha: 1 - k });
  }
}

// Claims that clash: dashed lines that pulse (not red: red is for errors).
function drawClash(map, k, t) {
  const alpha = 0.55 + 0.4 * Math.sin(t / 120);
  k.forEach((a, i) => k.slice(i + 1).forEach(b =>
    line(map, map.pos.claim[a], map.pos.claim[b], { color: inkA(alpha), width: 2, dash: [7, 5] })));
}

// ---- Labels ----

// A box grown by m on every side.
const padBox = (b, m) => ({ x0: b.x0 - m, x1: b.x1 + m, y0: b.y0 - m, y1: b.y1 + m });

// The places a field's name tries at the far zoom: [dx in CSS pixels, dy in lines].
const FIELD_MOVES = [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5].flatMap(k => [0, -40, 40, -80, 80].map(dx => [dx, k]));

// A field's name in its territory; when it would touch a name already placed or a box in style.avoid
// (at the far zoom: every lamp, and the core of every fog mark), it
// moves (style.moves: up to 5 lines down or up, 80 pixels aside, its middle still on its own land), then
// (style.shrink) tries a smaller size; else it is hidden (round 33: on phones the names covered
// debate hexes and each other). style: {size, alpha, moves, keepIn, narrow, shrink, avoid, plate}.
// placed gets the name's box with a gap around it (narrow: 3px, round 35). Placed: a truthy value.
function fieldLabel(map, f, style, placed) {
  const p = map.pos.field[f], moves = style.moves ? FIELD_MOVES : [[0, 0]];
  const ownLand = (dx, dy) => !style.moves || map.land.owner[hexKey(...hexOf(p.x + dx / map.cam.s, p.y + dy / map.cam.s))] === f;
  for (const size of style.shrink ? [style.size, 0.8 * style.size] : [style.size]) {
    for (const [dx, k] of moves.filter(([dx, k]) => ownLand(dx, k * 1.3 * size))) {
      const box = text(map, map.pos.field[f], style.narrow ? narrowName(f) : f.toUpperCase(), { size, color: inkA(style.alpha), weight: 600, dx, dy: k * 1.3 * size,
        spacing: size / 7, inside: style.moves, keepIn: style.keepIn, avoid: [...placed, ...style.avoid || []], plate: style.plate ? PAL.bg : null, onClick: () => map.ui.openField(f) });
      if (box) return placed.push(padBox(box, (style.narrow ? 3 : 6) * map.dpr));
    }
  }
}

// The number of each claim of the open debate (1…n, as in «Claim 1 of n») beside its dot: inside
// the shelf first; a number that would touch another label tries outside, then the sides.
function claimNumbers(map, avoid) {
  const d = map.ui.debate, centre = map.pos.debate[d.id], r = dotRadius(map) + 9;
  claimOrder(d).filter(c => map.atlas.claims[c].home === d.id).forEach(c => {
    const p = map.pos.claim[c], n = String(claimOrder(d).indexOf(c) + 1), len = Math.hypot(p.x - centre.x, p.y - centre.y) || 1;
    const ux = (centre.x - p.x) / len, uy = (centre.y - p.y) / len;
    [[ux * r, uy * r + 4], [-ux * r, -uy * r + 4], [r, 4], [-r, 4]].some(([dx, dy]) => {
      const box = text(map, p, n, { size: 11, color: INK.claim, weight: 600, dx, dy, avoid });
      return box && avoid.push(padBox(box, map.dpr));
    });
  });
}

// The boxes of the buttons over the map (View, projector, Map), in canvas pixels: labels keep clear of them.
function buttonBoxes(map) {
  const c = map.canvas.getBoundingClientRect(), k = map.dpr;
  return [...document.querySelectorAll('#tools button, #tools select')].filter(el => el.offsetParent).map(el => {
    const b = el.getBoundingClientRect();
    return { x0: (b.left - c.left) * k, x1: (b.right - c.left) * k, y0: (b.top - c.top) * k, y1: (b.bottom - c.top) * k };
  });
}

// A claim's label on the map: at most 48 characters, cut at a word.
const mapLabel = t => t.length > 48 ? t.slice(0, 46).replace(/[\s,;:]+\S*$/, '') + '…' : t;

// The boxes of the claim dots on the canvas (close level only): [[claim, box]].
function dotBoxes(map) {
  if (map.level() !== 'close') return [];
  const r = (dotRadius(map) + 2) * map.dpr;
  return Object.entries(map.pos.claim).filter(([, p]) => map.onScreen(p)).map(([c, p]) => [c, map.screen(p)])
    .map(([c, a]) => [c, { x0: a.x - r, x1: a.x + r, y0: a.y - r, y1: a.y + r }]);
}

// The claim labels ([[claim, colour]]): shortened (mapLabel), below the dot,
// inside the canvas. A label that would cover a dot, a number or another label is skipped.
function claimLabels(map, taken, list) {
  const dots = dotBoxes(map), dy = dotRadius(map) + 6 + 11 * INK.scale;
  for (const [c, color] of list) {
    const avoid = [...taken, ...dots.filter(([x]) => x !== c).map(([, b]) => b)];
    const box = text(map, map.pos.claim[c], mapLabel(claimText(c)), { size: 11, color, dy, avoid, keepIn: true });
    if (box) taken.push(box);
  }
}

// The box (canvas pixels) of each debate's mark on the canvas, by its lamp state: [[debate, box, big]]
// (big: a lamp, an opened debate or the friend's). Names keep clear of the marks of other debates:
// a name on a lamp would not be readable.
function markBoxes(map, L) {
  const rad = hexRadius(map);
  return debatesOnScreen(map).map(d => {
    const a = map.screen(map.pos.debate[d.id]), lit = L.state[d.id] === 'lit', big = lit || ['opened', 'shared'].includes(L.state[d.id]) || L.friend.has(d.id);
    const k = rad * (lit ? 0.94 : big ? 0.8 : 0.55);
    return [d, { x0: a.x - k * 0.87, x1: a.x + k * 0.87, y0: a.y - k, y1: a.y + k }, big];
  });
}

// A debate's name, inside its hex on a plate (round 31: names between the hex rows were unclear):
// on its middle; close in, where it must not cover a claim dot, else near its top or bottom corner.
// Lit, opened and the friend's in full ink; debates in the fog in a dimmer ink. A finished debate: «Name ✓».
// Skipped when it would touch a name already placed, another debate's lamp or (close in) a dot.
function debateLabel(map, d, placed, L) {
  const close = map.level() === 'close', bright = L.state[d.id] !== 'fog' || L.friend.has(d.id) || map.ui.debate === d;
  const r = HEX * map.cam.s, size = close ? 13 : 12, lamps = L.marks.filter(([x, , big]) => x !== d && big).map(([, b]) => b);
  for (const at of close ? [0, -0.84 * r, 0.84 * r] : [0]) {
    const box = text(map, map.pos.debate[d.id], d.title + (L.done?.has(d.id) ? ' ✓' : ''), { size, color: inkA(bright ? 1 : PAL.fogInk), weight: bright ? 600 : 400,
      dy: at + 0.4 * size, keepIn: true, avoid: [...placed, ...lamps, ...L.dots], plate: PAL.bg, id: d.id,
      onClick: () => map.ui.openDebate(d.id) });
    if (box) return placed.push(padBox(box, (2 * PLATE_PAD + NAME_GAP) * map.dpr));  // both plates, then the gap
  }
}

// A field's name for a narrow canvas: the full name of the Subfields list in capitals, a long one on
// two lines at its «&» (round 36: one set of field names everywhere; round 35's short words differed
// from the list).
const narrowName = f => f.toUpperCase().replace(' & ', ' &\n');

// The order of the debate names: in a party overlay the split and agreed debates (round 38: a split
// hex lost its name), the open debate, lit and opened ones, the friend's, then
// the debates with more positions.
function labelOrder(map, L) {
  const met = d => !!L.overlay && (L.split.has(d.id) || L.agree.has(d.id));
  const rank = d => met(d) * 32 + (map.ui.debate === d) * 16 + (L.state[d.id] === 'lit') * 4 + ['opened', 'shared'].includes(L.state[d.id]) * 2 + L.friend.has(d.id);
  return [...map.atlas.debates].sort((a, b) => rank(b) - rank(a) || b.positions.length - a.positions.length);
}

// The field names at the overview: they keep clear of every lamp, of the core of every fog mark and
// of each other; on a phone smaller, long ones on two lines. A name with no place between the hexes
// sits on a plate over them (as debate names do; round 35: a phone's whole land is about 390 × 195
// pixels; round 36: also on a laptop at a mid zoom, where every name must show).
function overviewFields(map, L, taken, narrow) {
  const hexes = L.marks.map(([, b, big]) => big ? b : padBox(b, -0.3 * (b.x1 - b.x0)));
  const style = { size: narrow ? 10 : 16, alpha: 0.85, moves: true, narrow, shrink: true, avoid: hexes };
  map.atlas.fields.forEach(f => fieldLabel(map, f, style, taken) || fieldLabel(map, f, { ...style, avoid: [], plate: true }, taken));
}

// At the overview zoom a debate's name shows only when it matters to this view (less is more): opened,
// the open one, in a party overlay or a comparison, or under the pointer.
const notable = (map, d, L) => L.state[d.id] !== 'fog' || map.ui.debate === d || L.friend.has(d.id)
  || L.split.has(d.id) || !!L.agree?.has(d.id) || map.hover === d.id;

// The overview zoom: up to this multiple of the fit (map.fit), field names come before debate names.
const OVERVIEW = 1.25;

function drawLabels(map) {
  const level = map.level(), narrow = map.W / map.dpr < 600, taken = buttonBoxes(map), L = { ...map.lamps() };
  L.marks = level === 'close' ? [] : markBoxes(map, L);
  L.dots = level === 'close' ? dotBoxes(map).map(([, b]) => b) : [];
  if (level === 'out') return overviewFields(map, L, taken, narrow);
  // Round 36: at the overview zoom of a large canvas (a laptop's fit is a mid zoom) the field names come first.
  if (level === 'mid' && map.cam.s <= OVERVIEW * map.fit()) overviewFields(map, L, taken, narrow);
  const named = level === 'mid' && map.cam.s <= OVERVIEW * map.fit() ? d => notable(map, d, L) : () => true;
  labelOrder(map, L).filter(d => named(d) && map.onScreen(map.pos.debate[d.id])).forEach(d => debateLabel(map, d, taken, L));
  if (level === 'mid') return map.atlas.fields.forEach(f => fieldLabel(map, f, { size: 11, alpha: PAL.fogInk, keepIn: true }, [...taken, ...L.marks.map(([, b]) => b)]));
  if (map.ui.debate) claimNumbers(map, taken);
  // The asked and the selected claim first; zoomed far in, every claim on the canvas.
  const { ui, pos } = map, first = [[ui.question, INK.now], [ui.selected, COLORS.blue]].filter(([c]) => c);
  const near = [ui.debate?.id, map.hover].filter(Boolean), own = c => near.includes(map.atlas.claims[c].home);  // the focused or hovered debate only
  const rest = map.cam.s > 3.5 ? Object.keys(pos.claim).filter(c => c !== ui.question && c !== ui.selected && own(c) && map.onScreen(pos.claim[c])) : [];
  claimLabels(map, taken, [...first, ...rest.map(c => [c, INK.claim])]);
}
