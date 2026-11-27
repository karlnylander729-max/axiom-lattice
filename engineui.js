// Analysis view and controller for the statement builder.

// With the route in use, a result shows its floor: "at least X%" (omitted at 0% or below).
// The conflict item's floor is for the negation of the statement.
function floorText(an, item) {
  const f = an.floor(item.assumptions || item.support);
  const what = item.assumptions ? ' against the statement' : '';
  return an.base.length && f > 0 ? ` <span class="muted">at least ${f}%${what}</span>` : '';
}

// items: every result with a support, so "Show steps" can find it by index.
function analysisView(an, items, shown) {
  const add = (text, item) => resultItem(text + floorText(an, item), item, items.push(item) - 1);
  const status = an.status();
  let body = `<div class="muted">${STATUS[status]}</div>`;
  if (status === 'clash') {
    const core = an.clashCore();
    body += section('Conflicts with', add('These accepted claims and the new statement cannot all hold.',
      { support: [STATEMENT, ...core], target: notTree(an.s), assumptions: core }));
  }
  if (status === 'contingent') {
    const atoms = an.forcedAtoms(), { entailed, excluded } = an.claimEffects();
    const atomText = r => `${r.value ? '' : 'Not: '}${atomHTML(r.atom)}`;
    body += section('Follows', atoms.map(r => add(atomText(r), r)).join('') +
      entailed.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">Nothing beyond the statement itself.</div>');
    body += section('Rules out', excluded.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">No atlas claim.</div>');
  }
  body += section('Positions', debateFitRows(an.positions()));
  return `${back('Builder', 'app.openBuilder()')}<div class="k">Statement</div>
    ${teleBlock(`<div class="claim">${english(ATLAS, shown)}</div>`)}${body}${assertBlock()}`;
}

// ---- First-order statements: bounded model search (bounded.js) ----

const thingsText = n => `${n} thing${n === 1 ? '' : 's'}`;
const modelBox = (m, focus, open) => `<details ${open ? 'open' : ''}><summary class="muted">The model</summary>${modelHTML(m, focus)}</details>`;
const NEEDS_ENGINE = 'Proof needs the engine (agent interface / command line).';

// No model (or countermodel) up to the bound, in words. reached < MAX_THINGS: the time ran out.
function noneText(r, what) {
  const upTo = r.reached ? `with up to ${thingsText(r.reached)}` : 'of any size';
  const cut = r.reached < MAX_THINGS ? ` The time limit stopped the search before ${thingsText(r.reached + 1)}.` : '';
  return `No ${what} ${upTo}.${cut}`;
}

function consistencyRow(r, focus, against = '') {
  if (r.model) return row('✓', 'a', `Consistent${against}: a model with ${thingsText(r.model.size)}.`) + modelBox(r.model, focus);
  return row('?', 'e', `${noneText(r, 'model')} This is not a proof of contradiction. ${NEEDS_ENGINE}`);
}

function validityRow(r, s, focus) {
  if (!r.countermodel) return row('?', 'e', `${noneText(r, 'countermodel')} Not proved here. ${NEEDS_ENGINE}`);
  const what = s[0] === 'imp' ? `Not a consequence: countermodel with ${thingsText(r.countermodel.size)}. In it the if-part holds and the then-part fails.`
    : `Not true by logic and the meaning postulates alone: countermodel with ${thingsText(r.countermodel.size)}.`;
  return row('✕', 'r', what) + modelBox(r.countermodel, focus, true);
}

function effectRows(list) {
  return list.map(c => `<div class="def">${esc(ATLAS.claims[c].claim)}</div>`).join('');
}

function folAnalysisView(an, shown) {
  const route = an.withRoute(), fx = an.effects(), post = an.postulates(), focus = folNames(an.s);
  const claims = an.base.map(c => `<div class="def">${esc(supportText(c))}</div>`).join('');
  const maybe = `<div class="muted">No countermodel with up to ${thingsText(MAX_THINGS)}, and the statement is needed for that. Not proved here.</div>`;
  return `${back('Builder', 'app.openBuilder()')}<div class="k">Statement</div>
    ${teleBlock(`<div class="claim">${english(ATLAS, shown)}</div>`)}
    <div class="alert soft">A first-order statement. The browser searches small models only, with up to ${thingsText(MAX_THINGS)}.
      A model it finds is real, so a countermodel is definitive. No model found is not a proof. ${NEEDS_ENGINE}</div>
    ${section('Consistency', consistencyRow(an.consistency(), focus))}
    ${section('Truth by logic', validityRow(an.validity(), an.s, focus))}
    ${route ? section('With the accepted claims', consistencyRow(route, focus, ' with these claims') + claims) : ''}
    ${section('May follow', fx.follows.length ? maybe + effectRows(fx.follows) : '<div class="muted">No atlas claim found.</div>')}
    ${section('May rule out', fx.rulesOut.length ? maybe + effectRows(fx.rulesOut) : '<div class="muted">No atlas claim found.</div>')}
    <div class="muted">Checked ${fx.checked} of ${fx.total} atlas claims that share its statements or base notions${fx.checked < fx.total ? ' before the time limit' : ''}.</div>
    ${section('Meaning postulates used', post.length ? `<details><summary class="muted">${post.length} postulates share base notions with it</summary>
      ${post.map(r => row('·', 'muted', `<b>${esc(r.p[0])}</b>: ${esc(r.p[2])} <span class="muted">(${esc(r.p[3])})</span>`)).join('')}</details>`
      : '<div class="muted">None.</div>')}${assertBlock()}`;
}

function marksFor(items) {
  const marks = {};
  for (const it of items) {
    if (it.claim) marks[it.claim] = it.kind === 'excluded' ? COLORS.red : COLORS.gold;
    it.support.filter(id => Object.hasOwn(ATLAS.claims, id)).forEach(id => { marks[id] = marks[id] || COLORS.blue; });
  }
  return marks;
}

const SAVED = () => JSON.parse(localStorage.atlasStatements || '[]');

Object.assign(app, {
  tokens: [],
  useRoute: true,
  items: [],

  openBuilder() {
    app.edit = null;
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(builderView(app.tokens, app.useRoute, SAVED()), () => app.openBuilder());
  },

  // The token list being built: a concept's (app.edit, see mine.js) or the statement's.
  active() { return app.edit ? app.edit.tokens : app.tokens; },
  addAtom(a) { app.active().push({ atom: a }); app.view(); },
  addDef(id) { app.active().push({ def: id }); app.view(); },
  addOp(o) { app.active().push({ op: o }); app.view(); },
  addPred(name) { app.active().push({ pred: name, args: Array(name === '=' ? 2 : FOL.preds[name][0]).fill(null) }); app.view(); },
  addQuant(kind) { app.active().push({ q: kind, args: [null] }); app.view(); },
  addUse(k, i) { app.active().push({ use: CONCEPT_NAMES[k], i, args: [null] }); app.view(); },

  // Puts a variable or a name into the first empty slot.
  fillSlot(value) {
    const list = app.active(), k = list.findIndex(x => x.args?.includes(null));
    if (!value || k < 0) return;
    const args = [...list[k].args];
    args[args.indexOf(null)] = value;
    list[k] = { ...list[k], args };
    app.view();
  },
  popToken() { app.active().pop(); app.view(); },
  clearTokens() { app.active().length = 0; app.view(); },
  toggleUseRoute() { app.useRoute = !app.useRoute; app.openBuilder(); },

  searchAtoms(q, fol) {
    const skip = app.edit?.kind === 'def' ? app.edit.id : null;
    document.getElementById('atomResults').innerHTML = atomResults(q, skip, fol);
  },

  analyze() {
    const { tree, shown, fol, free } = tokensToTree(app.tokens);
    if (!tree || free?.length) return app.openBuilder();  // a concept it used was deleted
    const saved = SAVED(), text = plain(english(ATLAS, shown));
    if (!saved.some(s => s.text === text)) {
      localStorage.atlasStatements = JSON.stringify([{ text, tokens: app.tokens }, ...saved].slice(0, 20));
    }
    if (fol) return app.analyzeFol(tree, shown);
    app.analysis = new Analysis(tree, route, app.useRoute, concepts.premises());
    app.items = [];
    app.show(analysisView(app.analysis, app.items, shown), () => app.analyze());
    ui.marks = marksFor(app.items);
    const first = Object.keys(ui.marks)[0];
    if (first) map.fly(map.pos.claim[first], 1.2);
    SOUND.accept();
  },

  toggleSteps(i) {
    const box = document.getElementById('steps' + i);
    if (box.innerHTML) { box.innerHTML = ''; return; }
    const it = app.items[i], an = app.analysis;
    box.innerHTML = stepRows(derive(it.assumptions || it.support, id => an.tree(id), it.target));
  },

  analyzeFol(tree, shown) {
    app.analysis = new FolAnalysis(tree, route, app.useRoute, concepts.premises());
    app.show(folAnalysisView(app.analysis, shown), () => app.analyzeFol(tree, shown));
    ui.marks = Object.fromEntries(app.analysis.base.filter(c => Object.hasOwn(ATLAS.claims, c)).map(c => [c, COLORS.blue]));
    SOUND.accept();
  },

  loadStatement(i) { app.tokens = [...SAVED()[i].tokens]; app.openBuilder(); },
});
