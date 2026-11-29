// Drawing primitives and the three layers of the map: edges, dots, labels.

function line(map, p, q, style) {
  const a = map.screen(p), b = map.screen(q), ctx = map.ctx;
  ctx.strokeStyle = style.color;
  ctx.lineWidth = (style.width || 1) * map.dpr;
  ctx.beginPath();
  ctx.moveTo(a.x, a.y);
  ctx.lineTo(b.x, b.y);
  ctx.stroke();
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

const overlaps = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;

// Writes text centred at p (moved by style.dx, style.dy) and records its box (with style.id), so a click can hit it.
// A text whose box overlaps a box in style.avoid is skipped; style.inside keeps the text inside the
// canvas; style.keepIn does so while p is on the canvas, and skips a text that an edge would
// still cut. Returns the box, or null when skipped.
function text(map, p, s, style) {
  const a = map.screen(p), ctx = map.ctx, size = style.size * INK.scale * map.dpr, dy = (style.dy || 0) * map.dpr;
  ctx.font = `${style.weight || 400} ${size}px -apple-system, Helvetica, sans-serif`;
  const w = ctx.measureText(s).width;
  a.x += (style.dx || 0) * map.dpr;
  if (style.inside || style.keepIn && map.onScreen(p)) a.x = Math.min(Math.max(a.x, w / 2 + 4), map.W - w / 2 - 4);
  if (style.inside) a.y = Math.min(Math.max(a.y, size + 4 - dy), map.H - 8 - dy);
  const y = a.y + dy, box = { x0: a.x - w / 2, x1: a.x + w / 2, y0: y - size, y1: y + 4 };
  if (style.avoid?.some(b => overlaps(box, b))) return null;
  if (style.keepIn && (box.x0 < 0 || box.x1 > map.W || box.y0 < 0 || box.y1 > map.H)) return null;  // never cut at the edge
  ctx.fillStyle = style.color;
  ctx.textAlign = 'center';
  ctx.fillText(s, a.x, y);
  if (style.onClick) map.hits.push({ ...box, onClick: style.onClick, id: style.id });
  map.boxes?.push(box);
  return box;
}

function drawEdges(map, now) {
  const { pos, route, ui } = map;
  // Edges between debates are decoration: they fade out as the map zooms in, gone above 1.
  const fade = Math.max(0, Math.min(1, (1 - map.cam.s) / 0.4));
  for (const [a, b] of fade ? map.debateEdges : []) {
    const same = a.field === b.field;
    line(map, pos.debate[a.id], pos.debate[b.id], { color: `rgba(${INK.web},${(same ? 0.12 : 0.035) * fade})` });
  }
  // With a debate in focus, a line shows only when both its ends are on the canvas.
  const shown = (p, q) => !ui.debate || map.onScreen(p) && map.onScreen(q);
  if (map.cam.s > 0.45) {
    for (const [a, b, cross] of map.claimEdges) {
      if (cross && map.cam.s > 1 || !shown(pos.claim[a], pos.claim[b])) continue;  // long lines to other debates: hidden when zoomed in
      const lit = route.accepted.has(a) && route.accepted.has(b);
      line(map, pos.claim[a], pos.claim[b], lit ? { color: INK.lit, width: 1.6 } : { color: `rgba(${INK.edge},.16)` });
    }
  }
  if (ui.debate) {
    for (const c of ui.debate.claims.filter(c => map.atlas.claims[c].home !== ui.debate.id && shown(pos.debate[ui.debate.id], pos.claim[c]))) {
      line(map, pos.debate[ui.debate.id], pos.claim[c], { color: 'rgba(122,156,255,.18)' });
    }
  }
  if (ui.clash) drawClash(map, ui.clash, now);
}

function drawClash(map, k, now) {
  const alpha = 0.55 + 0.4 * Math.sin(now / 120);
  k.forEach((a, i) => k.slice(i + 1).forEach(b =>
    line(map, map.pos.claim[a], map.pos.claim[b], { color: `rgba(229,115,115,${alpha})`, width: 2 })));
}

function compareStyle(a, b, c) {
  if (a.accepted.has(c) && b.accepted.has(c)) return { color: INK.now };
  if (a.accepted.has(c)) return { color: COLORS.gold };
  if (b.accepted.has(c)) return { color: COLORS.blue };
  return { color: COLORS.dim };
}

function dotStyle(route, c, other) {
  if (other) return compareStyle(route, other, c);
  // Accepted: gold, more opaque as p rises (55% -> 0.3, 100% -> 1). Rejected: red ring. 50%: grey ring.
  if (route.accepted.has(c)) return { color: COLORS.gold, alpha: 0.3 + 1.4 * (route.p[c] - 0.5) };
  if (route.rejected.has(c)) return { color: COLORS.red, ring: true };
  if (route.decided(c)) return { color: COLORS.grey, ring: true };
  if (route.excluded[c]) return { color: COLORS.excluded, ring: true };
  return { color: COLORS.dim };
}

function drawDots(map, now) {
  const { pos, route, ui } = map;
  const r = Math.max(1.5, Math.min(7, 5 * map.cam.s)) * map.dpr;
  for (const c in pos.claim) {
    circle(map, pos.claim[c], r, dotStyle(route, c, ui.other));
    if (!ui.other && route.accepted.has(c)) circle(map, pos.claim[c], r * 3, { color: COLORS.gold, alpha: 0.3 * (route.p[c] - 0.5) });
    if (ui.crux?.has(c)) circle(map, pos.claim[c], r * (2.2 + 0.4 * Math.sin(now / 200)), { color: COLORS.red, ring: true });
  }
  if (ui.question) circle(map, pos.claim[ui.question], r * (2 + Math.sin(now / 200)), { color: INK.now, ring: true });
  if (ui.selected) circle(map, pos.claim[ui.selected], r * 2.4, { color: COLORS.blue, ring: true });
  for (const c in ui.marks || {}) circle(map, pos.claim[c], r * 2.2, { color: ui.marks[c], ring: true });
  map.ripples = map.ripples.filter(x => now - x.t < 900);
  for (const x of map.ripples) {
    const k = Math.max(0, (now - x.t) / 900);
    circle(map, pos.claim[x.c], r + 40 * k * map.dpr, { color: x.color, ring: true, alpha: 1 - k });
  }
}

// A box grown by m on every side.
const padBox = (b, m) => ({ x0: b.x0 - m, x1: b.x1 + m, y0: b.y0 - m, y1: b.y1 + m });

// A subfield name; when it would touch a name already placed, it moves a line down or up
// (phones: the names stay apart and inside the canvas).
function fieldLabel(map, f, size, placed) {
  const step = 1.3 * size * INK.scale, moves = [0, 1, -1, 2, -2, 3, -3].flatMap(k => [[0, k], [-40, k], [40, k]]);
  for (const [dx, k] of moves) {
    const box = text(map, map.pos.field[f], f.toUpperCase(), { size, color: INK.field, weight: 600, dx, dy: -10 + k * step,
      inside: true, avoid: placed, onClick: () => map.ui.openField(f) });
    if (box) return placed.push(padBox(box, 4 * map.dpr));
  }
}

// The number of each claim of the open debate (1…n, as in «Claim 1 of n») beside its dot; a number
// that would touch another label tries the other sides of the dot.
function claimNumbers(map, avoid) {
  const r = Math.max(1.5, Math.min(7, 5 * map.cam.s)), sides = [[r + 8, 4], [-r - 8, 4], [0, -r - 4], [0, r + 13]];
  claimOrder(map.ui.debate).forEach((c, i) => sides.some(([dx, dy]) => {
    const box = text(map, map.pos.claim[c], String(i + 1), { size: 10, color: INK.claim, weight: 600, dx, dy, avoid });
    return box && avoid.push(padBox(box, map.dpr));
  }));
}

// The boxes of the buttons over the map (theme, Map), in canvas pixels: labels keep clear of them.
function buttonBoxes(map) {
  const c = map.canvas.getBoundingClientRect(), k = map.dpr;
  return ['themeToggle', 'projectorToggle', 'mapToggle'].map(id => document.getElementById(id)).filter(el => el?.offsetParent).map(el => {
    const b = el.getBoundingClientRect();
    return { x0: (b.left - c.left) * k, x1: (b.right - c.left) * k, y0: (b.top - c.top) * k, y1: (b.bottom - c.top) * k };
  });
}

// A claim's label on the map: at most 48 characters, cut at a word.
const mapLabel = t => t.length > 48 ? t.slice(0, 46).replace(/[\s,;:]+\S*$/, '') + '…' : t;

// The boxes of the claim dots on the canvas: [[claim, box]].
function dotBoxes(map) {
  const r = (Math.max(1.5, Math.min(7, 5 * map.cam.s)) + 2) * map.dpr;
  return Object.entries(map.pos.claim).filter(([, p]) => map.onScreen(p)).map(([c, p]) => [c, map.screen(p)])
    .map(([c, a]) => [c, { x0: a.x - r, x1: a.x + r, y0: a.y - r, y1: a.y + r }]);
}

// The claim labels ([[claim, colour]]): shortened (mapLabel), below the dot and its side numbers,
// inside the canvas. A label that would cover a dot, a number or another label is skipped.
function claimLabels(map, taken, list) {
  const dots = dotBoxes(map), dy = Math.max(1.5, Math.min(7, 5 * map.cam.s)) + 6 + 11 * INK.scale;
  for (const [c, color] of list) {
    const avoid = [...taken, ...dots.filter(([x]) => x !== c).map(([, b]) => b)];
    const box = text(map, map.pos.claim[c], mapLabel(claimText(c)), { size: 11, color, dy, avoid, keepIn: true });
    if (box) taken.push(box);
  }
}

// A debate's name above its spiral of dots. A name that would touch one already placed moves a line
// up, then down; when both touch too, it is skipped.
function debateLabel(map, d, placed) {
  const { pos, cam, ui } = map, step = 13 * INK.scale, base = -(pos.radius[d.id] * cam.s + 14);
  for (const k of [0, -1, 1]) {
    const box = text(map, pos.debate[d.id], d.title, { size: 11, color: cam.s > 0.55 ? INK.debate : INK.far,
      dy: base + k * step, keepIn: true, avoid: placed, id: d.id, onClick: () => ui.openDebate(d.id) });
    if (box) return placed.push(padBox(box, 2 * map.dpr));
  }
}

function drawLabels(map) {
  const { pos, atlas, cam, ui } = map, narrow = map.W / map.dpr < 600;  // phones: smaller subfield names
  const fieldBoxes = buttonBoxes(map);
  if (cam.s < 0.55) atlas.fields.forEach(f => fieldLabel(map, f, narrow ? 10 : 13 + 8 * (0.55 - cam.s), fieldBoxes));
  const taken = [];
  if (cam.s > 0.3) {  // the open debate first, so it always keeps its label
    const order = ui.debate ? [ui.debate, ...atlas.debates.filter(d => d !== ui.debate)] : atlas.debates;
    order.forEach(d => debateLabel(map, d, taken));
  }
  if (ui.debate && cam.s > 1) claimNumbers(map, taken);
  if (cam.s <= 1) return;
  // The asked and the selected claim first; zoomed far in, every claim on the canvas.
  const first = [[ui.question, INK.now], [ui.selected, COLORS.blue]].filter(([c]) => c);
  const rest = cam.s > 3.5 ? Object.keys(pos.claim).filter(c => c !== ui.question && c !== ui.selected && map.onScreen(pos.claim[c])) : [];
  claimLabels(map, taken, [...first, ...rest.map(c => [c, INK.claim])]);
}
