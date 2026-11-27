// Satisfiability for small sets of formula trees: Tseitin encoding into
// clauses, then DPLL with unit propagation. Trees come from parse() in logic.js.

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

// 'sat' if some literal is true, 'conflict' if all are false,
// the literal if exactly one is open, else null.
function clauseState(c, val) {
  let open = 0, last = 0;
  for (const l of c) {
    const v = val[Math.abs(l)];
    if (v === 0) { open++; last = l; } else if ((v > 0) === (l > 0)) return 'sat';
  }
  return open === 0 ? 'conflict' : open === 1 ? last : null;
}

function solve(clauses, n) {
  const val = new Int8Array(n + 1), trail = [];
  const set = l => { val[Math.abs(l)] = l > 0 ? 1 : -1; trail.push(Math.abs(l)); };
  const undo = to => { while (trail.length > to) val[trail.pop()] = 0; };
  const propagate = () => {
    for (let changed = true; changed;) {
      changed = false;
      for (const c of clauses) {
        const s = clauseState(c, val);
        if (s === 'conflict') return false;
        if (typeof s === 'number') { set(s); changed = true; }
      }
    }
    return true;
  };
  const search = () => {
    const mark = trail.length;
    if (!propagate()) { undo(mark); return false; }
    const v = val.findIndex((x, i) => i > 0 && x === 0);
    if (v < 0) return true;
    for (const l of [v, -v]) {
      const m = trail.length;
      set(l);
      if (search()) return true;
      undo(m);
    }
    undo(mark);
    return false;
  };
  return search();
}

function satisfiable(trees) {
  const cs = new Clauses();
  trees.forEach(t => cs.assert(t));
  return solve(cs.list, cs.n);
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
