// "My concepts": views and controller for the visitor's definitions and basic
// concepts (concepts.js). app.edit holds the item being edited:
// {kind: 'def', id, name, tokens} · {kind: 'atom', id, text} · {kind: 'link', atom, index, tokens, p};
// each may carry an error from the last save.

const errorLine = e => e.error ? `<div class="alert">${esc(e.error)}</div>` : '';
const saveButtons = call => `<div class="btns"><button class="acc" onclick="${call}">Save</button>
  <button onclick="app.openMine()">Cancel</button></div>`;

function defItem(d) {
  return `<div class="def">${teleBlock(`<b>${esc(d.name)}</b> := ${english(ATLAS, concepts.tree(d.tokens).shown)}`)}
    <div class="btns"><button onclick="app.editDef('${d.id}')">Edit</button>
      <button class="rej" onclick="app.deleteConcept('${d.id}')">Delete</button></div></div>`;
}

function linkRows(a) {
  return a.links.map((l, i) => row('⇄', 'e', `${english(ATLAS, concepts.tree(l.tokens).shown)}
    <span class="muted">${pct(l.p)} · <a onclick="app.editLink('${a.id}', ${i})">edit</a> ·
    <a onclick="app.deleteLink('${a.id}', ${i})">delete</a></span>`)).join('');
}

function atomItem(a) {
  const links = a.links.length ? teleBlock(linkRows(a))
    : '<div class="muted">No link statements yet. Without them the engine cannot connect it to the atlas.</div>';
  return `<div class="def">${teleBlock(`<div class="claim">${segsHTML(segments(a.text))}</div>`)}${links}
    <div class="btns wrap"><button onclick="app.newLink('${a.id}')">Add link statement</button>
      <button onclick="app.editAtom('${a.id}')">Edit text</button>
      <button class="rej" onclick="app.deleteConcept('${a.id}')">Delete</button></div></div>`;
}

function mineView(c) {
  const none = '<div class="muted">None yet.</div>';
  return `${back('Atlas', 'app.home()')}<div class="k">My concepts</div>
    <div class="muted">New terms and statements for the engine. They stay in this browser and travel in shared links.
      The public atlas does not change.</div>
    ${section('Definitions', c.defs.map(defItem).join('') || none)}
    <div class="muted">A definition gives a name to a statement built from the atlas.</div>
    <div class="btns"><button onclick="app.newDef()">New definition</button></div>
    ${section('Basic concepts', c.atoms.map(atomItem).join('') || none)}
    <div class="muted">A basic concept is a new statement in atlas words. Link statements connect it to the atlas.</div>
    <div class="btns"><button onclick="app.newAtom()">New basic concept</button></div>`;
}

function defView(e) {
  return `${back('My concepts', 'app.openMine()')}<div class="k">${e.id ? 'Edit' : 'New'} definition</div>
    <div class="muted">A name for a statement built from the atlas. Example: «hard determinism» :=
      «determinism is true» and not «we could have done otherwise». Other definitions can be used too.
      Base notions work as well. A free variable stays free: «free will» := x is free and x wills … .</div>
    <input class="search" placeholder="Name of the new term" value="${esc(e.name)}" oninput="app.edit.name = this.value">
    ${builderCore(e.tokens, e.id)}${errorLine(e)}${saveButtons('app.saveDef()')}`;
}

function vocabBlock(text) {
  if (!text.trim()) return '<div class="muted">No text yet.</div>';
  const { banned, uncovered } = vocabCheck(text);
  const ban = banned.map(([w, c]) => row('✕', 'r', `The atlas does not use «${esc(w)}». Write «${esc(c)}».`)).join('');
  const unk = uncovered.length ? row('?', 'r', `Not in the vocabulary: ${uncovered.map(esc).join(', ')}. Rephrase with atlas words.`) : '';
  const ok = ban || unk ? '' : row('✓', 'a', 'Every word is in the vocabulary.');
  return ban + unk + ok + teleBlock(`<div class="claim">${segsHTML(segments(text))}</div>`);
}

function atomView(e) {
  return `${back('My concepts', 'app.openMine()')}<div class="k">${e.id ? 'Edit' : 'New'} basic concept</div>
    <div class="muted">A short statement in atlas words: its terms, base words, grammar words and names.
      Underlined words open their definitions.</div>
    <textarea class="text" maxlength="${TEXT_MAX}" oninput="app.checkText(this.value)">${esc(e.text)}</textarea>
    <div id="vocabCheck">${vocabBlock(e.text)}</div>${errorLine(e)}${saveButtons('app.saveAtom()')}`;
}

function linkView(e) {
  const text = esc(concepts.text(e.atom));
  return `${back('My concepts', 'app.openMine()')}<div class="k">Link statement</div>
    <div class="muted">A link statement connects «${text}» to the atlas. The engine uses it as a premise,
      at the credence set here.</div>
    <div class="btns"><button onclick="app.addAtom('${e.atom}')">+ ${text}</button></div>
    ${builderCore(e.tokens, undefined, false)}
    <div class="row"><span>Credence</span><input type="range" min="55" max="100" step="5" value="${percent(e.p)}"
      oninput="app.edit.p = this.value / 100; this.nextElementSibling.textContent = this.value + '%'"><span>${pct(e.p)}</span></div>
    ${errorLine(e)}${saveButtons('app.saveLink()')}`;
}

const EDIT_VIEWS = { def: defView, atom: atomView, link: linkView };

function defError(c, e) {
  const name = e.name.trim();
  if (!NAME_RE.test(name)) return 'The name needs letters, spaces, hyphens or apostrophes only (at most 60).';
  if (c.defs.some(d => d.id !== e.id && d.name.toLowerCase() === name.toLowerCase())) return 'Another definition has this name.';
  return c.tree(e.tokens, e.id).error || null;
}

function atomError(c, e) {
  const text = e.text.trim();
  if (!text) return 'No text yet.';
  if (!vocabOk(text)) return 'Some words are not in the vocabulary (see above).';
  return c.atoms.some(a => a.id !== e.id && a.text === text) ? 'Another basic concept has this text.' : null;
}

Object.assign(app, {
  edit: null,

  openMine() {
    app.edit = null;
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(mineView(concepts), () => app.openMine());
  },

  openEdit() { app.show(EDIT_VIEWS[app.edit.kind](app.edit), () => app.openEdit()); },

  // Replaces the stored concepts with c (pruned) and returns to the list.
  commit(c) {
    concepts = c.prune();
    saveConcepts(concepts);
    SOUND.accept();
    app.openMine();
  },

  newDef() { app.edit = { kind: 'def', id: null, name: '', tokens: [] }; app.openEdit(); },
  editDef(id) {
    const d = concepts.def(id);
    app.edit = { kind: 'def', id, name: d.name, tokens: [...d.tokens] };
    app.openEdit();
  },

  saveDef() {
    const e = app.edit, c = concepts.copy();
    e.error = defError(c, e);
    if (e.error) return app.openEdit();
    const def = { id: e.id || c.newId('Myd'), name: e.name.trim(), tokens: [...e.tokens] };
    c.defs = e.id ? c.defs.map(d => d.id === e.id ? def : d) : [...c.defs, def];
    app.commit(c);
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

  // Asks first; items that use the deleted one go too, and the question says how many.
  deleteConcept(id) {
    const c = concepts.copy(), label = c.def(id)?.name ?? c.text(id);
    const own = c.atom(id) ? 1 + c.atom(id).links.length : 1, before = c.size();
    c.defs = c.defs.filter(d => d.id !== id);
    c.atoms = c.atoms.filter(a => a.id !== id);
    const others = before - own - c.prune().size();
    const note = others ? ` ${others} other item${others > 1 ? 's' : ''} use${others > 1 ? '' : 's'} it and go too.` : '';
    if (confirm(`Delete «${label}»?${note}`)) app.commit(c);
  },

  deleteLink(atom, i) {
    if (!confirm('Delete this link statement?')) return;
    const c = concepts.copy();
    c.atom(atom).links.splice(i, 1);
    app.commit(c);
  },
});
