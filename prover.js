// A small resolution prover for first-order statements, in the browser.
// To show premises ⊨ goal it negates the goal, puts every sentence in clausal
// form (negation normal form; a Skolem term for each «some»; conjunctive normal
// form) and searches for the empty clause by binary resolution and factoring.
// - Set of support: every new clause descends from the negated goal. So a
//   proof that needs only inconsistent premises is not found.
// - Equality: the equality axioms (reflexivity, symmetry, transitivity, and
//   substitution for each predicate and function the clauses use).
// - Given-clause loop: the lightest clause first (every fifth turn the oldest);
//   a new clause that an older one subsumes is dropped.
// "Proved" only when the empty clause is derived. A time or clause cap ends
// the search otherwise; the caller then falls back to bounded model search.
// Literals: {s: sign, p: predicate ('=' equality, '#id' an atom), a: [terms]}.
// Terms as in fol.js: ['var', x] · ['const', c] · ['fn', f, terms].

const PROVE_MS = 1000;
const MAX_KEPT = 4000;   // clauses kept, per search
const MAX_CNF = 400;     // clauses from one sentence
const SKOLEM = 'sk';
const PART = 'part';     // names of long parts of a formula
const SPLIT = 8;         // a disjunction past this many clauses names a part

const substTerm = (t, env) => t[0] === 'var' ? (env[t[1]] ?? t) : t[0] === 'fn' ? ['fn', t[1], t[2].map(x => substTerm(x, env))] : t;

// ---- Clausal form ----

// Atom definitions and contested concept definitions, by tree object (fol.js caches
// one tree per text, so every lifted copy is the same object): Map(tree → {p, v?, origin}).
let NAMED = null;
function namedDefinitions() {
  if (NAMED) return NAMED;
  NAMED = { atoms: new Map(), uses: new Map() };
  for (const a in FOL.defs) {
    const f = atomDefinition(a);
    if (!freeVars(f).length) NAMED.atoms.set(f, { p: '#' + a, origin: { kind: 'definition', atom: a } });
  }
  CONCEPT_NAMES.forEach(c => FOL.concepts[c].forEach(([, v, text], i) => {
    NAMED.uses.set(folCached(text), { p: `use|${c}|${i}`, v, origin: { kind: 'definition', concept: [c, i] } });
  }));
  return NAMED;
}

// Clausal form. An atom's definition (or a contested concept's) stays one literal,
// with its meaning in a separate definition: P if and only if the formula. So
// reasoning at the level of atoms stays short, and a proof opens a definition only
// where it needs to.
class Clausifier {
  constructor() { this.n = 0; this.used = new Map(); }
  fresh(prefix) { return `${prefix}${++this.n}`; }

  // Negation normal form without quantifiers. s: polarity; ctx: {env: variable → term,
  // univ: universal variables in scope, raw: a definition to open, not to name}.
  nnf(f, s, ctx) {
    const named = this.named(f, s, ctx);
    if (named) return named;
    const go = (g, sign) => this.nnf(g, sign, ctx), lit = (p, a) => ['lit', { s, p, a: a.map(t => substTerm(t, ctx.env)) }];
    switch (f[0]) {
      case 'pred': return lit(f[1], f[2]);
      case 'eq': return lit('=', [f[1], f[2]]);
      case 'atom': return lit('#' + f[1], []);
      case 'not': return go(f[1], !s);
      case 'and': case 'or': return [(f[0] === 'and') === s ? 'and' : 'or', go(f[1], s), go(f[2], s)];
      case 'imp': return [s ? 'or' : 'and', go(f[1], !s), go(f[2], s)];
      case 'iff': return [s ? 'and' : 'or', go(['imp', f[1], f[2]], s), go(['imp', f[2], f[1]], s)];
      case 'let': return this.nnf(f[3], s, { ...ctx, env: { ...ctx.env, [f[1]]: substTerm(f[2], ctx.env) } });
      case 'forall': case 'exists': return this.quant(f, s, ctx);
      default: throw new Error('cannot clausify ' + f[0]);
    }
  }

  // A universal quantifier gives a fresh variable; an existential one a Skolem term
  // over the universal variables in scope.
  quant(f, s, ctx) {
    if ((f[0] === 'forall') === s) {
      const v = this.fresh('_v');
      return this.nnf(f[2], s, { ...ctx, env: { ...ctx.env, [f[1]]: ['var', v] }, univ: [...ctx.univ, v] });
    }
    const sk = this.fresh(SKOLEM), term = ctx.univ.length ? ['fn', sk, ctx.univ.map(v => ['var', v])] : ['const', sk];
    return this.nnf(f[2], s, { ...ctx, env: { ...ctx.env, [f[1]]: term } });
  }

  // The literal for a named definition (an atom's, or a contested concept's said of a term), or null.
  named(f, s, ctx) {
    if (f === ctx.raw) return null;
    const { atoms, uses } = namedDefinitions(), atom = atoms.get(f), use = f[0] === 'let' && uses.get(f[3]);
    if (atom) return this.use(f, atom, ['lit', { s, p: atom.p, a: [] }]);
    if (use && use.v === f[1]) return this.use(f[3], use, ['lit', { s, p: use.p, a: [substTerm(f[2], ctx.env)] }]);
    return null;
  }

  use(f, entry, lit) {
    this.used.set(f, entry);
    return lit;
  }

  // The definitions named so far, each as [origin, clauses]; each one once.
  definitions(done = new Set()) {
    const out = [];
    for (let fresh = true; fresh;) {
      const todo = [...this.used].filter(([f]) => !done.has(f));
      todo.forEach(([f, e]) => { done.add(f); out.push([e.origin, this.definitionClauses(f, e)]); });
      fresh = todo.length > 0;
    }
    return out;
  }

  // "P if and only if the formula" (for every value of the concept's variable).
  definitionClauses(f, e) {
    const head = ['pred', e.p, e.v ? [['var', e.v]] : []], iff = ['iff', head, f];
    return this.clauses(e.v ? ['forall', e.v, iff] : iff, true, f);
  }

  // The clauses (lists of literals) of a sentence; throws 'too big' past MAX_CNF.
  // raw: a definition to open at the top (definitionClauses).
  clauses(f, sign = true, raw = null) {
    this.parts = [];
    const main = this.cnf(this.nnf(f, sign, { env: {}, univ: [], raw }));
    return [...main, ...this.parts].map(c => tidy(c, {})).filter(Boolean);
  }

  // Conjunctive normal form. Where a disjunction would multiply out past SPLIT
  // clauses, a long side gets a name: a new predicate P over its variables, with
  // the clauses "not P or …" (the side is in negation normal form, so this keeps
  // satisfiability and the proofs).
  cnf(t) {
    if (t[0] === 'lit') return [[t[1]]];
    let a = this.cnf(t[1]), b = this.cnf(t[2]);
    if (t[0] === 'and') return [...a, ...b];
    if (a.length * b.length > SPLIT && a.length > 1) a = this.part(a);
    if (a.length * b.length > SPLIT && b.length > 1) b = this.part(b);
    if (a.length * b.length > MAX_CNF) throw new Error('too big');
    return a.flatMap(x => b.map(y => [...x, ...y]));
  }

  part(clauses) {
    const vars = [...new Set(clauses.flat().flatMap(l => l.a.flatMap(termVars)))];
    const name = { s: true, p: this.fresh(PART), a: vars.map(v => ['var', v]) };
    clauses.forEach(c => this.parts.push([{ ...name, s: false }, ...c]));
    return [[name]];
  }
}

// ---- Terms: unification and matching ----

function walk(t, s) {
  while (t[0] === 'var' && Object.hasOwn(s, t[1])) t = s[t[1]];
  return t;
}

function occurs(v, t, s) {
  t = walk(t, s);
  return t[0] === 'var' ? t[1] === v : t[0] === 'fn' && t[2].some(x => occurs(v, x, s));
}

// The most general unifier extending s (a triangular substitution), or null.
function unify(a, b, s) {
  a = walk(a, s);
  b = walk(b, s);
  if (a[0] === 'var') return b[0] === 'var' && b[1] === a[1] ? s : occurs(a[1], b, s) ? null : { ...s, [a[1]]: b };
  if (b[0] === 'var') return unify(b, a, s);
  if (a[0] !== b[0] || a[1] !== b[1]) return null;
  return a[0] === 'const' ? s : unifyAll(a[2], b[2], s);
}

function unifyAll(xs, ys, s) {
  for (let i = 0; s && i < xs.length; i++) s = unify(xs[i], ys[i], s);
  return s;
}

const applyTerm = (t, s) => { t = walk(t, s); return t[0] === 'fn' ? ['fn', t[1], t[2].map(x => applyTerm(x, s))] : t; };
const termKey = t => t[0] === 'fn' ? `${t[1]}(${t[2].map(termKey).join(',')})` : t[0] === 'var' ? '?' + t[1] : t[1];
const litKey = l => `${l.s ? '' : '~'}${l.p}(${l.a.map(termKey).join(',')})`;

// One-way matching: binds variables of the pattern only (subsumption).
function match(pat, t, s) {
  if (pat[0] === 'var') {
    if (!Object.hasOwn(s, pat[1])) return { ...s, [pat[1]]: t };
    return termKey(s[pat[1]]) === termKey(t) ? s : null;
  }
  if (pat[0] !== t[0] || pat[1] !== t[1]) return null;
  if (pat[0] === 'const') return s;
  for (let i = 0; s && i < pat[2].length; i++) s = match(pat[2][i], t[2][i], s);
  return s;
}

// Does clause c subsume clause d (some substitution maps every literal of c into d)?
function subsumes(c, d, i = 0, s = {}) {
  if (i === c.length) return true;
  const l = c[i];
  return d.some(m => {
    if (m.s !== l.s || m.p !== l.p) return false;
    let t = s;
    for (let k = 0; t && k < l.a.length; k++) t = match(l.a[k], m.a[k], t);
    return t !== null && subsumes(c, d, i + 1, t);
  });
}

// ---- Clauses ----

// The literals under substitution s, with duplicates and false equalities (t ≠ t) dropped
// and variables renamed V0, V1, … in order; null for a tautology.
function tidy(lits, s) {
  const out = new Map();
  for (const l of lits) {
    const a = l.a.map(t => applyTerm(t, s));
    if (l.p === '=' && termKey(a[0]) === termKey(a[1])) { if (l.s) return null; continue; }
    const x = { s: l.s, p: l.p, a };
    if (out.has(litKey({ ...x, s: !x.s }))) return null;
    out.set(litKey(x), x);
  }
  return renameVars([...out.values()], 'V');
}

function renameVars(lits, prefix) {
  const names = {}, term = t => t[0] === 'var' ? ['var', names[t[1]] ??= prefix + Object.keys(names).length]
    : t[0] === 'fn' ? ['fn', t[1], t[2].map(term)] : t;
  return lits.map(l => ({ s: l.s, p: l.p, a: l.a.map(term) }));
}

const clauseWeight = lits => lits.reduce((n, l) => n + 1 + l.a.reduce((k, t) => k + termKey(t).split(/[(,]/).length, 0), 0);

// Equality axioms for the predicates and functions the clauses use.
function equalityAxioms(clauses) {
  const v = n => ['var', 'E' + n], eq = (s, a, b) => ({ s, p: '=', a: [a, b] });
  const out = [[eq(true, v(0), v(0))], [eq(false, v(0), v(1)), eq(true, v(1), v(0))],
    [eq(false, v(0), v(1)), eq(false, v(1), v(2)), eq(true, v(0), v(2))]];
  const preds = new Map(), fns = new Map();
  const term = t => { if (t[0] === 'fn') { fns.set(t[1], t[2].length); t[2].forEach(term); } };
  clauses.flat().forEach(l => { if (l.p !== '=') preds.set(l.p, l.a.length); l.a.forEach(term); });
  const args = (n, i, x) => [...Array(n).keys()].map(k => k === i ? x : v(k + 2));
  for (const [p, n] of preds) for (let i = 0; i < n; i++) {
    out.push([eq(false, v(0), v(1)), { s: false, p, a: args(n, i, v(0)) }, { s: true, p, a: args(n, i, v(1)) }]);
  }
  for (const [f, n] of fns) for (let i = 0; i < n; i++) {
    out.push([eq(false, v(0), v(1)), eq(true, ['fn', f, args(n, i, v(0))], ['fn', f, args(n, i, v(1))])]);
  }
  return out;
}

// The variables of the parent clauses that the unifier s sets to a term without variables:
// [{id: parent clause, v: its variable, t}]. parents: variable prefix → clause id (the
// second parent's variables are renamed W0, W1, … for V0, V1, …).
function instances(s, parents) {
  return Object.keys(s).flatMap(v => {
    const t = applyTerm(['var', v], s), id = parents[v[0]];
    return id !== undefined && !termVars(t).length ? [{ id, v: 'V' + v.slice(1), t }] : [];
  });
}

// ---- The search ----

class Resolution {
  constructor(deadline) {
    this.all = [];        // every clause, by id: {id, lits, w, origin?, from: [ids]}
    this.usable = [];
    this.sos = [];
    this.deadline = deadline;
    this.turn = 0;
  }

  add(lits, info, toSos) {
    if (this.all.length >= MAX_KEPT || Date.now() > this.deadline) throw new Error('limit');
    const c = { id: this.all.length, lits, w: clauseWeight(lits), ...info };
    this.all.push(c);
    (toSos ? this.sos : this.usable).push(c);
    return c;
  }

  // A derived clause, unless an older one subsumes it. Returns the empty clause when found.
  // inst: the instantiations the step makes (instances).
  derive(lits, from, inst) {
    if (!lits) return null;
    const old = [...this.usable, ...this.sos].some(c => c.lits.length <= lits.length && subsumes(c.lits, lits));
    if (old) return null;
    const c = this.add(lits, { from, inst }, true);
    return lits.length ? null : c;
  }

  // The next given clause: the lightest, or every fifth turn the oldest.
  pick() {
    let k = 0;
    if (++this.turn % 5) this.sos.forEach((c, i) => { if (c.w < this.sos[k].w) k = i; });
    return this.sos.splice(k, 1)[0];
  }

  // The empty clause, or null when the support set runs out; throws at a cap.
  run() {
    while (this.sos.length) {
      if (Date.now() > this.deadline) throw new Error('limit');
      const g = this.pick();
      const found = this.factors(g) || [...this.usable, g].reduce((hit, u) => hit || this.resolve(g, u), null);
      if (found) return found;
      this.usable.push(g);
    }
    return null;
  }

  factors(g) {
    for (let i = 0; i < g.lits.length; i++) for (let j = i + 1; j < g.lits.length; j++) {
      const [a, b] = [g.lits[i], g.lits[j]], s = a.s === b.s && a.p === b.p ? unifyAll(a.a, b.a, {}) : null;
      const hit = s && this.derive(tidy(g.lits.filter((_, k) => k !== j), s), [g.id], instances(s, { V: g.id }));
      if (hit) return hit;
    }
    return null;
  }

  // Every binary resolvent of g with u (u's variables renamed apart).
  resolve(g, u) {
    const other = renameVars(u.lits, 'W');
    for (let i = 0; i < g.lits.length; i++) for (let j = 0; j < other.length; j++) {
      const [a, b] = [g.lits[i], other[j]], s = a.s !== b.s && a.p === b.p ? unifyAll(a.a, b.a, {}) : null;
      if (!s) continue;
      const lits = [...g.lits.filter((_, k) => k !== i), ...other.filter((_, k) => k !== j)];
      const hit = this.derive(tidy(lits, s), [g.id, u.id], instances(s, { V: g.id, W: u.id }));
      if (hit) return hit;
    }
    return null;
  }

  // The clauses the empty clause c descends from, in order.
  proofOf(c) {
    const need = new Set(), visit = x => { if (!need.has(x.id)) { need.add(x.id); (x.from || []).forEach(i => visit(this.all[i])); } };
    visit(c);
    return [...need].sort((a, b) => a - b).map(i => this.all[i]);
  }
}

// Premises [{f, origin}] (closed, lifted sentences), a closed goal. origin: anything the
// caller uses to name the premise. {proof: [{lits, tree, origin, from: [step numbers]}]}
// when the empty clause is derived; else {open: 'limit' | 'too big' | 'saturated'}.
function prove(premises, goal, ms = PROVE_MS) {
  const clf = new Clausifier(), r = new Resolution(Date.now() + ms);
  try {
    const own = premises.map(p => ({ cs: clf.clauses(p.f), origin: p.origin, source: p.f }));
    const neg = clf.clauses(goal, false), defs = clf.definitions().map(([origin, cs]) => ({ cs, origin }));
    const every = [...own, ...defs].flatMap(x => x.cs).concat(neg);
    if (every.some(c => c.some(l => l.p === '='))) equalityAxioms(every).forEach(c => r.add(renameVars(c, 'V'), { origin: { kind: 'equality' } }, false));
    [...own, ...defs].forEach(x => x.cs.forEach(c => r.add(c, { origin: x.origin, source: x.source, parts: x.cs.length }, false)));
    const opposite = goal[0] === 'not' ? goal[1] : ['not', goal];
    neg.forEach(c => r.add(c, { origin: { kind: 'goal' }, source: opposite, parts: neg.length }, true));
    const empty = r.run();
    return empty ? { proof: proofSteps(r.proofOf(empty)) } : { open: 'saturated' };
  } catch (e) {
    if (e.message === 'limit' || e.message === 'too big' || e instanceof RangeError) return { open: e.message === 'too big' ? 'too big' : 'limit' };
    throw e;
  }
}

// The proof as numbered steps: each clause as a tree, its origin or the step numbers it comes from.
// inst: [{step, v, t}]: the step takes variable v of that earlier step as the term t.
// A premise whose clause reads differently from it comes first as written (a step with its
// origin); its clauses then follow from it. how: 'and' (one of several clauses: ∧-elimination)
// or 'form' (its only clause, rewritten).
function proofSteps(clauses) {
  const r = renumber(clauses.map(c => c.lits)), num = new Map(), sources = new Map(), out = [];
  clauses.forEach((c, k) => {
    const tree = clauseTree(r.lits[k]), shown = c.source && sourceTree(c.source);
    const own = !shown || readText(shown) === readText(tree);
    if (!own && !sources.has(c.source)) sources.set(c.source, out.push({ lits: [], tree: shown, origin: c.origin, from: [], inst: [] }));
    num.set(c.id, out.length + 1);
    out.push({ lits: r.lits[k], tree, origin: own ? c.origin : undefined, how: own ? undefined : c.parts > 1 ? 'and' : 'form',
      from: own ? (c.from || []).map(i => num.get(i)) : [sources.get(c.source)], inst: (c.inst || []).map(x => ({ step: num.get(x.id), v: x.v, t: r.term(x.t) })) });
  });
  return out;
}

const readText = f => f ? folEnglish(readableVars(f).tree) : '';

// A lifted premise as a reader sees it: no «let»; an atom's definition (or a contested
// concept's said of a term) back as the atom (or the concept), as in the clauses.
function sourceTree(f, env = {}) {
  const { atoms, uses } = namedDefinitions(), atom = atoms.get(f), use = f[0] === 'let' && uses.get(f[3]);
  const term = t => substTerm(t, env);
  if (atom) return ['atom', atom.origin.atom];
  if (use && use.v === f[1]) return ['use', use.origin.concept[0], use.origin.concept[1], term(f[2])];
  switch (f[0]) {
    case 'pred': return ['pred', f[1], f[2].map(term)];
    case 'eq': return ['eq', term(f[1]), term(f[2])];
    case 'atom': return f;
    case 'let': return sourceTree(f[3], { ...env, [f[1]]: term(f[2]) });
    case 'forall': case 'exists': {
      const v = `${f[1]}_${Object.keys(env).length}`;
      return [f[0], v, sourceTree(f[2], { ...env, [f[1]]: ['var', v] })];
    }
    default: return [f[0], ...f.slice(1).map(g => sourceTree(g, env))];
  }
}

const MADE_RE = new RegExp(`^(${SKOLEM}|${PART})\\d+$`);

// Skolem and part names renumbered 1, 2, … in order of first use (for display).
// {lits: the clauses renamed, term: renames a term the same way}.
function renumber(clauses) {
  const names = new Map(), count = {};
  const name = n => {
    if (!MADE_RE.test(n) || names.has(n)) return names.get(n) ?? n;
    const k = n.replace(/\d+$/, '');
    count[k] = (count[k] || 0) + 1;
    names.set(n, k + count[k]);
    return names.get(n);
  };
  const term = t => t[0] === 'const' ? ['const', name(t[1])] : t[0] === 'fn' ? ['fn', name(t[1]), t[2].map(term)] : t;
  return { lits: clauses.map(c => c.map(l => ({ s: l.s, p: name(l.p), a: l.a.map(term) }))), term };
}

// A clause as a formula, under «every» for each variable: "if A and B, then C or D"
// (negative literals A, B; positive C, D); "not (A and B)"; or "C or D".
function clauseTree(lits) {
  if (!lits.length) return null;
  const atom = l => l.p === '=' ? ['eq', l.a[0], l.a[1]] : l.p[0] === '#' ? ['atom', l.p.slice(1)]
    : l.p.startsWith('use|') ? ['use', l.p.split('|')[1], +l.p.split('|')[2], l.a[0]] : ['pred', l.p, l.a];
  const join = (op, list) => list.map(atom).reduce((a, b) => [op, a, b]);
  const neg = lits.filter(l => !l.s), pos = lits.filter(l => l.s);
  const body = !neg.length ? join('or', pos) : !pos.length ? ['not', join('and', neg)] : ['imp', join('and', neg), join('or', pos)];
  return freeVars(body).reduceRight((f, v) => ['forall', v, f], body);
}

// ---- Proof or counterexample ----

// The verdict on premises ⊨ goal (premises [{f, origin}], lifted): {proof} (proved),
// {countermodel} (a real counterexample: definitively not), else {reached} (open:
// no counterexample up to that many things, and no proof found in time).
// ms: the time for each of the two searches.
function decide(premises, goal, ms = PROVE_MS) {
  const cm = countermodel(premises.map(p => p.f), goal, MAX_THINGS, Date.now() + Math.max(ms, 200));
  if (cm.countermodel) return cm;
  const r = prove(premises, goal, ms);
  return r.proof ? r : { reached: cm.reached, open: r.open };
}

// Premises [{f, origin}] from the meaning postulates that share base notions with the formulas.
const postulatePremises = formulas => relevantPostulates(formulas).map(r => ({ f: r.f, origin: { kind: 'postulate', p: r.p } }));
