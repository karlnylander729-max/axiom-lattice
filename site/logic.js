// Logic of a route through the atlas: formulas, conflicts, entailment, positions.
// Coherence uses SAT (sat.js) and linkedClaims (engine.js) at call time.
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

// A literal: one statement or its negation. Rejecting a literal says it is false.
const isLiteral = t => t[0] === 'atom' || (t[0] === 'not' && t[1][0] === 'atom');

// The answer 'drop' (the Reject button): for a literal, a rejection at 10%; for any
// other claim (a principle), "does not accept it": rejected for positions and cruxes,
// but no negation enters the coherence checks.
const DROP = 'drop';

// Old storage {a: [...], r: [...]} becomes {id: 0.9 | 0.1}.
function migrateStored(s) {
  if (!Array.isArray(s.a)) return s;
  const out = {};
  s.a.forEach(c => { out[c] = 0.9; });
  (s.r || []).forEach(c => { out[c] = 0.1; });
  return out;
}

// QuickXplain: a minimal subset of items that is unsatisfiable together with fixed,
// preferring items early in the list. Precondition: items + fixed is unsatisfiable.
function quickCore(items, treeOf, fixed) {
  const sat = xs => satisfiable([...fixed, ...xs.map(treeOf)]);
  const qx = (bg, changed, cs) => {
    if (changed && !sat(bg)) return [];
    if (cs.length === 1) return cs;
    const h = cs.length >> 1, d2 = qx([...bg, ...cs.slice(0, h)], true, cs.slice(h));
    return [...qx([...bg, ...d2], d2.length > 0, cs.slice(0, h)), ...d2];
  };
  return items.length ? qx([], false, items) : [];
}

// Time for smallCore to try other orders, in ms.
const CORE_MS = 30;

// A small core: quickCore under the given order, then the reverse, then with each item of the first
// core moved last (so a core without it comes first). The core with the least total weight wins, then
// the one with fewer items; on a tie the earlier order. A core of 3 or fewer items is kept as it is.
// The core keeps the order of items.
function smallCore(items, treeOf, fixed, weight = () => 1) {
  const start = Date.now(), score = k => k.reduce((s, x) => s + weight(x), 0);
  let best = quickCore(items, treeOf, fixed);
  if (best.length <= 3) return best;
  const orders = [[...items].reverse(), ...best.map(x => [...items.filter(y => y !== x), x])];
  for (const order of orders) {
    if (Date.now() - start > CORE_MS) break;
    const k = quickCore(order, treeOf, fixed);
    if (score(k) < score(best) || score(k) === score(best) && k.length < best.length) best = k;
  }
  return items.filter(x => best.includes(x));
}

class Route {
  constructor(atlas) {
    this.atlas = atlas;
    this.trees = {};
    for (const id in atlas.claims) this.trees[id] = parse(atlas.claims[id].formula);
    this.p = {};
    this.drops = new Set();
    this.adjusted = new Set();  // answers set from a coherence prompt (app.resolve); cleared by any other change
    this.idle = new Set();
    this.idleCache = new Map();
    this.recompute();
  }

  decided(c) { return c in this.p; }

  // A principle this route does not accept, with no claim that it is false.
  dropped(c) { return this.drops.has(c); }

  // Rejected without a claim that it fails in this case: a dropped principle, or an idle
  // if-claim (idleConditionals) below 50%.
  asPrinciple(c) { return this.dropped(c) || this.idle.has(c) && this.p[c] < 0.5; }

  // Answered, and part of the probability rules: not a dropped principle, and not an idle
  // if-claim below 50% (asPrinciple).
  counted(c) { return c in this.p && !this.asPrinciple(c); }

  // The answer as set() takes it: DROP, a credence, or undefined.
  answerOf(c) { return this.dropped(c) ? DROP : this.p[c]; }

  // Sets an answer without recompute (undo). v: DROP, a credence, or undefined.
  restore(c, v) {
    this.drops.delete(c);
    this.adjusted.delete(c);
    if (v === undefined) delete this.p[c];
    else if (v === DROP) this.setDrop(c);
    else this.p[c] = v;
  }

  // DROP on a principle; on a literal, a rejection at 10%.
  setDrop(c) {
    this.p[c] = 0.1;
    if (!isLiteral(this.trees[c])) this.drops.add(c);
  }

  // Doubt 1 - p of an answered claim, in whole percents.
  doubt(c) { return 100 - percent(this.p[c]); }

  doubts(k) { return k.reduce((sum, x) => sum + this.doubt(x), 0); }

  // p: a credence, or DROP.
  set(c, p) {
    this.last = c;
    this.restore(c, p === DROP ? DROP : Math.min(1, Math.max(0, percent(p) / 100)));
    this.recompute();
  }

  // yes: true = accept (90%), false = Reject (DROP), or a credence (material).
  answer(c, yes) { this.set(c, yes === true ? 0.9 : yes === false ? DROP : yes); }

  withdraw(c) {
    this.restore(c, undefined);
    this.recompute();
  }

  // caps[c] = { cap, k }: the lowest coherent upper bound on an unanswered c, in percents,
  // from a conflict k whose other members are all answered. excluded[c] = k when cap <= 50.
  // Dropped principles count as unanswered here.
  recompute() {
    const ids = Object.keys(this.p);
    this.groupCache = null;
    this.partCache = new Map();
    this.accepted = new Set(ids.filter(c => this.p[c] > 0.5));
    this.rejected = new Set(ids.filter(c => this.p[c] < 0.5));
    this.idle = new Set();
    this.idle = this.idleConditionals();
    this.groupCache = null;
    this.partCache = new Map();
    this.caps = {};
    this.excluded = {};
    for (const k of this.atlas.conflicts) {
      const open = k.filter(x => !this.counted(x));
      if (open.length !== 1 || this.decided(open[0])) continue;
      const c = open[0], cap = Math.min(100, this.doubts(k.filter(x => x !== c)));
      if (!this.caps[c] || cap < this.caps[c].cap) this.caps[c] = { cap, k };
    }
    for (const c in this.caps) if (this.caps[c].cap <= 50) this.excluded[c] = this.caps[c].k;
    this.idleCache = new Map();
  }

  // Why the if-claim c holds here whatever its answer, from the firm answers other than c (held
  // sides, a consistent part: ifBase): 'if' when they rule out its "if" part, 'then' when they make
  // its "then" part true; '' when neither, or c is no if-claim. Material implication alone then
  // makes c hold, so c is idle: any answer on it is about the link as a principle.
  idleReason(c) {
    const t = this.trees[c];
    if (t?.[0] !== 'imp') return '';
    const base = this.ifBase(c).map(x => this.signed(x));
    if (!satisfiable([t[1], ...base])) return 'if';
    return satisfiable([['not', t[2]], ...base]) ? '' : 'then';
  }

  // Round 45: whether the other answers rule out the "if" part of if-claim c (idleReason 'if'), cached until
  // the next change. Unanswered, such a claim is optional (optionalClaim); in a comparison a difference on it
  // counts only when someone compared does not rule out its "if" part (crux.js weighs).
  ifRuledOut(c) {
    if (!this.idleCache.has(c)) this.idleCache.set(c, this.idleReason(c) === 'if');
    return this.idleCache.get(c);
  }

  // The firm answers other than c linked to c, on their held sides: a consistent part built
  // without c, so c's own answer never pushes out the answers that settle it.
  // A group without c shares its cached part with every other claim outside it (round 45: idle checks per claim).
  ifBase(c) {
    return this.groupsOf(c).flatMap(g => this.groupPart(g, 100, true, g.claims.includes(c) ? c : null));
  }

  // Answered idle if-claims (idleReason): the other answers rule out the "if" part or make the
  // "then" part true. Material implication alone then gives no demand: any credence on such a
  // claim is about the link as a principle. Below 50% it is no part of the coherence checks
  // (asPrinciple); at 50% or more it counts on its held side only, so real demands stay (an
  // accepted "if" part and the if-claim still demand the "then" part), but its far side never
  // starts a clash (clashAt).
  idleConditionals() {
    return new Set(this.countedIds().filter(c => this.idleReason(c)));
  }

  // ---- Coherence over answers (probability logic) ----
  // An item {c, neg} is one answer: neg = "c is false". Its doubt is the chance
  // that it is wrong: 1 - p(c), or p(c) when neg. Answers that cannot all be
  // right are coherent only if their doubts add up to at least 100%. So if
  // answers X entail c, then p(c) >= 1 - (doubts of X).

  held(c) { return { c, neg: this.p[c] < 0.5 }; }

  doubtOf(x) { return x.neg ? percent(this.p[x.c]) : 100 - percent(this.p[x.c]); }

  // A doubted link (round 44): an if-claim «if A, then C» answered above 10% and below 50%, not as a
  // principle (Lean against). Its side is «if A, then not C»: the link likely fails. It does not say
  // that A holds, as the material «A and not C» did (a lean against OWNBODY while undecided on
  // self-ownership was a clash). Both readings of «if» entail this side at the same credence, so every
  // clash it finds is real. 10% or less (Believe it is false in this case) stays material.
  doubtedLink(c) {
    const p = percent(this.p[c]);
    return this.trees[c][0] === 'imp' && !this.dropped(c) && p > 10 && p < 50;
  }

  signed(x) {
    const t = this.trees[x.c];
    if (!x.neg) return t;
    return this.doubtedLink(x.c) ? ['imp', t[1], t[2][0] === 'not' ? t[2][1] : ['not', t[2]]] : ['not', t];
  }

  // A conflict {items, ids, doubts}; atlas: the atlas conflict it comes from, if any.
  conflict(items, atlas = null) {
    return { items, ids: items.map(x => x.c), doubts: items.reduce((s, x) => s + this.doubtOf(x), 0), atlas };
  }

  // Answered claims that take part in the probability rules.
  countedIds() { return Object.keys(this.p).filter(c => this.counted(c)); }

  // Groups of counted claims linked by shared atoms: [{claims, atoms}], cached until the next change.
  groups() {
    if (this.groupCache) return this.groupCache;
    const left = new Set(this.countedIds());
    this.groupCache = [];
    for (const c of this.countedIds()) {
      if (!left.has(c)) continue;
      const g = linkedClaims(atomsIn(this.trees[c]), [...left], this.trees);
      g.claims.forEach(x => left.delete(x));
      this.groupCache.push(g);
    }
    return this.groupCache;
  }

  // The groups that share an atom with claim c.
  groupsOf(c) {
    const atoms = atomsIn(this.trees[c]);
    return this.groups().filter(g => atoms.some(a => g.atoms.has(a)));
  }

  // Answered claims other than c linked to c by shared atoms, on their held side.
  pool(c) {
    return this.groupsOf(c).flatMap(g => g.claims).filter(x => x !== c).map(x => this.held(x));
  }

  // A consistent part of a list, built from its start: the same as adding the items
  // one by one, but a block that fits goes in whole.
  consistentPart(list) {
    const sat = xs => satisfiable(xs.map(x => this.signed(x)));
    const add = (out, items) => {
      if (!items.length || sat([...out, ...items])) return [...out, ...items];
      if (items.length === 1) return out;
      const half = items.length >> 1;
      return add(add(out, items.slice(0, half)), items.slice(half));
    };
    return add([], list);
  }

  // The consistent part of a group's answers with doubts up to tier (firm: none at 50%), leaving
  // out the claim without (if any); most confident first; on a tie the last changed claim goes last.
  // Cached until the next change.
  groupPart(g, tier, firm, without = null) {
    const key = `${this.groups().indexOf(g)}|${tier}|${firm}|${without}`;
    if (!this.partCache.has(key)) {
      const rank = x => this.doubtOf(x) + (x.c === this.last ? 0.5 : 0);
      const list = g.claims.filter(x => x !== without && !(firm && this.p[x] === 0.5)).map(x => this.held(x))
        .filter(x => this.doubtOf(x) <= tier).sort((x, y) => rank(x) - rank(y));
      this.partCache.set(key, this.consistentPart(list));
    }
    return this.partCache.get(key);
  }

  // A minimal consistent set of answered claims (held sides) that rules out the
  // answer {c, neg}; that is, they entail its opposite. Null if there is none.
  // The pool grows in tiers (doubts up to 10%, 30%, then all), so confident
  // supports come first. Only answers with a doubt below budget take part (a set
  // with a larger one cannot make the conflict incoherent).
  support(c, neg, firm = false, budget = 100) {
    const target = this.signed({ c, neg }), groups = this.groupsOf(c);
    let size = -1;
    for (const tier of [10, 30, 100]) {
      const base = groups.flatMap(g => this.groupPart(g, tier, firm)).filter(x => x.c !== c && this.doubtOf(x) < budget);
      if (base.length === size) continue;
      size = base.length;
      if (satisfiable([target, ...base.map(x => this.signed(x))])) continue;
      const core = smallCore(this.coreOrder(base), x => this.signed(x), [target], x => this.doubtOf(x));
      return base.filter(x => core.includes(x));
    }
    return null;
  }

  // Answers in the order a clash core prefers them: the most confident first; on a tie the last
  // changed claim, then rejections (a rejected claim often settles a clash in few steps).
  coreOrder(items) {
    const tie = x => (x.c === this.last ? 0 : 2) + (x.neg ? 0 : 1);
    return [...items].sort((x, y) => this.doubtOf(x) - this.doubtOf(y) || tie(x) - tie(y));
  }

  // The conflict of the answer {c, neg} with its support, if incoherent.
  // The negation of an idle if-claim (idleConditionals) is no target: material implication alone.
  clashAt(c, neg) {
    if (neg && this.idle.has(c)) return null;
    const budget = 100 - this.doubtOf({ c, neg });
    const x = budget > 0 && this.support(c, neg, false, budget);
    const k = x && this.conflict([{ c, neg }, ...x]);
    return k && k.doubts < 100 ? k : null;
  }

  // An incoherent conflict that holds c (any conflict, without c), or null.
  // The smallest of the atlas conflicts and the one found by SAT for c's own answer
  // (or c's far side); else the far sides of the linked answers. A far side x joins an
  // incoherent conflict with c only if the doubts of both stay below 100%.
  incoherent(c) {
    if (c === undefined) {
      for (const x of this.countedIds()) { const k = this.incoherent(x); if (k) return k; }
      return null;
    }
    const atlas = this.atlas.conflicts.filter(k => k.includes(c) && k.every(x => this.counted(x)) && this.doubts(k) < 100)
      .map(k => this.conflict(k.map(x => ({ c: x, neg: false })), k));
    const own = this.counted(c) && (this.clashAt(c, this.held(c).neg) || this.clashAt(c, !this.held(c).neg));
    const found = [...atlas, ...own ? [own] : []];
    if (found.length) return found.reduce((a, b) => b.items.length < a.items.length ? b : a);
    if (!this.counted(c)) return null;
    for (const x of this.otherTargets(c)) {
      const k = this.clashAt(x.c, x.neg);
      if (k && k.ids.includes(c)) return k;
    }
    return null;
  }

  // Answers linked to c that can start a conflict with c: far sides whose doubt
  // leaves room for c's, and held sides left out of the consistent parts.
  otherTargets(c) {
    const dc = this.doubtOf(this.held(c)), kept = new Set(this.groupsOf(c).flatMap(g => this.groupPart(g, 100, false)).map(x => x.c));
    return this.pool(c).flatMap(x => [...(kept.has(x.c) ? [] : [x]), { c: x.c, neg: !x.neg }])
      .filter(x => x.neg === this.held(x.c).neg || dc + this.doubtOf(x) < 100);
  }

  // Every incoherent conflict found (My view): the atlas ones, then one per answer as target.
  incoherentAll() {
    const found = new Map(), add = k => found.set([...k.ids].sort().join(), k);
    this.atlas.conflicts.filter(k => k.every(x => this.counted(x)) && this.doubts(k) < 100)
      .forEach(k => add(this.conflict(k.map(x => ({ c: x, neg: false })), k)));
    for (const c of this.countedIds()) {
      const k = this.clashAt(c, this.held(c).neg) || this.clashAt(c, !this.held(c).neg);
      if (k) add(k);
    }
    return [...found.values()];
  }

  // Firm answers that cannot all be right while c keeps its side, though the
  // credences are coherent (the lottery paradox). A conflict, or null.
  inconsistentBeliefs(c) {
    if (this.p[c] === 0.5 || !this.counted(c)) return null;
    const x = this.support(c, this.held(c).neg, true);
    return x && this.conflict([this.held(c), ...x]);
  }

  // Coherent range of an unanswered (or any) claim c, in percents:
  // {cap, capBy, floor, floorBy}. capBy: answers that rule c out; floorBy: answers that entail c.
  // An idle if-claim (idleReason) has no floor.
  bounds(c) {
    const out = { cap: 100, capBy: null, floor: 0, floorBy: null };
    const a = this.caps[c], up = this.support(c, false), down = !this.idleReason(c) && this.support(c, true);
    const sum = xs => xs.reduce((s, x) => s + this.doubtOf(x), 0);
    if (up && sum(up) < out.cap) Object.assign(out, { cap: sum(up), capBy: up });
    if (a && a.cap < out.cap) Object.assign(out, { cap: a.cap, capBy: a.k.filter(x => x !== c).map(x => ({ c: x, neg: false })) });
    if (down && 100 - sum(down) > 0) Object.assign(out, { floor: 100 - sum(down), floorBy: down });
    return out;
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
  // extra: {accepted, rejected} (Sets) counted as well (the view's own entailments, view.js).
  compatible(debate, extra) {
    const acc = c => this.accepted.has(c) || !!extra?.accepted.has(c), rej = c => this.rejected.has(c) || !!extra?.rejected.has(c);
    return debate.positions.filter(p => !p.drop.some(acc) && debate.claims.every(c => !rej(c) || p.drop.includes(c)));
  }

  save() {
    localStorage.atlasRoute = JSON.stringify(this.p);
    localStorage.atlasDrops = JSON.stringify([...this.drops]);
    localStorage.atlasAdjusted = JSON.stringify([...this.adjusted]);
  }

  // Old storage has no drops: its rejections stay material.
  load() {
    const s = migrateStored(JSON.parse(localStorage.atlasRoute || '{}'));
    const drops = JSON.parse(localStorage.atlasDrops || '[]');
    this.p = {};
    this.drops = new Set();
    for (const c in s) if (c in this.atlas.claims && typeof s[c] === 'number') this.p[c] = s[c];
    for (const c of Array.isArray(drops) ? drops : []) if (this.p[c] < 0.5) this.setDrop(c);
    const adjusted = JSON.parse(localStorage.atlasAdjusted || '[]');
    this.adjusted = new Set((Array.isArray(adjusted) ? adjusted : []).filter(c => c in this.p));
    this.recompute();
  }

  reset() {
    this.p = {};
    this.drops = new Set();
    this.adjusted = new Set();
    this.recompute();
  }
}
