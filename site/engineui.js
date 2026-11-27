// Analysis view and controller for the statement builder.

// items: every result with a support, so "Show steps" can find it by index.
function analysisView(an, items) {
  const add = (text, item) => resultItem(text, item, items.push(item) - 1);
  const status = an.status();
  let body = `<div class="muted">${STATUS[status]}</div>`;
  if (status === 'clash') {
    const core = an.clashCore();
    body += section('Conflicts with', add('These accepted claims and the new statement cannot all hold.',
      { support: [STATEMENT, ...core], target: notTree(an.s), assumptions: core }));
  }
  if (status === 'contingent') {
    const atoms = an.forcedAtoms(), { entailed, excluded } = an.claimEffects();
    const atomText = r => `${r.value ? '' : 'Not: '}${esc(ATLAS.atoms[r.atom])}`;
    body += section('Follows', atoms.map(r => add(atomText(r), r)).join('') +
      entailed.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">Nothing beyond the statement itself.</div>');
    body += section('Rules out', excluded.map(r => add(esc(ATLAS.claims[r.claim].claim), r)).join('') || '<div class="muted">No atlas claim.</div>');
  }
  body += section('Positions', positionRows(an.positions()));
  return `${back('Builder', 'app.openBuilder()')}<div class="k">Statement</div>
    ${teleBlock(`<div class="claim">${english(ATLAS, an.s)}</div>`)}${body}`;
}

function marksFor(items) {
  const marks = {};
  for (const it of items) {
    if (it.claim) marks[it.claim] = it.kind === 'excluded' ? COLORS.red : COLORS.gold;
    it.support.filter(id => id !== STATEMENT).forEach(id => { marks[id] = marks[id] || COLORS.blue; });
  }
  return marks;
}

const SAVED = () => JSON.parse(localStorage.atlasStatements || '[]');

Object.assign(app, {
  tokens: [],
  useRoute: true,
  items: [],

  openBuilder() {
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(builderView(app.tokens, app.useRoute, SAVED()), () => app.openBuilder());
  },

  addAtom(a) { app.tokens.push({ atom: a }); app.openBuilder(); },
  addOp(o) { app.tokens.push({ op: o }); app.openBuilder(); },
  popToken() { app.tokens.pop(); app.openBuilder(); },
  clearTokens() { app.tokens = []; app.openBuilder(); },
  toggleUseRoute() { app.useRoute = !app.useRoute; app.openBuilder(); },

  searchAtoms(q) { document.getElementById('atomResults').innerHTML = atomResults(q); },

  analyze() {
    const { tree } = tokensToTree(app.tokens);
    const saved = SAVED(), text = english(ATLAS, tree).replace(/<[^>]+>/g, '');
    if (!saved.some(s => s.text === text)) {
      localStorage.atlasStatements = JSON.stringify([{ text, tokens: app.tokens }, ...saved].slice(0, 20));
    }
    app.analysis = new Analysis(tree, route, app.useRoute);
    app.items = [];
    app.show(analysisView(app.analysis, app.items), () => app.analyze());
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

  loadStatement(i) { app.tokens = SAVED()[i].tokens; app.openBuilder(); },
});
