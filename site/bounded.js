// Bounded model search for first-order statements. Z3 does not run in the
// browser, so this is weaker than the engine: it grounds the sentences over
// the domains {0, ..., n-1} for n = 1, ..., MAX_THINGS and asks the SAT solver
// (sat.js) for a model. A model found is a real model (checked again by
// holdsIn), so a countermodel is definitive. No model up to the bound proves
// nothing: proofs come from the resolution prover (prover.js) or the engine.
// Ground atoms: 'P|name|e1,e2' (a predicate), 'C|c|e' (constant c is e),
// 'F|f|e1,e2|e' (f of e1, e2 is e), 'A|id' (an atom without a definition).

const MAX_THINGS = 4;
const SEARCH_MS = 1500;  // per search
const EFFECT_MS = 500;   // per proof search, for each atlas claim checked

// Formulas over true / false / trees, simplified as they are built.
const gNot = a => a === true ? false : a === false ? true : ['not', a];
const gAnd = (a, b) => a === false || b === false ? false : a === true ? b : b === true ? a : ['and', a, b];
const gOr = (a, b) => a === true || b === true ? true : a === false ? b : b === false ? a : ['or', a, b];
const gAll = list => list.reduce(gAnd, true);
const gAny = list => list.reduce(gOr, false);

// deadline: grounding a large formula takes time too; past it, formula() throws 'timeout'.
class Grounding {
  constructor(n, deadline = Infinity) {
    this.range = [...Array(n).keys()];
    this.consts = new Set();
    this.funcs = new Map();
    Object.assign(this, { deadline, calls: 0 });
  }

  // true, false or a propositional tree equivalent to f under env {var: element}.
  formula(f, env) {
    if (++this.calls % 256 === 0 && Date.now() > this.deadline) throw new Error('timeout');
    const g = x => this.formula(x, env);
    switch (f[0]) {
      case 'atom': return ['atom', 'A|' + f[1]];
      case 'pred': return gAny(this.tuples(f[2], env).map(([t, tup]) => gAnd(t, ['atom', `P|${f[1]}|${tup}`])));
      case 'eq': return gAny(this.range.map(e => gAnd(this.is(f[1], e, env), this.is(f[2], e, env))));
      case 'not': return gNot(g(f[1]));
      case 'and': return gAnd(g(f[1]), g(f[2]));
      case 'or': return gOr(g(f[1]), g(f[2]));
      case 'imp': return gOr(gNot(g(f[1])), g(f[2]));
      case 'iff': { const a = g(f[1]), b = g(f[2]); return gAnd(gOr(gNot(a), b), gOr(gNot(b), a)); }
      case 'forall': return gAll(this.range.map(e => this.formula(f[2], { ...env, [f[1]]: e })));
      case 'exists': return gAny(this.range.map(e => this.formula(f[2], { ...env, [f[1]]: e })));
      case 'let': return gAny(this.range.map(e => gAnd(this.is(f[2], e, env), this.formula(f[3], { ...env, [f[1]]: e }))));
      default: throw new Error('cannot ground ' + f[0]);
    }
  }

  // The tree saying that term t has the value e.
  is(t, e, env) {
    if (t[0] === 'var') return env[t[1]] === e;
    if (t[0] === 'const') {
      this.consts.add(t[1]);
      return ['atom', `C|${t[1]}|${e}`];
    }
    this.funcs.set(t[1], t[2].length);
    return gAny(this.tuples(t[2], env).map(([g, tup]) => gAnd(g, ['atom', `F|${t[1]}|${tup}|${e}`])));
  }

  // [tree, 'e1,e2'] for every tuple of values the terms can take.
  tuples(terms, env) {
    let out = [[true, []]];
    for (const t of terms) {
      out = out.flatMap(([g, tup]) => this.range.map(e => [gAnd(g, this.is(t, e, env)), [...tup, e]]))
        .filter(([g]) => g !== false);
    }
    return out.map(([g, tup]) => [g, tup.join(',')]);
  }

  // Each constant and each function value is exactly one element. The first
  // constant is element 0: elements are interchangeable, so this loses no model.
  constraints() {
    const one = atoms => [gAny(atoms), ...atoms.flatMap((a, i) => atoms.slice(i + 1).map(b => ['not', ['and', a, b]]))];
    const out = [...this.consts].flatMap(c => one(this.range.map(e => ['atom', `C|${c}|${e}`])));
    if (this.consts.size) out.push(['atom', `C|${[...this.consts][0]}|0`]);
    for (const [fn, k] of this.funcs) {
      for (const tup of allTuples(this.range, k)) {
        out.push(...one(this.range.map(e => ['atom', `F|${fn}|${tup}|${e}`])));
      }
    }
    return out;
  }
}

// Every tuple of k elements, as 'e1,e2' (for the function tables).
function allTuples(range, k) {
  let out = [[]];
  for (let i = 0; i < k; i++) out = out.flatMap(tup => range.map(e => [...tup, e]));
  return out.map(tup => tup.join(','));
}

// The model read off a SAT assignment: {size, consts, funcs, holds: Set of ground atoms}.
function readModel(n, cs, val) {
  const on = new Set([...cs.ids].filter(([, v]) => val[v] > 0).map(([name]) => name));
  const consts = {}, funcs = {}, holds = new Set();
  for (const a of on) {
    const parts = a.split('|');
    if (parts[0] === 'C') consts[parts[1]] = +parts[2];
    else if (parts[0] === 'F') funcs[`${parts[1]}|${parts[2]}`] = +parts[3];
    else holds.add(a);
  }
  return { size: n, consts, funcs, holds };
}

// The value of a term in a model.
function valueIn(m, t, env) {
  if (t[0] === 'var') return env[t[1]];
  if (t[0] === 'const') return m.consts[t[1]] ?? 0;
  return m.funcs[`${t[1]}|${t[2].map(a => valueIn(m, a, env)).join(',')}`] ?? 0;
}

// Does f hold in the model? An independent check of what the SAT solver found.
function holdsIn(m, f, env = {}) {
  const h = x => holdsIn(m, x, env), every = [...Array(m.size).keys()];
  const at = (v, e) => ({ ...env, [v]: e });
  switch (f[0]) {
    case 'atom': return m.holds.has('A|' + f[1]);
    case 'pred': return m.holds.has(`P|${f[1]}|${f[2].map(t => valueIn(m, t, env)).join(',')}`);
    case 'eq': return valueIn(m, f[1], env) === valueIn(m, f[2], env);
    case 'not': return !h(f[1]);
    case 'and': return h(f[1]) && h(f[2]);
    case 'or': return h(f[1]) || h(f[2]);
    case 'imp': return !h(f[1]) || h(f[2]);
    case 'iff': return h(f[1]) === h(f[2]);
    case 'forall': return every.every(e => holdsIn(m, f[2], at(f[1], e)));
    case 'exists': return every.some(e => holdsIn(m, f[2], at(f[1], e)));
    default: return holdsIn(m, f[3], at(f[1], valueIn(m, f[2], env)));  // let
  }
}

// The sentences grounded over n things and solved: {cs, val}, or null when no model
// has n things. Throws 'timeout' past the deadline.
function solveAt(sentences, n, deadline) {
  const g = new Grounding(n, deadline), trees = sentences.map(f => g.formula(f, {}));
  if (trees.includes(false)) return null;
  const cs = new Clauses();
  [...trees.filter(t => t !== true), ...g.constraints()].forEach(t => cs.assert(t));
  const val = solve(cs.list, cs.n, deadline);
  return val ? { cs, val } : null;
}

// A model of every sentence with at most max things, smallest first.
// {model} if found; else {reached}: every size up to reached has no model
// (less than max if the time ran out).
function findModel(sentences, max = MAX_THINGS, deadline = Date.now() + SEARCH_MS) {
  for (let n = 1; n <= max; n++) {
    let found;
    try { found = solveAt(sentences, n, deadline); } catch (e) {
      if (e.message === 'timeout' || e instanceof RangeError) return { reached: n - 1 };
      throw e;
    }
    if (!found) continue;
    const model = readModel(n, found.cs, found.val);
    if (!sentences.every(f => holdsIn(model, f))) throw new Error('grounding error: the model fails a sentence');
    return { model };
  }
  return { reached: max };
}

// Is the goal a consequence of the premises (sentences, already lifted)?
// {countermodel}: definitively not. {reached}: no countermodel up to that size; not proved.
function countermodel(premises, goal, max, deadline) {
  const r = findModel([...premises, ['not', goal]], max, deadline);
  return r.model ? { countermodel: r.model } : r;
}

// ---- The model in words ----

const thingName = e => `thing ${e + 1}`;

// A kind as words: 'a person'.
const kindWord = k => FOL.preds[k][1].replace(/^\{0\} is /, '');

// The kinds (agent, act, world, …) an element falls under, as words: ['an agent', 'a person'].
function kindWords(m, e) {
  return FOL.kinds.filter(k => m.holds.has(`P|${k}|${e}`)).map(kindWord);
}

// ---- Things of several kinds ----

// The postulates over kinds only (exported and the visitor's): they say which kinds exclude or include others.
function sortPostulates() {
  return allPostulates().filter(r => { const n = folSymbols(r.f); return n.length && n.every(k => FOL.kinds.includes(k)); }).map(r => r.f);
}

const KIND_CACHE = new Map();

// Can one thing be (true) or not be (false) each of the kinds, by the postulates over kinds? list: [[kind, true | false]].
function kindsPossible(list) {
  const key = JSON.stringify([list, concepts.posts]);
  if (!KIND_CACHE.has(key)) {
    const x = ['var', 'x'], is = ([k, yes]) => yes ? ['pred', k, [x]] : ['not', ['pred', k, [x]]];
    const body = list.map(is).reduce((a, b) => ['and', a, b]);
    KIND_CACHE.set(key, Boolean(findModel([...sortPostulates(), ['exists', 'x', body]], 1).model));
  }
  return KIND_CACHE.get(key);
}

// The kinds of element e, less each kind that a postulate makes include another of them (an act is an event: event goes).
function ownKinds(m, e) {
  const ks = FOL.kinds.filter(k => m.holds.has(`P|${k}|${e}`)), within = (a, b) => !kindsPossible([[a, true], [b, false]]);
  return ks.filter(k => !ks.some(j => j !== k && within(j, k) && !within(k, j)));
}

// A note when one thing of the example falls under two or more kinds that no postulate orders.
// Kinds a postulate makes disjoint cannot meet in a model of the postulates; if they do, the note says so.
function kindsNote(m) {
  for (let e = 0; e < m.size; e++) {
    const ks = ownKinds(m, e);
    if (ks.length < 2) continue;
    const w = ks.map(k => `«${kindWord(k)}»`);
    const all = ks.length === 2 ? `both ${w[0]} and ${w[1]}` : `${w.slice(0, -1).join(', ')} and ${w.at(-1)} at once`;
    const apart = ks.some((a, i) => ks.slice(i + 1).some(b => !kindsPossible([[a, true], [b, true]])));
    return apart ? `In this example one thing is ${all}. A meaning postulate rules that out, so the example is faulty.`
      : `In this example one thing is ${all}; check whether the meaning postulates should keep them apart.`;
  }
  return '';
}

// "thing 1 (an agent, a person)", or "thing 1" when it falls under no kind.
function thingLabel(m, e) {
  const kinds = kindWords(m, e);
  return kinds.length ? `${thingName(e)} (${kinds.join(', ')})` : thingName(e);
}

// Plain lines: the things, then the constants, function values and true facts
// whose names are in focus (a Set of predicate, function, constant and atom names).
// Facts follow the order of focus (the statement's own names come first in it).
// Returns [lines, number of facts about other names].
function modelLines(m, focus) {
  const things = [...Array(m.size).keys()].map(e => thingLabel(m, e)).join(', ');
  const lines = [`${m.size} thing${m.size > 1 ? 's' : ''}: ${things}.`], seen = name => !focus || focus.has(name);
  const order = focus ? [...focus] : [], rank = a => order.indexOf(a.split('|')[1]);
  const consts = Object.entries(m.consts), funcs = Object.entries(m.funcs), facts = [...m.holds].sort().sort((a, b) => rank(a) - rank(b));
  for (const [c, e] of consts.filter(([c]) => seen(c))) lines.push(`${constLabel(c)} is ${thingName(e)}.`);
  for (const [key, e] of funcs.filter(([key]) => seen(key.split('|')[0]))) {
    const [fn, tup] = key.split('|'), args = tup.split(',').map(x => thingName(+x));
    lines.push(`${fillTemplate(FOL.funcs[fn]?.[1] ?? fn + '({0})', args)} is ${thingName(e)}.`);
  }
  for (const a of facts.filter(a => seen(a.split('|')[1]))) lines.push(factLine(a) + '.');
  return [lines, consts.length + funcs.length + facts.length + 1 - lines.length];
}

// Predicate, function, constant and atom names of a tree.
function folNames(f) {
  const consts = t => t[0] === 'const' ? [t[1]] : t[0] === 'fn' ? t[2].flatMap(consts) : [];
  const terms = n => n[0] === 'pred' ? n[2] : n[0] === 'eq' ? [n[1], n[2]] : n[0] === 'let' ? [n[2]] : [];
  return new Set([...folSymbols(f), ...folNodes(f).flatMap(terms).flatMap(consts), ...folAtoms(f)]);
}

// The names in focus for a statement: those of the tree as written (with the base notions
// of its contested concepts and visitor definitions) first, then those of its lifted form.
const focusOf = (tree, lifted) => new Set([...ownSymbols(tree), ...folNames(tree), ...folNames(lifted)]);

function factLine(a) {
  const [kind, name, tup] = a.split('|');
  if (kind === 'A') return `«${concepts.text(name) ?? name}» is true`;
  const args = tup ? tup.split(',').map(x => thingName(+x)) : [];
  return FOL.preds[name] ? fillTemplate(FOL.preds[name][1], args) : `${name}(${args.join(', ')})`;
}

// The model in words, about the names of the statement first. Facts about the other
// notions (those the meaning postulates or other claims bring in) stay in a fold.
// A thing of several kinds gets a note first (kindsNote).
function modelHTML(m, focus, limit = 40) {
  const [lines, other] = modelLines(m, focus), more = lines.length - limit, note = kindsNote(m);
  const rest = other ? modelLines(m, null)[0].filter(l => !lines.includes(l)) : [];
  const fold = rest.length ? `<details><summary class="muted">${countText(rest.length, 'more fact', 'more facts')} about other notions, from the meaning postulates or other debates</summary>
    <div class="muted">${rest.slice(0, limit).map(esc).join('<br>')}${rest.length > limit ? `<br>… ${rest.length - limit} more` : ''}</div></details>` : '';
  return `<div class="model">${note ? `<div class="alert soft kinds-note">${esc(note)}</div>` : ''}${lines.slice(0, limit).map(esc).join('<br>')}${more > 0 ? `<br>… ${more} more facts` : ''}
    ${fold}<div class="muted">Every other fact is false.</div></div>`;
}

// ---- Why a counterexample is one ----

// A shown tree (definitions from My concepts kept) lifted to base notions, to evaluate in a model.
function shownLift(f, c) {
  const defTree = id => folLift(c.tree(c.def(id).tokens, id).tree);
  switch (f[0]) {
    case 'atom': {
      const id = c.def(f[1]) ? f[1] : c.atom(f[1])?.def;
      return id ? defTree(id) : folLift(f);
    }
    case 'pred': {  // a visitor definition: its places follow its variables in alphabetical order
      if (!c.def(f[1])) return f;
      const body = defTree(f[1]);
      return letAll(freeVars(body).sort(), f[2], body);
    }
    case 'use': case 'eq': return folLift(f);
    case 'forall': case 'exists': return [f[0], f[1], shownLift(f[2], c)];
    case 'let': return [f[0], f[1], f[2], shownLift(f[3], c)];
    default: return [f[0], ...f.slice(1).map(g => shownLift(g, c))];
  }
}

// Where goal (a shown tree) fails in model m: {vars: [[v, element]], env, fails: [trees], holds: [trees]}.
// The outer «every» variables get the element that makes the rest false. fails empty with
// holds: a «not both» whose parts all hold. An outer «some» fails as a whole.
function failingPart(m, goal, c) {
  const env = {}, vars = [], at = (f, e = env) => holdsIn(m, shownLift(f, c), e);
  let g = goal;
  while (g[0] === 'forall') {
    const v = g[1], body = g[2], e = [...Array(m.size).keys()].find(x => !at(body, { ...env, [v]: x }));
    if (e === undefined) return null;  // the goal holds here: nothing to point to
    env[v] = e;
    vars.push([v, e]);
    g = body;
  }
  const parts = (f, op) => chainOf(f, op);
  if (g[0] === 'imp') return { vars, env, holds: parts(g[1], 'and'), fails: parts(g[2], 'and').filter(f => !at(f)).slice(0, 1) };
  if (g[0] === 'and') return { vars, env, holds: parts(g, 'and').filter(f => at(f)), fails: parts(g, 'and').filter(f => !at(f)).slice(0, 1) };
  if (g[0] === 'not' && g[1][0] !== 'eq') return { vars, env, holds: parts(g[1], 'and'), fails: [] };
  return { vars, env, holds: [], fails: [g] };
}

// The counterexample in words: what the variables and names stand for, and the part that fails.
function failureHTML(m, goal, c) {
  const r = failingPart(m, goal, c), q = f => { const t = folEnglish(f); return t.includes('«') ? `“${esc(t)}”` : `«${esc(t)}»`; };
  if (!r) return '';
  const names = [...folNames(goal)].filter(n => Object.hasOwn(m.consts, n));
  const map = [...r.vars.map(([v, e]) => `${esc(v)} = ${esc(thingLabel(m, e))}`),
    ...names.map(n => `${esc(constLabel(n))} = ${esc(thingLabel(m, m.consts[n]))}`)];
  const held = r.holds.map(q), list = held.length > 1 ? `${held.slice(0, -1).join(', ')} and ${held.at(-1)}` : held[0];
  const why = !r.fails.length ? `Here ${list} ${held.length === 2 ? 'both hold' : held.length > 2 ? 'all hold' : 'holds'}.`
    : held.length ? `Here ${q(r.fails[0])} is false while ${list} ${held.length > 1 ? 'hold' : 'holds'}.`
    : `Here ${q(r.fails[0])} is false.`;
  return `<div class="why-fails">${map.length ? `<div>${map.join('. ')}.</div>` : ''}<div>${why}</div></div>`;
}

// ---- Small steps, so that long searches do not freeze the page ----

// Runs a generator of steps to its end; returns its return value (the synchronous path).
function drain(gen) {
  for (;;) {
    const r = gen.next();
    if (r.done) return r.value;
  }
}

// Hard caps on the wall time of a whole page of searches.
const ANALYSIS_CAP_MS = 20000;  // a builder analysis
const MATRIX_CAP_MS = 30000;    // a definition against the contested concepts

// A run of steps that gives the browser control between steps. stop() ends it after the
// current step; so does the cap (wall time in ms, capped is then true). done is true
// when the steps ran out.
class Chunked {
  constructor(capMs = Infinity) { Object.assign(this, { stopped: false, done: false, capped: false, capMs }); }

  stop() { this.stopped = true; }

  // onStep(value) after each value the generator yields; then a pause.
  async run(gen, onStep) {
    const end = Date.now() + this.capMs;
    for (let r = gen.next(); !r.done; r = gen.next()) {
      onStep(r.value);
      await new Promise(res => setTimeout(res, 0));
      if (this.stopped) return;
      if (Date.now() > end) { this.capped = true; return; }
    }
    this.done = true;
  }
}

// ---- The engine for first-order statements ----

// Every meaning postulate: the exported ones, then the visitor's (My postulates). [{p: row, f: tree}]
const allPostulates = () => [...FOL.postulates.map(p => ({ p, f: folCached(p[1]) })), ...concepts.postulateRows()];

// Base notions and atoms of a tree, for linking postulates.
const linkNames = f => [...folSymbols(f), ...folAtoms(f)];

// Meaning postulates linked to the formulas by shared base notions (or atoms), closed
// under the same link (as mcp_server.background). [{p: row, f: tree}]
function linkedPostulates(formulas) {
  const syms = new Set(formulas.flatMap(linkNames)), chosen = [];
  let rest = allPostulates().map(r => ({ ...r, used: linkNames(r.f) }));
  for (let grew = true; grew;) {
    const hits = rest.filter(r => r.used.some(n => syms.has(n)));
    rest = rest.filter(r => !hits.includes(r));
    hits.forEach(r => { chosen.push(r); r.used.forEach(n => syms.add(n)); });
    grew = hits.length > 0;
  }
  return chosen;
}

// The premises from meaning postulates: every postulate of the visitor (My postulates) always,
// and the exported ones linked to the formulas or to the visitor's postulates. [{p: row, f: tree}]
function relevantPostulates(formulas) {
  const mine = concepts.postulateRows();
  return [...linkedPostulates([...formulas, ...mine.map(r => r.f)]).filter(r => !r.p.visitor), ...mine];
}

// The atoms whose debates hold the claims an analysis checks, in three sets, nearest first:
// the atoms S names; atoms whose definitions use a base notion of S (S lifted, so also the
// notions inside the definitions of its atoms); atoms whose definitions use a kind S uses.
function candidateAtoms(sTree, lifted) {
  const notions = [...new Set([...ownSymbols(sTree), ...folSymbols(lifted)])];
  const via = list => new Set(list.flatMap(n => notionUses()[n]?.atoms ?? []));
  return [new Set(folAtoms(sTree)), via(notions.filter(n => !FOL.kinds.includes(n))),
    via(notions.filter(n => FOL.kinds.includes(n)))];
}

// What a closed first-order statement S does, within the bound. Premises:
// the meaning postulates; with the route, also the accepted claims and link
// statements linked to S by atoms or by base notions S names (not kinds).
class FolAnalysis {
  constructor(sTree, route, useRoute, links = []) {
    this.s = folLift(sTree);
    this.trees = { ...route.trees, ...Object.fromEntries(links.map(l => [l.id, l.tree])) };
    const own = new Set(ownSymbols(sTree).filter(n => !FOL.kinds.includes(n)));
    const pool = [...(useRoute ? route.accepted : []), ...links.map(l => l.id)];
    const byAtoms = linkedClaims(folAtoms(sTree), pool, this.trees).claims;
    this.base = [...new Set([...byAtoms, ...pool.filter(c => folSymbols(this.lifted(c)).some(n => own.has(n)))])];
    this.atomSets = candidateAtoms(sTree, this.s);
    this.focus = focusOf(sTree, this.s);
  }

  lifted(id) { return folLift(this.trees[id]); }

  postulates(extra = []) { return relevantPostulates([this.s, ...this.base.map(c => this.lifted(c)), ...extra]); }

  consistency() { return this.modelOrRefutation(postulatePremises([this.s])); }

  // A model of S with the premises ([{f, origin}]): {model}; else a proof that S contradicts
  // them ({proof, reached}); else {reached} (no model up to that size, no proof found).
  modelOrRefutation(premises) {
    const r = findModel([this.s, ...premises.map(p => p.f)]);
    if (r.model) return r;
    const p = prove(premises, ['not', this.s]);
    if (!p.proof) return r;
    return { ...r, proof: p.proof.map(st => st.origin?.kind === 'goal' ? { ...st, origin: { kind: 'statement' } } : st) };
  }

  // True by logic and the meaning postulates? {proof}, {countermodel} or {reached} (prover.js decide).
  validity() { return decide(postulatePremises([this.s]), this.s); }

  withRoute() {
    if (!this.base.length) return null;
    return this.modelOrRefutation(this.premises([], false));
  }

  // Premises for the prover: S (unless withS is false), the base, and the postulates
  // that share base notions with them and the extra formulas.
  premises(extra = [], withS = true) {
    const own = withS ? [{ f: this.s, origin: { kind: 'statement' } }] : [];
    const base = this.base.map(c => ({ f: this.lifted(c), origin: { kind: 'claim', id: c } }));
    return [...own, ...base, ...this.postulates(extra).map(r => ({ f: r.f, origin: { kind: 'postulate', p: r.p } }))];
  }

  // Atlas claims that S (with the base) proves, rules out, or (no counterexample up to the
  // bound, no proof) may prove or rule out. Items {claim, proof?}; no proof: bounded only.
  // byDefault: proved conditionals whose condition S refutes ({claim, proof, condition}).
  // unsettled: claims with neither result. Stops at the time budget; checked counts the claims done.
  effects(budgetMs) { return drain(this.effectSteps(budgetMs)); }

  // effects, one claim at a time: yields the result so far before the first claim and after
  // each one; returns it at the end. The budget counts only the time spent in the steps.
  *effectSteps(budgetMs = 6000) {
    const out = { follows: [], rulesOut: [], byDefault: [], checked: 0, unsettled: 0 };
    const candidates = [...new Set(this.atomSets.flatMap(candidateClaims))].filter(c => !this.base.includes(c));
    out.total = candidates.length;
    let spent = 0;
    yield out;
    for (const c of candidates) {
      const start = Date.now();
      if (spent > budgetMs) break;
      this.effectOf(c, start + budgetMs - spent, out);
      out.checked++;
      spent += Date.now() - start;
      yield out;
    }
    return out;
  }

  // Adds what S does to atlas claim c to out (see effects); end: the deadline for its searches.
  effectOf(c, end, out) {
    const goal = this.lifted(c), yes = this.needsS(goal, end), no = this.needsS(['not', goal], end);
    const vacuous = yes?.proof && this.failedCondition(goal, end);
    if (vacuous) out.byDefault.push({ claim: c, ...vacuous });
    else if (yes) out.follows.push({ claim: c, ...yes });
    if (no) out.rulesOut.push({ claim: c, ...no });
    if (!yes && !no) out.unsettled++;
  }

  // S with the base gives goal, and the base alone does not: {proof} (proved) or
  // {} (no counterexample up to the bound, no proof); else null.
  needsS(goal, end) {
    const ms = Math.max(50, Math.min(EFFECT_MS, end - Date.now()));
    const r = decide(this.premises([goal]), goal, ms);
    if (r.countermodel || (!r.proof && r.reached < MAX_THINGS)) return null;
    const base = this.premises([goal], false).map(p => p.f);
    if (!countermodel(base, goal, MAX_THINGS, Date.now() + Math.min(SEARCH_MS, ms)).countermodel) return null;
    return r.proof ? { proof: r.proof } : {};
  }

  // A conditional goal ("every x: if A then B") true only because its condition fails:
  // {proof, condition} when the premises prove "no x: A" and do not prove "every x: B"; else null.
  failedCondition(goal, end) {
    const vars = [];
    let body = goal;
    while (body[0] === 'forall') { vars.push(body[1]); body = body[2]; }
    if (body[0] !== 'imp') return null;
    const all = f => vars.reduceRight((g, v) => ['forall', v, g], f), ms = Math.max(50, Math.min(EFFECT_MS, end - Date.now()));
    const fails = prove(this.premises([goal]), all(['not', body[1]]), ms);
    if (!fails.proof || prove(this.premises([goal]), all(body[2]), ms).proof) return null;
    return { proof: fails.proof, condition: body[1] };
  }
}
