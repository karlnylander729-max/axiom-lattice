// "My view" panel, the "Add to my view" block of the builder's analysis, and
// the Calculemus blocks of the comparison (calculemus.js).

// This view's own statements; they load at startup (input.js), after the concepts they may use.
let myStatements = [];

// The optional name of this view (shown in comparisons and class mode), at most NAME_MAX characters.
const NAME_MAX = 30;
let myViewName = cleanText(localStorage.atlasViewName, NAME_MAX);

const myView = () => ({ route, concepts, own: myStatements });
const otherView = () => ({ route: ui.other, concepts: ui.otherConcepts || new Concepts(), own: ui.otherOwn || [] });

// ---- Add to my view (analysis views of the builder) ----

function assertBlock() {
  const p = app.ownEdit ? myStatements[app.ownEdit.index]?.p ?? 0.9 : 0.9;
  return section('My view', `<div class="muted">Assert this statement as part of this view, at a credence of 55–100%.
      The view's check that the answers fit together then counts it. Debates count it only with «Also count what this view's own statements imply» on.</div>
    <div class="row"><span aria-hidden="true">Credence</span>${slider(percent(p), 55, 'id="assertP"')}</div>
    <div class="btns"><button class="acc" onclick="app.assertStatement()">${app.ownEdit ? 'Replace in my view' : 'Add to my view'}</button></div>`);
}

// ---- My view ----

// One answer: a link to its claim card, the answer in words, and «Change answer» with the five steps.
function answerRow(r, c) {
  const steps = LEVELS.map(([p, label, cls]) =>
    `<button class="${cls}" onclick="app.quickAnswer('${c}', ${p === 0.1 ? `'${DROP}'` : p})" ${about(label, c)}>${label}</button>`).join('');
  return `<div class="def">${pageLink(`#/claim/${c}`, `app.showClaim('${c}')`, esc(claimText(c)))}
    <span class="muted"${answerTitle(r, c)}>${answerWord(r, c)}</span>
    <div class="btns wrap change"><button type="button" aria-expanded="false" onclick="toggleNuance(this)" ${about('Change answer', c)}>Change answer</button>
      <span class="nuance" hidden>${steps}</span></div></div>`;
}

// The answers by group (answerGroups, view.js: the same counts as the summary); the most confident
// first, ten shown per group.
function answerRows(r) {
  const one = c => answerRow(r, c);
  const html = Object.entries(answerGroups(r)).map(([name, ids]) => section(name, ids.length &&
    `<div class="muted">${name === 'Rejected' ? rejectCount(r, ids) : countText(ids.length, 'claim', 'claims')}</div>${ids.slice(0, 10).map(one).join('')}${moreFold(ids.slice(10), one)}`, 3)).join('');
  return html || '<div class="muted">None yet. Answer the debates of the atlas.</div>';
}

function ownRows(list) {
  return list.map((s, i) => {
    const html = english(ATLAS, concepts.tree(s.tokens).shown), named = label => ` aria-label="${esc(label + ': ' + plain(html))}"`;
    return `<div class="def">${teleBlock(`<div class="claim">${html}</div>`)}
    <textarea class="text" maxlength="${WHY_MAX}" placeholder="Rationale (optional): why this view asserts it"${named('Rationale for')}
      oninput="app.setOwnWhy(${i}, this.value)">${esc(s.why || '')}</textarea>
    <div class="row">${slider(percent(s.p), 55, `onchange="app.setOwnP(${i}, this.value / 100)"`, 'Credence: ' + plain(html))}</div>
    <div class="btns"><button onclick="app.editOwn(${i})"${named('Edit')}>Edit</button>
      <button class="rej" onclick="app.dropOwn(${i})"${named('Remove')}>Remove</button></div></div>`;
  }).join('') || '<div class="muted">None yet. Build a statement, analyze it, then add it to this view.</div>';
}

function conceptLine(c) {
  const names = [...c.defs.map(d => d.name), ...c.atoms.map(a => a.text)];
  return `<div class="muted">${names.length ? names.map(n => quoted(n)).map(esc).join(' · ') : 'No concepts of its own.'}</div>
    <div class="btns"><button onclick="app.openMine()">My concepts</button></div>`;
}

// A part's stance: the answer in words for an atlas claim, else its kind and credence.
function partStance(x) {
  if (x.kind === 'accept') return credText(x.p);
  if (x.kind === 'reject') return credText(1 - x.p);
  if (x.kind === 'drop') return exactDropWord(x.id);
  return `${x.kind === 'link' ? 'link statement' : 'own statement'}, ${pct(x.p)}`;
}

// One conflict of the coherence check. A contradiction in the one wording (contradictionItem),
// then what its degrees of belief mean; a credence clash in its own wording (credalRow).
function conflictRow(k) {
  if (k.credal) return credalRow(k, k.parts.map(x => `· ${esc(x.text)} <span class="muted">${partStance(x)}</span>`).join('<br>'));
  const verdict = k.coherent ? LOWER_NOTE
    : 'The degrees of belief do not fit either: they say each is very likely, yet they cannot all be true.';
  return `<div class="alert"><b>Open contradiction.</b> ${esc(contradictionItem(k))}${clashWhyFold(partPremises(k))}
    <div class="muted">${verdict}</div><details><summary class="muted">Why</summary><div class="muted">The chances that each
    part is wrong add up to ${k.doubts}%. Coherence needs at least 100%. A contradiction stays one at any degree of belief.</div></details></div>`;
}

// Parts that can all be right as believed, with degrees of belief that leave too little doubt.
// With one answer too weak (shortfall, panel.js), the numbers are the view's own beliefs.
function credalRow(k, items) {
  if (k.short) return `<div class="alert"><b>These degrees of belief do not fit together.</b><br>${items}
    <div class="muted">${prose(shortfallText(k.route, k.short))} At least one degree of belief must change.</div></div>`;
  return `<div class="alert"><b>These degrees of belief do not fit together.</b><br>${items}
    <div class="muted">Taken as written, these ${k.parts.length} statements cannot all be true. So the doubts in this group must add up to
    at least 100%. Here they add up to ${k.doubts}%. At least one degree of belief must change.</div></div>`;
}

function boundedRow(r) {
  if (!r) return '';
  if (r.model) return row('✓', 'a', `First-order parts: consistent with the claims that share their notions. An example with ${thingsText(r.model.size)} makes them all true.`);
  return row('?', 'e', `First-order parts: ${noneText(r, 'example that makes them all true')} Finding none is not a proof.`);
}

function coherenceRows(coh) {
  const later = coh.bounded ? ' Statements built from base notions get their own check below.' : '';
  const ok = coh.conflicts.length ? '' : row('✓', 'a', `No contradiction: the accepted and rejected claims, link statements and own statements can all be true together. This check is exact.${later}`);
  return ok + coh.conflicts.map(conflictRow).join('') + boundedRow(coh.bounded);
}

// The open contradictions of a view in the one wording (contradictionHead, contradictionItem).
// act: each answer of this browser's view gets a button to give it up (app.settle). '' for none.
function contradictionBlock(list, name, act = false) {
  if (!list.length) return '';
  const item = k => `<li>${esc(contradictionItem(k))}${clashWhyFold(partPremises(k))}${act ? giveUpButtons(k) : ''}</li>`;
  return `<div class="alert contradiction"><b>${esc(contradictionHead(name, list.length))}</b>
    <ul class="clash-list">${list.map(item).join('')}</ul>${act ? `<div class="muted">${LOWER_NOTE}</div>` : ''}</div>`;
}

// For each answer of contradiction k: «Reject «claim»» for an accepted claim, «Accept instead «claim»» for a rejected one.
function giveUpButtons(k) {
  const one = x => x.kind === 'accept'
    ? `<button class="rej" onclick="app.settle('${x.id}', '${DROP}')" ${about('Reject this', x.id)}>Reject ${esc(handleQuote(x.id))}</button>`
    : `<button class="acc" onclick="app.settle('${x.id}', 0.9)" ${about('Accept instead', x.id)}>Accept instead ${esc(handleQuote(x.id))}</button>`;
  const xs = k.parts.filter(x => x.kind === 'accept' || x.kind === 'reject');
  return xs.length ? `<div class="btns wrap">${xs.map(one).join('')}</div>` : '';
}

// One debate under «Where this view stands»: its title (opens it), how far it is answered when not
// in full, where the view lands, and the debate's open contradictions.
function standRow(v, d) {
  const g = debateProgress(v.route, d), left = g.n < g.m ? ` <span class="muted">${debateProgressText(g)}</span>` : '';
  return `<div class="def stand">${linkButton(`app.openDebate('${d.id}')`, esc(d.title), ` aria-label="${esc('Open: ' + d.title)}"`)}${left}
    ${contradictionBadge(debateContradictions(v, d))}<div class="landing">${prose(landingText(v.route, d))}</div>${landingExtras(v.route, d)}</div>`;
}

// Contradictions that join debates the visitor opened, each held by no single one of them: the
// positions reached there conflict through shared claims.
function crossNotes(v, played) {
  const holds = (k, d) => k.parts.some(x => d.claims.includes(x.id)), inside = (k, d) => k.parts.every(x => d.claims.includes(x.id));
  return viewContradictions(v).map(k => [k, played.filter(d => holds(k, d))]).filter(([k, ds]) => ds.length > 1 && !ds.some(d => inside(k, d)))
    .map(([k, ds]) => `<div class="alert soft cross">The positions reached in ${esc(listText(ds.map(d => quoted(d.title)), ds.length))}
      conflict through shared claims: ${esc(contradictionItem(k))}</div>`).join('');
}

// «Where this view stands»: the open contradictions; then per big question each debate the visitor
// opened, with where the view lands; debates with answers only through shared claims in a closed fold.
function standsBlock(v) {
  const { played, spill } = debateSplit(v.route), row = d => standRow(v, d), inHub = new Set(HUBS.flatMap(h => h[2]));
  if (!played.length && !spill.length) return '<div class="muted">No debate answered yet.</div>';
  const groups = [...HUBS.map(([, q, ids]) => [q, played.filter(d => ids.includes(d.id))]), ['Other debates', played.filter(d => !inHub.has(d.id))]];
  return contradictionBlock(viewContradictions(v), nameA(), true) +
    groups.filter(([, ds]) => ds.length).map(([q, ds]) => section(esc(q), ds.map(row).join(''), 3)).join('') + crossNotes(v, played) +
    details(spill.map(row).join(''), `Also touched by shared claims (${spill.length})`) +
    unnamedNote([...played, ...spill].some(d => offNamed(v.route, d)));
}

function viewPanel(v) {
  return `${back(SITE_TITLE, 'app.home()')}<h1 class="k">My view${contradictionBadge(viewContradictions(v))}</h1>${undoBlock()}
    <div class="muted">A view: the answers so far, own statements and My concepts. It stays in this browser and travels in shared links.</div>
    ${section('Where this view stands', standsBlock(v))}
    ${section('Name', `<input class="search" maxlength="${NAME_MAX}" placeholder="A name for this view (optional)" aria-label="Name of this view"
      value="${esc(myViewName)}" oninput="app.setViewName(this.value)">
      <div class="muted">Comparisons and class views show this name. Shared links carry it.</div>`)}
    ${section('Summary', `<div class="def">${esc(viewSummary(v, nameA()))}</div>`)}
    <div class="btns"><button class="acc" onclick="app.present()">Present this view</button><button onclick="app.share()">Share this view</button></div>
    ${section('Answers', answerRows(v.route))}
    ${section('Own statements', ownRows(v.own))}
    <div class="muted">Own statements come from «Build a statement» in the ${pageLink('#/lab', 'app.openLab()', 'Lab')}.</div>
    ${section('Concepts', conceptLine(v.concepts))}
    ${section('Coherence', coherenceRows(viewCoherence(v)))}
    ${changesBlock()}${comparedBlock()}${manageBlock()}`;
}

// ---- Calculemus: clashes, calculations and closing lines ----

const sideName = side => side === 'A' ? nameA() : otherName();
const KIND_PHRASE = { accept: 'acceptance of', reject: 'rejection of', drop: 'rejection of the principle', link: 'link statement', own: 'statement' };
const BOTH_PHRASE = { accept: 'both accept', reject: 'both reject' };

// "this view's acceptance of «…»"; "both accept «…»" when both sides make the assertion.
// A dropped claim that is no if-claim reads as a plain rejection.
function partWho(x) {
  if (x.both) return `${BOTH_PHRASE[x.kind]} ${quoted(x.text)}`;
  const kind = x.kind === 'drop' && !isIfClaim(x.id) ? 'reject' : x.kind;
  return `${inSentence(sideName(x.side))}'s ${KIND_PHRASE[kind]} ${quoted(x.text)}`;
}

function calcSteps(clash, names) {
  const byKey = new Map(clash.parts.map(x => [x.key, x])), goal = clash.parts[0];
  const why = s => s.why === 'premise' ? `premise: ${esc(partWho(byKey.get(s.id)))}`
    : `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  const rows = clashSteps(clash).map(s => `<li>${calcEnglish(s.tree, names)} <span class="muted">— ${why(s)}</span></li>`);
  rows.push(`<li>Contradiction <span class="muted">— against ${esc(partWho(goal))}</span></li>`);
  return `<ol class="steps">${rows.join('')}</ol>`;
}

// One part of a clash: its text, side and stance; an own statement shows its rationale.
const clashPartRow = x => row('●', x.both ? 'a' : x.side === 'A' ? 'a' : 'e', `${esc(x.text)} <span class="muted">${x.both ? BOTH_PHRASE[x.kind] : `${esc(sideName(x.side))}: ${partStance(x)}`}</span>
  ${x.why ? `<div class="muted">Rationale: ${esc(x.why)}</div>` : ''}`);

// One clash: the disputed parts first, the parts both views hold folded, the calculation,
// and the closing line over the disputed parts. lead: 'this crux' or 'clash 2'.
function clashHTML(clash, calc, lead) {
  const disputed = clash.parts.filter(x => !x.both), shared = clash.parts.filter(x => x.both);
  const how = clash.exact
    ? (clashSteps(clash).length > 2 ? `<details><summary class="muted">The calculation</summary>${calcSteps(clash, calc.names)}</details>` : '')
    : `<div class="muted">No example with up to ${thingsText(MAX_THINGS)} makes these all true. A larger one may exist: finding none is not a proof.</div>`;
  const also = details(shared.map(clashPartRow).join(''), 'Also relies on premises both views accept');
  return `${disputed.map(clashPartRow).join('')}${also}${how}
    <div class="muted"><b>To settle ${lead}, one side must give up one of:</b> ${esc(disputed.map(partWho).join('; '))}.</div>`;
}

// The clashes of one atlas crux, without those that only restate a disagreement;
// with more than one, each needs settling.
function atlasClashes(clashes, calc) {
  const list = clashes.filter(k => !k.restates);
  if (list.length < 2) return list.map(k => clashHTML(k, calc, 'this crux')).join('');
  return `<div class="muted">This crux holds ${list.length} clashes. Settling it needs each of them settled.</div>` +
    list.map((k, j) => `<div class="def">${clashHTML(k, calc, `clash ${j + 1}`)}</div>`).join('');
}

// The cruxes from own statements, as items of the numbered crux list from number first.
function ownCruxItems(calc, first) {
  return calc.own.clashes.map((k, i) => `<li class="def"><b>Crux ${first + i}</b>
    <span class="tag">${k.exact ? 'exact' : `bounded: up to ${thingsText(MAX_THINGS)}`}</span>
    <div class="muted">From own statements: assertions from both views that cannot all be true.</div>
    ${clashHTML(k, calc, 'this crux')}${noteField(calc, k.parts.map(x => x.key), `Notes for crux ${first + i}: ${k.parts[0].text}`)}</li>`).join('');
}

// First-order own statements the time limit left unchecked, or ''.
function ownCruxNote(calc) {
  const n = calc.own.timedOut;
  return n ? `<div class="muted">The time limit stopped the search: ${n} first-order statement${n > 1 ? 's' : ''} not checked.</div>` : '';
}

// ---- Controller ----

Object.assign(app, {
  ownEdit: null,

  openView() {
    app.ownEdit = null;
    myStatements = checkedOwn(concepts, myStatements);
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    map.focusOn([], ATLAS.debates.filter(d => debateProgress(route, d).n).map(d => d.id));
    app.show(viewPanel(myView()), () => app.openView(), '#/view');
  },

  assertStatement() {
    const why = app.ownEdit ? myStatements[app.ownEdit.index]?.why || '' : '';
    const s = { tokens: [...app.tokens], p: Number(document.getElementById('assertP').value) / 100, why };
    myStatements = addOwn(concepts, myStatements, s, app.ownEdit?.index ?? -1);
    saveOwn(myStatements);
    forgetUndo();
    SOUND.accept();
    app.openView();
  },

  editOwn(i) {
    Object.assign(app, { tokens: [...myStatements[i].tokens], analyzed: false });
    app.openBuilder();
    app.ownEdit = { index: i };
  },

  dropOwn(i) {
    if (!confirm('Remove this statement from the view?')) return;
    myStatements = removeOwn(myStatements, i);
    saveOwn(myStatements);
    forgetUndo();
    app.openView();
  },

  setOwnWhy(i, text) {
    myStatements[i] = { ...myStatements[i], why: cleanText(text, WHY_MAX) };
    saveOwn(myStatements);
    forgetUndo();
  },

  setViewName(text) {
    myViewName = cleanText(text, NAME_MAX);
    localStorage.atlasViewName = myViewName;
    const own = document.getElementById('ownLabel');
    if (own) own.textContent = ownLabelText();  // round 34: the label line follows the name
    forgetUndo();
  },

  // The debate toggle: count the claims the own statements and links settle (panel.js countOwnBlock).
  toggleCountOwn() {
    ui.countOwn = !ui.countOwn;
    localStorage.atlasCountOwn = ui.countOwn ? '1' : '';
    app.view();
  },

  // From a contradiction block: gives up answer c (p: DROP or a credence), checked for coherence; then the same page again.
  settle(c, p) {
    const again = app.view;
    app.begin(c, 'Back', again, () => {
      again();
      announce(app.withShift(`Answered: ${answerWord(route, c)}.`));
    });
    app.change(c, p);
  },

  setOwnP(i, p) {
    myStatements[i] = { ...myStatements[i], p };
    saveOwn(myStatements);
    forgetUndo();
    app.openView();
  },
});
