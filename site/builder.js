// The statement builder and its analysis (the philosophy engine).
// A statement is a list of tokens: atoms from the atlas, concepts from
// My concepts (concepts.js) and the words if, then, and, or, not, ( and ).
// The statement builder and definitions also offer base notions with argument
// slots, contested concepts, every, some and "is the same thing as" (fol.js);
// a slot takes a variable or a constant of the definitions.
// Results show their support first (view A); "Show steps" expands a
// numbered derivation (view B).

// Tokens to {tree, shown} or {error}; definitions from My concepts expand (concepts.js).
const tokensToTree = (tokens, self) => concepts.tree(tokens, self);

const FOL_VARS = ['x', 'y', 'z', 'w', 'v', 'u'];

const slotLabel = x => VAR_RE.test(x) ? x : constLabel(x);

// The words of a slot token, with … for an empty slot.
function slotWords(t) {
  const a = t.args.map(x => x === null ? '…' : slotLabel(x));
  if (t.q !== undefined) return `${t.q} ${a[0]}`;
  if (t.def !== undefined) return concepts.def(t.def) ? fillTemplate(defReading(concepts.def(t.def)), a) : '?';
  if (t.pred === '=') return `${a[0]} is the same thing as ${a[1]}`;
  if (t.pred !== undefined) return fillTemplate(FOL.preds[t.pred]?.[1] ?? '?', a);
  return `${a[0]} ${a[0] === 'we' ? 'fit' : 'fits'} «${t.use}» as «${FOL.concepts[t.use]?.[t.i]?.[0] ?? '?'}»`;
}

function tokenChips(tokens) {
  const chip = t => t.op !== undefined ? `<span class="tok op">${esc(opWords(t.op))}</span>`
    : t.def !== undefined ? `<span class="tok def">${esc(t.args ? slotWords(t) : concepts.def(t.def)?.name ?? '?')}</span>`
    : t.q !== undefined ? `<span class="tok op">${esc(slotWords(t))}</span>`
    : t.args !== undefined ? `<span class="tok prim">${esc(slotWords(t))}</span>`
    : `<span class="tok atom">${esc(concepts.text(t.atom) ?? '?')}</span>`;
  return tokens.map(chip).join(' ') || '<span class="muted">No words yet.</span>';
}

// Matches for the search box: definitions and basic concepts from My concepts, then atlas atoms.
// Does a query word name the base notion (its name or one of its words, after lemmas)?
function notionWordHit(q, [n, p]) {
  const words = q.toLowerCase().split(/\s+/).filter(w => w && !STOP_WORDS.has(w));
  return words.some(w => lemmas(w).some(l => l === n || p[3].includes(l)));
}

// Base notions and contested concepts that match the words (for the search box).
// Base notions named by a query word come first.
function notionPicks(hit, q) {
  const named = e => notionWordHit(q, e) ? 0 : 1;
  const prims = Object.entries(FOL.preds).filter(([n, p]) => hit(`${n} ${p[3].join(' ')} ${p[1]}`))
    .sort((a, b) => named(a) - named(b)).slice(0, 6)
    .map(([n, p]) => `<button class="pick" onclick="app.addPred('${n}')"><b>${esc(fillTemplate(p[1], Array(p[0]).fill('…')))}</b><span class="muted"> · base notion</span></button>`);
  const uses = CONCEPT_NAMES.flatMap(c => FOL.concepts[c].map((d, i) => [c, i, d[0]]))
    .filter(([c, , label]) => hit(`${c} ${label}`)).slice(0, 6)
    .map(([c, i, label]) => `<button class="pick" onclick="app.addUse(${CONCEPT_NAMES.indexOf(c)}, ${i})">«${esc(c)}» as «${esc(label)}»<span class="muted"> · contested concept</span></button>`);
  return [...prims, ...uses];
}

const STOP_WORDS = new Set(['a', 'an', 'the', 'of', 'to', 'in', 'on', 'for', 'is', 'are', 'be', 'we', 'it', 'that', 'and', 'or', 'not',
  'there', 'what', 'which', 'who', 'how', 'why', 'do', 'does', 'can', 'was', 'were', 'has', 'have', 'with', 'by', 'as', 'at', 'from',
  'this', 'if', 'i', 'my', 'any', 'about', 'one', 'some', 'so', 'but', 'than', 'into', 'its', 'his', 'her', 'their', 'our', 'you', 'your',
  'he', 'she', 'they', 'should', 'would', 'could']);

// Search score of a text: 1000 for the exact phrase, else the number of query words
// it holds (any word counts; small words only when the query has nothing else). 0: no match.
function searchScore(q) {
  const phrase = q.trim().toLowerCase(), all = phrase.split(/\s+/).filter(Boolean);
  const words = all.some(w => !STOP_WORDS.has(w)) ? all.filter(w => !STOP_WORDS.has(w)) : all;
  return text => {
    const t = text.toLowerCase();
    return t.includes(phrase) ? 1000 : words.filter(w => t.includes(w)).length;
  };
}

// skip: a definition not to offer (the one being edited). fol: offer base notions too.
// Glossary terms and position names match too; they open their pages.
// Each group is ranked by score: exact phrase first, then the most words matched.
function atomResults(q, skip, fol) {
  if (!q.trim()) return '';
  const score = searchScore(q), hit = text => score(text) > 0, mine = '<span class="muted"> · My concepts</span>';
  const ranked = (list, text) => list.map(x => [x, score(text(x))]).filter(([, n]) => n > 0)
    .sort((a, b) => b[1] - a[1]).map(([x]) => x);
  const defs = ranked(concepts.defs.filter(d => d.id !== skip), d => d.name)
    .map(d => `<button class="pick" onclick="app.addDef('${d.id}')"><b>${esc(d.name)}</b>${mine}</button>`);
  const own = ranked(concepts.atoms, a => a.text)
    .map(a => `<button class="pick" onclick="app.addAtom('${a.id}')">${esc(a.text)}${mine}</button>`);
  const found = ranked(Object.entries(ATLAS.atoms), ([, text]) => text), exact = ([, text]) => score(text) === 1000;
  const atom = ([a, text]) => `<button class="pick" onclick="app.addAtom('${a}')">${esc(text)}</button>`;
  const notions = fol ? notionPicks(hit, q) : [], first = fol && Object.entries(FOL.preds).some(e => notionWordHit(q, e));
  const list = first ? [...notions, ...defs, ...own, ...found.map(atom)]
    : [...defs, ...own, ...found.filter(exact).map(atom), ...notions, ...found.filter(x => !exact(x)).map(atom)];
  const terms = [...termPicks(q), ...positionPicks(q)];  // these open their pages (terms.js)
  return [...list.slice(0, 18), ...terms].join('') || '<div class="muted">Nothing in the atlas matches.</div>';
}

// Buttons for the first empty slot: variables, and (except for a quantifier) constants.
function slotPicker(tokens) {
  const t = tokens.find(x => x.args?.includes(null));
  if (!t) return '';
  const vars = FOL_VARS.map(v => `<button onclick="app.fillSlot('${v}')">${v}</button>`).join('');
  const consts = t.q !== undefined ? '' : FOL.consts.slice(0, 8)
    .map(c => `<button onclick="app.fillSlot('${c}')">${esc(constLabel(c))}</button>`).join('') +
    `<select aria-label="More names" onchange="app.fillSlot(this.value)"><option value="">more names…</option>${FOL.consts.slice(8)
      .map(c => `<option value="${c}">${esc(constLabel(c))}</option>`).join('')}</select>`;
  const n = t.args.length, k = t.args.indexOf(null) + 1;
  return `<div class="alert soft slot">Fill ${n > 1 ? `place ${k} of ${n}` : 'the …'} in «${esc(slotWords(t))}»:
    <div class="btns wrap">${vars}${consts}</div>
    <div class="muted">A variable (x, y, …) is bound by every or some. A name is one fixed thing.</div></div>`;
}

// The part every builder shares: tokens, word buttons, search and the reading.
// fol: offer base notions, contested concepts, every, some and "is the same thing as".
function builderCore(tokens, skip, fol = true) {
  const res = tokensToTree(tokens, skip);
  const preview = res.tree ? teleBlock(`<div class="claim">${english(ATLAS, res.shown)}</div>`) : `<div class="muted">${res.error}</div>`;
  const ops = Object.keys(OPS).map(o => `<button onclick="app.addOp('${o}')">${esc(opWords(o))}</button>`).join('');
  const more = fol ? `<button onclick="app.addQuant('every')">every</button><button onclick="app.addQuant('some')">some</button>
    <button onclick="app.addPred('=')">is the same thing as</button>` : '';
  return `<div class="toks">${tokenChips(tokens)}</div>${slotPicker(tokens)}
    <div class="btns wrap">${ops}${more}<button onclick="app.popToken()" aria-label="Delete last word">⌫</button><button onclick="app.clearTokens()">Clear</button></div>
    ${fol ? typedBlock() : ''}
    <input class="search" id="atomSearch" placeholder="Search the atlas for a statement${fol ? ' or a base notion' : ''}…"
      aria-label="Search the atlas for a statement${fol ? ' or a base notion' : ''}" oninput="app.searchAtoms(this.value, ${fol})">
    <div id="atomResults"></div>
    ${section('Reads as', preview)}${scopeNoteRows(tokens, res.free)}`;
}

// Notes where the scope of «every» or «some» may differ from what was meant (concepts.js).
// free: the free variables of the parsed result.
function scopeNoteRows(tokens, free) {
  return scopeNotes(tokens, free).map(n => {
    const q = esc(slotWords(n.q)), at = esc(slotWords(n.at));
    const text = n.kind === 'wide'
      ? `«${q}» has no bracket right after it. So it covers all that follows it in its group, also «${at}».
        For a narrower scope, put «(» right after «${q}» and «)» where the scope ends.`
      : `The bracket right after «${q}» ends its scope. So ${esc(n.q.args[0])} in «${at}» is outside it.`;
    return `<div class="alert soft scope-note">${text}</div>`;
  }).join('');
}

// Why a statement cannot go to the engine yet: a free variable.
const freeNote = res => res.free?.length ? `<div class="alert soft">Free variable ${res.free.join(', ')}: bind it with every or some.</div>` : '';

// The intro's example; typed into the field, it parses (round 36).
const BUILDER_EXAMPLE = 'if «determinism is true» then not «we could have done otherwise»';

function builderView(tokens, useRoute, saved) {
  const res = tokensToTree(tokens), ok = res.tree && !res.free?.length, links = concepts.premises().length;
  const list = saved.map((s, i) => `<button class="pick" onclick="app.loadStatement(${i})">${esc(s.text)}</button>`).join('');
  return `${back('Lab', 'app.openLab()')}<h1 class="k">Build a statement</h1>
    <div class="muted">Join statements from the atlas with if/then, and, or, not. Example: ${BUILDER_EXAMPLE}.
      Base notions build statements from below. Example: every x (if x is free, then x wills …). Search for a word such as «free» or «will».</div>
    ${!tokens.length && app.lastTokens?.length ? `<div class="btns"><button onclick="app.continueLast()">Continue the last statement</button></div>` : ''}
    ${builderCore(tokens)}${freeNote(res)}${debateNotionsFold()}
    <label class="muted"><input type="checkbox" ${useRoute ? 'checked' : ''} onchange="app.toggleUseRoute()">
      Reason with the accepted claims (${route.accepted.size})</label>
    ${links ? `<div class="muted">The ${links} link statement${links > 1 ? 's' : ''} from My concepts always count as premises.</div>` : ''}
    <div class="btns"><button class="acc" onclick="app.analyze()" ${ok ? '' : 'disabled'}>Analyze</button></div>
    ${list ? section('Saved statements', list) : ''}`;
}

const plain = html => html.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
const supportText = id => id === STATEMENT ? 'the new statement'
  : Object.hasOwn(ATLAS.claims, id) ? claimText(id)
  : 'link statement: ' + plain(english(ATLAS, concepts.premise(id).shown));

function stepRows(steps) {
  const why = s => s.why === 'premise' ? `premise: ${esc(supportText(s.id))}` :
    `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  return `<ol class="steps">${steps.map(s => `<li>${english(ATLAS, s.tree)} <span class="muted">— ${why(s)}</span></li>`).join('')}</ol>`;
}

// The support line of a result. item.says ('contradiction' or 'follows'): one plain sentence
// about the view's claims; else "rests on: …".
function supportLine(item) {
  const claims = item.support.filter(id => id !== STATEMENT).map(id => quoted(supportText(id)));
  const list = listText(claims, claims.length);
  if (item.says === 'contradiction') return `Together with this view's claims ${esc(list)}, this statement leads to a contradiction.`;
  if (item.says === 'follows') return `From this view's claims ${esc(list)}, this statement follows.`;
  return 'rests on: ' + item.support.map(id => `<span class="rest">${esc(supportText(id))}</span>`).join(' ');
}

function resultItem(text, item, i) {
  return `<div class="def">${teleBlock(text)}<div class="muted">${supportLine(item)}</div>
    ${linkButton(`app.toggleSteps(${i}, this)`, 'Show steps', ` aria-expanded="false" aria-controls="steps${i}" aria-label="${esc(['Show steps', plain(text).trim()].filter(Boolean).join(': '))}"`)}<div id="steps${i}"></div></div>`;
}

const STATUS = {
  contradiction: 'The statement contradicts itself: no assignment of truth values makes it true.',
  tautology: 'The statement is true by logic alone: it says nothing about the world.',
  clash: 'The statement is consistent on its own, but not with this view (above).',
  contingent: 'The statement is consistent. What follows from it:',
};

// Debates that use the statement's terms, with the positions it fits and does not fit.
// A debate where it fits every position is left out, except the statement's own
// debate (it holds every atom of the statement), which gets one line.
function debateFitRows(list) {
  const fit = p => row('◇', 'a', positionHTML(ATLAS, p)), fail = p => row('○', 'muted', positionHTML(ATLAS, p));
  const own = list.filter(x => !x.fails.length && x.own).map(x => esc(x.debate.title));
  const note = own.length ? `<div class="muted">Fits every position of ${listText(own, 5)}.</div>` : '';
  return note + list.filter(x => x.fails.length).map(({ debate, fits, fails }) => `<div class="def"><b>${esc(debate.title)}</b>
    <div class="muted">Fits ${positionCount(fits, debate.positions)}:</div>
    ${fits.slice(0, 4).map(fit).join('')}${moreFold(fits.slice(4), fit)}
    <div class="muted">Does not fit:</div>
    ${fails.slice(0, 3).map(fail).join('')}${moreFold(fails.slice(3), fail)}</div>`).join('');
}

// ---- The map beside the builder and My concepts ----

// The atlas claims that tokens touch: claims with their atoms, or with atoms whose definitions
// use their base notions. Definitions from My concepts count by their own tokens.
function relatedClaims(tokens, seen = new Set()) {
  const atoms = new Set(tokens.filter(t => t.atom !== undefined).map(t => t.atom));
  tokens.filter(t => t.pred !== undefined).forEach(t => (notionUses()[t.pred]?.atoms ?? []).forEach(a => atoms.add(a)));
  const defs = tokens.filter(t => t.def !== undefined && !seen.has(t.def) && seen.add(t.def)).map(t => concepts.def(t.def)).filter(Boolean);
  const inDefs = relatedDefs(defs, seen);
  return Object.keys(ATLAS.claims).filter(c => inDefs.has(c) || atomsIn(parse(ATLAS.claims[c].formula)).some(a => atoms.has(a)));
}

const relatedDefs = (defs, seen) => new Set(defs.flatMap(d => relatedClaims(d.tokens, seen)));

// Centres the map on the claims that tokens touch, when they change and there are any.
let relatedKey = '';
function focusRelated(tokens) {
  const claims = relatedClaims(tokens), key = claims.join();
  if (key === relatedKey) return;
  relatedKey = key;
  if (claims.length) map.focusOn(claims);
}

// ---- What each debate is stated with ----

// For each debate, the base notions its statements are built from, most used first. A visitor's
// definition bears on a debate only through these notions (or postulates that reach them).
function debateNotionsFold() {
  const line = d => {
    const count = debateNotions(d), names = Object.keys(count).sort((a, b) => count[b] - count[a] || a.localeCompare(b));
    return `<div class="def"><b>${esc(d.title)}</b> is stated with: ${esc(names.map(n => n.replace(/_/g, ' ')).join(', ') || 'no base notions yet')}.</div>`;
  };
  const debates = [...ATLAS.debates].sort((a, b) => a.title.localeCompare(b.title));
  return details(`<div class="muted">A definition or postulate bears on a debate only through the base notions of its statements.
    To make a concept count in a debate, define it with these notions, or link it to them with a postulate.</div>
    ${debates.map(line).join('')}`, 'Base notions of each debate');
}

// ---- Typed statements ----
// A statement typed as text becomes the same tokens as the buttons make. Two forms (atlas
// statements by their text, with or without «», in the words form):
//   formula: all y (rational(y) -> desires(y, x))      words: every y (if y is rational then y desires x)
// textTokens: {tokens} or {error}; an error names the first word it cannot read.

const TEXT_QUANTS = { all: 'every', every: 'every', forall: 'every', some: 'some', exists: 'some' };
const isFormulaText = t => /[A-Za-z0-9_]\(|->|[&|~]/.test(t);

function textTokens(text) {
  const t = text.trim();
  if (!t) return { error: 'Type a statement first.' };
  try { return { tokens: isFormulaText(t) ? formulaTokens(t) : wordTokens(t) }; } catch (e) { return { error: e.message }; }
}

// The formula form, read by the fol.js parser after its quantifiers, & | and ~ are put in its syntax.
function formulaTokens(text) {
  const t = text.replace(/\b(all|every|forall|some|exists)\s+((?:[a-z][0-9]*\b[\s,]*)+)\.?/g,
    (m, q, vs) => `${TEXT_QUANTS[q] === 'every' ? 'forall' : 'exists'} ${vs.replace(/,/g, ' ').trim()}. `)
    .replace(/&/g, ' and ').replace(/\|/g, ' or ').replace(/~/g, ' not ');
  let f;
  try { f = folParse(t); } catch (e) { throw new Error(`The formula cannot be read (${e.message}). Check its brackets and words.`); }
  checkNames(f);
  return treeTokens(f);
}

// Every predicate a base notion with its number of places (or an atlas statement), every place
// a variable or a name. Throws a message that names the word.
function checkNames(f) {
  if (f[0] === 'forall' || f[0] === 'exists') return checkNames(f[2]);
  if (f[0] !== 'pred' && f[0] !== 'eq') return f.slice(1).forEach(checkNames);
  const terms = f[0] === 'eq' ? [f[1], f[2]] : f[2], bad = terms.find(x => x[0] === 'fn' || (x[0] === 'const' && !FOL.consts.includes(x[1])));
  if (bad) throw new Error(`Unknown word «${bad[1]}»: a place takes a variable (x, y, …) or a name of the atlas.`);
  if (f[0] === 'eq' || (!f[2].length && Object.hasOwn(ATLAS.atoms, f[1]))) return;
  const p = FOL.preds[f[1]];
  if (!p) throw new Error(`Unknown word «${f[1]}». Search for a base notion to find its name.`);
  if (p[0] !== f[2].length) throw new Error(`«${f[1]}» takes ${countText(p[0], 'place', 'places')}, not ${f[2].length}: ${fillTemplate(p[1], Array(p[0]).fill('…'))}.`);
}

// A checked tree as builder tokens. A part that is not a single notion goes in brackets.
function treeTokens(f) {
  const op = o => ({ op: o }), single = g => ['pred', 'eq', 'forall', 'exists'].includes(g[0]) || (g[0] === 'not' && single(g[1]));
  const group = g => single(g) ? treeTokens(g) : [op('('), ...treeTokens(g), op(')')];
  switch (f[0]) {
    case 'pred': return [!f[2].length ? { atom: f[1] } : { pred: f[1], args: f[2].map(a => a[1]) }];
    case 'eq': return [{ pred: '=', args: [f[1][1], f[2][1]] }];
    case 'not': return [op('not'), ...group(f[1])];
    case 'forall': case 'exists': return [{ q: f[0] === 'forall' ? 'every' : 'some', args: [f[1]] }, op('('), ...treeTokens(f[2]), op(')')];
    case 'imp': return [op('if'), ...treeTokens(f[1]), op('then'), ...group(f[2])];
    default: return [...group(f[1]), op(f[0]), ...group(f[2])];
  }
}

// The text field for a typed statement; its words join the statement (app.addText).
const typedBlock = () => `<label class="muted" for="typedText">Or type it, in words or as a formula. Examples:
    every y (if y is rational then y desires x) · all y (rational(y) -> desires(y, x)) · x is good if and only if x has value</label>
  <div class="btns wrap"><input class="search typed" id="typedText" autocomplete="off" spellcheck="false"
    onkeydown="if (event.key === 'Enter') app.addText()"><button onclick="app.addText()">Add the typed words</button></div>
  <div id="typedError" class="alert" hidden></div>`;

// ---- The words form ----

// The reading templates as word lists: base notions ("{0} is able to do {1}") and "is the same thing as".
let TEMPLATES = null;
function templates() {
  TEMPLATES ??= [...Object.entries(FOL.preds).map(([n, p]) => ({ pred: n, words: p[1].toLowerCase().split(/\s+/) })),
    { pred: '=', words: ['{0}', 'is', 'the', 'same', 'thing', 'as', '{1}'] }];
  return TEMPLATES;
}

const isSlot = w => VAR_RE.test(w) || FOL.consts.includes(w) || w === 'us';
// A word of the text against a template word; a verb may take the plural form after «we» ("we desire").
const PLURAL = { is: 'are', has: 'have', does: 'do' };
const sameWord = (w, x) => w === x || PLURAL[x] === w || (/s$/.test(x) && (w === x.slice(0, -1) || (/es$/.test(x) && w === x.slice(0, -2))));

// The places template t fills from words[i] on ("us" is «we»), or null when it does not read them.
function fillFrom(t, words, i) {
  const args = [];
  const ok = t.words.every((x, k) => {
    const slot = x.match(/^\{(\d)\}$/), w = words[i + k];
    if (!slot) return sameWord(w, x);
    args[+slot[1]] = w === 'us' ? 'we' : w;
    return w !== undefined && isSlot(w);
  });
  return ok ? args : null;
}

// The template that reads the words from i on, the longest: {pred, args, n: words used}, or null.
function matchTemplate(words, i) {
  let best = null;
  for (const t of templates()) {
    const args = fillFrom(t, words, i);
    if (args && (!best || t.words.length > best.n)) best = { pred: t.pred, args, n: t.words.length };
  }
  return best;
}

// Connective words of the words form: [words, token]. Longest first.
const TEXT_OPS = [[['if', 'and', 'only', 'if'], { op: 'iff' }], [['it', 'is', 'not', 'the', 'case', 'that'], { op: 'not' }],
  ...['if', 'then', 'and', 'or', 'not', 'iff', '(', ')'].map(o => [[o], { op: o }])];

// Atlas statements by their text (round 36: the Lab's own example «determinism is true» could not be
// typed): each basic statement's text, that text without its gloss in brackets, the gloss alone, and
// the text of each claim that is one basic statement. [{words, atom}] of two words or more, longest first.
let STATEMENT_TEXTS = null;
const textWords = s => s.toLowerCase().replace(/[.,;«»"()]/g, ' ').split(/\s+/).filter(Boolean);
function statementTexts() {
  if (STATEMENT_TEXTS) return STATEMENT_TEXTS;
  const out = [], add = (text, atom) => out.push({ words: textWords(text), atom });
  for (const [a, text] of Object.entries(ATLAS.atoms)) {
    const gloss = text.match(/^(.*?)\s*\((.*)\)\s*$/);
    [text, ...gloss ? [gloss[1], gloss[2]] : []].forEach(t => add(t, a));
  }
  for (const c of Object.values(ATLAS.claims)) if (Object.hasOwn(ATLAS.atoms, c.formula)) add(c.claim, c.formula);
  STATEMENT_TEXTS = out.filter(x => x.words.length > 1).sort((x, y) => y.words.length - x.words.length);
  return STATEMENT_TEXTS;
}

// The atlas statement that the words from i on spell out: {token, n}, or null.
function statementToken(words, i) {
  const hit = statementTexts().find(x => x.words.every((w, k) => words[i + k] === w));
  return hit && { token: { atom: hit.atom }, n: hit.words.length };
}

// The token that the words from i on start with: {token, n} (n: words used), or null. An atlas
// statement's text comes first: it is a closed sentence, never a connective or a base notion.
function wordToken(words, i) {
  const said = statementToken(words, i);
  if (said) return said;
  const q = TEXT_QUANTS[words[i]];
  if (q && VAR_RE.test(words[i + 1] ?? '')) return { token: { q, args: [words[i + 1]] }, n: 2 };
  const op = TEXT_OPS.find(([ws]) => ws.every((w, k) => words[i + k] === w));
  if (op) return { token: { ...op[1] }, n: op[0].length };
  const m = matchTemplate(words, i);
  return m && { token: { pred: m.pred, args: m.args }, n: m.n };
}

// The words form, read from left to right. Commas only separate.
function wordTokens(text) {
  const words = text.toLowerCase().replace(/[.,;«»"]/g, ' ').match(/\(|\)|[^\s()]+/g), tokens = [];
  for (let i = 0; i < words.length;) {
    const hit = wordToken(words, i);
    if (!hit) throw new Error(unreadText(words, i));
    tokens.push(hit.token);
    i += hit.n;
  }
  return tokens;
}

// Why the words from i on cannot be read: the first word no base notion uses, else the phrase.
function unreadText(words, i) {
  const known = new Set([...templates().flatMap(t => t.words), ...TEXT_OPS.flatMap(([ws]) => ws), ...Object.keys(TEXT_QUANTS)]);
  const rest = words.slice(i), bad = rest.find(w => !isSlot(w) && ![...known].some(x => sameWord(w, x)));
  if (bad) return `Unknown word «${bad}». Search for a base notion to find the words the atlas uses.`;
  return `No base notion reads «${rest.slice(0, 6).join(' ')}». Search for a base notion to see how it reads.`;
}
