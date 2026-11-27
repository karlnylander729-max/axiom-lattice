// Logic of a route through the atlas: formulas, conflicts, entailment, positions.
// The route is two sets of claim ids: accepted and rejected.

function parse(formula) {
  const t = formula.match(/→|∨|∧|¬|\(|\)|[A-Za-z]+/g) || [];
  let i = 0;
  const imp = () => {
    const left = or();
    if (t[i] !== '→') return left;
    i++;
    return ['imp', left, imp()];
  };
  const binary = (sym, name, lower) => () => {
    let left = lower();
    while (t[i] === sym) { i++; left = [name, left, lower()]; }
    return left;
  };
  const not = () => {
    if (t[i] === '¬') { i++; return ['not', not()]; }
    if (t[i] === '(') {
      i++;
      const inner = imp();
      if (t[i++] !== ')') throw new Error('missing )');
      return inner;
    }
    if (!/^[A-Za-z]+$/.test(t[i] || '')) throw new Error('expected a statement');
    return ['atom', t[i++]];
  };
  const and = binary('∧', 'and', not), or = binary('∨', 'or', and);
  const tree = imp();
  if (i !== t.length) throw new Error('unexpected ' + t[i]);
  return tree;
}

function evaluate(n, world) {
  switch (n[0]) {
    case 'atom': return world[n[1]];
    case 'not': return !evaluate(n[1], world);
    case 'and': return evaluate(n[1], world) && evaluate(n[2], world);
    case 'or': return evaluate(n[1], world) || evaluate(n[2], world);
    default: return !evaluate(n[1], world) || evaluate(n[2], world);
  }
}

function atomsIn(n) {
  return n[0] === 'atom' ? [n[1]] : n.slice(1).flatMap(atomsIn);
}

class Route {
  constructor(atlas) {
    this.atlas = atlas;
    this.trees = {};
    for (const id in atlas.claims) this.trees[id] = parse(atlas.claims[id].formula);
    this.accepted = new Set();
    this.rejected = new Set();
    this.recompute();
  }

  decided(c) { return this.accepted.has(c) || this.rejected.has(c); }

  answer(c, yes) {
    this.withdraw(c);
    (yes ? this.accepted : this.rejected).add(c);
    this.recompute();
  }

  withdraw(c) {
    this.accepted.delete(c);
    this.rejected.delete(c);
    this.recompute();
  }

  // excluded[c] = a conflict whose members other than c are all accepted.
  recompute() {
    this.excluded = {};
    for (const k of this.atlas.conflicts) {
      const open = k.filter(x => !this.accepted.has(x));
      if (open.length === 1 && !this.excluded[open[0]]) this.excluded[open[0]] = k;
    }
  }

  // A conflict all of whose members are accepted, if any.
  clash() {
    return this.atlas.conflicts.find(k => k.every(x => this.accepted.has(x))) || null;
  }

  // Atom values fixed by the accepted claims that speak only of this debate's atoms.
  // Returns [[atom, value], ...], or null if those claims are inconsistent.
  entailed(debate) {
    const own = new Set(debate.atoms);
    const acc = [...this.accepted].filter(c => atomsIn(this.trees[c]).every(a => own.has(a)));
    if (!acc.length) return [];
    let fixed = null;
    for (let m = 0; m < 1 << debate.atoms.length; m++) {
      const w = {};
      debate.atoms.forEach((a, k) => { w[a] = !!(m >> k & 1); });
      if (!acc.every(c => evaluate(this.trees[c], w))) continue;
      if (!fixed) fixed = { ...w };
      else for (const a in fixed) if (fixed[a] !== w[a]) delete fixed[a];
    }
    return fixed ? Object.entries(fixed) : null;
  }

  // Positions of the debate that keep every accepted claim and drop every rejected one.
  compatible(debate) {
    return debate.positions.filter(p =>
      !p.drop.some(x => this.accepted.has(x)) &&
      debate.claims.every(c => !this.rejected.has(c) || p.drop.includes(c)));
  }

  save() {
    localStorage.atlasRoute = JSON.stringify({ a: [...this.accepted], r: [...this.rejected] });
  }

  load() {
    const s = JSON.parse(localStorage.atlasRoute || '{"a":[],"r":[]}');
    const known = c => c in this.atlas.claims;
    this.accepted = new Set(s.a.filter(known));
    this.rejected = new Set(s.r.filter(known));
    this.recompute();
  }

  reset() {
    this.accepted.clear();
    this.rejected.clear();
    this.recompute();
  }
}
