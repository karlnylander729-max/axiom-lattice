// Visitor concepts. They stay in this browser (localStorage) and in shared
// links; the atlas data never changes.
// - A definition names a statement: {id, name, tokens, reading?}. In formulas it expands
//   to its own formula before parse, so the engine and derivations see atoms only.
//   A definition with one free variable takes a slot: {def: id, args: [term]} reads by
//   its reading template ("{0} has agential integrity"; default "{0} fits «<name>»") and
//   expands to ['let', its variable, term, its formula].
// - A basic concept is a new atom: {id, text, links: [{tokens, p}], def?}. Its text
//   passes the vocabulary check. Its link statements connect it to other atoms
//   and act as premises with credence p. With def (the id of a definition with
//   no free variable) it is defined by that definition: it expands to it, and
//   takes no link statements.
// Tokens: {atom: id} (atlas atom or basic concept), {def: id, args?}, {op: word}, and
// tokens with argument slots (fol.js): {pred: name, args} (a base notion, or '='
// for "is the same thing as"), {q: 'every' | 'some', args: [variable]} and
// {use: concept, i, args: [term]} (a contested concept's i-th definition).
// - A postulate of the visitor ("My postulates") is {id, tokens}: a closed sentence that
//   every analysis and comparison uses next to the meaning postulates.
// A slot holds a variable, a constant of the definitions, or null (still empty).
// A definition may keep a free variable; a statement to analyse may not.

const OPS = { if: '(', then: ') →', and: '∧', or: '∨', not: '¬', iff: '↔', '(': '(', ')': ')' };
// The words of an operator token on screen.
const opWords = o => o === 'iff' ? 'if and only if' : o;
const NAME_RE = /^[A-Za-zà-ÿ][A-Za-zà-ÿ' -]{0,59}$/;
const TEXT_MAX = 200;
const READING_RE = /^[A-Za-zà-ÿ' -]{0,60}\{0\}[A-Za-zà-ÿ' -]{0,60}$/;

// The reading template of a definition: "{0} fits «<name>»" unless the visitor gave one.
const defReading = d => d.reading || `{0} fits «${d.name}»`;

const letters = n => (n >= 26 ? letters(Math.floor(n / 26) - 1) : '') + String.fromCharCode(97 + n % 26);

class Concepts {
  constructor(defs = [], atoms = [], posts = []) { Object.assign(this, { defs, atoms, posts }); }

  def(id) { return this.defs.find(d => d.id === id); }
  atom(id) { return this.atoms.find(a => a.id === id); }
  text(a) { return Object.hasOwn(ATLAS.atoms, a) ? ATLAS.atoms[a] : this.atom(a)?.text; }
  size() { return this.defs.length + this.posts.length + this.atoms.reduce((n, a) => n + 1 + a.links.length, 0); }
  post(id) { return this.posts.find(p => p.id === id); }

  // A new id: prefix 'Myc' (basic concept), 'Myd' (definition) or 'Myp' (postulate), then letters.
  newId(prefix) {
    for (let n = 0; ; n++) {
      const id = prefix + letters(n);
      if (!this.def(id) && !this.atom(id) && !this.post(id)) return id;
    }
  }

  // Formula string of tokens. Definitions expand, or (shown) stay as their ids.
  // `path` holds the definitions being expanded; meeting one again is a cycle.
  // lets: {id: formula text} of the definitions used with a slot (filled here).
  formula(tokens, shown, path, lets = {}) {
    const { opens, closes } = bracketScopes(tokens);
    return tokens.map((t, k) => (opens.has(k) ? '( ' : '') + this.word(t, shown, path, lets) + ' )'.repeat(closes[k] || 0)).join(' ');
  }

  // The formula text of one token. A basic concept defined by a definition
  // expands to it (shown: stays its id), as a definition token does.
  word(t, shown, path, lets) {
    if (t.op !== undefined) {
      if (!Object.hasOwn(OPS, t.op)) throw new Error('Unknown word.');
      return OPS[t.op];
    }
    if (t.def !== undefined && t.args !== undefined) return this.slotWord(t, shown, path, lets);
    if (t.args !== undefined) return slotText(t);
    if (t.atom !== undefined && this.text(t.atom) === undefined) throw new Error('Uses a deleted concept.');
    const id = t.atom !== undefined ? this.atom(t.atom)?.def : t.def;
    if (id === undefined) return t.atom;
    const d = this.def(id);
    if (!d) throw new Error('Uses a deleted concept.');
    if (path.includes(d.id)) throw new Error('The definition uses itself (a cycle).');
    return shown ? t.atom ?? d.id : `(${this.formula(d.tokens, false, [...path, d.id], lets)})`;
  }

  // A definition with a slot: "Myda(x)" (shown) or "def__Myda(x)" (expanded; its text goes to lets).
  slotWord(t, shown, path, lets) {
    const d = this.def(t.def);
    if (!d) throw new Error('Uses a deleted concept.');
    if (t.args.length !== 1 || !t.args.every(slotOk)) throw new Error('Unknown word.');
    if (t.args[0] === null) throw new Error('Fill the empty slots (…) first.');
    if (path.includes(d.id)) throw new Error('The definition uses itself (a cycle).');
    if (shown) return `${d.id}(${t.args[0]})`;
    lets[d.id] = this.formula(d.tokens, false, [...path, d.id], lets);
    return `def__${d.id}(${t.args[0]})`;
  }

  // {tree, shown} or {error}. tree: definitions expanded; shown: definitions kept.
  // self: the id of a definition whose own tokens these are (for the cycle check).
  tree(tokens, self) {
    if (!tokens.length) return { error: 'Empty statement.' };
    let expanded, shown;
    const lets = {};
    try {
      expanded = this.formula(tokens, false, self ? [self] : [], lets);
      shown = this.formula(tokens, true, []);
    } catch (e) { return { error: e.message }; }
    if (FOL_TEXT.test(expanded)) return folTrees(expanded, shown, lets);
    const prop = text => text.includes('↔') ? propTree(text) : parse(text);
    try { return { tree: prop(expanded), shown: prop(shown) }; } catch (e) { return { error: 'Not yet a complete statement.' }; }
  }

  // A link statement must use its own concept and at least one other atom.
  linkError(id, l) {
    if (this.atom(id)?.def) return 'A basic concept defined by a definition takes its logic from the definition, not from link statements.';
    const res = this.tree(l.tokens);
    if (res.error) return res.error;
    if (res.fol) return 'A link statement joins only statements used on the site, without base notions.';
    const atoms = atomsIn(res.tree);
    if (!atoms.includes(id)) return 'The link statement must use the concept itself.';
    if (atoms.every(a => a === id)) return 'The link statement must use another statement too.';
    return l.p > 0.5 && l.p <= 1 ? null : 'The credence must be above 50%.';
  }

  // Drops the definitions, basic concepts and links that no longer check (after a deletion,
  // or bad input). A basic concept's text may use definition names; without them it goes.
  prune() {
    for (let n = -1; n !== this.size();) {
      n = this.size();
      for (const a of this.atoms) if (a.def && this.atomDefError(a.id, a.def)) delete a.def;
      this.defs = this.defs.filter(d => !this.tree(d.tokens, d.id).error);
      this.atoms = this.atoms.filter(a => vocabOk(a.text, this.defs.map(d => d.name)));
      for (const a of this.atoms) a.links = a.links.filter(l => !this.linkError(a.id, l));
      this.posts = this.posts.filter(p => !this.postError(p.tokens));
    }
    return this;
  }

  // Why tokens cannot be a postulate, or null: it must be a complete sentence with every variable bound.
  postError(tokens) {
    const res = this.tree(tokens);
    if (res.error) return res.error;
    return res.free?.length ? `Free variable ${res.free.join(', ')}: a postulate needs every variable bound.` : null;
  }

  // The visitor's postulates as rows like the exported ones: [{p: ["Visitor's postulate", '', English, ''], f}].
  // p.visitor marks them. Cached until the postulates change.
  postulateRows() {
    const key = JSON.stringify(this.posts);
    if (this.postCache?.key !== key) {
      const rows = this.posts.map(x => {
        const res = this.tree(x.tokens);
        return { p: Object.assign(["Visitor's postulate", '', plain(english(ATLAS, res.shown)), ''], { visitor: true, id: x.id }), f: folLift(res.tree) };
      });
      this.postCache = { key, rows };
    }
    return this.postCache.rows;
  }

  // Why basic concept id cannot be defined by definition defId, or null. The
  // definition must check, have no free variable and not use the concept itself.
  atomDefError(id, defId) {
    const d = this.def(defId);
    if (!d) return 'Uses a deleted concept.';
    const keep = this.atom(id).def;
    this.atom(id).def = defId;
    const res = this.tree([{ atom: id }]);
    this.atom(id).def = keep;
    if (res.error) return res.error;
    return res.free?.length ? 'A basic concept is a statement: its definition needs every variable bound.' : null;
  }

  // The link statements as premises for the engine: [{id, tree, p, shown}].
  premises() {
    return this.atoms.flatMap(a => a.links.map((l, i) => ({ id: `${a.id}:${i}`, p: l.p, ...this.tree(l.tokens) })));
  }

  premise(id) { return this.premises().find(x => x.id === id); }

  pack() {
    const toks = ts => ts.map(tokenCode);
    return { d: this.defs.map(d => [d.id, d.name, toks(d.tokens), ...(d.reading ? [d.reading] : [])]),
             a: this.atoms.map(a => [a.id, a.text, a.links.map(l => [toks(l.tokens), percent(l.p)]), ...(a.def ? [a.def] : [])]),
             ...(this.posts.length ? { p: this.posts.map(x => [x.id, toks(x.tokens)]) } : {}) };
  }

  copy() { return Concepts.unpack(this.pack()); }
}

// From the compact form {d: [[id, name, tokens, reading?]], a: [[id, text, [[tokens, percent]], def?]],
// p: [[id, tokens]]},
// as stored or shared. Every item is checked; an invalid one is dropped.
Concepts.unpack = function (o) {
  const arr = x => Array.isArray(x) ? x : [];
  const rows = x => arr(x).filter(Array.isArray);
  const toks = codeTokens;
  const defs = rows(o?.d).map(([id, name, t, reading]) => ({ id: String(id), name: String(name).trim(), tokens: toks(t),
    ...(READING_RE.test(reading) ? { reading } : {}) }));
  const atoms = rows(o?.a).map(([id, text, links, def]) => ({ id: String(id), text: String(text).trim(),
    links: rows(links).map(([t, p]) => ({ tokens: toks(t), p: Number(p) / 100 })), ...(def ? { def: String(def) } : {}) }));
  const posts = rows(o?.p).map(([id, t]) => ({ id: String(id), tokens: toks(t) }));
  return checked(defs, atoms, posts);
};

// A propositional formula text with ↔ (read by the fol.js parser) as a tree of logic.js, which has
// no ↔: A ↔ B becomes (A → B) ∧ (B → A).
function propTree(text) {
  const conv = f => f[0] === 'pred' ? ['atom', f[1]]
    : f[0] === 'iff' ? ['and', ['imp', conv(f[1]), conv(f[2])], ['imp', conv(f[2]), conv(f[1])]] : [f[0], ...f.slice(1).map(conv)];
  return conv(folParse(text));
}

// Keeps items with a fresh id of the right form, a valid name or text; then prunes.
function checked(defs, atoms, posts = []) {
  const ids = new Set(), names = new Set();
  const fresh = (id, re) => re.test(id) && !Object.hasOwn(ATLAS.atoms, id) && !ids.has(id) && ids.add(id);
  const okName = n => NAME_RE.test(n) && !names.has(n.toLowerCase()) && names.add(n.toLowerCase());
  defs = defs.filter(d => okName(d.name) && fresh(d.id, /^Myd[a-z]+$/));
  const okText = t => t && t.length <= TEXT_MAX && vocabOk(t, defs.map(d => d.name));
  atoms = atoms.filter(a => okText(a.text) && fresh(a.id, /^Myc[a-z]+$/));
  return new Concepts(defs, atoms, posts.filter(p => fresh(p.id, /^Myp[a-z]+$/))).prune();
}

// Compact token codes: an operator word, .atom, =definition (=definition(x) with a slot), or a slot code.
const tokenCode = t => t.op !== undefined ? t.op : t.atom !== undefined ? '.' + t.atom
  : t.def !== undefined ? '=' + t.def + (t.args ? `(${t.args.map(x => x ?? '?').join(',')})` : '') : slotCode(t);
function codeToken(s) {
  if (s[0] === '.') return { atom: s.slice(1) };
  const m = s.match(/^=([^(]*)(?:\((.*)\))?$/);
  if (m) return m[2] === undefined ? { def: m[1] } : { def: m[1], args: m[2].split(',').map(a => a === '?' ? null : a) };
  return slotToken(s) ?? { op: s };
}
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

// This view's concepts. The saved ones load at startup (input.js), after every script: a reading
// (a postulate with a slot) needs FOL_TEXT, DEPTH and slotOk, declared further down this file.
// Loaded here, it threw, and the view lost its readings on every reload (round 33).
let concepts = new Concepts(), conceptsLoaded = false;

// Loads the saved concepts. When that fails, saveConcepts keeps the stored copy as it is.
function loadSavedConcepts() {
  try {
    concepts = Concepts.unpack(JSON.parse(localStorage.atlasConcepts || '{}'));
    conceptsLoaded = true;
  } catch (e) { concepts = new Concepts(); }
}

// Saves concepts c; never before a successful load (the stored copy would be lost).
function saveConcepts(c) {
  if (conceptsLoaded) localStorage.atlasConcepts = JSON.stringify(c.pack());
}

// ---- Quantifier scope ----
// A quantifier directly followed by "(" binds up to the matching ")". Without
// that bracket it binds as far as it can: to the end of the group around it.

const DEPTH = { '(': 1, if: 1, ')': -1, then: -1 };

// The index of the ")" that closes the bracket at k, or -1 ("then" closes "if").
function matchingBracket(tokens, k) {
  for (let i = k, d = 0; i < tokens.length; i++) {
    d += DEPTH[tokens[i].op] || 0;
    if (d === 0) return tokens[i].op === ')' ? i : -1;
  }
  return -1;
}

// {opens: quantifier indices, closes: {index of ")": count}}: each quantifier
// directly followed by "(" opens a group before it that closes after the match.
function bracketScopes(tokens) {
  const opens = new Set(), closes = {};
  tokens.forEach((t, k) => {
    const m = t.q !== undefined && tokens[k + 1]?.op === '(' ? matchingBracket(tokens, k + 1) : -1;
    if (m < 0) return;
    opens.add(k);
    closes[m] = (closes[m] || 0) + 1;
  });
  return { opens, closes };
}

// The end of an unbracketed quantifier's scope: the index where its group closes.
function scopeEnd(tokens, k) {
  for (let i = k + 1, d = 0; i < tokens.length; i++) {
    d += DEPTH[tokens[i].op] || 0;
    if (d < 0) return i;
  }
  return tokens.length;
}

const slotVars = t => t.q === undefined && t.args ? t.args.filter(a => a !== null && VAR_RE.test(a)) : [];

// Places where the scope of a quantifier may differ from what was meant:
// [{kind: 'wide' | 'outside', q: quantifier token, at: slot token}].
// wide: an unbracketed quantifier also covers a slot after "and" or "or" that uses its variable.
// outside: a slot after the bracket that closes a quantifier uses its variable, and the parsed
// result leaves that variable free (free: its free variables). Another quantifier may bind it.
function scopeNotes(tokens, free = []) {
  const out = [];
  tokens.forEach((t, k) => {
    if (t.q === undefined || !t.args[0]) return;
    const m = tokens[k + 1]?.op === '(' ? matchingBracket(tokens, k + 1) : -1;
    const span = m >= 0 ? tokens.slice(m + 1) : afterConnective(tokens.slice(k + 1, scopeEnd(tokens, k)));
    const at = span.find(x => slotVars(x).includes(t.args[0]));
    if (at && (m < 0 || free.includes(t.args[0]))) out.push({ kind: m >= 0 ? 'outside' : 'wide', q: t, at });
  });
  return out;
}

// The tokens after the first "and" or "or" outside brackets, or [].
function afterConnective(tokens) {
  for (let i = 0, d = 0; i < tokens.length; i++) {
    d += DEPTH[tokens[i].op] || 0;
    if (d === 0 && ['and', 'or'].includes(tokens[i].op)) return tokens.slice(i + 1);
  }
  return [];
}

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
// A 0-ary name is an atom or a definition; use__k_i(t) is a contested concept;
// def__id(t) a definition with a slot, whose formula text is lets[id].
function folTrees(expanded, shown, lets = {}) {
  const mark = f => {
    if (f[0] === 'pred' && !f[2].length) return ['atom', f[1]];
    const use = f[0] === 'pred' && f[1].match(/^use__(\d+)_(\d+)$/);
    if (use) return ['use', CONCEPT_NAMES[+use[1]], +use[2], f[2][0]];
    const def = f[0] === 'pred' && f[1].match(/^def__(\w+)$/);
    if (def) return slotLet(mark(folParse(lets[def[1]])), f[2]);
    if (f[0] === 'pred' || f[0] === 'eq') return f;
    if (f[0] === 'forall' || f[0] === 'exists') return [f[0], f[1], mark(f[2])];
    return [f[0], ...f.slice(1).map(mark)];
  };
  try {
    const tree = mark(folParse(expanded));
    return { tree, shown: mark(folParse(shown)), fol: true, free: freeVars(tree) };
  } catch (e) { return { error: 'Not yet a complete statement.' }; }
}

// A definition with a slot as ['let', its one free variable, the term, its tree].
function slotLet(body, args) {
  const free = freeVars(body);
  if (free.length !== 1 || args.length !== 1) throw new Error('slot needs one free variable');
  return ['let', free[0], args[0], body];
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
