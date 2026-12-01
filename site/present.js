// Keeping a view safe and showing it: Undo after a replacement, "Make this my view",
// the view file (download and restore), the list of views compared with, and the
// presentable (printable) view.

// ---- Undo: a snapshot of the whole view, until the next change or for this session ----

const viewSnapshot = () => ({ route: encodeRoute(route), concepts: concepts.pack(), own: packOwn(myStatements), name: myViewName });

function saveUndo(label) { sessionStorage.atlasUndo = JSON.stringify({ label, snap: viewSnapshot() }); }

function forgetUndo() { delete sessionStorage.atlasUndo; }

function pendingUndo() {
  try { return JSON.parse(sessionStorage.atlasUndo || 'null'); } catch (e) { return null; }
}

// A view {route, concepts, own, name} from a snapshot or a file: each part checked as a shared link is.
function viewFromParts(code, packed, own, name) {
  let c;
  try { c = Concepts.unpack(packed && typeof packed === 'object' ? packed : {}); } catch (e) { c = new Concepts(); }
  return { route: decodeRoute(typeof code === 'string' ? code : ''), concepts: c, own: unpackOwn(c, own), name: cleanText(name, NAME_MAX) };
}

// Replaces this browser's answers, concepts, own statements and name with v's, and stores them.
function putView(v) {
  route.p = { ...v.route.p };
  route.drops = new Set(v.route.drops);
  route.adjusted = new Set(v.route.adjusted);
  route.recompute();
  route.save();
  concepts = v.concepts;
  saveConcepts(concepts);
  myStatements = checkedOwn(concepts, v.own);
  saveOwn(myStatements);
  myViewName = v.name;
  localStorage.atlasViewName = myViewName;
  openedFromAnswers(route);
}

// Something in this browser that a replacement would lose.
const hasView = () => !!(Object.keys(route.p).length || myStatements.length || concepts.size() || myViewName);

function undoBlock() {
  const u = pendingUndo();
  return u ? `<div class="alert soft undo"><span>${esc(u.label)}</span>
    <div class="btns"><button onclick="app.undoReplace()">Undo</button></div></div>` : '';
}

// ---- The view file ----

// The file: the route (link code, read back as a link is) with its credences and drops in plain
// form, the own statements with readings and rationales, concepts, postulates, name and atlas version.
function viewFile() {
  const pack = concepts.pack();
  return { format: 'atlas-of-arguments view', atlas: ATLAS.version || null, saved: new Date().toISOString().slice(0, 10),
    name: myViewName, route: encodeRoute(route),
    credences: Object.fromEntries(Object.keys(route.p).map(c => [c, percent(route.p[c])])), drops: [...route.drops],
    statements: myStatements.map(s => ({ text: ownText(concepts, s), credence: percent(s.p), rationale: s.why || '', tokens: s.tokens.map(tokenCode) })),
    concepts: { d: pack.d, a: pack.a }, postulates: pack.p || [] };
}

// The view in a file object, or null when it is not a view file.
function viewFromFile(o) {
  if (!o || typeof o !== 'object' || o.format !== 'atlas-of-arguments view' || typeof o.route !== 'string') return null;
  const rows = (Array.isArray(o.statements) ? o.statements : []).map(s => [s?.tokens, s?.credence, s?.rationale]);
  return viewFromParts(o.route, { ...(o.concepts || {}), p: Array.isArray(o.postulates) ? o.postulates : [] }, rows, o.name);
}

function manageBlock() {
  return section('Manage', `<div class="btns wrap"><button onclick="app.downloadView()">Download my view</button>
      ${Object.keys(route.p).length ? '<button class="rej" onclick="app.clearAnswers()">Clear all answers</button>' : ''}</div>
    <label class="muted file">Restore from file <input type="file" accept=".json,application/json" onchange="app.restoreFile(this)"></label>
    <div id="restoreError" class="muted" role="alert"></div>
    <div class="muted">The file holds the answers, own statements with rationales, My concepts, postulates and the name.
      Restoring replaces them in this browser. Undo stays available until the next change.</div>`);
}

// ---- Views compared with ----

const COMPARED_MAX = 20;
const loadCompared = () => { try { const x = JSON.parse(localStorage.atlasCompared || '[]'); return Array.isArray(x) ? x : []; } catch (e) { return []; } };

function rememberCompared(name, hash) {
  const at = new Date().toISOString().slice(0, 10), list = loadCompared().filter(x => x.hash !== hash);
  localStorage.atlasCompared = JSON.stringify([{ name, hash, at }, ...list].slice(0, COMPARED_MAX));
}

function comparedBlock() {
  const base = location.href.split('#')[0];
  const item = (x, i) => `<div class="row compared"><span>${pageLink(base + x.hash, `app.reopenCompared(${i})`, esc(x.name || 'Shared view'))}
    <span class="muted">${esc(x.at)}</span></span>
    <button type="button" class="linklike" onclick="app.removeCompared(${i})" aria-label="${esc('Remove: ' + (x.name || 'Shared view') + ', ' + x.at)}">remove</button></div>`;
  const list = loadCompared();
  return section('Views compared with', list.length ? list.map(item).join('') : '<div class="muted">None yet. A shared link opens a comparison.</div>');
}

// ---- The presentable view ----

// The answers of v in debate d, as plain sentences with stance words, then their reasons and readings.
function presentDebate(v, d) {
  const r = v.route, answered = d.claims.filter(c => r.decided(c));
  const items = answered.map(c => `<li>${esc(claimText(c))} <span class="stance">— ${answerWord(r, c)}</span></li>`);
  return `<section class="present-debate"><h2>${esc(d.title)}</h2><div class="q">${esc(d.question)}</div>
    <div><b>Position:</b> ${esc(landingText(r, d))}</div>${presentHeld(r, d)}<div class="muted">${debateProgressText(debateProgress(r, d))}</div>
    <ul>${items.join('')}</ul>${presentReasons(answered)}</section>`;
}

// The sources of the named position the view holds in d, one per main view (heldByText); else ''.
function presentHeld(r, d) {
  const p = standing(r, d).here, text = p?.named ? holderText(p) : '';
  return text ? `<div class="muted">${esc(text)}</div>` : '';
}

// Reasons and readings of the answered claims, compact: one item per claim (short handle) with
// "For", "Against" and "Read" parts; '' when no claim has any.
function presentReasons(claims) {
  const part = (k, t) => t ? ` <b>${k}:</b> ${esc(t)}` : '';
  const items = claims.filter(c => ATLAS.reasons?.[c]).map(c => {
    const x = ATLAS.reasons[c];
    return `<li><span title="${esc(claimText(c))}">${esc(handleQuote(c))}</span>${part('For', x.for)}${part('Against', x.against)}${part('Read', x.read)}</li>`;
  });
  return items.length ? `<h3>Reasons and readings</h3><ul class="present-reasons">${items.join('')}</ul>` : '';
}

// The coherence check in sentences: the open contradictions in the one wording, then the credence clashes.
function presentCoherence(v, name) {
  const coh = viewCoherence(v), part = x => `${quoted(x.text)} (${partStance(x)})`, credal = coh.conflicts.filter(k => k.credal);
  const lines = credal.map(k => `<li>These degrees of belief do not fit together: ${esc(listText(k.parts.map(part), k.parts.length))}.
    The doubts add up to ${k.doubts}%, below the 100% needed.</li>`);
  const none = '<p>No contradiction: the answers, link statements and own statements can all be true together. This check is exact.</p>';
  const contra = contradictionBlock(viewContradictions(v), name);
  return (contra || lines.length ? contra + (lines.length ? `<ul>${lines.join('')}</ul>` : '') : none) + boundedRow(coh.bounded);
}

// Debates with answers only through claims shared with other debates: one line each.
function presentSpill(r, spill) {
  return section('Also touched by shared claims', spill.length && `<ul>${spill.map(d => `<li>${esc(d.title)}: ${esc(landingText(r, d))}
    <span class="muted">(${debateProgressText(debateProgress(r, d))})</span></li>`).join('')}</ul>`);
}

function presentOwn(v) {
  return v.own.map(s => `<li>${esc(quoted(ownText(v.concepts, s)))} <span class="stance">— ${pct(s.p)}</span>
    ${s.why ? `<div class="why">Rationale: ${esc(s.why)}</div>` : ''}</li>`).join('');
}

function presentConcepts(c) {
  const line = (label, items) => items.length ? `<p><b>${label}:</b> ${esc(items.map(quoted).join(' · '))}</p>` : '';
  const posts = withConcepts(c, () => c.postulateRows().map(x => x.p[2]));
  return line('Definitions', c.defs.map(d => d.name)) + line('Basic concepts', c.atoms.map(a => a.text)) + line('Postulates', posts);
}

// The view v (named name) for reading and printing; shared: a view from a link (read-only).
function presentView(v, name, shared = false) {
  const ver = ATLAS.version ? ` (version ${esc(ATLAS.version.hash)}, ${esc(ATLAS.version.date)})` : '';
  const { played, spill } = debateSplit(v.route, !shared), debates = played.map(d => presentDebate(v, d)).join('');
  return `${back(shared ? 'Shared view' : 'My view', shared ? 'app.showShared()' : 'app.openView()')}
    <article class="present"><h1 class="name">${esc(name)}</h1>
    <div class="muted">A view on ${SITE_TITLE}${ver}.${shared ? ' Read-only: from a shared link.' : ''}</div>
    <div class="btns"><button class="acc" onclick="window.print()">Print</button></div>
    <p>${esc(viewSummary(v, name))}</p>
    ${debates || '<p>No debate answered yet.</p>'}${presentSpill(v.route, spill)}
    ${unnamedNote([...played, ...spill].some(d => offNamed(v.route, d)))}
    ${section('Coherence', presentCoherence(v, name))}
    ${section('Own statements', v.own.length ? `<ul>${presentOwn(v)}</ul>` : '<p>None.</p>')}
    ${section('Concepts', presentConcepts(v.concepts) || '<p>No concepts of its own.</p>')}</article>`;
}

// The label of the button to the shared view's presentation.
const sharedPresentLabel = () => ui.otherName ? `See ${ui.otherName}'s view` : 'See the shared view';

// ---- The brief as HTML (for print) ----

// The Markdown of briefMarkdown as HTML: # headings (one level below the page's h1), lists, bold, paragraphs.
function briefHTML(md) {
  const inline = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>'), out = [];
  let list = null;
  for (const line of md.split('\n')) {
    const h = line.match(/^(#{1,3}) (.*)$/), item = line.match(/^(?:- |\d+\. )(.*)$/);
    const kind = item ? (line.startsWith('- ') ? 'ul' : 'ol') : null;
    if (kind !== list) {
      if (list) out.push(`</${list}>`);
      if (kind) out.push(`<${kind}>`);
      list = kind;
    }
    if (h) out.push(`<h${h[1].length + 1}>${inline(h[2])}</h${h[1].length + 1}>`);
    else if (item) out.push(`<li>${inline(item[1])}</li>`);
    else if (line.trim()) out.push(`<p>${inline(line)}</p>`);
  }
  if (list) out.push(`</${list}>`);
  return out.join('');
}

// Saves text as a Markdown file named name.
function downloadMarkdown(text, name) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([text], { type: 'text/markdown' }));
  a.download = name;
  a.click();
  URL.revokeObjectURL(a.href);
}

// ---- Controller ----

Object.assign(app, {
  // Restores the snapshot taken before the last replacement.
  undoReplace() {
    const u = pendingUndo();
    if (!u) return;
    putView(viewFromParts(u.snap.route, u.snap.concepts, u.snap.own, u.snap.name));
    forgetUndo();
    if (app.path === '#/view') app.openView(); else app.home();  // as replaceView
    announce('Undone. The earlier view is back.');
  },

  // Replaces this browser's view with v after a confirmation (when there is something to lose).
  // Then My view when it is open (a file loaded there), else home (no link leads to My view): Undo shows on both.
  replaceView(v, label, question) {
    if (hasView() && !confirm(question)) return false;
    saveUndo(label);
    putView(v);
    if (app.path === '#/view') app.openView(); else app.home();
    announce(`${label} Undo is available.`);
    return true;
  },

  clearAnswers() {
    if (!confirm('Clear all answers in this browser? Undo stays available until the next change.')) return;
    saveUndo('All answers cleared.');
    route.reset();
    route.save();
    localStorage.atlasOpened = '{}';
    app.openView();
    announce('All answers cleared. Undo is available.');
  },

  adoptShared() {
    const v = { route: ui.other, concepts: (ui.otherConcepts || new Concepts()).copy(), own: ui.otherOwn || [], name: ui.otherName || '' };
    const n = Object.keys(route.p).length;
    app.replaceView(v, 'The view from the link is now this browser\'s view.', n
      ? `This replaces the ${countText(n, 'current answer', 'current answers')}. Undo stays available.`
      : 'Replace the view, concepts and name in this browser with the shared view?');
  },

  downloadView() {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(viewFile(), null, 1)], { type: 'application/json' }));
    a.download = `atlas-view${myViewName ? '-' + myViewName.replace(/[^\w-]+/g, '-') : ''}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  },

  restoreFile(input) {
    const file = input.files[0];
    input.value = '';
    file?.text().then(app.restoreText);
  },

  // The text of a view file: checked, then (confirmed) it replaces this browser's view.
  restoreText(text) {
    let v = null;
    try { v = viewFromFile(JSON.parse(text)); } catch (e) { v = null; }
    if (!v) {
      const box = document.getElementById('restoreError');
      if (box) box.textContent = 'This file is not a saved view from this site. Nothing changed.';
      return false;
    }
    return app.replaceView(v, 'The view from the file is now this browser\'s view.',
      'Replace the answers, view, concepts and name in this browser with the view from the file?');
  },

  present() {
    Object.assign(ui, { debate: null, question: null, selected: null });
    app.show(presentView(myView(), nameA()), () => app.present(), '#/present');
  },

  presentShared() { app.show(presentView(otherView(), otherName(), true), () => app.presentShared(), '#/present-shared'); },

  reopenCompared(i) {
    const x = loadCompared()[i];
    if (!x) return;
    app.loadShared(parseShared(x.hash));
    app.compare();
  },

  removeCompared(i) {
    localStorage.atlasCompared = JSON.stringify(loadCompared().filter((_, k) => k !== i));
    app.openView();
    announce('Removed from the list.');
  },
});
