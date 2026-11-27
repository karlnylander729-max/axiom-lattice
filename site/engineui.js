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
    const atomText = r => `${r.value ? '' : 'Not: '}${esc(concepts.text(r.atom))}`;
    body += section('Follows', atoms.map(r => add(atomText(r), r)).join('') +
      entailed.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">Nothing beyond the statement itself.</div>');
    body += section('Rules out', excluded.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">No atlas claim.</div>');
  }
  body += section('Positions', debateFitRows(an.positions()));
  return `${back('Builder', 'app.openBuilder()')}<div class="k">Statement</div>
    ${teleBlock(`<div class="claim">${english(ATLAS, shown)}</div>`)}${body}`;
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
  popToken() { app.active().pop(); app.view(); },
  clearTokens() { app.active().length = 0; app.view(); },
  toggleUseRoute() { app.useRoute = !app.useRoute; app.openBuilder(); },

  searchAtoms(q) {
    const skip = app.edit?.kind === 'def' ? app.edit.id : null;
    document.getElementById('atomResults').innerHTML = atomResults(q, skip);
  },

  analyze() {
    const { tree, shown } = tokensToTree(app.tokens);
    if (!tree) return app.openBuilder();  // a concept it used was deleted
    const saved = SAVED(), text = plain(english(ATLAS, shown));
    if (!saved.some(s => s.text === text)) {
      localStorage.atlasStatements = JSON.stringify([{ text, tokens: app.tokens }, ...saved].slice(0, 20));
    }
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

  loadStatement(i) { app.tokens = [...SAVED()[i].tokens]; app.openBuilder(); },
});
