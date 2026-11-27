// Satisfiability for small sets of formula trees: Tseitin encoding into
// clauses, then a CDCL search (DPLL with clause learning). Trees come from parse() in logic.js,
// or from the grounding of first-order formulas (bounded.js).

class Clauses {
  constructor() { this.ids = new Map(); this.n = 0; this.list = []; }

  atom(name) {
    if (!this.ids.has(name)) this.ids.set(name, ++this.n);
    return this.ids.get(name);
  }

  // A literal equivalent to the tree (new variables name its subformulas).
  encode(t) {
    if (t[0] === 'atom') return this.atom(t[1]);
    if (t[0] === 'not') return -this.encode(t[1]);
    const a = this.encode(t[1]), b = this.encode(t[2]), x = ++this.n;
    if (t[0] === 'and') this.list.push([-x, a], [-x, b], [x, -a, -b]);
    else if (t[0] === 'or') this.list.push([-x, a, b], [x, -a], [x, -b]);
    else this.list.push([-x, -a, b], [x, a], [x, -b]);  // implies
    return x;
  }

  assert(t) { this.list.push([this.encode(t)]); }
}

// CDCL search: two watched literals per clause, first-UIP clause learning,
// decisions by activity with saved phases (false first), and restarts.
// A clause that implies a literal keeps that literal first (c[0]).
class Cdcl {
  constructor(clauses, n) {
    this.n = n;
    this.val = new Int8Array(n + 1);
    this.level = new Int32Array(n + 1);
    this.reason = new Array(n + 1).fill(null);
    this.act = new Float64Array(n + 1);
    this.phase = new Int8Array(n + 1).fill(-1);
    this.trail = []; this.lims = []; this.qhead = 0; this.inc = 1;
    this.watches = Array.from({ length: 2 * n + 2 }, () => []);
    this.ok = clauses.every(c => this.add([...new Set(c)]));
  }

  // The watch list of clauses to visit when literal l becomes true.
  key(l) { return l > 0 ? 2 * l : -2 * l + 1; }
  value(l) { const v = this.val[Math.abs(l)]; return l > 0 ? v : -v; }
  watch(c) { this.watches[this.key(-c[0])].push(c); this.watches[this.key(-c[1])].push(c); }

  // An input clause, at level 0. False if it makes the set unsatisfiable at once.
  add(c) {
    if (c.some(l => c.includes(-l))) return true;
    if (c.length > 1) { this.watch(c); return true; }
    if (!c.length || this.value(c[0]) === -1) return false;
    if (!this.value(c[0])) this.assign(c[0], null);
    return true;
  }

  assign(l, reason) {
    const v = Math.abs(l);
    this.val[v] = l > 0 ? 1 : -1;
    this.level[v] = this.lims.length;
    this.reason[v] = reason;
    this.trail.push(l);
  }

  // Unit propagation. Returns a conflicting clause, or null.
  propagate() {
    while (this.qhead < this.trail.length) {
      const p = this.trail[this.qhead++], k = this.key(p), ws = this.watches[k];
      this.watches[k] = [];
      for (let i = 0; i < ws.length; i++) {
        const r = this.visit(ws[i], -p);
        if (r !== 'moved') this.watches[k].push(ws[i]);
        if (r !== 'conflict') continue;
        this.watches[k].push(...ws.slice(i + 1));
        return ws[i];
      }
    }
    return null;
  }

  // Clause c watches the literal f, now false: move the watch, imply c[0], or conflict.
  visit(c, f) {
    if (c[0] === f) { c[0] = c[1]; c[1] = f; }
    if (this.value(c[0]) === 1) return 'keep';
    for (let k = 2; k < c.length; k++) {
      if (this.value(c[k]) === -1) continue;
      c[1] = c[k]; c[k] = f;
      this.watches[this.key(-c[1])].push(c);
      return 'moved';
    }
    if (this.value(c[0]) === -1) return 'conflict';
    this.assign(c[0], c);
    return 'keep';
  }

  // First-UIP learning: the learnt clause (asserting literal first, then one of
  // the highest remaining level) and the level to jump back to.
  analyze(confl) {
    const seen = new Uint8Array(this.n + 1), learnt = [0], here = this.lims.length;
    let count = 0, p = 0, i = this.trail.length - 1, c = confl;
    do {
      for (const q of c) {
        const v = Math.abs(q);
        if (q === p || seen[v] || !this.level[v]) continue;
        seen[v] = 1;
        this.bump(v);
        if (this.level[v] === here) count++; else learnt.push(q);
      }
      while (!seen[Math.abs(this.trail[i])]) i--;
      p = this.trail[i--];
      c = this.reason[Math.abs(p)];
    } while (--count > 0);
    learnt[0] = -p;
    let top = 1;
    for (let k = 2; k < learnt.length; k++) if (this.level[Math.abs(learnt[k])] > this.level[Math.abs(learnt[top])]) top = k;
    if (learnt.length > 1) [learnt[1], learnt[top]] = [learnt[top], learnt[1]];
    return [learnt, learnt.length > 1 ? this.level[Math.abs(learnt[1])] : 0];
  }

  bump(v) {
    this.act[v] += this.inc;
    if (this.act[v] > 1e100) { this.act = this.act.map(a => a * 1e-100); this.inc *= 1e-100; }
  }

  // Undo every assignment above the level; each variable keeps its last value as its phase.
  backjump(level) {
    if (this.lims.length <= level) return;
    const to = this.lims[level];
    for (let k = this.trail.length - 1; k >= to; k--) {
      const v = Math.abs(this.trail[k]);
      this.phase[v] = this.val[v];
      this.val[v] = 0;
      this.reason[v] = null;
    }
    this.trail.length = to;
    this.lims.length = level;
    this.qhead = to;
  }

  // The open variable with the highest activity, or 0 if all are set.
  pick() {
    let best = 0;
    for (let v = 1; v <= this.n; v++) if (!this.val[v] && (!best || this.act[v] > this.act[best])) best = v;
    return best;
  }

  search(deadline) {
    let conflicts = 0, limit = 100;
    for (;;) {
      const confl = this.propagate();
      if (!confl) {
        const v = this.pick();
        if (!v) return this.val;
        this.lims.push(this.trail.length);
        this.assign(this.phase[v] > 0 ? v : -v, null);
        continue;
      }
      if (!this.lims.length) return null;
      if (++conflicts % 32 === 0 && deadline && Date.now() > deadline) throw new Error('timeout');
      const [learnt, back] = this.analyze(confl);
      this.backjump(back);
      if (learnt.length > 1) this.watch(learnt);
      this.assign(learnt[0], learnt.length > 1 ? learnt : null);
      this.inc /= 0.95;
      if (conflicts >= limit) { limit = Math.round(limit * 1.5); this.backjump(0); }
    }
  }
}

// The assignment (val[v] = 1 or -1) if the clauses are satisfiable, else null.
// With a deadline (ms since the epoch), the search throws Error('timeout') once past it.
function solve(clauses, n, deadline) {
  const s = new Cdcl(clauses, n);
  return s.ok ? s.search(deadline) : null;
}

function satisfiable(trees) {
  const cs = new Clauses();
  trees.forEach(t => cs.assert(t));
  return solve(cs.list, cs.n) !== null;
}

// A minimal subset of items that is still unsatisfiable together with
// `fixed` (deletion-based). Precondition: items + fixed is unsatisfiable.
function unsatCore(items, treeOf, fixed = []) {
  let keep = [...items];
  for (const x of items) {
    const trial = keep.filter(y => y !== x);
    if (!satisfiable([...fixed, ...trial.map(treeOf)])) keep = trial;
  }
  return keep;
}
