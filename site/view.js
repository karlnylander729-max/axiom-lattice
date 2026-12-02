// Viewpoints (step 3 of the predicate-engine design). A view has three parts:
// - the route: credences over atlas claims (logic.js);
// - My concepts: definitions and basic concepts (concepts.js);
// - own statements: statements built in the builder that the view asserts,
//   {tokens, p}, with a credence p of 55-100%.
// Own statements stay in this browser and travel in shared links.
// Coherence: propositional parts exactly (SAT; then, as for the route, the
// doubts of a minimal conflict must add up to at least 100%). First-order
// parts by bounded model search (bounded.js): a model found is definitive;
// no model up to the bound is not a proof.

const OWN_MAX = 40;
const OWN_MIN = 0.55;
const WHY_MAX = 300;   // the length cap of a rationale

// A rationale or a view name as safe plain text: no control characters or angle brackets, capped.
// Security review (2026-12-01): no direction controls either (a name with U+202E showed reversed text).
const cleanText = (s, max) => String(s ?? '').replace(/[\u0000-\u001f\u007f-\u009f<>\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]/g, ' ')
  .replace(/\s+/g, ' ').trim().slice(0, max);

// Why a statement cannot be part of a view, or null.
function ownError(c, s) {
  const res = c.tree(s.tokens);
  if (res.error) return res.error;
  if (res.free?.length) return `Free variable ${res.free.join(', ')}: bind it with every or some.`;
  return s.p >= OWN_MIN && s.p <= 1 ? null : 'The credence must be between 55% and 100%.';
}

// The plain reading of a statement, with the concepts c (also for another view's concepts).
function ownText(c, s) {
  return withConcepts(c, () => plain(english(ATLAS, c.tree(s.tokens).shown)));
}

// Runs fn with c as the global concepts, so that readings use c's names.
function withConcepts(c, fn) {
  const keep = concepts;
  concepts = c;
  try { return fn(); } finally { concepts = keep; }
}

// Keeps the valid statements, one per reading, at most OWN_MAX.
function checkedOwn(c, list) {
  const seen = new Set();
  return list.filter(s => {
    if (ownError(c, s)) return false;
    const text = ownText(c, s);
    return !seen.has(text) && seen.add(text);
  }).slice(0, OWN_MAX);
}

// Adds s; a statement with the same reading gives way to it. at: the index of the statement s replaces.
function addOwn(c, list, s, at = -1) {
  const text = ownText(c, s);
  const out = list.filter((x, i) => i !== at && ownText(c, x) !== text);
  const k = at >= 0 ? at : list.findIndex(x => ownText(c, x) === text);
  out.splice(k < 0 ? out.length : Math.min(k, out.length), 0, s);
  return checkedOwn(c, out);
}

const removeOwn = (list, i) => list.filter((_, k) => k !== i);

// Stored and shared form: [[token codes], percent, rationale?].
const packOwn = list => list.map(s => s.why ? [s.tokens.map(tokenCode), percent(s.p), s.why] : [s.tokens.map(tokenCode), percent(s.p)]);

function unpackOwn(c, o) {
  const rows = Array.isArray(o) ? o.filter(Array.isArray) : [];
  return checkedOwn(c, rows.map(([t, p, why]) => ({ tokens: codeTokens(t), p: Number(p) / 100, why: cleanText(why, WHY_MAX) })));
}

const encodeOwn = list => list.length ? toB64url(packOwn(list)) : '';

function decodeOwn(c, code) {
  try { return unpackOwn(c, fromB64url(code)); } catch (e) { return []; }
}

function loadOwn(c) {
  try { return unpackOwn(c, JSON.parse(localStorage.atlasView || '[]')); } catch (e) { return []; }
}

function saveOwn(list) { localStorage.atlasView = JSON.stringify(packOwn(list)); }

// ---- The parts of a view ----

// Every assertion of a view v = {route, concepts, own} as a part
// {key, side, kind, id, tree, p, text, fol}. Kinds: accept (a claim above 50%),
// reject (a claim below 50%, asserted as its rejected side at 1 - p: Route.signed), link, own.
// A dropped principle asserts nothing, so it is no part (see dropPart); nor does an idle if-claim
// below 50% (Route.asPrinciple). An accepted idle if-claim stays: the other answers entail it.
// rename: maps the view's basic-concept ids to shared ones (two views).
function viewParts(v, side = '', rename = x => x) {
  const out = [], tree = t => renameAtoms(t, rename);
  for (const c of Object.keys(v.route.p).filter(c => !v.route.asPrinciple(c))) {
    const p = v.route.p[c], text = claimText(c);
    if (p > 0.5) out.push({ kind: 'accept', id: c, tree: v.route.trees[c], p, text });
    if (p < 0.5) out.push({ kind: 'reject', id: c, tree: v.route.signed({ c, neg: true }), p: 1 - p, text });
  }
  for (const l of v.concepts.premises()) {
    out.push({ kind: 'link', id: l.id, tree: tree(l.tree), p: l.p, text: withConcepts(v.concepts, () => plain(english(ATLAS, l.shown))) });
  }
  v.own.forEach((s, i) => out.push({ kind: 'own', id: 'Mys' + letters(i), tree: tree(v.concepts.tree(s.tokens).tree),
    p: s.p, text: ownText(v.concepts, s), why: s.why || '' }));
  return out.map(x => ({ ...x, side, key: `${side}${x.kind}:${x.id}`, fol: isFol(x.tree) }));
}

const doubtOf = parts => parts.reduce((sum, x) => sum + 100 - percent(x.p), 0);

// Propositional parts other than s linked to s by shared atoms, in pool order.
function linkedParts(s, pool) {
  const trees = Object.fromEntries(pool.map(x => [x.key, x.tree]));
  const picked = new Set(linkedClaims(atomsIn(s.tree), Object.keys(trees), trees).claims);
  return pool.filter(x => picked.has(x.key));
}

// A minimal conflict that holds the propositional part s, from the pool (exact), or null.
// The deletion drops parts early in the pool first. A conflict that does not need s is skipped.
function propConflict(s, pool) {
  const linked = linkedParts(s, pool), byKey = new Map(linked.map(x => [x.key, x]));
  if (satisfiable([s.tree, ...linked.map(x => x.tree)])) return null;
  const core = unsatCore(linked.map(x => x.key), k => byKey.get(k).tree, [s.tree]).map(k => byKey.get(k));
  return satisfiable(core.map(x => x.tree)) ? [s, ...core] : null;
}

// Minimal conflicts that hold a link or an own statement of the view (propositional parts).
function propConflicts(parts) {
  const prop = parts.filter(x => !x.fol), found = new Map();
  for (const s of prop.filter(x => x.kind === 'link' || x.kind === 'own')) {
    const k = propConflict(s, prop.filter(x => x !== s));
    if (k) found.set(k.map(x => x.key).sort().join(), k);
  }
  return [...found.values()];
}

// Parts linked to first-order parts: a shared atom, or a base notion they name (not a kind).
function folLinked(fo, parts) {
  const atoms = new Set(fo.flatMap(x => folAtoms(x.tree)));
  const names = new Set(fo.flatMap(x => ownSymbols(x.tree)).filter(n => !FOL.kinds.includes(n)));
  return parts.filter(x => folAtoms(x.tree).some(a => atoms.has(a)) || folSymbols(folLift(x.tree)).some(n => names.has(n)));
}

// Sentences for bounded search: the parts lifted to base notions, then the meaning postulates.
function withPostulates(parts) {
  const sentences = parts.map(x => folLift(x.tree));
  return [...sentences, ...relevantPostulates(sentences).map(r => r.f)];
}

// Bounded search over the first-order parts and the parts linked to them, or null without first-order parts.
function folCoherence(parts) {
  const fo = parts.filter(x => x.fol);
  if (!fo.length) return null;
  return findModel(withPostulates([...fo, ...folLinked(fo, parts.filter(x => !x.fol))]));
}

// The part for one answer {c, neg} of a route conflict (neg: the claim's negation at 1 - p).
function answerPart(r, x) {
  const p = x.neg ? 1 - r.p[x.c] : r.p[x.c];
  return { kind: x.neg ? 'reject' : 'accept', id: x.c, tree: r.signed(x), p, text: claimText(x.c),
    side: '', key: `${x.neg ? 'reject' : 'accept'}:${x.c}`, fol: false };
}

// Whether the parts, each on the side the view believes (above or below 50%; 50% left out),
// are consistent: then only their degrees of belief clash. First-order parts: not checked (false).
function credalParts(ps) {
  if (ps.some(x => x.fol)) return false;
  return satisfiable(ps.filter(x => x.p !== 0.5).map(x => x.p > 0.5 ? x.tree : notTree(x.tree)));
}

// A conflict record {parts, doubts, coherent, credal, short, route} for the parts ps of view v.
function conflictOf(v, ps, credal) {
  return { parts: ps, doubts: doubtOf(ps), coherent: doubtOf(ps) >= 100, credal, short: credal && ps.k ? shortfall(v.route, ps.k) : null, route: v.route };
}

// Minimal sets of route r's answers that cannot all be true as held: accepted claims true,
// rejected claims false (undecided answers and dropped principles assert nothing). Per group of
// linked answers, the most confident first (Route.coreOrder): a small clash (smallCore), then the
// search goes on without its least confident answer, until the rest fit. So each one asks for one more change.
function heldContradictions(r) {
  const out = [], sat = xs => satisfiable(xs.map(x => r.signed(x)));
  for (const g of r.groups()) {
    let items = r.coreOrder(g.claims.filter(c => r.p[c] !== 0.5).map(c => r.held(c)));
    while (!sat(items)) {
      const core = smallCore(items, x => r.signed(x), [], x => r.doubtOf(x));
      out.push(core);
      items = items.filter(x => x !== core[core.length - 1]);
    }
  }
  return out;
}

const keyOfParts = ps => ps.map(x => x.key).sort().join();

// The one test of every page for "does this view contain a contradiction": the groups of its
// answers, link statements and own statements (propositional) that cannot all be true as held.
// Degrees of belief that only fail to fit are no contradiction (credalConflicts). Kept for the last
// view checked, since every page with a debate asks.
let contradictionCache = { key: null };
function viewContradictions(v) {
  const parts = viewParts(v), key = JSON.stringify([v.route.p, [...v.route.drops], parts.map(x => [x.key, x.tree, x.p])]);
  if (contradictionCache.key === key) return contradictionCache.list;
  const found = new Map(), held = heldContradictions(v.route).map(k => k.map(x => answerPart(v.route, x)));
  for (const ps of [...held, ...propConflicts(parts).filter(ps => !credalParts(ps))]) found.set(keyOfParts(ps), conflictOf(v, ps, false));
  contradictionCache = { key, list: [...found.values()] };
  return contradictionCache.list;
}

// Credence clashes: answers and statements that can all be true as held, with degrees of belief
// that leave too little doubt.
function credalConflicts(v) {
  const r = v.route, answers = r.incoherentAll().map(k => Object.assign(k.items.map(x => answerPart(r, x)), { k }));
  const list = [...answers, ...propConflicts(viewParts(v))].filter(ps => credalParts(ps) && doubtOf(ps) < 100);
  return [...new Map(list.map(ps => [keyOfParts(ps), conflictOf(v, ps, true)])).values()];
}

// The contradictions of view v that hold a claim of debate d.
const debateContradictions = (v, d) => viewContradictions(v).filter(k => k.parts.some(x => d.claims.includes(x.id)));

// The contradictions, then the credence clashes, and the bounded result for the first-order parts.
function viewCoherence(v) {
  return { conflicts: [...viewContradictions(v), ...credalConflicts(v)], bounded: folCoherence(viewParts(v)) };
}

// ---- The one wording of a contradiction (result page, My view, comparison, presentation) ----

// "1 open contradiction", "2 open contradictions".
const contradictionCount = n => countText(n, 'open contradiction', 'open contradictions');

// "This view's answers contain a contradiction." / "Anna's answers contain 2 contradictions." (round 40:
// «Anna contains» said it of the person).
const contradictionHead = (name, n) => `${name}'s answers contain ${n === 1 ? 'a contradiction' : n + ' contradictions'}.`;

// "«A» (accepted) and «B» (rejected) cannot all be true."
const contradictionItem = k => `${listText(k.parts.map(x => `${quoted(x.text)} (${partStance(x)})`), k.parts.length)} cannot all be true.`;

const LOWER_NOTE = 'Lowering certainty keeps the contradiction, held with less confidence.';

// The key of the first contradiction of list made of answers only («accept:C,reject:D»); '' when none.
const contradictionKey = list => list.find(k => k.parts.every(x => x.kind === 'accept' || x.kind === 'reject'))?.parts.map(x => x.key).join() || '';

// The badge "1 open contradiction" for a list of contradictions; '' for none. Round 40: a button to the
// clash screen of its first contradiction (app.openContradiction), to resolve it.
const contradictionBadge = list => list.length ? ` <button type="button" class="badge clash" data-k="${esc(contradictionKey(list))}" onclick="app.openContradiction(this.dataset.k)"
  title="Resolve">${contradictionCount(list.length)}</button>` : '';

// ---- The summary ----

const quoted = t => `«${t.replace(/\.$/, '')}»`;

// "a, b and c", or "a, b, c and 4 more" past max.
function listText(items, max = 3) {
  const shown = items.slice(0, max), more = items.length - shown.length;
  if (more) return `${shown.join(', ')} and ${more} more`;
  return shown.length > 1 ? `${shown.slice(0, -1).join(', ')} and ${shown[shown.length - 1]}` : shown.join('');
}

const countText = (n, one, many) => `${n} ${n === 1 ? one : many}`;

// Claims the answers of route r rule out without answering them: rejected as a consequence.
const inferredRejections = r => Object.keys(r.excluded).filter(c => !r.decided(c));

// The group of an answer: accepted (above 80%), leaning towards, undecided, leaning against,
// rejected (below 20%, or a dropped claim: a dropped if-claim is rejected as a principle).
function answerGroup(r, c) {
  const p = r.p[c];
  if (r.dropped(c) || p < 0.2) return 'Rejected';
  if (p > 0.8) return 'Accepted';
  return p === 0.5 ? 'Undecided' : p > 0.5 ? 'Leaning towards' : 'Leaning against';
}

// The answers of route r by group, the most confident first. The one source of the counts of
// My view's list and of every summary.
function answerGroups(r) {
  const groups = { Accepted: [], 'Leaning towards': [], Undecided: [], 'Leaning against': [], Rejected: [] };
  Object.keys(r.p).sort((x, y) => Math.abs(r.p[y] - 0.5) - Math.abs(r.p[x] - 0.5)).forEach(c => groups[answerGroup(r, c)].push(c));
  return groups;
}

// The one count of rejected claims (summary, My view, result page): "4 claims (3 of them
// if-claims)"; the part only when some are if-claims rejected as principles.
function rejectCount(r, list) {
  const ifs = list.filter(c => r.dropped(c) && isIfClaim(c)).length;
  const part = ifs === list.length ? (ifs === 1 ? 'an if-claim' : 'all if-claims') : ifs === 1 ? '1 of them an if-claim' : `${ifs} of them if-claims`;
  return countText(list.length, 'claim', 'claims') + (ifs ? ` (${part})` : '');
}

// One paragraph from the parts of the view, in the third person. side: the view's name
// ("This view", "The shared view"). The counts are the groups of answerGroups; rejections in the one
// count wording (rejectCount: "rejects 4 claims (3 of them if-claims)").
// lead: claims whose answers open the paragraph ("«…» — rejected."), such as a debate's question.
function viewSummary(v, side = 'This view', lead = []) {
  const r = v.route, g = answerGroups(r), claims = list => listText(list.map(c => quoted(claimText(c))));
  const say = (verb, list, one = 'claim', many = 'claims') => list.length ? `${side} ${verb} ${countText(list.length, one, many)}: ${claims(list)}.` : '';
  const none = `${side} accepts no claim${Object.keys(r.p).length ? '' : ' yet'}.`, inferred = inferredRejections(r);
  const out = [...lead.map(c => `${quoted(claimText(c))} — ${answerWord(r, c)}.`), say('accepts', g.Accepted) || none,
    say('leans towards', g['Leaning towards']), say('is undecided on', g.Undecided), say('leans against', g['Leaning against']),
    g.Rejected.length ? `${side} rejects ${rejectCount(r, g.Rejected)}: ${claims(g.Rejected)}.` : ''];
  if (inferred.length) out.push(`${side} rejects, as a consequence, ${listText(inferred.map(c => quoted(claimText(c))))}.`);
  out.push(...conceptSentences(v, side));
  return out.filter(Boolean).join(' ');
}

// The sentences of a summary on own statements, definitions, basic concepts and postulates.
function conceptSentences(v, side) {
  const out = [];
  if (v.own.length) {
    const own = v.own.map(s => `${quoted(ownText(v.concepts, s))} (${pct(s.p)})`);
    out.push(`${side} adds ${countText(v.own.length, 'own statement', 'own statements')}: ${listText(own, 4)}.`);
  }
  const defs = v.concepts.defs.map(d => quoted(d.name)), atoms = v.concepts.atoms.map(a => quoted(a.text));
  if (defs.length) out.push(`${side} defines ${listText(defs, 4)}.`);
  if (atoms.length) out.push(`${side} introduces the basic ${atoms.length === 1 ? 'concept' : 'concepts'} ${listText(atoms, 4)}.`);
  const posts = withConcepts(v.concepts, () => v.concepts.postulateRows()).map(x => quoted(x.p[2]));
  if (posts.length) out.push(`${side} adds ${posts.length === 1 ? 'the postulate' : countText(posts.length, 'postulate', 'postulates') + ':'} ${listText(posts, 4)}.`);
  return out;
}

// ---- What own statements and links settle in a debate ----

const OWN_PROVE_MS = 300;
const ownCache = new Map();

// The unanswered claims of debate d that the view's own statements and link statements
// entail (accepted) or rule out (rejected): {accepted: Set, rejected: Set, inconsistent}.
// Only propositional parts: exact (SAT). With first-order parts: proved results only (prover.js).
// inconsistent: the parts contradict each other (propositional), so nothing is counted.
function ownEntailments(v, d) {
  const parts = viewParts(v).filter(x => x.kind === 'own' || x.kind === 'link');
  const open = d.claims.filter(c => !v.route.decided(c)), key = JSON.stringify([open, parts.map(x => x.tree)]);
  if (!ownCache.has(key)) ownCache.set(key, settled(parts, open, v.route.trees));
  return ownCache.get(key);
}

function settled(parts, claims, trees) {
  const out = { accepted: new Set(), rejected: new Set(), inconsistent: false };
  if (!parts.length) return out;
  const follows = parts.some(x => x.fol) ? folFollows(parts) : propFollows(parts);
  if (!follows) return { ...out, inconsistent: true };
  for (const c of claims) {
    if (follows(trees[c])) out.accepted.add(c);
    else if (follows(notTree(trees[c]))) out.rejected.add(c);
  }
  return out;
}

// t => do the propositional parts entail t? null when the parts contradict each other.
function propFollows(parts) {
  const trees = parts.map(x => x.tree);
  return satisfiable(trees) ? t => !satisfiable([...trees, notTree(t)]) : null;
}

// t => does the prover prove t from the parts (lifted) and the meaning postulates?
function folFollows(parts) {
  const own = parts.map(x => ({ f: folLift(x.tree), origin: { kind: x.kind, label: x.text } }));
  return t => {
    const goal = folLift(t);
    return !!decide([...own, ...postulatePremises([...own.map(p => p.f), goal])], goal, OWN_PROVE_MS).proof;
  };
}
