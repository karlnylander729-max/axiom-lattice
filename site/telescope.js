// Telescopic definitions. Every defined word is a link; clicking it opens
// its definition underneath, whose own words are links again. Each chain
// ends at a base word (a primitive), which the vocabulary leaves undefined.
// Definitions from My concepts open the same way. An atlas atom also opens
// down to its first-order definition over base notions (fol.js); each base
// notion in it opens its gloss, and a contested concept its definition.

function segsHTML(segs) {
  return segs.map(s => typeof s === 'string' ? esc(s) :
    `<span class="w" data-kind="${s[1]}" data-key="${esc(s[2])}" onclick="tele(this)">${esc(s[0])}</span>`).join('');
}

// A text block: the text, then a slot for the definitions opened from it.
function teleBlock(html, cls = '') {
  return `<div class="tb ${cls}"><div class="tt">${html}</div><div class="tx"></div></div>`;
}

// A definition or basic concept from My concepts. A definition's name opens its statement.
function conceptHTML(id) {
  const d = concepts.def(id);
  if (d) return `<span class="w udef" data-kind="udef" data-key="${esc(id)}" onclick="tele(this)">${esc(d.name)}</span>`;
  return segsHTML(segments(concepts.text(id) ?? id));
}

// An atom's text, then (atlas atoms) the opener for its base notions.
function atomHTML(id) {
  const text = Object.hasOwn(ATLAS.atomSegs, id) ? segsHTML(ATLAS.atomSegs[id]) : conceptHTML(id);
  const open = Object.hasOwn(ATLAS.atoms, id) ? `<span class="w opener" data-kind="atom" data-key="${esc(id)}"
    onclick="tele(this)" title="Built from base notions"></span>` : '';  // label in style.css, so plain() skips it
  return `<span class="atom">${text}</span>${open}`;
}

// Template with its slots shown as x, y, z: "x is able to do y".
const slotForm = template => template.replace(/\{(\d)\}/g, (_, k) => 'xyz'[k]);

function atomBox(id) {
  const def = atomDefinition(id), head = `<b>${esc(ATLAS.atoms[id])}</b>`;
  if (!def) {
    const why = FOL.skipped[id] ? ` Reason: ${esc(FOL.skipped[id])}.` : '';
    return `<div class="box base">${head}<div class="muted">Not yet built from base notions. The atlas keeps it as one whole statement.${why}</div></div>`;
  }
  return teleBlock(`${head}<div class="muted">Built from base notions:</div>${folEnglish(def, true)}
    <div class="mono muted">${esc(FOL.defs[id][0])}</div>`, 'box');
}

function primBox(name) {
  const p = FOL.preds[name], f = FOL.funcs[name];
  const note = p ? 'Base notion: the atlas does not define it further. The gloss only says which everyday meaning is intended.'
    + (p[4] ? ' Contested: the debates turn on its meaning.' : '') : 'Base function: it names one thing for its arguments.';
  return `<div class="box base"><b>${esc(slotForm((p || f)[1]))}</b>: ${esc((p || f)[2])}
    <div class="muted">${note}</div></div>`;
}

function conceptBox(key) {
  const k = key.lastIndexOf('|'), name = key.slice(0, k), defs = FOL.concepts[name], [label, v, text] = defs[+key.slice(k + 1)];
  return teleBlock(`<b>«${esc(name)}» as «${esc(label)}»</b>: ${v} such that ${folEnglish(folCached(text), true)}
    <div class="muted">One of ${defs.length} competing definitions of a contested concept. None is privileged.</div>`, 'box');
}

function teleBox(kind, key) {
  if (kind === 'atom') return atomBox(key);
  if (kind === 'prim') return primBox(key);
  if (kind === 'concept') return conceptBox(key);
  if (kind === 'udef') {
    const d = concepts.def(key);
    return teleBlock(`<b>${esc(d.name)}</b>: ${english(ATLAS, tokensToTree(d.tokens).shown)}
      <div class="muted">A definition from My concepts.</div>`, 'box');
  }
  const head = `<b>${esc(key)}</b>: `;
  if (kind === 'term') return teleBlock(head + segsHTML(ATLAS.terms[key].segs), 'box');
  if (kind === 'name') return `<div class="box base">${head}${esc(ATLAS.names[key])}<div class="muted">Name.</div></div>`;
  const w = ATLAS.words[key];
  const note = 'Base word: the atlas does not define it further. The note above only says which everyday meaning of the word is intended.' +
    (w.loaded ? ' Contested: the debates turn on its meaning.' : '');
  return `<div class="box base">${head}${esc(w.gloss)}<div class="muted">${note}</div></div>`;
}

function tele(el) {
  const slot = el.closest('.tb').querySelector(':scope > .tx');
  const key = el.dataset.kind + ':' + el.dataset.key;
  const open = [...slot.children].find(b => b.dataset.key === key);
  if (open) {
    open.remove();
    el.classList.remove('open');
    return;
  }
  slot.insertAdjacentHTML('beforeend', teleBox(el.dataset.kind, el.dataset.key));
  slot.lastElementChild.dataset.key = key;
  el.classList.add('open');
}
