// Telescopic definitions. Every defined word is a link; clicking it opens
// its definition underneath, whose own words are links again. Each chain
// ends at a base word (a primitive), which the vocabulary leaves undefined.
// Definitions from My concepts open the same way.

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

function teleBox(kind, key) {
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
  const open = [...slot.children].find(b => b.dataset.key === el.dataset.key);
  if (open) {
    open.remove();
    el.classList.remove('open');
    return;
  }
  slot.insertAdjacentHTML('beforeend', teleBox(el.dataset.kind, el.dataset.key));
  slot.lastElementChild.dataset.key = el.dataset.key;
  el.classList.add('open');
}
