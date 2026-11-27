// Leibniz debate ("Calculemus"): two views side by side. Side A is this
// browser's view, side B a shared view or a named position.
// A clash is a minimal set of assertions, from both sides, that cannot all be
// true. Removing any one of them removes the clash, so to settle it one side
// must give up one of them. Two kinds of crux:
// - atlas cruxes (crux.js): each disagreement on a claim gives one clash.
//   If the rejection is forced, the clash is the claim (accepter) against the
//   rest of the forcing conflict (rejecter); else the acceptance against the rejection.
// - own cruxes: minimal conflicts of the union of both views that hold an own
//   statement and parts of both sides. Propositional ones are exact (SAT);
//   first-order ones come from bounded model search and are not proofs.

const DEBATE_FOL_MS = 6000;  // budget for the first-order own cruxes

// The parts of both views. Basic concepts get shared ids by text (concepts.js),
// so that the same text means the same atom on both sides. both: the other
// side makes the same atlas assertion.
function debateParts(a, b) {
  const ids = sharedIds(a.concepts, b.concepts);
  const parts = [...viewParts(a, 'A', ids(a.concepts)), ...viewParts(b, 'B', ids(b.concepts))];
  const sameOn = x => parts.some(y => y.side !== x.side && y.kind === x.kind && y.id === x.id);
  return parts.map(x => ({ ...x, both: (x.kind === 'accept' || x.kind === 'reject') && sameOn(x) }));
}

// ---- Atlas cruxes ----

// The clash behind a disagreement on claim c: {parts, exact: true}.
function claimClash(parts, res, c) {
  const part = (side, kind, id) => parts.find(x => x.side === side && x.kind === kind && x.id === id);
  const acc = part('A', 'accept', c) ? 'A' : 'B', rej = acc === 'A' ? 'B' : 'A';
  const rejecter = rej === 'A' ? res.a : res.b;
  const k = res.forced.has(c) && (CONFLICTS_OF[c] || []).find(m => m.every(x => x === c || rejecter.accepted.has(x)));
  const against = k ? k.filter(x => x !== c).map(x => part(rej, 'accept', x)) : [part(rej, 'reject', c)];
  return { parts: [part(acc, 'accept', c), ...against], exact: true };
}

// ---- Own cruxes ----

// The pool for s: the parts of s's side first, so the deletion drops them first
// and keeps the other side.
const poolFor = (s, parts) => [...parts.filter(x => x !== s && x.side === s.side), ...parts.filter(x => x.side !== s.side)];

// A clash of the propositional own statement s with the other side, or null.
function propClash(s, parts) {
  const k = propConflict(s, poolFor(s, parts).filter(x => !x.fol));
  return k && { parts: k, exact: true };
}

// Like unsatCore, by bounded search: a minimal subset of items that, with s,
// has no model up to the bound. {reached: MAX_THINGS} counts as no model.
function boundedCore(s, items, deadline) {
  const none = list => {
    const r = findModel(withPostulates([s, ...list]), MAX_THINGS, Math.min(deadline, Date.now() + SEARCH_MS));
    return !r.model && r.reached === MAX_THINGS;
  };
  if (!none(items)) return null;
  let keep = [...items];
  for (const x of items) {
    const trial = keep.filter(y => y !== x);
    if (none(trial)) keep = trial;
  }
  return keep;
}

// A clash of the first-order own statement s with the other side, within the bound, or null.
function folClash(s, parts, deadline) {
  const pool = poolFor(s, parts), linked = [...pool.filter(x => x.fol), ...folLinked([s], pool.filter(x => !x.fol))];
  const core = boundedCore(s, pool.filter(x => linked.includes(x)), deadline);
  return core && { parts: [s, ...core], exact: false };
}

// Clashes that hold an own statement and parts of both sides, one per own statement at most.
// A clash whose other-side parts s's side asserts too is internal to that side (its coherence check).
// timedOut: first-order statements left unchecked when the budget ran out.
function ownCruxes(parts, budgetMs = DEBATE_FOL_MS) {
  const found = new Map(), end = Date.now() + budgetMs;
  let timedOut = 0;
  for (const s of parts.filter(x => x.kind === 'own')) {
    if (s.fol && Date.now() > end) { timedOut++; continue; }
    const clash = s.fol ? folClash(s, parts, end) : propClash(s, parts);
    if (!clash || !clash.parts.some(x => x.side !== s.side && !x.both)) continue;  // else internal to s's side
    found.set(clash.parts.map(x => x.key).sort().join(), clash);
  }
  return { clashes: [...found.values()], timedOut };
}

// Own statements both sides assert: the same formula (propositional: equivalent).
function sharedOwn(parts) {
  const own = side => parts.filter(x => x.side === side && x.kind === 'own');
  const same = (x, y) => x.fol || y.fol ? JSON.stringify(x.tree) === JSON.stringify(y.tree) : equivalent(x.tree, y.tree);
  return own('A').filter(x => own('B').some(y => same(x, y)));
}

// The calculation of an exact clash: derivation steps of the opposite of its
// first part from the others (derive.js). Premise steps carry part keys as ids.
function clashSteps(clash) {
  const [goal, ...rest] = clash.parts, byKey = new Map(rest.map(x => [x.key, x]));
  const opposite = goal.tree[0] === 'not' ? goal.tree[1] : notTree(goal.tree);
  return derive(rest.map(x => x.key), k => byKey.get(k).tree, opposite);
}

// Shared basic-concept id → text, for the readings of derivation steps.
function sharedNames(a, b) {
  const ids = sharedIds(a.concepts, b.concepts);
  return Object.fromEntries([a.concepts, b.concepts].flatMap(c => c.atoms.map(x => [ids(c)(x.id), x.text])));
}

// Everything the debate view shows. a, b: views {route, concepts, own}.
function calculemus(a, b) {
  const parts = debateParts(a, b), res = { ...compareRoutes(a.route, b.route), a: a.route, b: b.route };
  const atlas = res.groups.map(g => g.map(c => claimClash(parts, res, c)));
  return { res, atlas, own: ownCruxes(parts), sharedOwn: sharedOwn(parts), names: sharedNames(a, b) };
}
