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

// Stored and shared form: [[token codes], percent].
const packOwn = list => list.map(s => [s.tokens.map(tokenCode), percent(s.p)]);

function unpackOwn(c, o) {
  const rows = Array.isArray(o) ? o.filter(Array.isArray) : [];
  return checkedOwn(c, rows.map(([t, p]) => ({ tokens: codeTokens(t), p: Number(p) / 100 })));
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
// reject (a claim below 50%, asserted as its negation at 1 - p), link, own.
// rename: maps the view's basic-concept ids to shared ones (two views).
function viewParts(v, side = '', rename = x => x) {
  const out = [], tree = t => renameAtoms(t, rename);
  for (const c in v.route.p) {
    const p = v.route.p[c], text = ATLAS.claims[c].claim;
    if (p > 0.5) out.push({ kind: 'accept', id: c, tree: v.route.trees[c], p, text });
    if (p < 0.5) out.push({ kind: 'reject', id: c, tree: notTree(v.route.trees[c]), p: 1 - p, text });
  }
  for (const l of v.concepts.premises()) {
    out.push({ kind: 'link', id: l.id, tree: tree(l.tree), p: l.p, text: withConcepts(v.concepts, () => plain(english(ATLAS, l.shown))) });
  }
  v.own.forEach((s, i) => out.push({ kind: 'own', id: 'Mys' + letters(i), tree: tree(v.concepts.tree(s.tokens).tree),
    p: s.p, text: ownText(v.concepts, s) }));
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

// Conflicts {parts, doubts, coherent} and the bounded result for the first-order parts.
// Atlas conflicts whose claims the route accepts come from ATLAS.conflicts.
function viewCoherence(v) {
  const parts = viewParts(v), claim = c => parts.find(x => x.kind === 'accept' && x.id === c);
  const route = ATLAS.conflicts.filter(k => k.every(c => v.route.accepted.has(c))).map(k => k.map(claim));
  const conflicts = [...route, ...propConflicts(parts)]
    .map(ps => ({ parts: ps, doubts: doubtOf(ps), coherent: doubtOf(ps) >= 100 }));
  return { conflicts, bounded: folCoherence(parts) };
}

// ---- The summary ----

const quoted = t => `«${t.replace(/\.$/, '')}»`;

// "a, b and c", or "a, b, c and 4 more" past max.
function listText(items, max = 3) {
  const shown = items.slice(0, max), more = items.length - shown.length;
  if (more) return `${shown.join(', ')} and ${more} more`;
  return shown.length > 1 ? `${shown.slice(0, -1).join(', ')} and ${shown[shown.length - 1]}` : shown.join('');
}

const countText = (n, one, many) => `${n} ${n === 1 ? one : many}`;

// One paragraph from the parts of the view, in the third person.
function viewSummary(v) {
  const r = v.route, byP = s => [...s].sort((x, y) => Math.abs(r.p[y] - 0.5) - Math.abs(r.p[x] - 0.5));
  const claims = s => listText(byP(s).map(c => quoted(ATLAS.claims[c].claim)));
  const out = [r.accepted.size ? `This view accepts ${countText(r.accepted.size, 'atlas claim', 'atlas claims')}: ${claims(r.accepted)}.`
    : 'This view accepts no atlas claim yet.'];
  if (r.rejected.size) out.push(`It rejects ${claims(r.rejected)}.`);
  if (v.own.length) {
    const own = v.own.map(s => `${quoted(ownText(v.concepts, s))} (${pct(s.p)})`);
    out.push(`It adds ${countText(v.own.length, 'statement', 'statements')} of its own: ${listText(own, 4)}.`);
  }
  const defs = v.concepts.defs.map(d => quoted(d.name)), atoms = v.concepts.atoms.map(a => quoted(a.text));
  if (defs.length) out.push(`It defines ${listText(defs, 4)}.`);
  if (atoms.length) out.push(`It introduces the basic ${atoms.length === 1 ? 'concept' : 'concepts'} ${listText(atoms, 4)}.`);
  return out.join(' ');
}
