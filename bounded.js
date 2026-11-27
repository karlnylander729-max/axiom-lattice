// Bounded model search for first-order statements. Z3 does not run in the
// browser, so this is weaker than the engine: it grounds the sentences over
// the domains {0, ..., n-1} for n = 1, ..., MAX_THINGS and asks the SAT solver
// (sat.js) for a model. A model found is a real model (checked again by
// holdsIn), so a countermodel is definitive. No model up to the bound proves
// nothing: a proof needs the engine (agent interface or command line).
// Ground atoms: 'P|name|e1,e2' (a predicate), 'C|c|e' (constant c is e),
// 'F|f|e1,e2|e' (f of e1, e2 is e), 'A|id' (an atom without a definition).

const MAX_THINGS = 3;
const SEARCH_MS = 1500;  // per search

// Formulas over true / false / trees, simplified as they are built.
const gNot = a => a === true ? false : a === false ? true : ['not', a];
const gAnd = (a, b) => a === false || b === false ? false : a === true ? b : b === true ? a : ['and', a, b];
const gOr = (a, b) => a === true || b === true ? true : a === false ? b : b === false ? a : ['or', a, b];
const gAll = list => list.reduce(gAnd, true);
const gAny = list => list.reduce(gOr, false);

class Grounding {
  constructor(n) {
    this.range = [...Array(n).keys()];
    this.consts = new Set();
    this.funcs = new Map();
  }

  // true, false or a propositional tree equivalent to f under env {var: element}.
  formula(f, env) {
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

// A model of every sentence with at most max things, smallest first.
// {model} if found; else {reached}: every size up to reached has no model
// (less than max if the time ran out).
function findModel(sentences, max = MAX_THINGS, deadline = Date.now() + SEARCH_MS) {
  for (let n = 1; n <= max; n++) {
    const g = new Grounding(n), trees = sentences.map(f => g.formula(f, {}));
    if (trees.includes(false)) continue;
    const cs = new Clauses();
    [...trees.filter(t => t !== true), ...g.constraints()].forEach(t => cs.assert(t));
    let val;
    try { val = solve(cs.list, cs.n, deadline); } catch (e) {
      if (e.message === 'timeout' || e instanceof RangeError) return { reached: n - 1 };
      throw e;
    }
    if (!val) continue;
    const model = readModel(n, cs, val);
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

// Plain lines: the things, then the constants, function values and true facts
// whose names are in focus (a Set of predicate, function and constant names).
// Returns [lines, number of facts about other names].
function modelLines(m, focus) {
  const things = [...Array(m.size).keys()].map(thingName).join(', ');
  const lines = [`${m.size} thing${m.size > 1 ? 's' : ''}: ${things}.`], seen = name => !focus || focus.has(name);
  const consts = Object.entries(m.consts), funcs = Object.entries(m.funcs), facts = [...m.holds].sort();
  for (const [c, e] of consts.filter(([c]) => seen(c))) lines.push(`${c.replace(/_/g, ' ')} is ${thingName(e)}.`);
  for (const [key, e] of funcs.filter(([key]) => seen(key.split('|')[0]))) {
    const [fn, tup] = key.split('|'), args = tup.split(',').map(x => thingName(+x));
    lines.push(`${fillTemplate(FOL.funcs[fn]?.[1] ?? fn + '({0})', args)} is ${thingName(e)}.`);
  }
  for (const a of facts.filter(a => a[0] === 'A' || seen(a.split('|')[1]))) lines.push(factLine(a) + '.');
  return [lines, consts.length + funcs.length + facts.length + 1 - lines.length];
}

// Predicate, function and constant names of a tree.
function folNames(f) {
  const consts = t => t[0] === 'const' ? [t[1]] : t[0] === 'fn' ? t[2].flatMap(consts) : [];
  const terms = n => n[0] === 'pred' ? n[2] : n[0] === 'eq' ? [n[1], n[2]] : n[0] === 'let' ? [n[2]] : [];
  return new Set([...folSymbols(f), ...folNodes(f).flatMap(terms).flatMap(consts)]);
}

function factLine(a) {
  const [kind, name, tup] = a.split('|');
  if (kind === 'A') return `«${concepts.text(name) ?? name}» is true`;
  const args = tup ? tup.split(',').map(x => thingName(+x)) : [];
  return FOL.preds[name] ? fillTemplate(FOL.preds[name][1], args) : `${name}(${args.join(', ')})`;
}

// The model in words, about the names of the statement first.
function modelHTML(m, focus, limit = 40) {
  const [lines, other] = modelLines(m, focus), more = lines.length - limit;
  const rest = other ? `<div class="muted">${other} more facts about notions the meaning postulates bring in.</div>` : '';
  return `<div class="model">${lines.slice(0, limit).map(esc).join('<br>')}${more > 0 ? `<br>… ${more} more facts` : ''}
    ${rest}<div class="muted">Every other fact is false.</div></div>`;
}

// ---- The engine for first-order statements ----

// Meaning postulates linked to the formulas by shared base notions, closed
// under the same link (as mcp_server.background). [{p: exported row, f: tree}]
function relevantPostulates(formulas) {
  const syms = new Set(formulas.flatMap(folSymbols)), chosen = [];
  let rest = FOL.postulates.map(p => ({ p, f: folCached(p[1]) })).map(r => ({ ...r, used: folSymbols(r.f) }));
  for (let grew = true; grew;) {
    const hits = rest.filter(r => r.used.some(n => syms.has(n)));
    rest = rest.filter(r => !hits.includes(r));
    hits.forEach(r => { chosen.push(r); r.used.forEach(n => syms.add(n)); });
    grew = hits.length > 0;
  }
  return chosen;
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
    this.atoms = new Set([...folAtoms(sTree), ...[...own].flatMap(n => notionUses()[n]?.atoms ?? [])]);
  }

  lifted(id) { return folLift(this.trees[id]); }

  postulates(extra = []) { return relevantPostulates([this.s, ...this.base.map(c => this.lifted(c)), ...extra]); }

  consistency() { return findModel([this.s, ...relevantPostulates([this.s]).map(r => r.f)]); }

  validity() { return countermodel(relevantPostulates([this.s]).map(r => r.f), this.s); }

  withRoute() {
    if (!this.base.length) return null;
    return findModel([this.s, ...this.base.map(c => this.lifted(c)), ...this.postulates().map(r => r.f)]);
  }

  // Atlas claims with no countermodel up to the bound, that need S for it.
  // Stops at the deadline; checked counts the claims done.
  effects(budgetMs = 4000) {
    const end = Date.now() + budgetMs, out = { follows: [], rulesOut: [], checked: 0 };
    const candidates = candidateClaims(this.atoms).filter(c => !this.base.includes(c));
    out.total = candidates.length;
    for (const c of candidates) {
      if (Date.now() > end) break;
      const goal = this.lifted(c);
      if (this.needsS(goal, end)) out.follows.push(c);
      if (this.needsS(['not', goal], end)) out.rulesOut.push(c);
      out.checked++;
    }
    return out;
  }

  // No countermodel to S + base ⊨ goal up to the bound, but one to base ⊨ goal.
  needsS(goal, end) {
    const base = this.base.map(c => this.lifted(c)), post = this.postulates([goal]).map(r => r.f);
    const deadline = Math.min(end, Date.now() + SEARCH_MS);
    const r = countermodel([this.s, ...base, ...post], goal, MAX_THINGS, deadline);
    return !r.countermodel && r.reached === MAX_THINGS && !!countermodel([...base, ...post], goal, MAX_THINGS, deadline).countermodel;
  }
}
