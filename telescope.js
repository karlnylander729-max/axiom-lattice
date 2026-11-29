// Telescopic definitions. Every defined word is a link; clicking it opens
// its definition underneath, whose own words are links again. Each chain
// ends at a base word (a primitive), which the vocabulary leaves undefined.
// Definitions from My concepts open the same way. An atlas atom also opens
// down to its first-order definition over base notions (fol.js); each base
// notion in it opens its gloss, and a contested concept its definition.

// A defined word: a button that opens or closes its definition (tele). more: {cls: extra classes, attrs: extra attributes}.
const teleWord = (kind, key, html, more = {}) => `<button type="button" class="w${more.cls ? ' ' + more.cls : ''}" data-kind="${kind}"` +
  ` data-key="${esc(key)}" aria-expanded="false" onclick="tele(this)"${more.attrs ?? ''}>${html}</button>`;

// A defined word stays on one line with the marks that touch it ("(hedonism", "views),"):
// each run of text without spaces that holds a defined word is one unbreakable span.
function segsHTML(segs) {
  const runs = [[]];
  for (const s of segs) {
    if (typeof s !== 'string') { runs[runs.length - 1].push(teleWord(s[1], s[2], esc(s[0]))); continue; }
    s.split(/(\s+)/).forEach((part, i) => i % 2 ? runs.push(part, []) : part && runs[runs.length - 1].push(esc(part)));
  }
  return runs.map(r => typeof r === 'string' ? r : r.length > 1 && r.some(x => x.startsWith('<button')) ? `<span class="nw">${r.join('')}</span>` : r.join('')).join('');
}

// A text block: the text, then a slot for the definitions opened from it.
function teleBlock(html, cls = '') {
  return `<div class="tb ${cls}"><div class="tt">${html}</div><div class="tx"></div></div>`;
}

// A definition or basic concept from My concepts. A definition's name opens its statement.
function conceptHTML(id) {
  const d = concepts.def(id);
  if (d) return teleWord('udef', id, esc(d.name), { cls: 'udef' });
  return segsHTML(segments(concepts.text(id) ?? id));
}

// An atom's text, then (atlas atoms) the opener for its base notions.
function atomHTML(id) {
  const text = Object.hasOwn(ATLAS.atomSegs, id) ? segsHTML(ATLAS.atomSegs[id]) : conceptHTML(id);
  const name = ` aria-label="${esc('Base notions: ' + ATLAS.atoms[id])}" title="Built from base notions"`;
  const open = Object.hasOwn(ATLAS.atoms, id) ? teleWord('atom', id, '', { cls: 'opener', attrs: name }) : '';  // label in style.css, so plain() skips it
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
  const shown = folShown(FOL.defs[id][0]);
  return teleBlock(`${head}<div class="muted">Built from base notions:</div>${shown.english}
    ${logicFold(shown.text)}`, 'box');
}

// A gloss or a postulate's reason without internal names: Lean names, file and module names, code
// identifiers and atom ids. '' when nothing readable is left.
function cleanReason(text) {
  const t = text.replace(/\s*\([^()]*(?:Lean|\.py|defs_)[^()]*\)/g, '')
    .replace(/\s*\([A-Z][a-z]?(?:(?:, |: )[A-Z]\w*)*\)/g, '').replace(/\s*\([A-Z][a-z]?: [^()]*\)/g, '').replace(/\s*\([A-Z][a-z]+[A-Z]\w*:[^()]*\)/g, '')
    .replace(/[;,]?\s*\bLean [\w.]+/g, '').replace(/^primitives(?:\.\w+)?:\s*/, '').replace(/\s*\bof \w+\.py\b/g, '')
    .replace(/^\s*;\s*/, '').trim();
  return /\b\w+_\w+\b|\w\(|\.py\b|\bLean\b/.test(t) ? '' : t;
}

function primBox(name) {
  const p = FOL.preds[name], f = FOL.funcs[name];
  const note = p ? 'Base notion: the atlas does not define it further. The gloss only says which everyday meaning is intended.'
    + (p[4] ? ' Disputed word: the debates turn on its meaning.' : '') : 'Base function: it names one thing for its arguments.';
  return `<div class="box base"><b>${esc(slotForm((p || f)[1]))}</b>: ${esc(slotForm(cleanReason((p || f)[2])))}
    <div class="muted">${note}</div></div>`;
}

function conceptBox(key) {
  const k = key.lastIndexOf('|'), name = key.slice(0, k), defs = FOL.concepts[name], [label, v, text] = defs[+key.slice(k + 1)];
  const shown = folShown(text, v);
  return teleBlock(`<b>«${esc(name)}» as «${esc(label)}»</b>: ${shown.v} such that ${shown.english}
    <div class="muted">One of ${defs.length} competing definitions of a contested concept. None is privileged.</div>`, 'box');
}

function teleBox(kind, key) {
  if (kind === 'atom') return atomBox(key);
  if (kind === 'prim') return primBox(key);
  if (kind === 'concept') return conceptBox(key);
  if (kind === 'udef') {
    const d = concepts.def(key), one = defOfOne(concepts, key);
    const head = one ? `«${esc(fillTemplate(defReading(d), [one.v]))}» means` : `<b>${esc(d.name)}</b>`;
    return teleBlock(`${head}: ${english(ATLAS, tokensToTree(d.tokens).shown)}
      <div class="muted">A definition from My concepts.</div>`, 'box');
  }
  const head = `<b>${esc(key)}</b>: `;
  if (kind === 'term') return teleBlock(head + segsHTML(ATLAS.terms[key].segs), 'box');
  if (kind === 'name') return `<div class="box base">${head}${esc(ATLAS.names[key])}<div class="muted">Name.</div></div>`;
  const w = ATLAS.words[key];
  const note = 'Base word: the atlas does not define it further. The note above only says which everyday meaning of the word is intended.' +
    (w.loaded ? ' Disputed word: the debates turn on its meaning.' : '');
  return `<div class="box base">${head}${esc(w.gloss)}<div class="muted">${note}</div></div>`;
}

let teleCount = 0;

// Opens the definition of word button el under its text block, or closes it. The buttons
// of the same word in that text show the state (class open, aria-expanded, aria-controls).
function tele(el) {
  const block = el.closest('.tb'), slot = block.querySelector(':scope > .tx');
  const key = el.dataset.kind + ':' + el.dataset.key;
  const open = [...slot.children].find(b => b.dataset.key === key);
  if (open) open.remove();
  else {
    slot.insertAdjacentHTML('beforeend', teleBox(el.dataset.kind, el.dataset.key));
    Object.assign(slot.lastElementChild, { id: 'tele' + ++teleCount });
    slot.lastElementChild.dataset.key = key;
  }
  const same = [...block.querySelector(':scope > .tt').querySelectorAll('.w')].filter(b => b.dataset.kind + ':' + b.dataset.key === key);
  for (const b of same.includes(el) ? same : [el]) {
    b.classList.toggle('open', !open);
    b.setAttribute('aria-expanded', String(!open));
    if (!open) b.setAttribute('aria-controls', slot.lastElementChild.id);
  }
}
