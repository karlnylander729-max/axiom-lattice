// First-order formulas in the browser: the surface syntax of engine/logic.py
// and the controlled English of engine/english.py. Templates come from data.js
// (ATLAS.fol, exported by export.py), so the two sides share one source.
// Trees: ['pred', name, terms] · ['eq', s, t] · ['not', f] · [op, f, g] with op
// in and, or, imp, iff · ['forall' | 'exists', var, body] · ['atom', id] (an
// atlas atom or a concept from My concepts) · ['use', concept, i, term] (the
// i-th definition of a contested concept, said of a term) · ['let', var, term,
// body] (the expansion of a 'use': body with var bound to the term's value).
// Terms: ['var', x] · ['const', c] · ['fn', name, terms].

const FOL = ATLAS.fol;
const CONCEPT_NAMES = Object.keys(FOL.concepts);
const VAR_RE = /^[a-z][0-9]*$/;
const FOL_SYMBOLS = { '↔': '<->', '→': '->', '∨': 'or', '∧': 'and', '¬': 'not', '∀': 'forall', '∃': 'exists', '≠': '!=' };
const FOL_KEYWORDS = new Set(['not', 'and', 'or', 'forall', 'exists']);
const FOL_NODES = new Set(['pred', 'eq', 'forall', 'exists', 'iff', 'use', 'let']);
const leaf = n => VAR_RE.test(n) ? ['var', n] : ['const', n];

function folTokens(text) {
  const re = /\s*(<->|->|!=|[↔→∨∧¬∀∃≠=(),.]|[A-Za-z_][A-Za-z0-9_]*)/y, out = [];
  text = text.trim();
  while (re.lastIndex < text.length) {
    const at = re.lastIndex, m = re.exec(text);
    if (!m) throw new Error('bad formula at ' + text.slice(at));
    out.push(FOL_SYMBOLS[m[1]] || m[1]);
  }
  return out;
}

// Recursive descent, lowest precedence first: <->, ->, or, and, not / quantifier.
class FolParser {
  constructor(toks) { this.t = toks; this.i = 0; }
  peek() { return this.t[this.i]; }
  take(want) {
    const x = this.peek();
    if (x === undefined || (want && x !== want)) throw new Error(`expected ${want || 'more input'}, got ${x}`);
    this.i++;
    return x;
  }
  iff() {
    let left = this.imp();
    while (this.peek() === '<->') { this.take(); left = ['iff', left, this.imp()]; }
    return left;
  }
  imp() {
    const left = this.binary('or', () => this.binary('and', () => this.unary()));
    if (this.peek() !== '->') return left;
    this.take();
    return ['imp', left, this.imp()];
  }
  binary(op, lower) {
    let left = lower();
    while (this.peek() === op) { this.take(); left = [op, left, lower()]; }
    return left;
  }
  unary() {
    const x = this.peek();
    if (x === 'not') { this.take(); return ['not', this.unary()]; }
    if (x === 'forall' || x === 'exists') return this.quant();
    if (x !== '(') return this.atom();
    this.take();
    const f = this.iff();
    this.take(')');
    return f;
  }
  quant() {
    const kind = this.take(), vars = [];
    while (this.peek() !== '.') {
      const v = this.take();
      if (!VAR_RE.test(v)) throw new Error(`${v} is not a variable (x, y, z1, ...)`);
      vars.push(v);
    }
    this.take('.');
    if (!vars.length) throw new Error(kind + ' binds no variable');
    return vars.reduceRight((body, v) => [kind, v, body], this.iff());
  }
  atom() {
    const n = this.name(), args = this.peek() === '(' ? this.args() : [];
    if (this.peek() !== '=' && this.peek() !== '!=') return ['pred', n, args];
    const left = args.length ? ['fn', n, args] : leaf(n), op = this.take(), eq = ['eq', left, this.term()];
    return op === '=' ? eq : ['not', eq];
  }
  args() {
    this.take('(');
    const out = [this.term()];
    while (this.peek() === ',') { this.take(); out.push(this.term()); }
    this.take(')');
    return out;
  }
  term() {
    const n = this.name();
    return this.peek() === '(' ? ['fn', n, this.args()] : leaf(n);
  }
  name() {
    const x = this.take();
    if (FOL_KEYWORDS.has(x) || !/^[A-Za-z_]/.test(x)) throw new Error('expected a name, got ' + x);
    return x;
  }
}

function folParse(text) {
  const p = new FolParser(folTokens(text)), f = p.iff();
  if (p.peek() !== undefined) throw new Error('unexpected ' + p.peek());
  return f;
}

// Does the tree use first-order parts (else it is a propositional tree of logic.js)?
const isFol = n => FOL_NODES.has(n[0]) || (['not', 'and', 'or', 'imp'].includes(n[0]) && n.slice(1).some(isFol));

// ---- Controlled English (a port of engine/english.py) ----
// html: links each predicate and function word to its base notion (telescope.js).

const QUANT_EN = { forall: 'every thing', exists: 'some thing' };

const IRREGULAR = { is: 'are', has: 'have', does: 'do', was: 'were' };

// Plural verb after the subject 'we' (same rule as engine/english.py agree).
function agree(template, first) {
  const m = template.match(/^\{0\} (\S+)(.*)$/);
  if (first !== 'we' || !m) return template;
  let verb = m[1];
  if (IRREGULAR[verb]) verb = IRREGULAR[verb];
  else if (/(ches|shes|sses|xes)$/.test(verb)) verb = verb.slice(0, -2);
  else if (/s$/.test(verb) && !/ss$/.test(verb)) verb = verb.slice(0, -1);
  return `{0} ${verb}${m[2]}`;
}

function fillTemplate(template, args, link, html) {
  template = agree(template, args[0]);
  return template.split(/\{(\d)\}/).map((piece, k) => {
    if (k % 2) return args[+piece];
    if (!html || !piece.trim()) return html ? esc(piece) : piece;
    const [, lead, word, tail] = piece.match(/^(\s*)(.*?)(\s*)$/);
    return `${lead}<span class="w prim" data-kind="prim" data-key="${link}" onclick="tele(this)">${esc(word)}</span>${tail}`;
  }).join('');
}

function folTerm(t, html) {
  if (t[0] === 'var') return t[1];
  if (t[0] === 'const') return html ? esc(t[1].replace(/_/g, ' ')) : t[1].replace(/_/g, ' ');
  const args = t[2].map(a => folTerm(a, html)), fn = FOL.funcs[t[1]];
  return fn ? fillTemplate(fn[1], args, t[1], html) : `${t[1]}(${args.join(', ')})`;
}

function folPred(f, html) {
  const args = f[2].map(a => folTerm(a, html)), p = FOL.preds[f[1]];
  if (p) return fillTemplate(p[1], args, f[1], html);
  return args.length ? `${f[1]}(${args.join(', ')})` : f[1];
}

function folUse(f, html) {
  const [, name, i, term] = f, label = FOL.concepts[name][i][0];
  if (!html) return `${folTerm(term)} fits «${name}» as «${label}»`;
  return `${folTerm(term, true)} fits <span class="w concept" data-kind="concept" data-key="${esc(name)}|${i}"
    onclick="tele(this)">«${esc(name)}» as «${esc(label)}»</span>`;
}

const chainOf = (f, op) => f[0] === op ? [...chainOf(f[1], op), ...chainOf(f[2], op)] : [f];

function folEnglish(f, html = false) {
  const en = g => folEnglish(g, html);
  const wrap = g => ['pred', 'eq', 'not', 'atom', 'use'].includes(g[0]) ? en(g) : `(${en(g)})`;
  const same = (g, verb) => `${folTerm(g[1], html)} ${verb} the same thing as ${folTerm(g[2], html)}`;
  switch (f[0]) {
    case 'pred': return folPred(f, html);
    case 'atom': return html ? atomHTML(f[1]) : concepts.text(f[1]) ?? f[1];
    case 'use': return folUse(f, html);
    case 'eq': return same(f, 'is');
    case 'not': return f[1][0] === 'eq' ? same(f[1], 'is not') : `it is not the case that ${wrap(f[1])}`;
    case 'forall': case 'exists': {
      const body = en(f[2]), bin = ['and', 'or', 'iff'].includes(f[2][0]);
      return `${QUANT_EN[f[0]]} ${f[1]} is such that ${bin ? `(${body})` : body}`;
    }
    case 'imp': return `if ${wrap(f[1])}, then ${wrap(f[2])}`;
    case 'iff': return `${wrap(f[1])} if and only if ${wrap(f[2])}`;
    default: return chainOf(f, f[0]).map(wrap).join(` ${f[0]} `);
  }
}

// ---- Structure ----

function termVars(t) {
  return t[0] === 'var' ? [t[1]] : t[0] === 'fn' ? t[2].flatMap(termVars) : [];
}

function freeVars(f) {
  switch (f[0]) {
    case 'pred': return [...new Set(f[2].flatMap(termVars))];
    case 'eq': return [...new Set([...termVars(f[1]), ...termVars(f[2])])];
    case 'atom': return [];
    case 'use': return termVars(f[3]);
    case 'forall': case 'exists': return freeVars(f[2]).filter(v => v !== f[1]);
    case 'let': return [...new Set([...termVars(f[2]), ...freeVars(f[3]).filter(v => v !== f[1])])];
    default: return [...new Set(f.slice(1).flatMap(freeVars))];
  }
}

// Every node of a tree (formulas only, not terms), in order.
function folNodes(f) {
  const kids = { not: [1], and: [1, 2], or: [1, 2], imp: [1, 2], iff: [1, 2], forall: [2], exists: [2], let: [3] }[f[0]] || [];
  return [f, ...kids.flatMap(k => folNodes(f[k]))];
}

const folAtoms = f => folNodes(f).filter(n => n[0] === 'atom').map(n => n[1]);

// Predicate and function names of a tree.
function folSymbols(f) {
  const fromTerm = t => t[0] === 'fn' ? [t[1], ...t[2].flatMap(fromTerm)] : [];
  return [...new Set(folNodes(f).flatMap(n => n[0] === 'pred' ? [n[1], ...n[2].flatMap(fromTerm)]
    : n[0] === 'eq' ? [...fromTerm(n[1]), ...fromTerm(n[2])] : n[0] === 'let' ? fromTerm(n[2]) : []))];
}

// ---- From atoms to base notions ----

const folCache = new Map();
const folCached = text => { if (!folCache.has(text)) folCache.set(text, folParse(text)); return folCache.get(text); };

// The definition of an atlas atom over base notions, or null.
const atomDefinition = id => Object.hasOwn(FOL.defs, id) ? folCached(FOL.defs[id][0]) : null;

// Each atom with a definition becomes it; each 'use' becomes its 'let' expansion.
// Atoms without a definition stay (0-ary statements). Works on propositional trees too.
function folLift(f) {
  if (f[0] === 'atom') return atomDefinition(f[1]) ?? f;
  if (f[0] === 'use') return useExpansion(f[1], f[2], f[3]);
  if (['pred', 'eq'].includes(f[0])) return f;
  if (f[0] === 'let') return [f[0], f[1], f[2], folLift(f[3])];
  if (f[0] === 'forall' || f[0] === 'exists') return [f[0], f[1], folLift(f[2])];
  return [f[0], ...f.slice(1).map(folLift)];
}

function useExpansion(name, i, term) {
  const [, v, formula] = FOL.concepts[name][i];
  return ['let', v, term, folCached(formula)];
}

// {name: {atoms, concepts}}: for each base notion or function, the atoms whose
// definitions use it and the contested concepts ([name, i]) that use it.
let NOTION_USES = null;
function notionUses() {
  if (NOTION_USES) return NOTION_USES;
  NOTION_USES = {};
  const add = (n, key, x) => { (NOTION_USES[n] ??= { atoms: [], concepts: [] })[key].push(x); };
  for (const a in FOL.defs) folSymbols(atomDefinition(a)).forEach(n => add(n, 'atoms', a));
  for (const c of CONCEPT_NAMES) {
    FOL.concepts[c].forEach((d, i) => folSymbols(folCached(d[2])).forEach(n => add(n, 'concepts', [c, i])));
  }
  return NOTION_USES;
}

// Base notions a statement names itself: its own and those of the contested concepts it uses.
function ownSymbols(f) {
  const uses = folNodes(f).filter(n => n[0] === 'use').map(n => useExpansion(n[1], n[2], n[3]));
  return [...new Set([f, ...uses].flatMap(folSymbols))];
}
