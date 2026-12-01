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

// The clash behind a disagreement on claim c: {parts, exact: true}. restates: the clash is
// only the two answers on c (it restates the disagreement). drop: the rejecter does not
// accept c as a principle; then there is a disagreement but no contradiction.
function claimClash(parts, res, c) {
  const part = (side, kind, id) => parts.find(x => x.side === side && x.kind === kind && x.id === id);
  const acc = part('A', 'accept', c) ? 'A' : 'B', rej = acc === 'A' ? 'B' : 'A';
  const rejecter = rej === 'A' ? res.a : res.b;
  const k = res.forced.has(c) && (CONFLICTS_OF[c] || []).find(m => m.every(x => x === c || rejecter.accepted.has(x)));
  if (k) return { parts: [part(acc, 'accept', c), ...k.filter(x => x !== c).map(x => part(rej, 'accept', x))], exact: true };
  if (rejecter.asPrinciple(c)) return { parts: [part(acc, 'accept', c), dropPart(rej, c)], exact: false, drop: true, restates: true };
  return { parts: [part(acc, 'accept', c), part(rej, 'reject', c)], exact: true, restates: true };
}

// Clashes with different sets of assertions: two clashes that differ only in the direction of the
// proof (which side's copy of a shared premise, which part is the goal) count once.
function distinctClashes(list) {
  const key = k => k.parts.map(x => x.both ? `both:${x.kind}:${x.id}` : x.key).sort().join();
  return [...new Map(list.map(k => [key(k), k])).values()];
}

// A dropped principle as a part of a clash: it asserts nothing (no tree).
const dropPart = (side, c) => ({ side, kind: 'drop', id: c, tree: null, p: 0, text: claimText(c), key: `${side}drop:${c}`, fol: false });

// ---- Arguing from shared ground ----

// Propositional premises both views hold: atlas claims both accept, and own statements
// both assert (side A's copies), without claim c.
function groundParts(parts, c) {
  const own = sharedOwn(parts).filter(x => !x.fol);
  return [...parts.filter(x => x.side === 'A' && x.kind === 'accept' && x.both && x.id !== c), ...own];
}

// A minimal set of parts from pool that, with fixed parts, entails target; null if none.
// Only parts linked to target by shared atoms take part.
function entailingCore(target, pool, fixed = []) {
  const goal = { key: '_goal', tree: target }, linked = linkedParts(goal, [...fixed, ...pool]);
  const use = pool.filter(x => linked.includes(x)), keep = fixed.filter(x => linked.includes(x));
  if (satisfiable([notTree(target), ...keep.map(x => x.tree), ...use.map(x => x.tree)])) return null;
  const byKey = new Map(use.map(x => [x.key, x]));
  return unsatCore(use.map(x => x.key), k => byKey.get(k).tree, [notTree(target), ...keep.map(x => x.tree)]).map(k => byKey.get(k));
}

// What side's answer on c needs: c (accepted), its rejected side (Route.signed: a negation, or for a
// doubted link «if A, then not C»), or null (none to argue).
function sideTarget(r, c) {
  if (r.accepted.has(c)) return parse(ATLAS.claims[c].formula);
  return r.rejected.has(c) && !r.asPrinciple(c) ? r.signed({ c, neg: true }) : null;
}

// The premises side would need the other view to grant: its own parts, not held by both,
// that with the shared ground entail its answer on c. null: none of its parts give it.
function neededPremises(parts, side, r, c) {
  const target = sideTarget(r, c);
  if (!target) return null;
  const own = parts.filter(x => x.side === side && !x.fol && !x.both && x.id !== c);
  const core = entailingCore(target, own, groundParts(parts, c));
  return core && core.filter(x => own.includes(x));
}

// An argument for claim c, or against it, from shared ground only:
// {target, positive, steps} (steps from derive.js, premise ids are part keys), or
// {needs: {A, B}}: the premises each side would need the other to grant.
function sharedArgument(calc, c) {
  const ground = groundParts(calc.parts, c), t = parse(ATLAS.claims[c].formula);
  for (const target of [t, notTree(t)]) {
    const core = entailingCore(target, ground);
    if (core) return { target, positive: target === t, premises: core, steps: derive(core.map(x => x.key), k => core.find(x => x.key === k).tree, target) };
  }
  return { needs: { A: neededPremises(calc.parts, 'A', calc.res.a, c), B: neededPremises(calc.parts, 'B', calc.res.b, c) } };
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

// A view as one code (route and own statements), for keys such as crux notes.
const viewCode = v => `${encodeRoute(v.route)}|${encodeOwn(v.own)}`;

// Everything the debate view shows. a, b: views {route, concepts, own}.
function calculemus(a, b) {
  const parts = debateParts(a, b), res = { ...compareRoutes(a.route, b.route), a: a.route, b: b.route };
  const atlas = res.groups.map(g => distinctClashes(g.map(c => claimClash(parts, res, c))));
  return { res, atlas, parts, own: ownCruxes(parts), sharedOwn: sharedOwn(parts), names: sharedNames(a, b),
    codes: [viewCode(a), viewCode(b)], concepts: conceptDiffs(a, b) };
}

// ---- Different concepts and postulates ----
// The definitions, basic concepts and postulates that only one view has, or that the two views give
// different meanings, each with what it settles among the claims either view answered. A postulate
// counts alone: its side's other postulates stay out, so that each item shows its own effect.

const SETTLE_MS = 1500;       // for all items together
const SETTLE_CLAIM_MS = 150;  // per claim and direction

// The statement an item makes, or null: a definition said of its sample subject (relate.js
// sampleStatement) or as it stands when closed; a basic concept with its link statements; a postulate itself.
function itemStatement(c, x) {
  if (x.kind === 'postulate') return { tree: x.f, of: 'itself' };
  if (x.kind === 'basic concept') {
    const at = c.atoms.find(y => y.text === x.label), res = c.tree([{ atom: at.id }]), links = linksTree(c, at);
    return { tree: links && !at.def ? ['and', res.tree, links] : res.tree, of: 'holds' };
  }
  const d = c.defs.find(y => y.name.toLowerCase() === x.label.toLowerCase()), res = c.tree(d.tokens, d.id), free = res.free ?? [];
  if (res.error || free.length > 1) return null;
  return free.length ? sampleStatement(res.tree, free[0]) : { tree: res.tree, of: 'itself' };
}

// Does the statement (lifted) entail goal, beyond what the meaning postulates give alone?
function entailsBeyond(f, goal, ms) {
  const own = { f, origin: { kind: 'own', label: 'the item' } };
  if (!decide([own, ...postulatePremises([f, goal])], goal, ms).proof) return false;
  return !decide(postulatePremises([goal]), goal, ms).proof;
}

// What tree t settles among claims: {follows, rulesOut, unchecked}. Propositional: exact (SAT);
// first-order: proved results only, with claims that share a base notion or statement with t.
function settledBy(t, claims, end) {
  const out = { follows: [], rulesOut: [], unchecked: 0 };
  const fol = isFol(t), f = fol ? folLift(t) : t, mine = new Set(fol ? folSymbols(f) : atomsIn(t));
  const goalOf = c => fol ? folLift(parse(ATLAS.claims[c].formula)) : parse(ATLAS.claims[c].formula);
  const near = claims.filter(c => (fol ? folSymbols(goalOf(c)) : atomsIn(goalOf(c))).some(n => mine.has(n)));
  const holds = g => fol ? entailsBeyond(f, g, SETTLE_CLAIM_MS) : !satisfiable([t, notTree(g)]) && satisfiable([notTree(g)]);
  for (const c of near) {
    if (Date.now() > end) { out.unchecked++; continue; }
    if (holds(goalOf(c))) out.follows.push(c);
    else if (holds(notTree(goalOf(c)))) out.rulesOut.push(c);
  }
  return out;
}

// The postulates of both views, as items {kind: 'postulate', label, status: 'here' | 'there', f}.
function postulateItems(a, b) {
  const rows = c => withConcepts(c, () => c.postulateRows()), [x, y] = [rows(a), rows(b)];
  const missing = (r, list) => !list.some(s => JSON.stringify(s.f) === JSON.stringify(r.f));
  const item = status => r => ({ kind: 'postulate', label: r.p[2], status, f: r.f });
  return [...x.filter(r => missing(r, y)).map(item('here')), ...y.filter(r => missing(r, x)).map(item('there'))];
}

// One side's effect of item x: {of, follows, rulesOut, unchecked}, or null when it makes no statement.
function sideEffect(c, x, claims, end) {
  const noPosts = new Concepts(c.defs, c.atoms, []);
  return withConcepts(noPosts, () => {
    const st = itemStatement(noPosts, x);
    return st && { of: st.of, ...settledBy(st.tree, claims, end) };
  });
}

// Every differing item with its effect on each side that has it: [{kind, label, status, here?, there?}].
function conceptDiffs(a, b) {
  const end = Date.now() + SETTLE_MS, claims = [...new Set([...Object.keys(a.route.p), ...Object.keys(b.route.p)])];
  const items = [...compareConcepts(a.concepts, b.concepts).filter(x => x.status !== 'same'), ...postulateItems(a.concepts, b.concepts)];
  return items.map(x => ({ ...x,
    here: x.status !== 'there' ? sideEffect(a.concepts, x, claims, end) : null,
    there: x.status !== 'here' ? sideEffect(b.concepts, x, claims, end) : null }));
}
