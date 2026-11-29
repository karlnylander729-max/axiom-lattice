// The map: subfields on a ring, debates in spirals inside them, claims in
// spirals inside debates. Zoom level decides which labels show.
const GOLDEN = 2.39996;
// Two themes: dark (default) and a light, high-contrast one for projectors, with larger labels.
// colors: the dots and rings; ink: the labels, lines and the scale of the label size.
const THEMES = {
  dark: { colors: { gold: '#f0d68a', red: '#e57373', dim: '#4a5370', excluded: '#6b4444', blue: '#7a9cff', grey: '#9aa3b8' },
    ink: { field: 'rgba(210,215,228,.8)', debate: '#9aa3b8', far: 'rgba(150,160,180,.55)', claim: '#c3c8d2', now: '#ffffff',
      lit: 'rgba(240,214,138,.55)', edge: '110,125,160', web: '110,130,190', scale: 1 } },
  light: { colors: { gold: '#a86f00', red: '#c62828', dim: '#8a93a8', excluded: '#8d4a4a', blue: '#1f4fd1', grey: '#4d5464' },
    ink: { field: '#111827', debate: '#1c2333', far: '#3a4152', claim: '#111827', now: '#000000',
      lit: 'rgba(168,111,0,.7)', edge: '60,70,100', web: '60,80,140', scale: 1.4 } },
};
const COLORS = { ...THEMES.dark.colors };
const INK = { ...THEMES.dark.ink };

function applyTheme(name) {
  const t = THEMES[name] || THEMES.dark;
  Object.assign(COLORS, t.colors);
  Object.assign(INK, t.ink);
  document.body.classList.toggle('light', t === THEMES.light);
}

function spiral(center, i, step) {
  const r = step * Math.sqrt(i + 0.5), a = i * GOLDEN;
  return { x: center.x + r * Math.cos(a), y: center.y + r * Math.sin(a) };
}

// A claim's dot: the next free place on its debate's spiral, so no two dots share a place.
// placed: the dots so far. Returns the place.
function freeSpot(centre, j, placed) {
  let q = spiral(centre, j, 18);
  for (let k = j + 1; placed.some(t => Math.hypot(t.x - q.x, t.y - q.y) < 8); k++) q = spiral(centre, k, 18);
  placed.push(q);
  return q;
}

// radius: how far each debate's spiral of claims reaches (debate labels sit above it).
function layout(atlas) {
  const field = {}, debate = {}, claim = {}, radius = {}, placed = [];
  for (const f of atlas.fields) field[f] = { x: atlas.fieldCentres[f][0], y: atlas.fieldCentres[f][1] };
  for (const d of atlas.debates) debate[d.id] = { x: d.x, y: d.y };
  for (const d of atlas.debates) {
    const home = d.claims.filter(c => atlas.claims[c].home === d.id);
    home.forEach((c, j) => { claim[c] = freeSpot(debate[d.id], j, placed); });
    radius[d.id] = Math.max(0, ...home.map(c => Math.hypot(claim[c].x - d.x, claim[c].y - d.y)));
  }
  return { field, debate, claim, radius };
}

function edges(atlas, trees) {
  const atoms = {};
  for (const c in trees) atoms[c] = new Set(atomsIn(trees[c]));
  const claimEdges = [], debateEdges = [];
  for (const d of atlas.debates) {
    const cs = d.claims;
    for (let i = 0; i < cs.length; i++) {
      for (let j = i + 1; j < cs.length; j++) {
        const cross = atlas.claims[cs[i]].home !== atlas.claims[cs[j]].home;
        if ([...atoms[cs[i]]].some(a => atoms[cs[j]].has(a))) claimEdges.push([cs[i], cs[j], cross]);
      }
    }
  }
  const ds = atlas.debates;
  for (let i = 0; i < ds.length; i++) {
    const own = new Set(ds[i].atoms);
    for (let j = i + 1; j < ds.length; j++) {
      if (ds[j].atoms.some(a => own.has(a))) debateEdges.push([ds[i], ds[j]]);
    }
  }
  return { claimEdges, debateEdges };
}

class AtlasMap {
  constructor(canvas, atlas, route, ui) {
    Object.assign(this, { canvas, atlas, route, ui });
    this.ctx = canvas.getContext('2d');
    this.pos = layout(atlas);
    Object.assign(this, edges(atlas, route.trees));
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

  // Scale and centre that show every debate, with a margin.
  bounds() {
    const ps = Object.values(this.pos.debate), xs = ps.map(p => p.x), ys = ps.map(p => p.y);
    const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
    return { cx: (x0 + x1) / 2, cy: (y0 + y1) / 2, w: x1 - x0 + 700, h: y1 - y0 + 700 };
  }

  // At least 0.05: a hidden map (phones) has no size.
  fit() { const b = this.bounds(); return Math.max(0.05, Math.min(this.W / this.dpr / b.w, this.H / this.dpr / b.h)); }

  centre() { const b = this.bounds(); return { x: b.cx, y: b.cy }; }

  // Whether a point of the map shows on the canvas.
  onScreen(p) { const a = this.screen(p); return a.x >= 0 && a.x <= this.W && a.y >= 0 && a.y <= this.H; }

  screen(p) {
    const k = this.cam.s * this.dpr;
    return { x: (p.x - this.cam.x) * k + this.W / 2, y: (p.y - this.cam.y) * k + this.H / 2 };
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
    const s = Math.min(this.W / this.dpr / (x1 - x0 + 220), this.H / this.dpr / (y1 - y0 + 220), max);
    this.fly({ x: (x0 + x1) / 2, y: (y0 + y1) / 2 }, Math.max(0.1, s));
  }

  // The last focus again (after the canvas changes size).
  refocus() { if (this.focused) this.focus(...this.focused); }

  // Focus on claims (by id) and debates (by id).
  focusOn(claims, debates = []) {
    this.focus([...claims.map(c => this.pos.claim[c]), ...debates.map(d => this.pos.debate[d])]);
  }

  ripple(c, color) { this.ripples.push({ c, color, t: performance.now() }); }

  step(now) {
    if (!this.flight) return;
    const f = this.flight, k = Math.max(0, Math.min(1, (now - f.t) / 900));
    const e = k * k * (3 - 2 * k);
    this.cam = { x: f.from.x + (f.to.x - f.from.x) * e, y: f.from.y + (f.to.y - f.from.y) * e,
                 s: f.from.s * Math.pow(f.to.s / f.from.s, e) };
    if (k === 1) this.flight = null;
  }

  draw() {
    const now = performance.now();
    this.step(now);
    this.ctx.clearRect(0, 0, this.W, this.H);
    this.hits = [];
    this.boxes = [];
    drawEdges(this, now);
    drawDots(this, now);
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
