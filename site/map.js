// The map: one pointy-top hex per debate (hq, hr from export.py layout.hex_map), each field one
// compact cluster of its debates' hexes (no empty land). Three zoom levels: out (field names), mid
// (debate names), close (a debate's claims on shelves along its walls). Fog: debates not opened are
// dim; opened ones are lamps.
const HEX = 100;              // a hex's radius in map units
const MID = 0.2, CLOSE = 1;   // the camera scales where the mid and the close levels start
const SQ3 = Math.sqrt(3);
const SERIF = '"Iowan Old Style", Georgia, serif';

// Two themes with the same keys. map: the hex map (ink as "r,g,b" for alphas; bg: the page, also
// the plate under a debate name; fogInk: the alpha of a dim label, 4.5:1 or more on every field tint;
// cell: the alpha of a field's tint; border: the ink alpha of the field borders; fields: one tint per
// field, nine hues at one lightness, so the territories read by their tint). colors: claim dots and
// rings. ink: labels.
const THEMES = {
  dark: {  // blue/purple on near-black
    map: { ink: '232,232,240', bg: '#0e0e12', line: '#2c2c3a', me: '#6f8dff', friend: '#c39bff', crimson: '#ff5a6e', agree: '#5fd3a8',
      fog: '#24242e', fogInk: 0.66, cell: 0.8, border: 0.28,
      fields: ['#1d2335', '#271d35', '#1d3135', '#351d35', '#35291d', '#351d23', '#1d352b', '#1d2b35', '#35311d'] },
    colors: { gold: '#6f8dff', red: '#e57373', dim: '#4a4a60', excluded: '#6b4450', blue: '#c39bff', grey: '#9e9eb4', crimson: '#ff5a6e' },
    ink: { claim: '#c8c8d4', now: '#ffffff', scale: 1 } },
  light: {  // blue/lavender on white; friend: lavender #b48be6 darkened to 3.4:1 or more on every field tint
    map: { ink: '17,17,24', bg: '#ffffff', line: '#dcdce6', me: '#1d3fa8', friend: '#8f62cf', crimson: '#c22d45', agree: '#2a8a6a',
      fog: '#ececf2', fogInk: 0.66, cell: 1, border: 0.28,
      fields: ['#e1e6f4', '#e9e1f4', '#e1f1f4', '#f4e1f4', '#f4ebe1', '#f4e1e6', '#e1f4ec', '#e1ecf4', '#f4f1e1'] },
    colors: { gold: '#1d3fa8', red: '#3c3c4a', dim: '#8e8ea4', excluded: '#b4b4c6', blue: '#9d6fd8', grey: '#6a6a7e', crimson: '#c22d45' },
    ink: { claim: '#111118', now: '#000000', scale: 1 } },
};
const PAL = { ...THEMES.dark.map };
const COLORS = { ...THEMES.dark.colors };
const INK = { ...THEMES.dark.ink };

function applyTheme(name) {
  const t = THEMES[name] || THEMES.dark;
  Object.assign(PAL, t.map);
  Object.assign(COLORS, t.colors);
  Object.assign(INK, t.ink);
  document.body.classList.toggle('light', t === THEMES.light);
  document.body.classList.toggle('dark', t !== THEMES.light);  // style.css: the OS theme applies only before this
}

const inkA = a => `rgba(${PAL.ink},${a})`;
const hexKey = (q, r) => q + ',' + r;
const hexCentre = (q, r) => ({ x: HEX * SQ3 * (q + r / 2), y: HEX * 1.5 * r });

// The corner i (0…5, the first at the top) of a hex of radius rad around p.
function corner(p, rad, i) {
  const a = Math.PI / 3 * i - Math.PI / 2;
  return { x: p.x + rad * Math.cos(a), y: p.y + rad * Math.sin(a) };
}

// The point at t (0…6, along the walls from the top corner) of a hex of radius rad around p.
function wallPoint(p, rad, t) {
  const i = Math.floor(t) % 6, a = corner(p, rad, i), b = corner(p, rad, i + 1), k = t - Math.floor(t);
  return { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k };
}

// The hex at a map point: the axial coordinates of the hex that holds it.
function hexOf(x, y) {
  const q = (SQ3 / 3 * x - y / 3) / HEX, r = 2 / 3 * y / HEX, s = -q - r;
  let [rq, rr, rs] = [Math.round(q), Math.round(r), Math.round(s)];
  const [dq, dr, ds] = [Math.abs(rq - q), Math.abs(rr - r), Math.abs(rs - s)];
  if (dq > dr && dq > ds) rq = -rr - rs;
  else if (dr > ds) rr = -rq - rs;
  return [rq, rr];
}

// The claims of a debate on its shelves: its home claims evenly along a hex inside its walls.
function shelves(d, home, claim) {
  const p = hexCentre(d.hq, d.hr);
  home.forEach((c, j) => { claim[c] = wallPoint(p, HEX * 0.7, 6 * (j + 0.5) / home.length); });
}

function layout(atlas) {
  const field = {}, debate = {}, claim = {};
  for (const f of atlas.fields) field[f] = hexCentre(...atlas.fieldHex[f]);
  for (const d of atlas.debates) {
    debate[d.id] = hexCentre(d.hq, d.hr);
    shelves(d, d.claims.filter(c => atlas.claims[c].home === d.id), claim);
  }
  return { field, debate, claim };
}

// A hex path of radius rad around p, added to path (map units).
function addHex(path, p, rad) {
  for (let i = 0; i < 6; i++) { const c = corner(p, rad, i); i ? path.lineTo(c.x, c.y) : path.moveTo(c.x, c.y); }
  path.closePath();
}

// The static layer, built once: per field a Path2D of its debates' hexes (each field is one cluster of
// its debates, layout.py hex_map); one Path2D of the field borders (along the edges of the clusters).
function territories(atlas) {
  const owner = {}, debateAt = {}, fills = {}, borders = new Path2D();
  for (const d of atlas.debates) { owner[hexKey(d.hq, d.hr)] = d.field; debateAt[hexKey(d.hq, d.hr)] = d; }
  for (const f of atlas.fields) fills[f] = new Path2D();
  const NB = [[1, -1], [1, 0], [0, 1], [-1, 1], [-1, 0], [0, -1]];  // the neighbour beyond wall i (corners i, i+1)
  for (const d of atlas.debates) {
    const p = hexCentre(d.hq, d.hr);
    addHex(fills[d.field], p, HEX * 0.97);  // a thin seam of the page between hexes
    NB.forEach(([dq, dr], i) => {
      if (owner[hexKey(d.hq + dq, d.hr + dr)] === d.field) return;
      const a = corner(p, HEX, i), b = corner(p, HEX, i + 1);
      borders.moveTo(a.x, a.y);
      borders.lineTo(b.x, b.y);
    });
  }
  return { fills, borders, debateAt, owner };
}

// For each debate, the pairs of its claims that belong to one conflict of two or three claims
// (the dashed lines of the close level).
function conflictPairs(atlas) {
  const out = {}, homeOf = c => atlas.claims[c].home;
  for (const k of atlas.conflicts) {
    if (k.length > 3 || new Set(k.map(homeOf)).size > 1) continue;
    const pairs = out[homeOf(k[0])] ||= [];
    k.forEach((a, i) => k.slice(i + 1).forEach(b => pairs.push([a, b])));
  }
  return out;
}

class AtlasMap {
  constructor(canvas, atlas, route, ui) {
    Object.assign(this, { canvas, atlas, route, ui });
    this.ctx = canvas.getContext('2d');
    this.pos = layout(atlas);
    this.land = territories(atlas);
    this.pairs = conflictPairs(atlas);
    this.cam = { x: 0, y: 0, s: 0.2 };
    this.flight = null;
    this.ripples = [];
    this.hits = [];
    this.dpr = devicePixelRatio;
  }

  resize() {
    this.W = this.canvas.width = this.canvas.clientWidth * this.dpr;
    this.H = this.canvas.height = this.canvas.clientHeight * this.dpr;
  }

  // The zoom level: 'out', 'mid' or 'close'.
  level() { return this.cam.s < MID ? 'out' : this.cam.s < CLOSE ? 'mid' : 'close'; }

  // Centre and size of the whole land: the debate hexes' outer edges and a margin of 0.3 hex.
  bounds() {
    const ps = this.atlas.debates.map(d => hexCentre(d.hq, d.hr)), xs = ps.map(p => p.x), ys = ps.map(p => p.y);
    const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
    return { cx: (x0 + x1) / 2, cy: (y0 + y1) / 2, w: x1 - x0 + (SQ3 + 0.6) * HEX, h: y1 - y0 + 2.6 * HEX };
  }

  // The CSS pixels at the top and the bottom of the canvas that the tools bar and the hint cover.
  insets() {
    const c = this.canvas.getBoundingClientRect(), tools = document.getElementById('tools'), hint = document.getElementById('hint');
    const top = tools?.offsetParent ? Math.max(0, tools.getBoundingClientRect().bottom - c.top) : 0;
    const bottom = hint?.offsetParent ? Math.max(0, c.bottom - hint.getBoundingClientRect().top) : 0;
    return { top, bottom };
  }

  // The scale at which the land fills the canvas below the tools and above the hint. At least 0.02:
  // a hidden map (phones) has no size.
  fit() {
    const b = this.bounds(), i = this.insets();
    return Math.max(0.02, Math.min(this.W / this.dpr / b.w, (this.H / this.dpr - i.top - i.bottom) / b.h));
  }

  // The map point at the canvas's middle when the land fills it (fit): the land sits between the tools and the hint.
  centre() { const b = this.bounds(), i = this.insets(); return { x: b.cx, y: b.cy - (i.top - i.bottom) / 2 / this.fit() }; }

  // Whether a point of the map shows on the canvas.
  onScreen(p) { const a = this.screen(p); return a.x >= 0 && a.x <= this.W && a.y >= 0 && a.y <= this.H; }

  screen(p) {
    const k = this.cam.s * this.dpr;
    return { x: (p.x - this.cam.x) * k + this.W / 2, y: (p.y - this.cam.y) * k + this.H / 2 };
  }

  // The debate whose hex holds a canvas point (canvas pixels), or null.
  hexAt(px, py) {
    const k = this.cam.s * this.dpr;
    return this.land.debateAt[hexKey(...hexOf((px - this.W / 2) / k + this.cam.x, (py - this.H / 2) / k + this.cam.y))] || null;
  }

  fly(p, s) {
    this.flight = { from: { ...this.cam }, to: { x: p.x, y: p.y, s }, t: performance.now() };
  }

  // Flies to the box around the points (with a margin), at a scale of at most max.
  focus(points, max = 2.5) {
    this.focused = [points, max];
    if (!points.length) return this.fly(this.centre(), this.fit());
    const xs = points.map(p => p.x), ys = points.map(p => p.y);
    const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
    const s = Math.min(this.W / this.dpr / (x1 - x0 + 2.4 * HEX), this.H / this.dpr / (y1 - y0 + 2.4 * HEX), max);
    this.fly({ x: (x0 + x1) / 2, y: (y0 + y1) / 2 }, Math.max(0.05, s));
  }

  // The last focus again (after the canvas changes size).
  refocus() { if (this.focused) this.focus(...this.focused); }

  // Focus on claims (by id) and debates (by id).
  focusOn(claims, debates = []) {
    this.focus([...claims.map(c => this.pos.claim[c]), ...debates.map(d => this.pos.debate[d])]);
  }

  ripple(c, color) { this.ripples.push({ c, color, t: performance.now() }); }

  // Debates (by id) that glow for a while: a pulsing ring (Explore nearby, round 33: the map showed
  // only the current debate).
  glow(ids) { this.glows = { ids: new Set(ids), t: performance.now() }; }

  step(now) {
    if (!this.flight) return;
    const f = this.flight, k = Math.max(0, Math.min(1, (now - f.t) / 900));
    const e = k * k * (3 - 2 * k);
    this.cam = { x: f.from.x + (f.to.x - f.from.x) * e, y: f.from.y + (f.to.y - f.from.y) * e,
                 s: f.from.s * Math.pow(f.to.s / f.from.s, e) };
    if (k === 1) this.flight = null;
  }

  // The lamps (lampState), worked out again at most every 200 ms.
  lamps(now = performance.now()) {
    if (!this.lampCache || now - this.lampCache.t > 200) this.lampCache = { t: now, state: lampState(this.atlas, this.route, this.ui) };
    return this.lampCache.state;
  }

  draw() {
    const now = performance.now();
    this.step(now);
    this.ctx.clearRect(0, 0, this.W, this.H);
    this.hits = [];
    this.boxes = [];
    drawLand(this);
    drawHexes(this, now);
    if (this.level() === 'close') drawClaims(this);
    drawRings(this, now);
    drawLabels(this);
    this.hideHint();
  }

  // The drag hint hides while a label or a claim dot of the map is under it.
  hideHint() {
    const hint = document.getElementById('hint');
    if (!hint || !hint.offsetParent) return;
    const c = this.canvas.getBoundingClientRect(), h = hint.getBoundingClientRect(), k = this.dpr;
    const box = { x0: (h.left - c.left) * k, x1: (h.right - c.left) * k, y0: (h.top - c.top) * k, y1: (h.bottom - c.top) * k };
    hint.classList.toggle('covered', this.boxes.some(b => overlaps(b, box)) || dotBoxes(this).some(([, b]) => overlaps(b, box)));
  }
}

// ---- Fog and lamps ----

// Whether route r has an answer on a claim of debate d's own (as progress.js homeAnswered).
const hasAnswerIn = (atlas, r, d) => d.claims.some(c => atlas.claims[c].home === d.id && r.decided(c));

// The debates where the other side of a comparison or a thread has answers.
function friendDebates(atlas, ui) {
  if (ui.other) return new Set(atlas.debates.filter(d => hasAnswerIn(atlas, ui.other, d)).map(d => d.id));
  if (typeof loadThreads !== 'function') return new Set();
  return new Set(Object.keys(loadThreads()).filter(id => threadOthers(id).length));
}

// Whether route r has an answer on any claim of debate d (also claims shared with other debates).
const hasAnyAnswer = (r, d) => d.claims.some(c => r.decided(c));

// The state of each debate's hex: {id: 'fog' | 'opened' | 'shared' | 'lit'}, the finished debates (done: a ✓
// after the name, draw.js debateLabel), the friend's debates, the split
// debates (a claim of the last comparison's disagreements at home there). With a
// party overlay (party.js overlayState): the member's debates, and of those both answered the split and
// the agreed ones (agree).
// 'lit' only when the visitor opened the debate and answered one of its claims (round 35: a claim's
// home debate lit up unopened debates); answers in a debate not opened are 'shared' (round 34).
function lampState(atlas, route, ui) {
  const opened = typeof loadOpened === 'function' ? loadOpened() : {}, state = {};
  for (const d of atlas.debates) {
    const open = Object.hasOwn(opened, d.id), any = hasAnyAnswer(route, d);
    state[d.id] = open && any ? 'lit' : any ? 'shared' : open ? 'opened' : 'fog';
  }
  const split = new Set([...ui.crux || []].map(c => atlas.claims[c]?.home).filter(Boolean));
  const done = new Set(atlas.debates.filter(d => debateFinished(route, d)).map(d => d.id));  // finished (progress.js)
  const ov = typeof overlayState === 'function' ? overlayState(atlas, route) : null;  // a party member on the map (party.js)
  if (ov) return { state, done, friend: ov.friend, split: ov.split, agree: ov.agree, overlay: true };
  return { state, done, friend: friendDebates(atlas, ui), split, agree: new Set() };
}
