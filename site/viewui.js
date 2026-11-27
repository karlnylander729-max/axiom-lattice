// "My view" panel, the "Add to my view" block of the builder's analysis, and
// the Calculemus blocks of the comparison (calculemus.js).

let myStatements = loadOwn(concepts);

const myView = () => ({ route, concepts, own: myStatements });
const otherView = () => ({ route: ui.other, concepts: ui.otherConcepts || new Concepts(), own: ui.otherOwn || [] });

// ---- Add to my view (analysis views of the builder) ----

function assertBlock() {
  const p = app.ownEdit ? myStatements[app.ownEdit.index]?.p ?? 0.9 : 0.9;
  return section('My view', `<div class="muted">Assert this statement as part of this view, at a credence of 55–100%.
      The view's coherence check and debates then count it.</div>
    <div class="row"><span>Credence</span><input id="assertP" type="range" min="55" max="100" step="5" value="${percent(p)}"
      oninput="this.nextElementSibling.textContent = this.value + '%'"><span>${pct(p)}</span></div>
    <div class="btns"><button class="acc" onclick="app.assertStatement()">${app.ownEdit ? 'Replace in my view' : 'Add to my view'}</button></div>`);
}

// ---- My view ----

function acceptedRows(r) {
  const ids = [...r.accepted].sort((x, y) => r.p[y] - r.p[x]);
  const item = c => `<div class="pick" onclick="app.showClaim('${c}')">${esc(ATLAS.claims[c].claim)} <span class="muted">${pct(r.p[c])}</span></div>`;
  const more = ids.length > 10 ? `<details><summary class="muted">${ids.length - 10} more</summary>${ids.slice(10).map(item).join('')}</details>` : '';
  return ids.slice(0, 10).map(item).join('') + more || '<div class="muted">None yet. Answer the debates of the atlas.</div>';
}

function ownRows(list) {
  return list.map((s, i) => `<div class="def">${teleBlock(`<div class="claim">${english(ATLAS, concepts.tree(s.tokens).shown)}</div>`)}
    <div class="row"><input type="range" min="55" max="100" step="5" value="${percent(s.p)}"
      oninput="this.nextElementSibling.textContent = this.value + '%'" onchange="app.setOwnP(${i}, this.value / 100)"><span>${pct(s.p)}</span></div>
    <div class="btns"><button onclick="app.editOwn(${i})">Edit</button>
      <button class="rej" onclick="app.dropOwn(${i})">Remove</button></div></div>`).join('')
    || '<div class="muted">None yet. Build a statement, analyze it, then add it to this view.</div>';
}

function conceptLine(c) {
  const names = [...c.defs.map(d => d.name), ...c.atoms.map(a => a.text)];
  return `<div class="muted">${names.length ? names.map(n => quoted(n)).map(esc).join(' · ') : 'No concepts of its own.'}</div>
    <div class="btns"><button onclick="app.openMine()">My concepts</button></div>`;
}

const KIND_WORD = { accept: 'accepts', reject: 'rejects', link: 'link statement', own: 'own statement' };

function conflictRow(k) {
  const items = k.parts.map(x => `· ${esc(x.text)} <span class="muted">${KIND_WORD[x.kind]} · ${pct(x.p)}</span>`).join('<br>');
  const verdict = k.coherent
    ? `As credences they are coherent: their doubts add up to ${k.doubts}%. Each can be likely while not all are true.`
    : `As credences they are incoherent: their doubts add up to ${k.doubts}%; coherence needs at least 100%.`;
  return `<div class="alert ${k.coherent ? 'soft' : ''}"><b>These ${k.parts.length} parts cannot all be true.</b><br>${items}
    <div class="muted">${verdict}</div></div>`;
}

function boundedRow(r) {
  if (!r) return '';
  if (r.model) return row('✓', 'a', `First-order parts: consistent with the claims that share their notions. A model with ${thingsText(r.model.size)} exists, so this is definitive.`);
  return row('?', 'e', `First-order parts: ${noneText(r, 'model')} This is not a proof of contradiction. ${NEEDS_ENGINE}`);
}

function coherenceRows(coh) {
  const ok = coh.conflicts.length ? '' : row('✓', 'a', 'Propositional parts: consistent. The check is exact (SAT over the accepted and rejected claims, link statements and own statements).');
  return ok + coh.conflicts.map(conflictRow).join('') + boundedRow(coh.bounded);
}

function viewPanel(v) {
  return `${back('Atlas', 'app.home()')}<div class="k">My view</div>
    <div class="muted">A view: the credences of the route, own statements and My concepts. It stays in this browser and travels in shared links.</div>
    ${section('Summary', `<div class="def">${esc(viewSummary(v))}</div>`)}
    ${section('Accepted atlas claims', acceptedRows(v.route))}
    ${section('Own statements', ownRows(v.own))}
    <div class="btns"><button onclick="app.openBuilder()">Build a statement</button></div>
    ${section('Concepts', conceptLine(v.concepts))}
    ${section('Coherence', coherenceRows(viewCoherence(v)))}
    <div class="btns"><button onclick="app.share()">Share for a debate</button></div>`;
}

// ---- Calculemus: clashes, calculations and closing lines ----

const sideName = (side, label) => side === 'A' ? 'this view' : `the ${label}`;
const KIND_PHRASE = { accept: 'acceptance of', reject: 'rejection of', link: 'link statement', own: 'statement' };

// "this view's acceptance of «…»", with a note when both sides make the assertion.
function partWho(x, label) {
  const both = x.both ? ' (both views)' : '';
  return `${sideName(x.side, label)}'s ${KIND_PHRASE[x.kind]} ${quoted(x.text)}${both}`;
}

// A propositional tree in words; basic concepts by their text (names: shared id → text).
function calcEnglish(t, names) {
  if (t[0] === 'atom') return esc(ATLAS.atoms[t[1]] ?? names[t[1]] ?? t[1]);
  const wrap = x => ['atom', 'not'].includes(x[0]) ? calcEnglish(x, names) : `(${calcEnglish(x, names)})`;
  if (t[0] === 'not') return `not: ${wrap(t[1])}`;
  if (t[0] === 'imp') return `if ${wrap(t[1])}, then ${wrap(t[2])}`;
  return `${wrap(t[1])} ${t[0]} ${wrap(t[2])}`;
}

function calcSteps(clash, names, label) {
  const byKey = new Map(clash.parts.map(x => [x.key, x])), goal = clash.parts[0];
  const why = s => s.why === 'premise' ? `premise: ${esc(partWho(byKey.get(s.id), label))}`
    : `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  const rows = clashSteps(clash).map(s => `<li>${calcEnglish(s.tree, names)} <span class="muted">— ${why(s)}</span></li>`);
  rows.push(`<li>Contradiction <span class="muted">— against ${esc(partWho(goal, label))}</span></li>`);
  return `<ol class="steps">${rows.join('')}</ol>`;
}

// One clash: its parts by side, the calculation, and the closing line. lead: 'this crux' or 'clash 2'.
function clashHTML(clash, calc, label, lead) {
  const rows = clash.parts.map(x => row(x.side === 'A' ? 'A' : 'B', x.side === 'A' ? 'a' : 'e',
    `${esc(x.text)} <span class="muted">${esc(sideName(x.side, label))} · ${KIND_WORD[x.kind]} · ${pct(x.p)}${x.both ? ' · both views' : ''}</span>`)).join('');
  const how = clash.exact
    ? `<details><summary class="muted">The calculation</summary>${calcSteps(clash, calc.names, label)}</details>`
    : `<div class="muted">No model with up to ${thingsText(MAX_THINGS)} makes these all true. A larger model may exist: this is not a proof. ${NEEDS_ENGINE}</div>`;
  const settle = clash.parts.map(x => partWho(x, label)).join('; ');
  return `${rows}${how}<div class="muted"><b>To settle ${lead}, one side must give up one of:</b> ${esc(settle)}.</div>`;
}

// The clashes of one atlas crux; with more than one, each needs settling.
function atlasClashes(clashes, calc, label) {
  if (clashes.length === 1) return clashHTML(clashes[0], calc, label, 'this crux');
  return `<div class="muted">This crux holds ${clashes.length} clashes. Settling it needs each of them settled.</div>` +
    clashes.map((k, j) => `<div class="def">${clashHTML(k, calc, label, `clash ${j + 1}`)}</div>`).join('');
}

function ownCruxBlock(calc, label, first) {
  const { clashes, timedOut } = calc.own;
  const late = timedOut ? `<div class="muted">The time limit stopped the search: ${timedOut} first-order statement${timedOut > 1 ? 's' : ''} not checked.</div>` : '';
  const boxes = clashes.map((k, i) => `<div class="def"><b>Crux ${first + i}</b>
    <span class="tag">${k.exact ? 'exact' : `bounded: up to ${thingsText(MAX_THINGS)}`}</span>${clashHTML(k, calc, label, 'this crux')}</div>`).join('');
  return section('Cruxes from own statements', `<div class="muted">Minimal sets of assertions from both views that cannot all be true.
    Each holds an own statement. Propositional ones are exact; first-order ones come from a search in small models.</div>
    ${boxes || '<div class="muted">No clash found.</div>'}${late}`);
}

// ---- Controller ----

Object.assign(app, {
  ownEdit: null,

  openView() {
    app.ownEdit = null;
    myStatements = checkedOwn(concepts, myStatements);
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(viewPanel(myView()), () => app.openView());
  },

  assertStatement() {
    const s = { tokens: [...app.tokens], p: Number(document.getElementById('assertP').value) / 100 };
    myStatements = addOwn(concepts, myStatements, s, app.ownEdit?.index ?? -1);
    saveOwn(myStatements);
    SOUND.accept();
    app.openView();
  },

  editOwn(i) {
    app.tokens = [...myStatements[i].tokens];
    app.openBuilder();
    app.ownEdit = { index: i };
  },

  dropOwn(i) {
    if (!confirm('Remove this statement from the view?')) return;
    myStatements = removeOwn(myStatements, i);
    saveOwn(myStatements);
    app.openView();
  },

  setOwnP(i, p) {
    myStatements[i] = { ...myStatements[i], p };
    saveOwn(myStatements);
    app.openView();
  },
});
