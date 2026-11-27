// Logic of a route through the atlas: formulas, conflicts, entailment, positions.
// The route holds a credence per answered claim; accepted and rejected are derived.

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

// A credence p in [0, 1] per answered claim, kept to whole percents.
// accepted = p > 0.5, rejected = p < 0.5; 50% counts as answered.
// Coherence (Adams): the doubts 1 - p of the members of a conflict add up to at least 1.
const percent = p => Math.round(p * 100);

// Old storage {a: [...], r: [...]} becomes {id: 0.9 | 0.1}.
function migrateStored(s) {
  if (!Array.isArray(s.a)) return s;
  const out = {};
  s.a.forEach(c => { out[c] = 0.9; });
  (s.r || []).forEach(c => { out[c] = 0.1; });
  return out;
}

class Route {
  constructor(atlas) {
    this.atlas = atlas;
    this.trees = {};
    for (const id in atlas.claims) this.trees[id] = parse(atlas.claims[id].formula);
    this.p = {};
    this.recompute();
  }

  decided(c) { return c in this.p; }

  // Doubt 1 - p of an answered claim, in whole percents.
  doubt(c) { return 100 - percent(this.p[c]); }

  doubts(k) { return k.reduce((sum, x) => sum + this.doubt(x), 0); }

  set(c, p) {
    this.p[c] = Math.min(1, Math.max(0, percent(p) / 100));
    this.recompute();
  }

  // yes: true = accept (90%), false = reject (10%), or a credence.
  answer(c, yes) { this.set(c, yes === true ? 0.9 : yes === false ? 0.1 : yes); }

  withdraw(c) {
    delete this.p[c];
    this.recompute();
  }

  // caps[c] = { cap, k }: the lowest coherent upper bound on an unanswered c, in percents,
  // from a conflict k whose other members are all answered. excluded[c] = k when cap <= 50.
  recompute() {
    const ids = Object.keys(this.p);
    this.accepted = new Set(ids.filter(c => this.p[c] > 0.5));
    this.rejected = new Set(ids.filter(c => this.p[c] < 0.5));
    this.caps = {};
    this.excluded = {};
    for (const k of this.atlas.conflicts) {
      const open = k.filter(x => !this.decided(x));
      if (open.length !== 1) continue;
      const c = open[0], cap = Math.min(100, this.doubts(k.filter(x => x !== c)));
      if (!this.caps[c] || cap < this.caps[c].cap) this.caps[c] = { cap, k };
    }
    for (const c in this.caps) if (this.caps[c].cap <= 50) this.excluded[c] = this.caps[c].k;
  }

  // A fully answered conflict whose doubts add up to less than 100%, if any.
  // With c given, only conflicts that hold c count.
  // A conflict holding c whose members are all accepted: inconsistent as
  // flat-out beliefs, though the credences may still be coherent.
  inconsistentBeliefs(c) {
    return this.atlas.conflicts.find(k => k.includes(c) && k.every(x => this.accepted.has(x))) || null;
  }

  incoherent(c) {
    const bad = k => (c === undefined || k.includes(c)) && k.every(x => this.decided(x)) && this.doubts(k) < 100;
    return this.atlas.conflicts.find(bad) || null;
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
    localStorage.atlasRoute = JSON.stringify(this.p);
  }

  load() {
    const s = migrateStored(JSON.parse(localStorage.atlasRoute || '{}'));
    this.p = {};
    for (const c in s) if (c in this.atlas.claims && typeof s[c] === 'number') this.p[c] = s[c];
    this.recompute();
  }

  reset() {
    this.p = {};
    this.recompute();
  }
}
