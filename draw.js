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
  ctx.globalAlpha = style.alpha ?? 1;
  if (style.fill) { ctx.fillStyle = style.fill; ctx.fill(path); }
  ctx.globalAlpha = 1;
  if (style.ring) { ctx.strokeStyle = style.ring; ctx.lineWidth = style.width; ctx.stroke(path); }
}

const overlaps = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;

// Writes text centred at p (moved by style.dx, style.dy) and records its box (with style.id), so a click can hit it.
// A text whose box overlaps a box in style.avoid is skipped; style.inside keeps the text inside the
// canvas; style.keepIn does so while p is on the canvas, and skips a text that an edge would
// still cut. style.spacing: letter spacing in pixels. Returns the box, or null when skipped.
function text(map, p, s, style) {
  const a = map.screen(p), ctx = map.ctx, size = style.size * INK.scale * map.dpr, dy = (style.dy || 0) * map.dpr;
  ctx.font = `${style.weight || 400} ${size}px ${SERIF}`;
  ctx.letterSpacing = `${(style.spacing || 0) * map.dpr}px`;
  const w = ctx.measureText(s).width;
  a.x += (style.dx || 0) * map.dpr;
  if (style.inside || style.keepIn && map.onScreen(p)) a.x = Math.min(Math.max(a.x, w / 2 + 4), map.W - w / 2 - 4);
  if (style.inside) a.y = Math.min(Math.max(a.y, size + 4 - dy), map.H - 8 - dy);
  const y = a.y + dy, box = { x0: a.x - w / 2, x1: a.x + w / 2, y0: y - size, y1: y + 4 };
  if (style.avoid?.some(b => overlaps(box, b)) || style.keepIn && (box.x0 < 0 || box.x1 > map.W || box.y0 < 0 || box.y1 > map.H)) {
    ctx.letterSpacing = '0px';
    return null;  // skipped: it would touch another label or be cut at the edge
  }
  ctx.fillStyle = style.color;
  ctx.textAlign = 'center';
  ctx.fillText(s, a.x, y);
  ctx.letterSpacing = '0px';
  if (style.onClick) map.hits.push({ ...box, onClick: style.onClick, id: style.id });
  map.boxes?.push(box);
  return box;
}

// ---- The land: the field territories (static paths in map units, drawn with the camera) ----

function drawLand(map) {
  const { ctx, cam, land, atlas } = map, k = cam.s * map.dpr;
  ctx.setTransform(k, 0, 0, k, map.W / 2 - cam.x * k, map.H / 2 - cam.y * k);
  atlas.fields.forEach((f, i) => {
    ctx.fillStyle = PAL.fields[i % PAL.fields.length];
    ctx.globalAlpha = PAL.empty;
    ctx.fill(land.fills[f].empty);
    ctx.globalAlpha = PAL.cell;
    ctx.fill(land.fills[f].debates);
  });
  ctx.globalAlpha = 1;
  ctx.strokeStyle = inkA(PAL.border);
  ctx.lineWidth = Math.min(Math.max(1.2, HEX * cam.s * 0.07), 4) * map.dpr / k;  // heavier borders between fields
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
    debateHex(map, d, a, L);
    if (map.ui.debate === d) hex(map, a, rad, { ring: inkA(0.9), width: 2 * map.dpr });  // the open debate
  }
}

// One debate's hex at the canvas point a, by its lamp state L (map.lamps).
function debateHex(map, d, a, L) {
  const rad = hexRadius(map), state = L.state[d.id], lit = state === 'lit', friend = L.friend.has(d.id), w = Math.min(Math.max(2, rad / map.dpr * 0.12), 6) * map.dpr;
  if (L.split.has(d.id)) hex(map, a, rad, { fill: PAL.crimson, alpha: 0.22 });  // the Crimson Hexagon: a tint, and a ring on top
  const close = map.level() === 'close';  // close in, the lamp is a tint, so the claim dots show on it
  if (lit && close) hex(map, a, rad * 0.8, { fill: PAL.me, alpha: 0.12, ring: PAL.me, width: w / 3 });
  else if (lit) {
    hex(map, a, rad * 0.94, { fill: PAL.me, alpha: 0.25 });  // the lamp's soft glow
    hex(map, a, rad * 0.8, { fill: PAL.me });
  } else if (state === 'opened') hex(map, a, rad * 0.8, { fill: PAL.me, alpha: close ? 0.12 : 0.35 });
  if (friend && !lit) hex(map, a, rad * 0.8, { fill: PAL.friend, alpha: 0.14 });
  if (friend) hex(map, a, rad * (lit ? 0.9 : 0.8), { ring: PAL.friend, width: w });  // the friend: an outlined hex
  if (L.split.has(d.id)) hex(map, a, rad * 0.97, { ring: PAL.crimson, width: Math.min(Math.max(2.5, rad / map.dpr * 0.1), 6) * map.dpr });
  if (lit || friend || state === 'opened') return;
  if (d.id === L.start) {
    hex(map, a, rad * (0.8 + 0.08 * Math.sin(performance.now() / 300)), { fill: PAL.start, alpha: 0.3 });  // the start glows
    return hex(map, a, rad * 0.55, { fill: PAL.start, ring: inkA(0.4), width: map.dpr });
  }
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

// A field's name in its territory; when it would touch a name already placed, it moves a line down
// or up (phones: the names stay apart and inside the canvas). style: {size, alpha, moves, keepIn}.
function fieldLabel(map, f, style, placed) {
  const step = 1.3 * style.size, moves = style.moves ? [0, 1, -1, 2, -2, 3, -3].flatMap(k => [[0, k], [-40, k], [40, k]]) : [[0, 0]];
  for (const [dx, k] of moves) {
    const box = text(map, map.pos.field[f], f.toUpperCase(), { size: style.size, color: inkA(style.alpha), weight: 600, dx, dy: k * step,
      spacing: style.size / 7, inside: style.moves, keepIn: style.keepIn, avoid: placed, onClick: () => map.ui.openField(f) });
    if (box) return placed.push(padBox(box, 4 * map.dpr));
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
    const a = map.screen(map.pos.debate[d.id]), lit = L.state[d.id] === 'lit', big = lit || L.state[d.id] === 'opened' || L.friend.has(d.id);
    const k = rad * (lit ? 0.94 : big ? 0.8 : 0.55);
    return [d, { x0: a.x - k * 0.87, x1: a.x + k * 0.87, y0: a.y - k, y1: a.y + k }, big];
  });
}

// A debate's name: below its hex at the mid level, above it close in. Lit, opened, the friend's and
// the suggested start in full ink; debates in the fog in a dimmer ink (still 4.5:1, also on a pale
// mark). Skipped when it would touch a name already placed or another debate's lamp.
function debateLabel(map, d, placed, L) {
  const close = map.level() === 'close', bright = L.state[d.id] !== 'fog' || L.friend.has(d.id) || map.ui.debate === d || L.start === d.id;
  const r = HEX * map.cam.s, size = close ? 13 : 12, lamps = L.marks.filter(([x, , big]) => x !== d && big).map(([, b]) => b);
  const box = text(map, map.pos.debate[d.id], d.title, { size, color: inkA(bright ? 1 : PAL.fogInk), weight: bright ? 600 : 400,
    dy: close ? -(r + 8) : r * 0.95 + size, keepIn: true, avoid: [...placed, ...lamps], id: d.id,
    onClick: () => map.ui.openDebate(d.id) });
  if (box) placed.push(padBox(box, 2 * map.dpr));
}

// The order of the debate names: the open debate, the suggested start, lit and opened ones, the friend's, then
// the debates with more positions.
function labelOrder(map, L) {
  const rank = d => (map.ui.debate === d) * 16 + (L.start === d.id) * 8 + (L.state[d.id] === 'lit') * 4 + (L.state[d.id] === 'opened') * 2 + L.friend.has(d.id);
  return [...map.atlas.debates].sort((a, b) => rank(b) - rank(a) || b.positions.length - a.positions.length);
}

function drawLabels(map) {
  const level = map.level(), narrow = map.W / map.dpr < 600, taken = buttonBoxes(map), L = { ...map.lamps() };
  L.marks = level === 'close' ? [] : markBoxes(map, L);
  if (level === 'out') {  // the field names keep clear of the lamps
    const avoid = [...taken, ...L.marks.filter(([, , big]) => big).map(([, b]) => b)];
    return map.atlas.fields.forEach(f => fieldLabel(map, f, { size: narrow ? 11 : 16, alpha: 0.85, moves: true }, avoid));
  }
  labelOrder(map, L).filter(d => map.onScreen(map.pos.debate[d.id])).forEach(d => debateLabel(map, d, taken, L));
  if (level === 'mid') return map.atlas.fields.forEach(f => fieldLabel(map, f, { size: 11, alpha: PAL.fogInk, keepIn: true }, [...taken, ...L.marks.map(([, b]) => b)]));
  if (map.ui.debate) claimNumbers(map, taken);
  // The asked and the selected claim first; zoomed far in, every claim on the canvas.
  const { ui, pos } = map, first = [[ui.question, INK.now], [ui.selected, COLORS.blue]].filter(([c]) => c);
  const rest = map.cam.s > 3.5 ? Object.keys(pos.claim).filter(c => c !== ui.question && c !== ui.selected && map.onScreen(pos.claim[c])) : [];
  claimLabels(map, taken, [...first, ...rest.map(c => [c, INK.claim])]);
}
