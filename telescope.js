// Telescopic definitions. Every defined word is a link; clicking it opens
// its definition underneath, whose own words are links again. Each chain
// ends at a base word (a primitive), which the vocabulary leaves undefined.
// Definitions from My concepts open the same way. An atlas atom also opens
// down to its first-order definition over base notions (fol.js); each base
// notion in it opens its gloss, and a contested concept its definition.

// A defined word: a button that opens or closes its definition (tele). more: {cls: extra classes, attrs: extra attributes}.
const teleWord = (kind, key, html, more = {}) => `<button type="button" class="w${more.cls ? ' ' + more.cls : ''}" data-kind="${kind}"` +
  ` data-key="${esc(key)}" aria-expanded="false" onclick="tele(this, event)"${more.attrs ?? ''}>${html}</button>`;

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
    return `<div class="box base">${head}<div class="muted">Not yet built from base notions. The site keeps it as one whole statement.${why}</div></div>`;
  }
  const shown = folShown(FOL.defs[id][0]);
  return teleBlock(`${head}<div class="muted">Built from base notions:</div>${shown.english}
    ${logicFold(shown.text)}`, 'box');
}

// A gloss or a postulate's reason without internal names: Lean names, file and module names, code
// identifiers and atom ids. '' when nothing readable is left.
function cleanReason(text) {
  const t = text.replace(/\s*\([^()]*(?:Lean|\.py|defs_)[^()]*\)/g, '')
    .replace(/\s*\([A-Z][a-z]{0,2}(?:(?:, |: )[A-Z]\w*)*\)/g, '').replace(/\s*\([A-Z][a-z]{0,2}: [^()]*\)/g, '').replace(/\s*\([A-Z][a-z]+[A-Z]\w*:[^()]*\)/g, '')
    .replace(/[;,]?\s*\bLean [\w.]+/g, '').replace(/^primitives(?:\.\w+)?:\s*/, '').replace(/\s*\bof \w+\.py\b/g, '')
    .replace(/^\s*;\s*/, '').trim();
  return /\b\w+_\w+\b|\w\(|\.py\b|\bLean\b/.test(t) ? '' : t;
}

function primBox(name) {
  const p = FOL.preds[name], f = FOL.funcs[name];
  const note = p ? 'Base notion: the site does not define it further. The gloss only says which everyday meaning is intended.'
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
  const note = 'Base word: the site does not define it further. The note above only says which everyday meaning of the word is intended.' +
    (w.loaded ? ' Disputed word: the debates turn on its meaning.' : '');
  return `<div class="box base">${head}${esc(w.gloss)}<div class="muted">${note}</div></div>`;
}

let teleCount = 0;

// ---- Word popovers (round 41): a term, a base word or a name opens its definition next to the word ----

// The kinds whose definition is short enough for a popover; the others (base notions, contested
// concepts, own definitions) open their box under the text.
const POP_KINDS = new Set(['term', 'word', 'name']);

// Where definitions end (2026-12-01). A term's definition links its own words; a tap on one shows its
// definition in the same popover, with «‹ back» to the word before. The chain ends at a base word,
// which says so: a starting word of the site, or a contested word, whose main readings (competing
// definitions, FOL.concepts) are one tap further, each with the debate that argues it.
const BASE_END = "Not defined further: one of the site's starting words.";
const debatedEnd = w => `Not defined further, because ${w.debated} is itself debated.`;

// A small control of the popover, wrapped (a button right in a .popover is a menu item, style.css).
const popControl = (cls, call, text, attrs = '') =>
  `<span class="pop-ctl"><button type="button" class="linklike ${cls}" onclick="${call}"${attrs}>${text}</button></span>`;

// The popover's content for word kind:key: the word and its definition; for a term, «More» opens its page
// (the debates that use it); for a base word, where the chain ends. o: {back: a «‹ back» first, claim: the
// asked claim the popover opened from (its «Choose your reading»), or null}.
function popHTML(kind, key, o = {}) {
  const back = o.back ? popControl('pop-back', 'popBack(this, event)', '‹ back') : '';
  const def = kind === 'term' ? segsHTML(ATLAS.terms[key].segs) : esc(kind === 'name' ? ATLAS.names[key] : ATLAS.words[key].gloss);
  const more = kind === 'term' ? `<span class="pop-more">${pageLink('#/term/' + encodeURIComponent(key), `app.openTerm(${esc(JSON.stringify(key))})`,
    'More', ` aria-label="${esc('More about ' + key)}"`)}</span>` : '';
  return `${back}<span class="pop-def"><b>${esc(key)}</b>: ${def}</span>${more}${kind === 'word' ? wordEnd(key, o.claim) : ''}`;
}

// Where a base word's chain ends: a starting word, or a contested word and why, then «Main readings ›»
// (closed) when the word has readings.
function wordEnd(key, claim) {
  const w = ATLAS.words[key];
  if (!w.debated) return `<span class="pop-end">${esc(BASE_END)}</span>`;
  const open = w.readings ? popControl('pop-open', 'popReadings(this, event)', 'Main readings ›', ' aria-expanded="false"') +
    `<span class="pop-readings" hidden>${w.readings.map(n => conceptReadings(key, n)).join('')}${ownReading(key, claim)}</span>` : '';
  return `<span class="pop-end">${esc(debatedEnd(w))}</span>${open}`;
}

// The debate id as a link to it.
function debateLink(id, text = '') {
  const title = ATLAS.debates.find(d => d.id === id).title;
  return pageLink('#/debate/' + id, `app.openDebate('${id}')`, esc(text + title) + ' ›', ` aria-label="${esc('Argued in ' + quoted(title))}"`);
}

// The readings of contested concept name, one short line each («leeway: could have done otherwise»), named
// first when the name is not the word. Each links the debate that argues it; one link ends the list when
// they share it. A reading no debate argues has no link.
function conceptReadings(word, name) {
  const defs = FOL.concepts[name], ids = new Set(defs.map(d => d[4])), shared = ids.size === 1 ? defs[0][4] : null;
  const line = ([label, , , , id]) => {
    const k = label.indexOf(': '), text = k < 0 ? `<b>${esc(label)}</b>` : `<b>${esc(label.slice(0, k))}</b>: ${esc(label.slice(k + 2))}`;
    return `<span class="pop-reading">${text}${id && !shared ? ' ' + debateLink(id) : ''}</span>`;
  };
  const head = name === word ? '' : `<span class="pop-concept">Readings of ${esc(quoted(name))}:</span>`;
  return head + defs.map(line).join('') + (shared ? `<span class="pop-reading pop-argued">${debateLink(shared, 'Argued in ')}</span>` : '');
}

// On the asked claim, when the word can be read otherwise there («Disagree with a word?», contest.js):
// «Choose your reading ›», which opens that control with the word picked; else ''.
function ownReading(key, claim) {
  const k = CONTESTED_WORDS.findIndex(w => w.word === key);
  if (!claim || k < 0 || !contestedWords(claim).includes(k)) return '';
  return popControl('pop-own', `popOwn(${k}, event)`, 'Choose your reading ›');
}

// Opens or closes the readings under «Main readings ›»; the popover is placed again (it grew or shrank).
function popReadings(b, e) {
  e.stopPropagation();
  const list = b.parentElement.nextElementSibling, pop = b.closest('.word-pop');
  list.hidden = !list.hidden;
  b.setAttribute('aria-expanded', String(!list.hidden));
  placePop(pop.previousElementSibling, pop);
}

// «Choose your reading ›»: the asked claim's «Disagree with a word?», open on word k.
function popOwn(k, e) {
  e.stopPropagation();
  closeMenus();
  app.contestAt(ui.debate.id, ui.question, k);
}

// Shows word at ({kind, key}) in popover pop, placed again next to its word.
function popShow(pop, at) {
  pop.at = at;
  pop.innerHTML = popHTML(at.kind, at.key, { back: pop.trail.length > 0, claim: pop.claim });
  pop.querySelectorAll('.w').forEach(b => b.removeAttribute('aria-expanded'));  // they open nothing of their own
  placePop(pop.previousElementSibling, pop);
  announce([...pop.querySelectorAll('.pop-def, .pop-end')].map(x => x.textContent).join(' '));
}

// A word of a definition in popover pop: its definition in its place; the focus on «‹ back».
function popWalk(pop, el) {
  pop.trail.push(pop.at);
  popShow(pop, { kind: el.dataset.kind, key: el.dataset.key });
  pop.querySelector('.pop-back').focus();
}

// «‹ back»: the word before, the focus on the word just left (else «‹ back», else the popover's word).
function popBack(b, e) {
  e.stopPropagation();
  const pop = b.closest('.word-pop'), from = pop.at;
  popShow(pop, pop.trail.pop());
  const left = [...pop.querySelectorAll('.w')].find(x => x.dataset.kind === from.kind && x.dataset.key === from.key);
  (left ?? pop.querySelector('.pop-back') ?? pop.previousElementSibling).focus();
}

// Opens the definition of word button el in a popover right after it, or closes it. One at a time:
// a click elsewhere, Escape (the focus back on the word) or another word closes it (closeMenus,
// input.js). The popover is absolute (no layout shift) and follows the word in the page, so Tab
// goes from the word into it.
function wordPop(el) {
  const open = el.getAttribute('aria-expanded') === 'true';
  closeMenus();
  if (open) return;
  const pop = Object.assign(document.createElement('span'), { id: 'pop' + ++teleCount, className: 'popover word-pop', trail: [],
    claim: el.closest('.claim.ask') ? ui.question : null });
  el.after(pop);
  el.setAttribute('aria-expanded', 'true');
  el.setAttribute('aria-controls', pop.id);
  el.setAttribute('aria-describedby', pop.id);
  popShow(pop, { kind: el.dataset.kind, key: el.dataset.key });
}

// Puts popover pop under word el (above it when there is no room below), inside the viewport with
// 8px to spare. Measured, so any containing block works; k: the page's zoom (projector mode).
// Round 43: a word of the question page's claim opens above the whole claim when there is room: under the
// word the popover covered Accept, Reject and the nuance row (on a phone a tap on Accept hit the popover).
function placePop(el, pop) {
  pop.style.left = pop.style.top = '0px';
  const w = el.getBoundingClientRect(), p = pop.getBoundingClientRect(), k = p.width / pop.offsetWidth || 1, ask = el.closest('.claim.ask');
  const x = Math.max(8, Math.min(w.left, document.documentElement.clientWidth - p.width - 8));
  const top = (ask || el).getBoundingClientRect().top, room = top - p.height - 6 > 8;
  const up = room && (!!ask || w.bottom + 6 + p.height > innerHeight - 8);
  pop.style.left = (x - p.left) / k + 'px';
  pop.style.top = ((up ? top - p.height - 6 : w.bottom + 6) - p.top) / k + 'px';
}

// A defined word clicked (e: the click; never also a click on the row, card or summary around it).
// A term, base word or name: its popover (wordPop), or inside one, the next step of the chain (popWalk).
// Else: opens the definition under its text block, or closes it; the buttons of the same word in that
// text show the state (class open, aria-expanded, aria-controls).
function tele(el, e) {
  if (POP_KINDS.has(el.dataset.kind)) {
    e?.stopPropagation?.();
    e?.preventDefault?.();
    const pop = el.closest('.word-pop');  // a word of a definition in a popover: the chain goes on there
    return pop ? popWalk(pop, el) : wordPop(el);
  }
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
