// A visitor's definition (concepts.js) against the atlas: how it relates to the
// definitions of related contested concepts (or, for a relation, to two-place base
// notions), and what it settles among atlas claims. Each verdict comes from the prover
// (proved) or bounded model search (a counterexample is definitive; else open). Labels:
// equivalent, entails, is entailed by, incompatible, independent, open.

const RELATE_MS = 400;        // per search
const MATRIX_MS = 8000;       // per matrix

// A definition with exactly one free variable: {v, f} (f lifted), or null.
function defOfOne(c, id) {
  const res = c.tree(c.def(id).tokens, id);
  return res.tree && res.free?.length === 1 ? { v: res.free[0], f: folLift(res.tree) } : null;
}

// A definition with exactly two free variables (a relation): {vs, f}, or null. Its places
// follow its variables in alphabetical order.
function defOfTwo(c, id) {
  const res = c.tree(c.def(id).tokens, id);
  return res.tree && res.free?.length === 2 ? { vs: [...res.free].sort(), f: folLift(res.tree) } : null;
}

// ---- Topic: the debates a formula's base notions point to ----

const DEBATE_NOTIONS = {};

// The base notions the atom definitions of debate d use: {name: number of its atoms that use it}.
function debateNotions(d) {
  if (!DEBATE_NOTIONS[d.id]) {
    const count = DEBATE_NOTIONS[d.id] = {};
    d.atoms.map(atomDefinition).filter(Boolean).forEach(f => folSymbols(f).forEach(n => { count[n] = (count[n] || 0) + 1; }));
  }
  return DEBATE_NOTIONS[d.id];
}

const kindName = k => kindWord(k).replace(/^(a|an) /, '');
const conceptHead = name => name.replace(/ \(.*\)$/, '').toLowerCase();

// The contested concepts named by a kind among the notions: person(x) names «person» and
// «person (bearer of a right to life)».
function kindConcepts(notions) {
  const heads = new Set(notions.filter(n => FOL.kinds.includes(n)).map(kindName));
  return CONCEPT_NAMES.filter(c => heads.has(conceptHead(c)));
}

// The atoms of debate d built from a definition of contested concept name: the atom's
// definition uses every base notion of that concept definition.
function coverAtoms(name, d) {
  const own = FOL.concepts[name].map(c => folSymbols(folCached(c[2]))).filter(list => list.length);
  return d.atoms.filter(a => {
    const f = atomDefinition(a), set = f && new Set(folSymbols(f));
    return set && own.some(list => list.every(n => set.has(n)));
  });
}

// Is contested concept name used in debate d (an atom of d is built from one of its definitions)?
const usedIn = (name, d) => coverAtoms(name, d).length > 0;

// Debates ranked by how strongly formula f points to them: per base notion of f, the share of
// the atoms using it that sit in the debate; plus, per contested concept a kind of f names,
// the number of the debate's atoms built from its definitions. [{d, score}], highest first, none at 0.
function topicDebates(f) {
  const notions = folSymbols(f), named = kindConcepts(notions);
  const share = (n, d) => { const atoms = notionUses()[n]?.atoms ?? []; return atoms.length ? atoms.filter(a => d.atoms.includes(a)).length / atoms.length : 0; };
  const score = d => notions.reduce((sum, n) => sum + share(n, d), 0) + named.reduce((sum, c) => sum + coverAtoms(c, d).length, 0);
  return ATLAS.debates.map(d => ({ d, score: score(d) })).filter(x => x.score > 0).sort((a, b) => b.score - a.score);
}

// The debates of the topic: the top debate and those at least half as strongly pointed to (at most 3).
function topicOf(f) {
  const ranked = topicDebates(f);
  return ranked.filter(x => x.score >= ranked[0].score / 2).slice(0, 3);
}

// The contested concepts related to a one-place formula f, most related first: [{name, shared, score}].
// shared: they share vocabulary (a base notion other than a kind, or a kind f uses is the concept's
// own name, as person(x) and «person»). Else the topic links them: the concept is used in a
// debate f's base notions point to. Shared ones come first, then by score.
function relatedConcepts(f) {
  const syms = folSymbols(f), words = syms.filter(n => !FOL.kinds.includes(n));
  const named = kindConcepts(syms), topics = topicOf(f);
  return CONCEPT_NAMES.map(name => {
    const notions = new Set(FOL.concepts[name].flatMap(c => folSymbols(folCached(c[2]))));
    const common = words.filter(n => notions.has(n)).length, kind = named.includes(name);
    const topic = topics.filter(x => usedIn(name, x.d)).reduce((sum, x) => sum + x.score, 0);
    return { name, shared: common > 0 || kind, score: 2 * common + (kind ? 3 : 0) + topic };
  }).filter(x => x.score > 0).sort((a, b) => b.shared - a.shared || b.score - a.score);
}

// The two-place base notions to compare with a relation f, each in both orders: those f uses
// (shared vocabulary), then those the atom definitions of its topic debates use. [{pred, flip, shared}]
function relatedRelations(f) {
  const two = n => FOL.preds[n]?.[0] === 2, own = folSymbols(f).filter(two);
  const near = topicOf(f).flatMap(x => Object.keys(debateNotions(x.d))).filter(n => two(n) && !own.includes(n));
  const list = [...own.map(pred => ({ pred, shared: true })), ...[...new Set(near)].map(pred => ({ pred, shared: false }))];
  return list.flatMap(x => [{ ...x, flip: false }, { ...x, flip: true }]);
}

// "every x: if A(x) then B(x)" with A, B formulas of one free variable {v, f}.
const everyIf = (a, b) => ['forall', 'x', ['imp', ['let', a.v, ['var', 'x'], a.f], ['let', b.v, ['var', 'x'], b.f]]];
const noBoth = (a, b) => ['forall', 'x', ['not', ['and', ['let', a.v, ['var', 'x'], a.f], ['let', b.v, ['var', 'x'], b.f]]]];

// The verdicts of decide (prover.js) on the goals {forward, backward, apart}, and their label.
function verdicts(goals, ms) {
  const post = postulatePremises(Object.values(goals));
  const out = { forward: decide(post, goals.forward, ms), backward: decide(post, goals.backward, ms) };
  if (!out.forward.proof && !out.backward.proof) out.apart = decide(post, goals.apart, ms);
  return { ...out, label: relationLabel(out) };
}

// The relation of definition d to contested concept definition [name, i]:
// {label, forward, backward, apart} with the verdicts of decide (prover.js).
// forward: every d is the concept; backward: the converse; apart: nothing is both.
function relation(d, name, i, ms = RELATE_MS) {
  const [, v, text] = FOL.concepts[name][i], c = { v, f: folCached(text) };
  return verdicts({ forward: everyIf(d, c), backward: everyIf(c, d), apart: noBoth(d, c) }, ms);
}

// The relation of a two-place definition d {vs, f} to base notion pred, said of its places in
// order (flip: the other way round). Same verdicts and labels as relation.
function pairRelation(d, pred, flip, ms = RELATE_MS) {
  const [a, b] = d.vs.map(v => ['var', v]), p = ['pred', pred, flip ? [b, a] : [a, b]];
  const all = g => ['forall', d.vs[0], ['forall', d.vs[1], g]];
  return verdicts({ forward: all(['imp', d.f, p]), backward: all(['imp', p, d.f]), apart: all(['not', ['and', d.f, p]]) }, ms);
}

function relationLabel({ forward: f, backward: b, apart: a }) {
  if (f.proof && b.proof) return 'equivalent';
  if (f.proof) return 'entails';
  if (b.proof) return 'is entailed by';
  if (a?.proof) return 'incompatible';
  return f.countermodel && b.countermodel && a?.countermodel ? 'independent' : 'open';
}

// The matrix of definition id against each definition of the related concepts (or, for a
// relation, the related two-place base notions): {rows: [{name, i, shared, label, rel}] or
// [{pred, flip, shared, label, rel}], skipped: number left at the time limit, total, id, c,
// vs (a relation's variables)} or {error}.
function relationMatrix(c, id, budgetMs) { return drain(matrixSteps(c, id, budgetMs)); }

// The cells of the matrix and how to check one: {cells, check, vs?}, or null.
function matrixPlan(c, id) {
  const one = defOfOne(c, id);
  if (one) {
    const cells = relatedConcepts(one.f).flatMap(x => FOL.concepts[x.name].map((_, i) => ({ name: x.name, i, shared: x.shared })));
    return { cells, check: x => relation(one, x.name, x.i) };
  }
  const two = defOfTwo(c, id);
  return two && { cells: relatedRelations(two.f), check: x => pairRelation(two, x.pred, x.flip), vs: two.vs };
}

// relationMatrix, one cell at a time: yields the matrix so far before the first cell and
// after each one; returns it at the end. The budget counts only the time spent in the steps.
function* matrixSteps(c, id, budgetMs = MATRIX_MS) {
  const plan = matrixPlan(c, id);
  if (!plan) return { error: 'The comparison needs a definition with one free variable (such as x), or two for a relation.' };
  const m = { rows: [], skipped: 0, total: plan.cells.length, id, c, vs: plan.vs };
  let spent = 0;
  yield m;
  for (const x of plan.cells) {
    const start = Date.now();
    if (spent > budgetMs) { m.skipped++; continue; }
    const rel = plan.check(x);
    m.rows.push({ ...x, label: rel.label, rel });
    spent += Date.now() - start;
    yield m;
  }
  return m;
}

// ---- No connection: why an analysis settles no atlas claim ----

// The most related debate of an analysis (bounded.js FolAnalysis), the base notions of the
// statement (mine), the base notions of the debate's claims it never touches (theirs, kinds
// last), and the claims of the debate that it can reach at all (reached): a claim is out of
// reach when it shares no base notion or atom with the statement, its premises and the meaning
// postulates linked to them. A claim out of reach follows only if it holds without the statement
// or the premises contradict each other. {debate, mine, theirs, reached} or null.
function noConnection(an) {
  const mine = folSymbols(an.s), top = topicDebates(an.s)[0];
  if (!top) return null;
  const count = debateNotions(top.d), kindLast = n => FOL.kinds.includes(n) ? 1 : 0;
  const theirs = Object.keys(count).filter(n => !mine.includes(n)).sort((a, b) => kindLast(a) - kindLast(b) || count[b] - count[a]);
  const own = [an.s, ...an.base.map(c => an.lifted(c))];
  const reach = new Set([...own, ...relevantPostulates(own).map(r => r.f)].flatMap(linkNames));
  const reached = top.d.claims.filter(c => linkNames(folLift(parse(ATLAS.claims[c].formula))).some(n => reach.has(n)));
  return { debate: top.d, mine: [...mine].sort((a, b) => kindLast(a) - kindLast(b)), theirs, reached };
}

// ---- The sample subject of a definition with a slot ----

// The places of base notions that the atlas fills with «we» ("knows:0"), in its atom definitions and
// contested concepts, and the first place of person, agent and human: the places for people.
let PERSON_PLACES = null;
const wePlaces = f => folNodes(f).filter(n => n[0] === 'pred')
  .flatMap(n => n[2].map((a, k) => a[0] === 'const' && a[1] === 'we' ? `${n[1]}:${k}` : null)).filter(Boolean);
function personPlaces() {
  if (!PERSON_PLACES) {
    const formulas = [...Object.values(FOL.defs).map(d => d[0]), ...CONCEPT_NAMES.flatMap(n => FOL.concepts[n].map(d => d[2]))];
    PERSON_PLACES = new Set(['person:0', 'agent:0', 'human:0', ...formulas.flatMap(t => wePlaces(folCached(t)))]);
  }
  return PERSON_PLACES;
}

// Whether variable v of tree f stands for a person: it fills a place for people, directly or
// through a contested concept or a definition with a slot (a 'let' that binds a variable to v).
function personVar(f, v) {
  const isV = t => t[0] === 'var' && t[1] === v;
  return folNodes(f).some(n => n[0] === 'pred' ? n[2].some((a, k) => isV(a) && personPlaces().has(`${n[1]}:${k}`))
    : n[0] === 'use' ? isV(n[3]) && personVar(useExpansion(n[1], n[2], n[3])[3], FOL.concepts[n[1]][n[2]][1])
    : n[0] === 'let' && isV(n[2]) && personVar(n[3], n[1]));
}

// The statement a definition with one free variable v makes, said of a sample subject by its sort:
// «we» when v stands for a person, else «something» (some thing fits it). {tree, of: 'we' | 'something'}.
const sampleStatement = (tree, v) => personVar(tree, v)
  ? { tree: ['let', v, ['const', 'we'], tree], of: 'we' } : { tree: ['exists', v, tree], of: 'something' };

// What a definition settles in the atlas, as a FolAnalysis (bounded.js) of the statement it
// makes: itself when closed; with one free variable, said of its sample subject (sampleStatement).
// {analysis, of: 'itself' | 'we' | 'something'} or {error}. r: a route (for the claims' formulas).
function definitionStatement(c, id, r) {
  const res = c.tree(c.def(id).tokens, id);
  if (res.error) return { error: res.error };
  const free = res.free ?? [];
  if (free.length > 1) return { error: 'A definition with more than one free variable makes no statement to check.' };
  const st = free.length ? sampleStatement(res.tree, free[0]) : { tree: res.tree, of: 'itself' };
  return { analysis: new FolAnalysis(st.tree, r, false), of: st.of };
}

// The definitions a token list uses, directly or inside other definitions and defined basic concepts.
function defsUsed(c, tokens, seen = new Set()) {
  for (const t of tokens) {
    const id = t.def ?? (t.atom !== undefined ? c.atom(t.atom)?.def : undefined);
    if (id === undefined || seen.has(id) || !c.def(id)) continue;
    seen.add(id);
    defsUsed(c, c.def(id).tokens, seen);
  }
  return [...seen];
}
