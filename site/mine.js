// "My concepts": views and controller for the visitor's definitions and basic
// concepts (concepts.js). app.edit holds the item being edited:
// {kind: 'def', id, name, tokens} · {kind: 'atom', id, text} · {kind: 'link', atom, index, tokens, p}
// · {kind: 'post', id, tokens}; each may carry an error from the last save.

const errorLine = e => e.error ? `<div class="alert">${esc(e.error)}</div>` : '';
const saveButtons = call => `<div class="btns"><button class="acc" onclick="${call}">Save</button>
  <button onclick="app.openMine()">Cancel</button></div>`;

// The name of a button for item text: "Edit: free will".
const itemLabel = (label, text) => `aria-label="${esc(label + ': ' + text)}"`;

function defItem(d) {
  return `<div class="def">${teleBlock(`<b>${esc(d.name)}</b> := ${english(ATLAS, concepts.tree(d.tokens).shown)}`)}
    <div class="btns wrap"><button onclick="app.editDef('${d.id}')" ${itemLabel('Edit', d.name)}>Edit</button>
      <button onclick="app.openDefConnect('${d.id}')" ${itemLabel('Compare with contested concepts', d.name)}>Compare with contested concepts</button>
      <button class="rej" onclick="app.deleteConcept('${d.id}')" ${itemLabel('Delete', d.name)}>Delete</button></div></div>`;
}

function linkRows(a) {
  return a.links.map((l, i) => {
    const html = english(ATLAS, concepts.tree(l.tokens).shown), text = 'link statement ' + plain(html);
    return row('⇄', 'e', `${html}
    <span class="muted">${pct(l.p)} · ${linkButton(`app.editLink('${a.id}', ${i})`, 'edit', ' ' + itemLabel('Edit', text))} ·
    ${linkButton(`app.deleteLink('${a.id}', ${i})`, 'delete', ' ' + itemLabel('Delete', text))}</span>`);
  }).join('');
}

// The "defined by" choice of a basic concept: the definitions that can define it.
function definedByRow(a) {
  const opts = concepts.defs.filter(d => d.id === a.def || !concepts.atomDefError(a.id, d.id))
    .map(d => `<option value="${d.id}" ${d.id === a.def ? 'selected' : ''}>${esc(d.name)}</option>`).join('');
  if (!opts) return '';
  return `<div class="row"><label class="muted" for="def-${a.id}">Defined by</label><select id="def-${a.id}" onchange="app.setAtomDef('${a.id}', this.value)">
    <option value="">no definition (link statements)</option>${opts}</select></div>`;
}

function atomItem(a) {
  const def = a.def && concepts.def(a.def);
  const links = def ? `<div class="muted">Its logic comes from the definition «${esc(def.name)}». It takes no link statements.</div>`
    : a.links.length ? teleBlock(linkRows(a))
    : '<div class="muted">No link statements yet. Without them the engine cannot connect it to the other statements.</div>';
  const add = def ? '' : `<button onclick="app.newLink('${a.id}')" ${itemLabel('Add link statement', a.text)}>Add link statement</button>`;
  return `<div class="def">${teleBlock(`<div class="claim">${segsHTML(segments(a.text))}</div>`)}${links}${definedByRow(a)}
    <div class="btns wrap">${add}
      <button onclick="app.editAtom('${a.id}')" ${itemLabel('Edit text', a.text)}>Edit text</button>
      <button class="rej" onclick="app.deleteConcept('${a.id}')" ${itemLabel('Delete', a.text)}>Delete</button></div></div>`;
}

function postItem(x) {
  const html = english(ATLAS, concepts.tree(x.tokens).shown), text = 'postulate ' + plain(html);
  return `<div class="def">${teleBlock(`<div class="claim">${html}</div>`)}
    <div class="btns wrap"><button onclick="app.editPost('${x.id}')" ${itemLabel('Edit', text)}>Edit</button>
      <button class="rej" onclick="app.deleteConcept('${x.id}')" ${itemLabel('Delete', text)}>Delete</button></div></div>`;
}

function mineView(c) {
  const none = '<div class="muted">None yet.</div>';
  return `${back('Lab', 'app.openLab()')}<h1 class="k">My concepts</h1>
    <div class="muted">New terms and statements for the engine. They stay in this browser and travel in shared links.
      The site's debates do not change.</div>
    ${section('Definitions', c.defs.map(defItem).join('') || none)}
    <div class="muted">A definition gives a name to a statement built from existing statements.</div>
    <div class="btns"><button onclick="app.newDef()">New definition</button></div>
    ${section('Basic concepts', c.atoms.map(atomItem).join('') || none)}
    <div class="muted">A basic concept is a new statement in the site's words. Link statements connect it to the existing statements.
      Or a definition without free variables defines it: its logic then comes from that definition.</div>
    <div class="btns"><button onclick="app.newAtom()">New basic concept</button></div>
    ${section('My postulates', c.posts.map(postItem).join('') || none)}
    <div class="muted">A postulate of this view: a sentence with every variable bound. Every analysis and comparison
      uses it next to the meaning postulates. Proofs name it «Visitor's postulate».</div>
    <div class="btns"><button onclick="app.newPost()">Add a postulate</button></div>`;
}

function postView(e) {
  return `${back('My concepts', 'app.openMine()')}<h1 class="k">${e.id ? 'Edit' : 'New'} postulate</h1>
    <div class="muted">A postulate fixes how base notions relate. Example: every x (if x is a person, then not x is an act).
      Bind every variable with every or some.</div>
    ${builderCore(e.tokens)}${debateNotionsFold()}${errorLine(e)}${saveButtons('app.savePost()')}`;
}

// Why tokens cannot be a postulate of c, or null: a complete, closed sentence that the meaning postulates do not refute.
function postError(c, tokens) {
  const err = c.postError(tokens);
  if (err) return err;
  const f = folLift(c.tree(tokens).tree);
  return prove(postulatePremises([f]), ['not', f]).proof ? 'The meaning postulates refute this sentence.' : null;
}

// «Define your own» from a claim (contest.js): the definition becomes this view's reading of the word.
const contestNote = e => e.contest ? `<div class="alert soft contest-note">Define «${esc(CONTESTED_WORDS[e.contest.k].word)}» with one free variable x,
  the thing that is «${esc(CONTESTED_WORDS[e.contest.k].word)}». Saved, it becomes this view's reading of the word.</div>` : '';

function defView(e) {
  const out = e.contest ? back('Back to the claim', 'app.cancelEdit()') : back('My concepts', 'app.openMine()');
  return `${out}<h1 class="k">${e.id ? 'Edit' : 'New'} definition</h1>${contestNote(e)}
    <div class="muted">A name for a statement built from existing statements. Example: «hard determinism» :=
      «determinism is true» and not «we could have done otherwise». Other definitions can be used too.
      Base notions work as well. A free variable stays free: «free will» := x is free and x wills … .</div>
    <input class="search" placeholder="Name of the new term" aria-label="Name of the new term" value="${esc(e.name)}" oninput="app.edit.name = this.value">
    ${builderCore(e.tokens, e.id)}${debateNotionsFold()}
    <div class="muted">With one free variable, the definition takes a slot. Its reading puts «…» where the thing goes,
      for example «… has agential integrity». Empty: … fits «${esc(e.name.trim() || '<name>')}».</div>
    <input class="search" placeholder="Reading, for example: … has ${esc(e.name.trim() || 'the property')}" aria-label="Reading of the definition" value="${esc(e.reading)}"
      oninput="app.edit.reading = this.value">
    ${errorLine(e)}${e.warn ? twoPlaceWarning() : e.contest ? contestButtons() : saveButtons('app.saveDef()')}`;
}

function vocabBlock(text) {
  if (!text.trim()) return '<div class="muted">No text yet.</div>';
  const { banned, uncovered } = vocabCheck(text, defNames(concepts));
  const ban = banned.map(([w, c]) => row('✕', 'r', `The site does not use «${esc(w)}». Write «${esc(c)}».`)).join('');
  const unk = uncovered.length ? row('?', 'r', `Not in the vocabulary: ${uncovered.map(esc).join(', ')}. Rephrase with the site's words.`) : '';
  const ok = ban || unk ? '' : row('✓', 'a', 'Every word is in the vocabulary.');
  return ban + unk + ok + teleBlock(`<div class="claim">${segsHTML(segments(text))}</div>`);
}

function atomView(e) {
  return `${back('My concepts', 'app.openMine()')}<h1 class="k">${e.id ? 'Edit' : 'New'} basic concept</h1>
    <div class="muted">A short statement in the site's words: its terms, base words, grammar words and names.
      The names of the definitions in My concepts count as the site's words too.
      Underlined words open their definitions.</div>
    <textarea class="text" maxlength="${TEXT_MAX}" aria-label="Text of the basic concept" oninput="app.checkText(this.value)">${esc(e.text)}</textarea>
    <div id="vocabCheck">${vocabBlock(e.text)}</div>${errorLine(e)}${saveButtons('app.saveAtom()')}`;
}

function linkView(e) {
  const text = esc(concepts.text(e.atom));
  return `${back('My concepts', 'app.openMine()')}<h1 class="k">Link statement</h1>
    <div class="muted">A link statement connects «${text}» to the existing statements. The engine uses it as a premise,
      at the credence set here.</div>
    <div class="btns"><button onclick="app.addAtom('${e.atom}')">+ ${text}</button></div>
    ${builderCore(e.tokens, undefined, false)}
    <div class="row"><span aria-hidden="true">Credence</span>${slider(percent(e.p), 55, `onchange="app.edit.p = this.value / 100"`)}</div>
    ${errorLine(e)}${saveButtons('app.saveLink()')}`;
}

const contestButtons = () => `<div class="btns"><button class="acc" onclick="app.saveDef()">Save and use as the reading</button>
  <button onclick="app.cancelEdit()">Cancel</button></div>`;

const defNames = c => c.defs.map(d => d.name);

const TWO_PLACE_NOTE = 'A relation between x and y. Comparisons use one-place definitions; a relation is compared with relations.';

// Before a definition with two free variables is saved: what that means, and «Save anyway».
const twoPlaceWarning = () => `<div class="alert soft two-place">${TWO_PLACE_NOTE}</div>
  <div class="btns"><button class="acc" onclick="app.saveDef(true)">Save anyway</button><button onclick="app.openMine()">Cancel</button></div>`;

const EDIT_VIEWS = { def: defView, atom: atomView, link: linkView, post: postView };

// A reading as the visitor writes it («…», "..." or a lone x for the slot) as a template with {0}.
// '' for none; null when it does not fit READING_RE.
function readingTemplate(text) {
  const t = text.trim();
  if (!t) return '';
  const marked = t.replace(/…|\.\.\./g, '{0}').replace(/(^|\s)x(?=\s|$)/, '$1{0}');
  return READING_RE.test(marked) ? marked : null;
}

function defError(c, e) {
  const name = e.name.trim();
  if (e.contest && c.tree(e.tokens, e.id).free?.length !== 1 && !c.tree(e.tokens, e.id).error) return 'A reading needs exactly one free variable: the thing the word is said of.';
  if (readingTemplate(e.reading) === null) return 'The reading needs one «…» for the thing, and only letters, spaces, hyphens or apostrophes besides.';
  if (!NAME_RE.test(name)) return 'The name needs letters, spaces, hyphens or apostrophes only (at most 60).';
  if (c.defs.some(d => d.id !== e.id && d.name.toLowerCase() === name.toLowerCase())) return 'Another definition has this name.';
  return c.tree(e.tokens, e.id).error || null;
}

function atomError(c, e) {
  const text = e.text.trim();
  if (!text) return 'No text yet.';
  if (!vocabOk(text, defNames(c))) return 'Some words are not in the vocabulary (see above).';
  return c.atoms.some(a => a.id !== e.id && a.text === text) ? 'Another basic concept has this text.' : null;
}

Object.assign(app, {
  edit: null,

  openMine() {
    app.edit = null;
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(mineView(concepts), () => app.openMine(), '#/mine');
    focusRelated([...concepts.defs, ...concepts.posts, ...concepts.atoms.flatMap(a => a.links)].flatMap(x => x.tokens));
  },

  openEdit() {
    app.show(EDIT_VIEWS[app.edit.kind](app.edit), () => app.openEdit(), '#/mine/edit');
    focusRelated(app.edit.tokens ?? []);
  },

  // Replaces the stored concepts with c (pruned) and returns to the list.
  commit(c) {
    concepts = c.prune();
    saveConcepts(concepts);
    forgetUndo();
    SOUND.accept();
    app.openMine();
  },

  newDef() { app.edit = { kind: 'def', id: null, name: '', tokens: [], reading: '' }; app.openEdit(); },
  editDef(id) {
    const d = concepts.def(id);
    app.edit = { kind: 'def', id, name: d.name, tokens: [...d.tokens], reading: (d.reading ?? '').replace('{0}', '…') };
    app.openEdit();
  },

  // sure: the visitor saw the note on two free variables and saves anyway.
  saveDef(sure) {
    const e = app.edit, c = concepts.copy();
    e.error = defError(c, e);
    e.warn = !e.error && !sure && c.tree(e.tokens, e.id).free?.length === 2;
    if (e.error || e.warn) return app.openEdit();
    const reading = readingTemplate(e.reading);
    const def = { id: e.id || c.newId('Myd'), name: e.name.trim(), tokens: [...e.tokens], ...(reading ? { reading } : {}) };
    c.defs = e.id ? c.defs.map(d => d.id === e.id ? def : d) : [...c.defs, def];
    if (!e.contest) return app.commit(c);
    app.putConcepts(c);
    app.contestSaved(def.id);
  },

  // Cancel or back on a form: «Define your own» returns to its claim, the rest to My concepts.
  cancelEdit() {
    const back = app.edit?.contest?.back;
    app.edit = null;
    return back ? back() : app.openMine();
  },

  newAtom() { app.edit = { kind: 'atom', id: null, text: '' }; app.openEdit(); },
  editAtom(id) { app.edit = { kind: 'atom', id, text: concepts.atom(id).text }; app.openEdit(); },

  checkText(text) {
    app.edit.text = text;
    document.getElementById('vocabCheck').innerHTML = vocabBlock(text);
  },

  saveAtom() {
    const e = app.edit, c = concepts.copy();
    e.error = atomError(c, e);
    if (e.error) return app.openEdit();
    if (e.id) c.atom(e.id).text = e.text.trim();
    else c.atoms.push({ id: c.newId('Myc'), text: e.text.trim(), links: [] });
    app.commit(c);
  },

  newLink(atom) { app.edit = { kind: 'link', atom, index: null, tokens: [], p: 0.9 }; app.openEdit(); },
  editLink(atom, i) {
    const l = concepts.atom(atom).links[i];
    app.edit = { kind: 'link', atom, index: i, tokens: [...l.tokens], p: l.p };
    app.openEdit();
  },

  saveLink() {
    const e = app.edit, c = concepts.copy(), link = { tokens: [...e.tokens], p: e.p };
    e.error = c.linkError(e.atom, link);
    if (e.error) return app.openEdit();
    const links = c.atom(e.atom).links;
    if (e.index === null) links.push(link); else links[e.index] = link;
    app.commit(c);
  },

  newPost() { app.edit = { kind: 'post', id: null, tokens: [] }; app.openEdit(); },
  editPost(id) { app.edit = { kind: 'post', id, tokens: [...concepts.post(id).tokens] }; app.openEdit(); },

  savePost() {
    const e = app.edit, c = concepts.copy();
    e.error = postError(c, e.tokens);
    if (e.error) return app.openEdit();
    const post = { id: e.id || c.newId('Myp'), tokens: [...e.tokens] };
    c.posts = e.id ? c.posts.map(x => x.id === e.id ? post : x) : [...c.posts, post];
    app.commit(c);
  },

  // Asks first; items that use the deleted one go too, and the question says how many.
  deleteConcept(id) {
    const c = concepts.copy(), label = c.def(id)?.name ?? c.text(id), what = label ? `«${label}»` : 'this postulate';
    const own = c.atom(id) ? 1 + c.atom(id).links.length : 1, before = c.size();
    c.defs = c.defs.filter(d => d.id !== id);
    c.atoms = c.atoms.filter(a => a.id !== id);
    c.posts = c.posts.filter(x => x.id !== id);
    const others = before - own - c.prune().size();
    const note = others ? ` ${others} other item${others > 1 ? 's' : ''} use${others > 1 ? '' : 's'} it and go too.` : '';
    if (confirm(`Delete ${what}?${note}`)) app.commit(c);
  },

  // Defines basic concept id by definition defId ('' for none). Its link statements go.
  setAtomDef(id, defId) {
    const c = concepts.copy(), a = c.atom(id);
    if (defId && c.atomDefError(id, defId)) return app.openMine();
    if (defId && a.links.length && !confirm(`Its ${a.links.length} link statement${a.links.length > 1 ? 's go' : ' goes'}. Go on?`)) return app.openMine();
    if (defId) { a.def = defId; a.links = []; } else delete a.def;
    app.commit(c);
  },

  deleteLink(atom, i) {
    if (!confirm('Delete this link statement?')) return;
    const c = concepts.copy();
    c.atom(atom).links.splice(i, 1);
    app.commit(c);
  },
});
