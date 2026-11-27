// The philosophy engine: what a new statement S entails, excludes and
// contradicts, against the atlas and (optionally) the claims a route accepts.
// Every result carries its support: a minimal set of assumptions it rests on.

const STATEMENT = 'S';  // id of the new statement among the assumptions

// Ids of accepted claims linked to the atoms through shared atoms (transitively).
function linkedClaims(startAtoms, ids, trees) {
  const atoms = new Set(startAtoms), picked = new Set();
  for (let grew = true; grew;) {
    grew = false;
    for (const c of ids) {
      if (picked.has(c) || !atomsIn(trees[c]).some(a => atoms.has(a))) continue;
      picked.add(c);
      atomsIn(trees[c]).forEach(a => atoms.add(a));
      grew = true;
    }
  }
  return { claims: [...picked], atoms };
}

// Claims of every debate that uses one of the atoms.
function candidateClaims(atoms) {
  const out = new Set();
  for (const d of ATLAS.debates) {
    if (d.atoms.some(a => atoms.has(a))) d.claims.forEach(c => out.add(c));
  }
  return [...out];
}

const notTree = t => ['not', t];
const atomTree = (a, v) => v ? ['atom', a] : ['not', ['atom', a]];

// links: the visitor's link statements [{id, tree, p}] (concepts.premises()).
// They count as premises always, like accepted route claims with credence p.
class Analysis {
  constructor(sTree, route, useRoute, links = []) {
    this.s = sTree;
    this.p = { ...(useRoute ? route.p : {}), ...Object.fromEntries(links.map(l => [l.id, l.p])) };
    this.trees = { ...route.trees, ...Object.fromEntries(links.map(l => [l.id, l.tree])), [STATEMENT]: sTree };
    const pool = [...(useRoute ? route.accepted : []), ...links.map(l => l.id)];
    const linked = linkedClaims(atomsIn(sTree), pool, this.trees);
    this.base = linked.claims;  // route claims and link statements linked to S
    this.atoms = linked.atoms;
    this.assumptions = [STATEMENT, ...this.base];
  }

  tree(id) { return this.trees[id]; }

  // Lower bound, in percents, on the probability of a result that follows from ids:
  // 100 minus the doubts of the route claims and links among them; the statement counts as 100%.
  floor(ids) {
    return 100 - ids.filter(i => i !== STATEMENT).reduce((sum, i) => sum + 100 - percent(this.p[i]), 0);
  }

  // Does the set of ids together with `extra` trees have no model?
  unsat(ids, extra = []) { return !satisfiable([...ids.map(i => this.tree(i)), ...extra]); }

  // A consequence (a tree) that needs S: entailed by S + base but not by base alone.
  // Returns its support, or null.
  supportFor(target) {
    const neg = [notTree(target)];
    if (!this.unsat(this.assumptions, neg) || this.unsat(this.base, neg)) return null;
    return unsatCore(this.assumptions, i => this.tree(i), neg);
  }

  status() {
    if (!satisfiable([this.s])) return 'contradiction';
    if (!satisfiable([notTree(this.s)])) return 'tautology';
    return this.unsat(this.assumptions) ? 'clash' : 'contingent';
  }

  clashCore() { return unsatCore(this.base, i => this.tree(i), [this.s]); }

  forcedAtoms() {
    const out = [];
    for (const a of [...this.atoms].sort()) {
      for (const v of [true, false]) {
        const support = this.supportFor(atomTree(a, v));
        if (support) out.push({ atom: a, value: v, target: atomTree(a, v), support });
      }
    }
    return out;
  }

  // Atlas claims S (with the base) entails or excludes.
  claimEffects() {
    const entailed = [], excluded = [];
    for (const c of candidateClaims(this.atoms)) {
      if (this.base.includes(c)) continue;
      const yes = this.supportFor(this.tree(c));
      if (yes) entailed.push({ claim: c, kind: 'entailed', target: this.tree(c), support: yes });
      const no = this.supportFor(notTree(this.tree(c)));
      if (no) excluded.push({ claim: c, kind: 'excluded', target: notTree(this.tree(c)), support: no });
    }
    return { entailed, excluded };
  }

  // For each debate using S's own atoms: which positions S is compatible with.
  positions() {
    const own = new Set(atomsIn(this.s));
    return ATLAS.debates.filter(d => d.atoms.some(a => own.has(a))).map(d => {
      const ok = p => satisfiable([this.s, ...d.claims.filter(c => !p.drop.includes(c)).map(c => this.tree(c))]);
      return { debate: d, fits: d.positions.filter(ok), fails: d.positions.filter(p => !ok(p)) };
    });
  }
}
