// The map: subfields on a ring, debates in spirals inside them, claims in
// spirals inside debates. Zoom level decides which labels show.
const GOLDEN = 2.39996;
const COLORS = { gold: '#f0d68a', red: '#e57373', dim: '#4a5370', excluded: '#6b4444', blue: '#7a9cff', grey: '#9aa3b8' };

function spiral(center, i, step) {
  const r = step * Math.sqrt(i + 0.5), a = i * GOLDEN;
  return { x: center.x + r * Math.cos(a), y: center.y + r * Math.sin(a) };
}

function layout(atlas) {
  const field = {}, debate = {}, claim = {};
  for (const f of atlas.fields) field[f] = { x: atlas.fieldCentres[f][0], y: atlas.fieldCentres[f][1] };
  for (const d of atlas.debates) debate[d.id] = { x: d.x, y: d.y };
  for (const d of atlas.debates) {
    d.claims.filter(c => atlas.claims[c].home === d.id)
      .forEach((c, j) => { claim[c] = spiral(debate[d.id], j, 18); });
  }
  return { field, debate, claim };
}

function edges(atlas, trees) {
  const atoms = {};
  for (const c in trees) atoms[c] = new Set(atomsIn(trees[c]));
  const claimEdges = [], debateEdges = [];
  for (const d of atlas.debates) {
    const cs = d.claims;
    for (let i = 0; i < cs.length; i++) {
      for (let j = i + 1; j < cs.length; j++) {
        if ([...atoms[cs[i]]].some(a => atoms[cs[j]].has(a))) claimEdges.push([cs[i], cs[j]]);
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

  fit() { const b = this.bounds(); return Math.min(this.W / this.dpr / b.w, this.H / this.dpr / b.h); }

  centre() { const b = this.bounds(); return { x: b.cx, y: b.cy }; }

  screen(p) {
    const k = this.cam.s * this.dpr;
    return { x: (p.x - this.cam.x) * k + this.W / 2, y: (p.y - this.cam.y) * k + this.H / 2 };
  }

  fly(p, s) {
    this.flight = { from: { ...this.cam }, to: { x: p.x, y: p.y, s }, t: performance.now() };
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
    drawEdges(this, now);
    drawDots(this, now);
    drawLabels(this);
  }
}
