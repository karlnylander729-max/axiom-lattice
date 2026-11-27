// Visitor concepts. They stay in this browser (localStorage) and in shared
// links; the atlas data never changes.
// - A definition names a statement: {id, name, tokens}. In formulas it expands
//   to its own formula before parse, so the engine and derivations see atoms only.
// - A basic concept is a new atom: {id, text, links: [{tokens, p}]}. Its text
//   passes the vocabulary check. Its link statements connect it to other atoms
//   and act as premises with credence p.
// Tokens: {atom: id} (atlas atom or basic concept), {def: id}, {op: word}, and
// tokens with argument slots (fol.js): {pred: name, args} (a base notion, or '='
// for "is the same thing as"), {q: 'every' | 'some', args: [variable]} and
// {use: concept, i, args: [term]} (a contested concept's i-th definition).
// A slot holds a variable, a constant of the definitions, or null (still empty).
// A definition may keep a free variable; a statement to analyse may not.

const OPS = { if: '(', then: ') →', and: '∧', or: '∨', not: '¬', '(': '(', ')': ')' };
const NAME_RE = /^[A-Za-zà-ÿ][A-Za-zà-ÿ' -]{0,59}$/;
const TEXT_MAX = 200;

const letters = n => (n >= 26 ? letters(Math.floor(n / 26) - 1) : '') + String.fromCharCode(97 + n % 26);

class Concepts {
  constructor(defs = [], atoms = []) { this.defs = defs; this.atoms = atoms; }

  def(id) { return this.defs.find(d => d.id === id); }
  atom(id) { return this.atoms.find(a => a.id === id); }
  text(a) { return Object.hasOwn(ATLAS.atoms, a) ? ATLAS.atoms[a] : this.atom(a)?.text; }
  size() { return this.defs.length + this.atoms.reduce((n, a) => n + 1 + a.links.length, 0); }

  // A new id: prefix 'Myc' (basic concept) or 'Myd' (definition), then letters.
  newId(prefix) {
    for (let n = 0; ; n++) if (!this.def(prefix + letters(n)) && !this.atom(prefix + letters(n))) return prefix + letters(n);
  }

  // Formula string of tokens. Definitions expand, or (shown) stay as their ids.
  // `path` holds the definitions being expanded; meeting one again is a cycle.
  formula(tokens, shown, path) {
    return tokens.map(t => {
      if (t.op !== undefined) {
        if (!Object.hasOwn(OPS, t.op)) throw new Error('Unknown word.');
        return OPS[t.op];
      }
      if (t.atom !== undefined) {
        if (this.text(t.atom) === undefined) throw new Error('Uses a deleted concept.');
        return t.atom;
      }
      if (t.args !== undefined) return slotText(t);
      const d = this.def(t.def);
      if (!d) throw new Error('Uses a deleted concept.');
      if (path.includes(d.id)) throw new Error('The definition uses itself (a cycle).');
      return shown ? d.id : `(${this.formula(d.tokens, false, [...path, d.id])})`;
    }).join(' ');
  }

  // {tree, shown} or {error}. tree: definitions expanded; shown: definitions kept.
  // self: the id of a definition whose own tokens these are (for the cycle check).
  tree(tokens, self) {
    if (!tokens.length) return { error: 'Empty statement.' };
    let expanded, shown;
    try {
      expanded = this.formula(tokens, false, self ? [self] : []);
      shown = this.formula(tokens, true, []);
    } catch (e) { return { error: e.message }; }
    if (FOL_TEXT.test(expanded)) return folTrees(expanded, shown);
    try { return { tree: parse(expanded), shown: parse(shown) }; } catch (e) { return { error: 'Not yet a complete statement.' }; }
  }

  // A link statement must use its own concept and at least one other atom.
  linkError(id, l) {
    const res = this.tree(l.tokens);
    if (res.error) return res.error;
    if (res.fol) return 'A link statement joins atlas statements only, without base notions.';
    const atoms = atomsIn(res.tree);
    if (!atoms.includes(id)) return 'The link statement must use the concept itself.';
    if (atoms.every(a => a === id)) return 'The link statement must use another statement too.';
    return l.p > 0.5 && l.p <= 1 ? null : 'The credence must be above 50%.';
  }

  // Drops the definitions and links that no longer check (after a deletion, or bad input).
  prune() {
    for (let n = -1; n !== this.size();) {
      n = this.size();
      this.defs = this.defs.filter(d => !this.tree(d.tokens, d.id).error);
      for (const a of this.atoms) a.links = a.links.filter(l => !this.linkError(a.id, l));
    }
    return this;
  }

  // The link statements as premises for the engine: [{id, tree, p, shown}].
  premises() {
    return this.atoms.flatMap(a => a.links.map((l, i) => ({ id: `${a.id}:${i}`, p: l.p, ...this.tree(l.tokens) })));
  }

  premise(id) { return this.premises().find(x => x.id === id); }

  pack() {
    const toks = ts => ts.map(tokenCode);
    return { d: this.defs.map(d => [d.id, d.name, toks(d.tokens)]),
             a: this.atoms.map(a => [a.id, a.text, a.links.map(l => [toks(l.tokens), percent(l.p)])]) };
  }

  copy() { return Concepts.unpack(this.pack()); }
}

// From the compact form {d: [[id, name, tokens]], a: [[id, text, [[tokens, percent]]]]},
// as stored or shared. Every item is checked; an invalid one is dropped.
Concepts.unpack = function (o) {
  const arr = x => Array.isArray(x) ? x : [];
  const rows = x => arr(x).filter(Array.isArray);
  const toks = codeTokens;
  const defs = rows(o?.d).map(([id, name, t]) => ({ id: String(id), name: String(name).trim(), tokens: toks(t) }));
  const atoms = rows(o?.a).map(([id, text, links]) => ({ id: String(id), text: String(text).trim(),
    links: rows(links).map(([t, p]) => ({ tokens: toks(t), p: Number(p) / 100 })) }));
  return checked(defs, atoms);
};

// Keeps items with a fresh id of the right form, a valid name or text; then prunes.
function checked(defs, atoms) {
  const ids = new Set(), names = new Set();
  const fresh = (id, re) => re.test(id) && !Object.hasOwn(ATLAS.atoms, id) && !ids.has(id) && ids.add(id);
  const okText = t => t && t.length <= TEXT_MAX && vocabOk(t);
  const okName = n => NAME_RE.test(n) && !names.has(n.toLowerCase()) && names.add(n.toLowerCase());
  atoms = atoms.filter(a => okText(a.text) && fresh(a.id, /^Myc[a-z]+$/));
  defs = defs.filter(d => okName(d.name) && fresh(d.id, /^Myd[a-z]+$/));
  return new Concepts(defs, atoms).prune();
}

// Compact token codes: an operator word, .atom, =definition, or a slot code.
const tokenCode = t => t.op !== undefined ? t.op : t.atom !== undefined ? '.' + t.atom
  : t.def !== undefined ? '=' + t.def : slotCode(t);
const codeToken = s => s[0] === '.' ? { atom: s.slice(1) } : s[0] === '=' ? { def: s.slice(1) } : slotToken(s) ?? { op: s };
// Tokens from a stored or shared list; anything but a non-empty string is dropped.
const codeTokens = x => (Array.isArray(x) ? x : []).filter(s => typeof s === 'string' && s).map(codeToken);

// Base64url of UTF-8 JSON, for the parameters of a shared link. fromB64url throws on bad input.
function toB64url(o) {
  const bytes = new TextEncoder().encode(JSON.stringify(o));
  return btoa(Array.from(bytes, b => String.fromCharCode(b)).join('')).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

function fromB64url(code) {
  const bin = atob(code.replace(/-/g, '+').replace(/_/g, '/'));
  return JSON.parse(new TextDecoder().decode(Uint8Array.from(bin, ch => ch.charCodeAt(0))));
}

const encodeConcepts = c => c.size() ? toB64url(c.pack()) : '';

function decodeConcepts(code) {
  try { return Concepts.unpack(fromB64url(code)); } catch (e) { return new Concepts(); }
}

function loadConcepts() {
  try { return Concepts.unpack(JSON.parse(localStorage.atlasConcepts || '{}')); } catch (e) { return new Concepts(); }
}

function saveConcepts(c) { localStorage.atlasConcepts = JSON.stringify(c.pack()); }

let concepts = loadConcepts();

// ---- Tokens with argument slots ----

// The text of a first-order formula: a name directly before "(", a quantifier or "=".
// Atom ids start with a capital letter and are followed by a space, so they never match.
const FOL_TEXT = /[a-z0-9_]\(|\bforall\b|\bexists\b|=/;
const SLOT_ARITY = t => t.pred === '=' ? 2 : t.pred !== undefined ? FOL.preds[t.pred]?.[0] : 1;
const slotOk = a => a === null || VAR_RE.test(a) || FOL.consts.includes(a);

// The formula text of a slot token. Throws on an unknown word or an empty slot.
function slotText(t) {
  const known = t.pred !== undefined ? t.pred === '=' || Object.hasOwn(FOL.preds, t.pred)
    : t.q !== undefined ? ['every', 'some'].includes(t.q) : Boolean(FOL.concepts[t.use]?.[t.i]);
  if (!known || t.args.length !== SLOT_ARITY(t) || !t.args.every(slotOk) || (t.q && !VAR_RE.test(t.args[0] ?? 'x'))) {
    throw new Error('Unknown word.');
  }
  if (t.args.includes(null)) throw new Error('Fill the empty slots (…) first.');
  if (t.q) return `${t.q === 'every' ? 'forall' : 'exists'} ${t.args[0]}.`;
  if (t.pred === '=') return `${t.args[0]} = ${t.args[1]}`;
  if (t.pred !== undefined) return `${t.pred}(${t.args.join(', ')})`;
  return `use__${CONCEPT_NAMES.indexOf(t.use)}_${t.i}(${t.args[0]})`;
}

// Compact codes: /name(x,we) · @every(x) · %concept#i(x); '?' marks an empty slot.
function slotCode(t) {
  const a = t.args.map(x => x ?? '?').join(',');
  return t.pred !== undefined ? `/${t.pred}(${a})` : t.q !== undefined ? `@${t.q}(${a})` : `%${t.use}#${t.i}(${a})`;
}

function slotToken(s) {
  const m = typeof s === 'string' && s.match(/^([/@%])(.*)\((.*)\)$/);
  if (!m) return null;
  const args = m[3] ? m[3].split(',').map(a => a === '?' ? null : a) : [];
  if (m[1] === '/') return { pred: m[2], args };
  if (m[1] === '@') return { q: m[2], args };
  const k = m[2].lastIndexOf('#');
  return { use: m[2].slice(0, k), i: Number(m[2].slice(k + 1)), args };
}

// {tree, shown, fol, free} from formula texts in the first-order syntax.
// A 0-ary name is an atom or a definition; use__k_i(t) is a contested concept.
function folTrees(expanded, shown) {
  const mark = f => {
    if (f[0] === 'pred' && !f[2].length) return ['atom', f[1]];
    const use = f[0] === 'pred' && f[1].match(/^use__(\d+)_(\d+)$/);
    if (use) return ['use', CONCEPT_NAMES[+use[1]], +use[2], f[2][0]];
    if (f[0] === 'pred' || f[0] === 'eq') return f;
    if (f[0] === 'forall' || f[0] === 'exists') return [f[0], f[1], mark(f[2])];
    return [f[0], ...f.slice(1).map(mark)];
  };
  try {
    const tree = mark(folParse(expanded));
    return { tree, shown: mark(folParse(shown)), fol: true, free: freeVars(tree) };
  } catch (e) { return { error: 'Not yet a complete statement.' }; }
}

// ---- Comparison of two visitors' concepts (for the crux finder) ----
// Basic concepts match by text, definitions by name. A matching pair has the
// same meaning when the formulas are equivalent: a definition's expansion, or
// the conjunction of a basic concept's links. Both sides' basic concepts get
// shared ids by text, so that the formulas can be compared.

const renameAtoms = (t, f) => !Array.isArray(t) ? t : t[0] === 'atom' ? ['atom', f(t[1])] : t.map(x => renameAtoms(x, f));
const equivalent = (x, y) => !satisfiable([x, notTree(y)]) && !satisfiable([notTree(x), y]);

function sharedIds(a, b) {
  const texts = [...new Set([...a.atoms, ...b.atoms].map(x => x.text))];
  const id = new Map(texts.map((t, i) => [t, 'Myz' + letters(i)]));
  return c => x => c.atom(x) ? id.get(c.atom(x).text) : x;
}

function linksTree(c, x) {
  const trees = x.links.map(l => c.tree(l.tokens).tree);
  return trees.length ? trees.reduce((s, t) => ['and', s, t]) : null;
}

// 'same', 'differ' or (first-order, no difference found in small models) 'open'.
function sameMeaning(s, t) {
  if (!isFol(s) && !isFol(t)) return equivalent(s, t) ? 'same' : 'differ';
  if (JSON.stringify(s) === JSON.stringify(t)) return 'same';
  const iff = ['iff', folLift(s), folLift(t)];
  return countermodel([], freeVars(iff).reduce((f, v) => ['forall', v, f], iff)).countermodel ? 'differ' : 'open';
}

// Rows {kind, label, status}; status: 'same', 'differ', 'open', 'here' (this side only), 'there'.
function compareConcepts(a, b) {
  const ids = sharedIds(a, b), out = [];
  const status = (x, y, tree) => !y ? 'here' : !x ? 'there' : meaning(tree(a, x), tree(b, y));
  const meaning = (s, t) => !s && !t ? 'same' : !s || !t ? 'differ'
    : sameMeaning(renameAtoms(s, ids(a)), renameAtoms(t, ids(b)));
  const defTree = (c, d) => c.tree(d.tokens).tree;
  const names = new Set([...a.defs, ...b.defs].map(d => d.name.toLowerCase()));
  for (const n of names) {
    const [x, y] = [a.defs, b.defs].map(ds => ds.find(d => d.name.toLowerCase() === n));
    out.push({ kind: 'definition', label: (x || y).name, status: status(x, y, defTree) });
  }
  for (const t of new Set([...a.atoms, ...b.atoms].map(x => x.text))) {
    const [x, y] = [a.atoms, b.atoms].map(xs => xs.find(z => z.text === t));
    out.push({ kind: 'basic concept', label: t, status: status(x, y, linksTree) });
  }
  return out;
}
