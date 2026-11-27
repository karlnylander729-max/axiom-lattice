// Controller: connects the route, the map and the panel.
const panel = document.getElementById('panel');
const route = new Route(ATLAS);
route.load();
const ui = { debate: null, question: null, clash: null, selected: null, other: null, crux: null, marks: null,
             openField: f => app.openField(f), openDebate: id => app.openDebate(id) };
const map = new AtlasMap(document.getElementById('map'), ATLAS, route, ui);
const byId = Object.fromEntries(ATLAS.debates.map(d => [d.id, d]));
const isSimple = c => /^¬?[A-Za-z]+$/.test(ATLAS.claims[c].formula);

const app = {
  view: () => app.home(),

  show(html, view) {
    panel.innerHTML = html;
    panel.scrollTop = 0;
    if (view) app.view = view;
  },

  home() {
    app.ownEdit = null;
    Object.assign(ui, { debate: null, question: null, clash: null, selected: null, marks: null });
    map.fly(map.centre(), map.fit());
    app.show(homeView(ATLAS, route), () => app.home());
  },

  openField(f) {
    Object.assign(ui, { debate: null, question: null, selected: null });
    map.fly(map.pos.field[f], 0.75);
    app.show(fieldView(ATLAS, route, f), () => app.openField(f));
  },

  openDebate(id) {
    Object.assign(ui, { debate: byId[id], clash: null, selected: null });
    map.fly(map.pos.debate[id], 1.8);
    app.next();
  },

  // Simple claims first, then the conditionals that connect them.
  next() {
    const d = ui.debate, order = [...d.claims.filter(isSimple), ...d.claims.filter(c => !isSimple(c))];
    ui.question = order.find(c => !route.decided(c)) || null;
    if (!ui.question) return app.finish();
    app.show(questionView(ATLAS, route, d, ui.question), () => app.next());
  },

  // Sets a credence, then checks coherence for the conflicts that hold the claim.
  answer(p) {
    const c = ui.question;
    app.setCredence(c, p);
    if (route.incoherent(c)) return app.incoherent(c);
    ui.notice = p > 0.5 ? route.inconsistentBeliefs(c) : null;
    ui.clash = ui.notice;
    (ui.notice ? SOUND.clash : p >= 0.5 ? SOUND.accept : SOUND.reject)();
    app.next();
  },

  setCredence(c, p) {
    route.set(c, p);
    route.save();
    map.ripple(c, p > 0.5 ? COLORS.gold : p < 0.5 ? COLORS.red : COLORS.dim);
  },

  incoherent(c) {
    ui.clash = route.incoherent(c);
    SOUND.clash();
    app.show(incoherentView(ATLAS, route, ui.clash));
  },

  // Lowers one member of the incoherent conflict; continues once no conflict holding it is incoherent.
  resolve(c, p) {
    app.setCredence(c, p);
    ui.clash = null;
    if (route.incoherent(c)) return app.incoherent(c);
    SOUND.reject();
    if (ui.selected) return app.showClaim(ui.selected);
    app.next();
  },

  // From the claim card's range input.
  setExact(c, p) {
    app.setCredence(c, p);
    if (route.incoherent(c)) return app.incoherent(c);
    app.showClaim(c);
  },

  finish() {
    SOUND.done();
    map.fly(map.pos.debate[ui.debate.id], 0.9);
    app.show(resultView(ATLAS, route, ui.debate), () => app.show(resultView(ATLAS, route, ui.debate)));
  },

  showClaim(c) {
    ui.selected = c;
    app.show(claimView(ATLAS, route, c));
  },

  back() {
    ui.selected = null;
    app.view();
  },

  withdraw(c) {
    route.withdraw(c);
    route.save();
    app.showClaim(c);
  },

  reset() {
    route.reset();
    route.save();
    app.home();
  },
};
