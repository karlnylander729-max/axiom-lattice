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

// The words of a slot token, with … for an empty slot.
function slotWords(t) {
  const a = t.args.map(x => x === null ? '…' : x.replace(/_/g, ' '));
  if (t.q !== undefined) return `${t.q} ${a[0]}`;
  if (t.pred === '=') return `${a[0]} is the same thing as ${a[1]}`;
  if (t.pred !== undefined) return fillTemplate(FOL.preds[t.pred]?.[1] ?? '?', a);
  return `${a[0]} fits «${t.use}» as «${FOL.concepts[t.use]?.[t.i]?.[0] ?? '?'}»`;
}

function tokenChips(tokens) {
  const chip = t => t.op !== undefined ? `<span class="tok op">${esc(t.op)}</span>`
    : t.def !== undefined ? `<span class="tok def">${esc(concepts.def(t.def)?.name ?? '?')}</span>`
    : t.q !== undefined ? `<span class="tok op">${esc(slotWords(t))}</span>`
    : t.args !== undefined ? `<span class="tok prim">${esc(slotWords(t))}</span>`
    : `<span class="tok atom">${esc(concepts.text(t.atom) ?? '?')}</span>`;
  return tokens.map(chip).join(' ') || '<span class="muted">No words yet.</span>';
}

// Matches for the search box: definitions and basic concepts from My concepts, then atlas atoms.
// Base notions and contested concepts that match the words (for the search box).
function notionPicks(hit) {
  const prims = Object.entries(FOL.preds).filter(([n, p]) => hit(`${n} ${p[3].join(' ')} ${p[1]}`)).slice(0, 6)
    .map(([n, p]) => `<div class="pick" onclick="app.addPred('${n}')"><b>${esc(slotForm(p[1]))}</b><span class="muted"> · base notion</span></div>`);
  const uses = CONCEPT_NAMES.flatMap(c => FOL.concepts[c].map((d, i) => [c, i, d[0]]))
    .filter(([c, , label]) => hit(`${c} ${label}`)).slice(0, 6)
    .map(([c, i, label]) => `<div class="pick" onclick="app.addUse(${CONCEPT_NAMES.indexOf(c)}, ${i})">«${esc(c)}» as «${esc(label)}»<span class="muted"> · contested concept</span></div>`);
  return [...prims, ...uses];
}

// skip: a definition not to offer (the one being edited). fol: offer base notions too.
function atomResults(q, skip, fol) {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  if (!words.length) return '';
  const hit = text => words.every(w => text.toLowerCase().includes(w));
  const mine = '<span class="muted"> · My concepts</span>';
  const defs = concepts.defs.filter(d => d.id !== skip && hit(d.name))
    .map(d => `<div class="pick" onclick="app.addDef('${d.id}')"><b>${esc(d.name)}</b>${mine}</div>`);
  const own = concepts.atoms.filter(a => hit(a.text))
    .map(a => `<div class="pick" onclick="app.addAtom('${a.id}')">${esc(a.text)}${mine}</div>`);
  const atlas = Object.entries(ATLAS.atoms).filter(([, text]) => hit(text))
    .map(([a, text]) => `<div class="pick" onclick="app.addAtom('${a}')">${esc(text)}</div>`);
  const notions = fol ? notionPicks(hit) : [];
  return [...defs, ...own, ...notions, ...atlas].slice(0, 18).join('') || '<div class="muted">Nothing in the atlas matches.</div>';
}

// Buttons for the first empty slot: variables, and (except for a quantifier) constants.
function slotPicker(tokens) {
  const t = tokens.find(x => x.args?.includes(null));
  if (!t) return '';
  const vars = FOL_VARS.map(v => `<button onclick="app.fillSlot('${v}')">${v}</button>`).join('');
  const consts = t.q !== undefined ? '' : FOL.consts.slice(0, 8)
    .map(c => `<button onclick="app.fillSlot('${c}')">${esc(c.replace(/_/g, ' '))}</button>`).join('') +
    `<select onchange="app.fillSlot(this.value)"><option value="">more names…</option>${FOL.consts.slice(8)
      .map(c => `<option value="${c}">${esc(c.replace(/_/g, ' '))}</option>`).join('')}</select>`;
  return `<div class="alert soft">Fill the first … of «${esc(slotWords(t))}»:
    <div class="btns wrap">${vars}${consts}</div>
    <div class="muted">A variable (x, y, …) is bound by every or some. A name is one fixed thing.</div></div>`;
}

// The part every builder shares: tokens, word buttons, search and the reading.
// fol: offer base notions, contested concepts, every, some and "is the same thing as".
function builderCore(tokens, skip, fol = true) {
  const res = tokensToTree(tokens, skip);
  const preview = res.tree ? teleBlock(`<div class="claim">${english(ATLAS, res.shown)}</div>`) : `<div class="muted">${res.error}</div>`;
  const ops = Object.keys(OPS).map(o => `<button onclick="app.addOp('${o}')">${esc(o)}</button>`).join('');
  const more = fol ? `<button onclick="app.addQuant('every')">every</button><button onclick="app.addQuant('some')">some</button>
    <button onclick="app.addPred('=')">is the same thing as</button>` : '';
  return `<div class="toks">${tokenChips(tokens)}</div>${slotPicker(tokens)}
    <div class="btns wrap">${ops}${more}<button onclick="app.popToken()">⌫</button><button onclick="app.clearTokens()">Clear</button></div>
    <input class="search" placeholder="Search the atlas for a statement${fol ? ' or a base notion' : ''}…" oninput="app.searchAtoms(this.value, ${fol})">
    <div id="atomResults"></div>
    ${section('Reads as', preview)}`;
}

// Why a statement cannot go to the engine yet: a free variable.
const freeNote = res => res.free?.length ? `<div class="alert soft">Free variable ${res.free.join(', ')}: bind it with every or some.</div>` : '';

function builderView(tokens, useRoute, saved) {
  const res = tokensToTree(tokens), ok = res.tree && !res.free?.length, links = concepts.premises().length;
  const list = saved.map((s, i) => `<div class="pick" onclick="app.loadStatement(${i})">${esc(s.text)}</div>`).join('');
  return `${back('Atlas', 'app.home()')}<div class="k">Build a statement</div>
    <div class="muted">Join statements from the atlas with if/then, and, or, not. Example: if «determinism is true» then not «we could have done otherwise».
      Base notions build statements from below. Example: every x (if x is free, then x wills …). Search for a word such as «free» or «will».</div>
    ${builderCore(tokens)}${freeNote(res)}
    <label class="muted"><input type="checkbox" ${useRoute ? 'checked' : ''} onchange="app.toggleUseRoute()">
      Reason with the accepted claims of this route (${route.accepted.size})</label>
    ${links ? `<div class="muted">The ${links} link statement${links > 1 ? 's' : ''} from My concepts always count as premises.</div>` : ''}
    <div class="btns"><button class="acc" onclick="app.analyze()" ${ok ? '' : 'disabled'}>Analyze</button></div>
    ${list ? section('Saved statements', list) : ''}`;
}

const plain = html => html.replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
const supportText = id => id === STATEMENT ? 'the new statement'
  : Object.hasOwn(ATLAS.claims, id) ? ATLAS.claims[id].claim
  : 'link statement: ' + plain(english(ATLAS, concepts.premise(id).shown));

function stepRows(steps) {
  const why = s => s.why === 'premise' ? `premise: ${esc(supportText(s.id))}` :
    `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  return `<ol class="steps">${steps.map(s => `<li>${english(ATLAS, s.tree)} <span class="muted">— ${why(s)}</span></li>`).join('')}</ol>`;
}

function resultItem(text, item, i) {
  const rests = item.support.map(id => `<span class="rest">${esc(supportText(id))}</span>`).join(' ');
  return `<div class="def">${teleBlock(text)}<div class="muted">rests on: ${rests}</div>
    <a class="more" onclick="app.toggleSteps(${i})">Show steps</a><div id="steps${i}"></div></div>`;
}

const STATUS = {
  contradiction: 'The statement contradicts itself: no assignment of truth values makes it true.',
  tautology: 'The statement is true by logic alone: it says nothing about the world.',
  clash: 'The statement conflicts with claims this route accepts (below).',
  contingent: 'The statement is consistent. What follows from it:',
};

function debateFitRows(list) {
  const open = list.filter(x => !x.fails.length).length;
  const note = open ? `<div class="muted">Fits every position of ${open} other debate${open > 1 ? 's' : ''} that use${open > 1 ? '' : 's'} its terms.</div>` : '';
  return note + list.filter(x => x.fails.length).map(({ debate, fits, fails }) => `<div class="def"><b>${esc(debate.title)}</b>
    <div class="muted">fits ${fits.length} of ${debate.positions.length} positions</div>
    ${fits.slice(0, 4).map(p => row('◇', 'a', esc(p.name))).join('')}
    ${fails.slice(0, 3).map(p => row('✕', 'r', esc(p.name))).join('')}</div>`).join('');
}
