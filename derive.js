// Step-by-step derivations (view B). Given the support set of a result,
// chain simple rules over literals: premises, modus ponens, modus tollens,
// disjunctive syllogism, "not both". If the rules stall, the last step
// cites the engine's truth-table check, so every derivation ends correctly.

// [[atom, value], ...] if the tree is a literal or a conjunction of literals, else null.
function literals(t) {
  if (t[0] === 'atom') return [[t[1], true]];
  if (t[0] === 'not' && t[1][0] === 'atom') return [[t[1][1], false]];
  if (t[0] === 'and') {
    const a = literals(t[1]), b = literals(t[2]);
    return a && b ? [...a, ...b] : null;
  }
  return null;
}

// Disjuncts of an 'or' chain, or conjuncts under a 'not and'.
const chain = (t, op) => t[0] === op ? [...chain(t[1], op), ...chain(t[2], op)] : [t];

class Derivation {
  constructor(support, treeOf) {
    this.steps = [];
    this.known = new Map();  // "atom=value" → step number
    this.rules = support.map(id => ({ id, tree: treeOf(id) }));
    for (const r of this.rules) {
      r.step = this.add({ tree: r.tree, why: 'premise', id: r.id, from: [] });
      const lits = literals(r.tree) || [];
      if (lits.length === 1) this.known.set(`${lits[0][0]}=${lits[0][1]}`, r.step);
      else lits.forEach(([a, v]) => this.learn(a, v, 'and-elimination', [r.step]));
    }
  }

  add(step) { this.steps.push(step); return this.steps.length; }

  has(a, v) { return this.known.get(`${a}=${v}`); }

  learn(a, v, why, from) {
    if (this.has(a, v)) return false;
    const n = this.add({ tree: atomTree(a, v), why, from });
    this.known.set(`${a}=${v}`, n);
    return true;
  }

  // Each step number a list of literals rests on, or null if one is unknown.
  allKnown(lits) {
    const ns = lits.map(([a, v]) => this.has(a, v));
    return ns.every(Boolean) ? ns : null;
  }

  fire(r) {
    const t = r.tree;
    if (t[0] === 'imp') return this.fireImplies(r, literals(t[1]), literals(t[2]));
    if (t[0] === 'or') return this.fireOr(r, chain(t, 'or').map(literals));
    if (t[0] === 'not' && t[1][0] === 'and') return this.fireNotBoth(r, chain(t[1], 'and').map(literals));
    return false;
  }

  fireImplies(r, ante, cons) {
    let grew = false;
    const ok = ante && this.allKnown(ante);
    if (ok && cons && cons.length === 1) grew = this.learn(cons[0][0], cons[0][1], 'modus ponens', [r.step, ...ok]);
    if (ok && cons && cons.length > 1 && !this.allKnown(cons)) {
      const both = this.add({ tree: r.tree[2], why: 'modus ponens', from: [r.step, ...ok] });
      cons.forEach(([a, v]) => this.learn(a, v, 'and-elimination', [both]));
      grew = true;
    }
    if (ante && cons && cons.length === 1) grew = this.tollens(r, ante, cons[0]) || grew;
    return grew;
  }

  // A1 ∧ … ∧ An → B with B false and all Ai but one true: that one is false.
  tollens(r, ante, [b, w]) {
    const neg = this.has(b, !w), open = ante.filter(([a, v]) => !this.has(a, v));
    if (!neg || open.length !== 1) return false;
    const from = ante.filter(l => l !== open[0]).map(([a, v]) => this.has(a, v));
    return this.learn(open[0][0], !open[0][1], 'modus tollens', [r.step, neg, ...from]);
  }

  fireOr(r, parts) {
    if (parts.some(p => !p || p.length !== 1)) return false;
    const open = parts.filter(([[a, v]]) => !this.has(a, !v));
    if (open.length !== 1) return false;
    const from = parts.filter(p => p !== open[0]).map(([[a, v]]) => this.has(a, !v));
    return this.learn(open[0][0][0], open[0][0][1], 'disjunctive syllogism', [r.step, ...from]);
  }

  fireNotBoth(r, parts) {
    if (parts.some(p => !p || p.length !== 1)) return false;
    const open = parts.filter(([[a, v]]) => !this.has(a, v));
    if (open.length !== 1) return false;
    const from = parts.filter(p => p !== open[0]).map(([[a, v]]) => this.has(a, v));
    return this.learn(open[0][0][0], !open[0][0][1], 'not both', [r.step, ...from]);
  }

  run(target) {
    for (let grew = true; grew;) {
      grew = false;
      for (const r of this.rules) grew = this.fire(r) || grew;
    }
    const lits = literals(target), done = lits && this.allKnown(lits);
    if (done && lits.length === 1) return this.needed(done[0]);
    return this.needed(this.add({ tree: target, why: done ? 'together' : 'truth-table check of the premises', from: done || [] }));
  }

  // The premises and the steps that step `last` rests on, renumbered; `last` ends the list.
  needed(last) {
    const keep = new Set(this.rules.map(r => r.step)), visit = n => { if (!keep.has(n) || n === last) { keep.add(n); this.steps[n - 1].from.forEach(visit); } };
    visit(last);
    const order = [...keep].filter(n => n !== last).sort((a, b) => a - b).concat(last), num = new Map(order.map((n, i) => [n, i + 1]));
    return order.map(n => ({ ...this.steps[n - 1], from: this.steps[n - 1].from.map(k => num.get(k)) }));
  }
}

function derive(support, treeOf, target) {
  return new Derivation(support, treeOf).run(target);
}

// ---- Why answers clash: a derivation that ends in a claim and its opposite ----

// A held answer in the forms the rules read: no double negation; a rejected if-claim as its parts
// (the "if" part holds, the "then" part fails); a rejected "or" as each part false.
function plainPremise(t) {
  if (t[0] !== 'not') return t;
  const u = t[1];
  if (u[0] === 'not') return plainPremise(u[1]);
  if (u[0] === 'imp') return ['and', u[1], plainPremise(['not', u[2]])];
  if (u[0] === 'or') return ['and', plainPremise(['not', u[1]]), plainPremise(['not', u[2]])];
  return t;
}

// The steps that step n rests on, n last, each once: first the derived ones, then the premises
// (so a rule stands next to its result). A part taken from a step stands for that step.
function stepOrder(d, n, out = []) {
  const s = d.steps[n - 1], premise = k => d.steps[k - 1].why === 'premise';
  if (s.why === 'and-elimination') return stepOrder(d, s.from[0], out);
  [...s.from.filter(k => !premise(k)), ...s.from.filter(premise)].forEach(k => stepOrder(d, k, out));
  if (!out.includes(n)) out.push(n);
  return out;
}

// Why the premises (held trees) cannot all hold: {steps, pair} or null when the rules stall.
// steps: [{premise (index into trees) | tree, from: [step numbers]}], numbered from 1 in order;
// pair: the two step numbers that say a statement and its opposite (the last step is one of them).
// Of all such pairs, the one with the fewest steps; a premise side comes last ("But …").
function clashDerivation(trees) {
  const d = new Derivation(trees.map((_, i) => i), i => plainPremise(trees[i]));
  for (let grew = true; grew;) {
    grew = false;
    for (const r of d.rules) grew = d.fire(r) || grew;
  }
  const pairs = [...d.known].filter(([k]) => k.endsWith('=true')).map(([k, n]) => [n, d.known.get(k.replace(/=true$/, '=false'))])
    .filter(([, m]) => m).map(p => d.steps[p[0] - 1].why === 'premise' ? [p[1], p[0]] : p);
  if (!pairs.length) return null;
  const orders = pairs.map(([a, b]) => [stepOrder(d, b, stepOrder(d, a)), a, b]);
  const [order, a, b] = orders.reduce((x, y) => y[0].length < x[0].length ? y : x);
  const num = n => order.indexOf(stepOrder(d, n).pop()) + 1;
  const steps = order.map(n => {
    const s = d.steps[n - 1];
    return s.why === 'premise' ? { premise: s.id, from: [] } : { tree: s.tree, from: [...new Set(s.from.map(num))].sort((x, y) => x - y) };
  });
  return { steps, pair: [num(a), num(b)] };
}
