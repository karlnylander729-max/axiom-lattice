// Two browsers for the first-order layer (fol.js): the base notions (the
// predicates that atlas statements are built from) and the contested
// concepts, each with its competing definitions side by side.

const NOTIONS_SHOWN = 30;

// Base notions that match every word of the query (name, source words, template, gloss).
// Exact word matches first, then the most used.
function notionMatches(q) {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean), uses = notionUses();
  const text = ([n, p]) => `${n} ${p[3].join(' ')} ${p[1]} ${p[2]}`.toLowerCase();
  const exact = ([n, p]) => words.some(w => n === w || p[3].includes(w)) ? 0 : 1;
  const count = ([n]) => -(uses[n]?.atoms.length ?? 0);
  return Object.entries(FOL.preds).filter(e => words.every(w => text(e).includes(w)))
    .sort((a, b) => exact(a) - exact(b) || count(a) - count(b));
}

function notionItem(name) {
  const p = FOL.preds[name], u = notionUses()[name] ?? { atoms: [], concepts: [] };
  const names = [...new Set(u.concepts.map(([c]) => c))];
  const atoms = u.atoms.length ? `<details><summary class="muted">Statements built with it: ${u.atoms.length}</summary>
    ${teleBlock(u.atoms.map(a => row('·', 'muted', atomHTML(a))).join(''))}</details>` : '<div class="muted">No atlas statement uses it yet.</div>';
  const used = names.length ? `<div class="muted">Disputed ideas that use it:</div>
    <div class="chips">${names.map(c => chip(c, `app.openContested(${CONCEPT_NAMES.indexOf(c)})`)).join('')}</div>` : '';
  return `<div class="def"><b>${esc(slotForm(p[1]))}</b>${p[4] ? ' <span class="tag">disputed word</span>' : ''}
    <div>${esc(p[2])}</div><div class="muted">${p[0]} place${p[0] > 1 ? 's' : ''} · words: ${esc(p[3].join(', '))}</div>
    ${logicFold(name)}
    ${atoms}${used}</div>`;
}

function notionResults(q) {
  if (!q.trim()) {
    const loaded = Object.keys(FOL.preds).filter(n => FOL.preds[n][4]);
    return `<div class="muted">Type a word, for example «free» or «will». The disputed words:</div>
      ${loaded.map(notionItem).join('')}`;
  }
  const found = notionMatches(q), item = ([n]) => notionItem(n);
  return found.slice(0, NOTIONS_SHOWN).map(item).join('') + moreFold(found.slice(NOTIONS_SHOWN), item) ||
    '<div class="muted">No base notion matches.</div>';
}

function notionsView(q = '') {
  return `${back('Atlas', 'app.home()')}<h1 class="k">Basic words (base notions)</h1>
    <div class="muted">${Object.keys(FOL.preds).length} base notions. Each is a property or relation with argument places (x, y, z).
      The atlas does not define them further. ${Object.keys(FOL.defs).length} atlas statements are built from them.
      A disputed word is a base notion whose meaning the debates turn on.</div>
    <div class="muted">«x is free» is a base notion: the atlas leaves it undefined and fixes one everyday meaning. «Free will» is a contested concept: the debates give competing definitions of it, each built from base notions.</div>
    <input class="search" placeholder="Search base notions by word…" aria-label="Search base notions by word" value="${esc(q)}" oninput="app.searchNotions(this.value)">
    <div id="notionResults">${notionResults(q)}</div>`;
}

// The competing definitions of one concept, side by side.
function contestedItem(name) {
  const card = ([label, v, text], shown = folShown(text, v)) => `<div class="def">${teleBlock(`<b>${esc(label)}</b>
    <div>${shown.v} such that ${shown.english}</div>`)}${logicFold(shown.text)}</div>`;
  const cards = FOL.concepts[name].map(d => card(d)).join('');
  return `<h2 class="name" id="cc${CONCEPT_NAMES.indexOf(name)}" tabindex="-1">${esc(name)}</h2>
    <div class="muted">${FOL.concepts[name].length} competing definitions. None is privileged.</div><div class="side">${cards}</div>`;
}

function contestedView() {
  return `${back('Atlas', 'app.home()')}<h1 class="k">Disputed ideas</h1>
    <div class="muted">Each concept has competing definitions over base notions. Each definition is a position.
      The builder offers them: search for the concept's name.</div>
    <div class="muted">«x is free» is a base notion: the atlas leaves it undefined and fixes one everyday meaning. «Free will» is a contested concept: the debates give competing definitions of it, each built from base notions.</div>
    <div class="chips">${CONCEPT_NAMES.map((c, k) => chip(c, `app.openContested(${k})`)).join('')}</div>
    ${CONCEPT_NAMES.map(contestedItem).join('')}`;
}

Object.assign(app, {
  // q: words to search for (from the home search).
  openNotions(q = '') {
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(notionsView(q), () => app.openNotions(q), '#/notions');
  },

  searchNotions(q) {
    document.getElementById('notionResults').innerHTML = notionResults(q);
    announceMatches('notionResults', '.def');
  },

  // k: a concept to scroll to.
  openContested(k) {
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(contestedView(), () => app.openContested(), '#/concepts');
    if (k !== undefined) document.getElementById('cc' + k).focus();
  },
});
