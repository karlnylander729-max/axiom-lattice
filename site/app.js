// Controller: connects the route and the panel.
const panel = document.getElementById('panel');
const route = new Route(ATLAS);  // loaded in input.js, once every script is in (load needs sat.js, engine.js)
const ui = { debate: null, question: null, clash: null, selected: null, other: null, countOwn: !!localStorage.atlasCountOwn };
// No prototype (security review 2026-12-01): «__proto__» or «constructor» from a link or the group server is no debate.
const byId = Object.assign(Object.create(null), Object.fromEntries(ATLAS.debates.map(d => [d.id, d])));

// Page routes: the hash of each page (#/home, #/debate/freewill, …) and what opens it again.
// Back and Forward (popstate) and a loaded link with such a hash open the page by its route.
// A hash that means to open a debate, a claim, a group, a thread, an invite or a shared view (app.openIncomplete when it does not resolve).
const LINK_HASH = /^#(g=|t=|party=|route=|debate=|claim=|\/(debate|overview|essay|claim|field|differ)\/)/;

// The stub page's debate (?d=, round 36): a cut-off link still opens it. Read before input.js drops the query.
const STUB_DEBATE = new URLSearchParams(location.search).get('d') || '';

const ROUTES = {
  home: () => app.home(),
  field: f => ATLAS.fields.includes(f) ? app.openField(f) : app.openIncomplete(),
  atlas: () => app.openMap(),
  map: () => app.openMap(),  // the older address of #/atlas, kept for a published link
  debate: id => byId[id] ? app.openDebate(id) : app.openIncomplete(),
  overview: id => byId[id] ? app.openOverview(id) : app.openIncomplete(),
  essay: id => byId[id] ? app.openEssayBrief(id) : app.openIncomplete(),
  hub: key => HUBS.some(h => h[0] === key) ? app.openHub(key) : app.openIncomplete(),  // round 45: not home in silence
  hubs: () => app.openHubs(),
  term: t => Object.hasOwn(ATLAS.terms, t) ? app.openTerm(t) : app.openIncomplete(),
  claim: c => Object.hasOwn(ATLAS.claims, c) ? app.showClaim(c) : app.openIncomplete(),
  view: () => app.openView(),
  lab: () => app.openLab(),
  build: () => app.openBuilder(),
  analysis: () => app.lastAnalysis ? app.showAnalysis(...app.lastAnalysis) : app.openBuilder(),
  notions: () => app.openNotions(),
  concepts: () => app.openContested(),
  postulates: () => app.openPostulates(),
  mine: (part, id) => part === 'edit' && app.edit ? app.openEdit() : part === 'compare' ? app.openDefConnect(id) : app.openMine(),
  class: () => app.openClass(),
  shared: () => ui.other ? app.showShared() : app.home(),
  compare: () => ui.other ? app.compare() : app.reopenComparison(),
  brief: () => ui.other || restoreComparison() ? app.printBrief() : app.home(),
  present: () => app.present(),
  'present-shared': () => ui.other ? app.presentShared() : app.home(),
  projector: arg => { setProjector(arg !== 'off'); app.home(); },  // input.js; no button (address only)
};

// nav.ready: the first page is up (input.js); before that, pages do not change the address.
// nav.popping: a page opens from Back or Forward, so it adds no history entry.
const nav = { ready: false, popping: false };

// The pages a debate or its overview can be opened from, so its back button returns there.
const FROM_PAGES = ['home', 'atlas', 'field', 'hub', 'overview', 'term', 'shared', 'debate'];
const pageKind = path => path.slice(2).split('/')[0];

// The browser tab's title for the page shown (round 35): "Free will · A White Whale"; its h1's
// own text (badges left out), a fixed word for some pages; the home page: SITE_TITLE (panel.js).
const PAGE_TITLES = { compare: 'Comparison' };
function pageTitle() {
  const h = panel.querySelector('h1'), name = PAGE_TITLES[pageKind(app.path)] || h?.firstChild?.textContent.trim();
  return name && name !== SITE_TITLE ? `${name} · ${SITE_TITLE}` : SITE_TITLE;
}

// Opens the page of route path (#/name/arg…, ROUTES); false when the path has no route.
function openRoute(path) {
  const [name, ...args] = path.slice(2).split('/').map(urlDecode);  // thread.js: a broken escape is ''
  if (!path.startsWith('#/') || !Object.hasOwn(ROUTES, name)) return false;
  ROUTES[name](...args);
  return true;
}

const app = {
  view: () => app.home(),
  path: '',
  // Where each debate and overview page was opened from: {route of the page: {path}} (panel.js debateBack).
  from: {},

  // Shows a page. view: what shows it again (app.back); path: its route (ROUTES), pushed to the
  // history when it is new. A new page puts the focus on its h1 (app.placeFocus); the same page
  // shown again keeps the focus on the same control when it is still there.
  // A permalink's concepts (engineui.js openPermalink) hold for its own page only.
  show(html, view, path) {
    if (ui.pending?.open && app.leaveClash() && app.showAgain(view, path)) return;
    app.job?.stop();  // a page's searches in progress (engineui.js runSteps)
    app.job = null;
    if (ui.ownConcepts && !app.keepLinked) {
      concepts = ui.ownConcepts;
      ui.ownConcepts = null;
    }
    const same = !path || path === app.path, key = same && focusKey(document.activeElement);
    const wasHome = !app.path || app.path === '#/home';
    if (path && path !== '#/claim/' + ui.asked) ui.asked = null;  // the claim card left (app.aboutClaim)
    if (path) keepLinkContext(path);  // groups.js: a page outside the open link's debate closes it
    panel.innerHTML = onceNotes(app.shiftBlock() + html);
    showHome((path || app.path) === '#/home');  // input.js: home's search, or a page
    panel.scrollTop = 0;
    if (view) app.view = view;
    if (path) app.go(path);
    showWide(app.path);
    fitThreadTables();
    document.title = pageTitle();
    const el = findByKey(key);
    el?.focus();
    if (!el || document.activeElement !== el) app.placeFocus(wasHome);  // gone, or hidden (closed More options)
  },

  // The page about to show, made again (an answer was undone after its HTML was made): by its view,
  // else by its route. false when it has neither.
  showAgain(view, path) {
    if (!view) return !!path && openRoute(path);
    view();
    return true;
  },

  // The focus on a new page: its h1. Back home from a page: the search field; on a touch screen
  // home's h1 (round 40: a focused field opens the phone's keyboard).
  placeFocus(wasHome) {
    if (app.path !== '#/home') return focusHeading();
    if (wasHome) return;
    if (touchScreen()) focusHeading();
    else document.getElementById('searchBox').focus({ preventScroll: true });
  },

  // Before a debate or overview page (path) opens: when the page shown now is a hub, the search,
  // a field, a debate, an overview or a term page, the new page keeps it for its back button.
  // A return to the page the current one was opened from keeps that page's own back target.
  enter(path) {
    if (path === app.path || !FROM_PAGES.includes(pageKind(app.path)) || app.from[app.path]?.path === path) return;
    app.from[path] = { path: app.path };
  },

  // Records the route of the page shown; a new one becomes a history entry.
  go(path) {
    app.path = path;
    if (nav.ready && !nav.popping && path !== location.hash) history.pushState(null, '', location.href.split('#')[0] + path);
  },

  // Opens the page of a hash: a route (#/…), a group (#g=…), a thread (#t=…), a shared view (#route=…) or a deep link; else the home page.
  openPath(hash) {
    nav.popping = true;
    try {
      if (openRoute(hash)) return;
      if (parseGroup(hash)) app.openGroup(parseGroup(hash));
      else if (parseInvite(hash)) app.loadShared(parseInvite(hash));
      else if (parseThread(hash)) app.openThread(parseThread(hash));
      else if (parseShared(hash).route) app.loadShared(parseShared(hash));
      else if (deepLink(hash, ATLAS) || hash.startsWith('#analyze=')) app.openDeepLink(hash);
      else if (LINK_HASH.test(hash)) app.openIncomplete();
      else app.home();
    } catch (e) {
      console.error(e);
      app.openIncomplete();  // security review (2026-12-01): a crafted or broken link never leaves the page half drawn
    } finally {
      nav.popping = false;
    }
  },

  // A link to a debate, a claim or a thread that does not resolve (round 36: cut off in a chat, it
  // landed home without a word): the debate of the stub page it came through (?d=), else home; a
  // line at the top says that the link is incomplete.
  openIncomplete() {
    const d = byId[STUB_DEBATE], text = d ? `This link is incomplete. It opens ${quoted(d.title)}.` : 'This link is incomplete.';
    if (d) app.openDebate(d.id); else app.home();
    panel.insertAdjacentHTML('afterbegin', `<div class="alert soft link-incomplete">${esc(text)}</div>`);
    announce(text);
  },

  // Home: the search (input.js showHome); back from a page, the focus goes to the search field.
  home() {
    app.ownEdit = null;
    Object.assign(ui, { debate: null, question: null, clash: null, selected: null });
    app.show(homeView(), () => app.home(), '#/home');
  },

  // The back button of a debate or overview page (path): the page it was opened from.
  returnFrom(path) {
    openRoute(app.from[path].path);
  },

  openField(f) {
    Object.assign(ui, { debate: null, question: null, selected: null });
    app.show(fieldView(ATLAS, route, f), () => app.openField(f), '#/field/' + encodeURIComponent(f));
  },

  // The atlas (panel.js mapView). Back from a debate opened on it, the focus goes to that debate's tile.
  openMap() {
    const last = ui.debate?.id;
    Object.assign(ui, { debate: null, question: null, selected: null });
    app.show(mapView(ATLAS, route), () => app.openMap(), '#/atlas');
    if (last) panel.querySelector(`.tile[data-debate="${last}"]`)?.focus();
  },

  openDebate(id) {
    app.enter('#/debate/' + id);
    markOpened(id);
    Object.assign(ui, { debate: byId[id], question: null, clash: null, selected: null });
    app.next();
    refreshGroup(id);  // groups.js: a live group's people may have changed
  },

  // The first open claim of the debate (claimOrder). Round 45: an optional claim (progress.js optionalClaim) only
  // after the claim shown: «Next ›» on it moves on with no answer, and a debate opened again does not ask it.
  next() {
    const order = claimOrder(ui.debate), i = order.indexOf(ui.question);
    ui.question = order.find((c, k) => !route.decided(c) && (i >= 0 && k > i || !optionalClaim(route, c))) || null;
    if (!ui.question) return app.finish();
    app.show(questionView(ATLAS, route, ui.debate, ui.question), () => app.next(), '#/debate/' + ui.debate.id);
  },

  // Shows claim c of the open debate again, answered or not (to change the answer).
  ask(c) {
    ui.question = c;
    app.show(questionView(ATLAS, route, ui.debate, c), () => app.ask(c), '#/debate/' + ui.debate.id);
  },

  // Sets a credence, then checks coherence for the conflicts that hold the claim.
  answer(p) {
    const c = ui.question, path = app.path;
    app.begin(c, 'Back to the question', () => app.ask(c), () => {
      ui.notice = p !== 0.5 ? route.inconsistentBeliefs(c) : null;
      ui.clash = ui.notice?.ids || null;
      (ui.notice ? SOUND.clash : route.p[c] >= 0.5 ? SOUND.accept : SOUND.reject)();
      app.next();
      app.announceStep();
      if (app.path === path && p === 0.1) app.focusMore();  // «Believe it is false in this case» (More options)
    });
    ui.pending.answering = true;  // changes in other debates wait for the result page
    app.change(c, p);
  },

  // After an answer from More options, the next claim's page has its choices closed again, so the
  // focus (on the h1 then) goes to the new claim's «More options…»: near the answer, the claim in view.
  // The nuance row's answers keep the focus on the same button of the next claim (app.show findByKey).
  // A claim without More options (round 41: only the rarer extras are there): its Reject.
  focusMore() {
    if (!ui.question || document.activeElement !== panel.querySelector('h1')) return;
    (panel.querySelector('.quiet-row button[aria-controls^="more-"]') || panel.querySelector('.answer-pair button.rej'))?.focus();
  },

  // «More about this claim» on a debate's question page: the claim card, whose answers then go on
  // to the next open claim of the debate as the question page's answers do (ui.asked).
  aboutClaim(c) {
    ui.asked = c;
    app.showClaim(c);
  },

  // "The link holds, but a part is wrong" (panel.js partsBlock): part claim x gets answer p. When x
  // already has an answer on the other side, an in-line question asks first.
  partAnswer(x, p) {
    if (!route.decided(x) || partSide(route, x, p)) return app.applyPart(x, p);
    const box = panel.querySelector('.part-confirm');
    box.dataset.claim = x;
    box.innerHTML = partConfirmHTML(route, x, p);
    box.querySelector('button').focus();
    announce(box.querySelector('.def').firstChild.textContent.trim());
  },

  // Accepts the open if-claim (the link) and gives part claim x answer p, as one answer: one undo,
  // one clash check. An answer of x already on that side stays as it is.
  applyPart(x, p) {
    const c = ui.question, keep = route.decided(x) && partSide(route, x, p);
    app.begin(c, 'Back to the question', () => app.ask(c), () => {
      ui.notice = route.inconsistentBeliefs(c) || route.inconsistentBeliefs(x);
      ui.clash = ui.notice?.ids || null;
      (ui.notice ? SOUND.clash : SOUND.accept)();
      app.next();
      ui.lead = [ui.lead, `Link accepted. ${quoted(claimShort(x))} ${p === DROP ? 'rejected' : 'accepted'}.`].filter(Boolean).join(' ');
      app.announceStep();  // the lead comes first (withShift)
      const next = ui.question && [...panel.querySelectorAll('button.acc')].find(b => b.getAttribute('aria-label') === 'Accept: ' + claimText(ui.question));
      next?.focus();
    });
    ui.pending.answering = true;
    if (keep) return app.change(c, 0.9);
    ui.pending.changes.push([c, route.answerOf(c), route.adjusted.has(c)]);
    app.setCredence(c, 0.9);
    app.change(x, p);
  },

  // After an answer: the next claim and the number of positions still open, or the end of the debate
  // ("Debate finished." first).
  announceStep() {
    const d = ui.debate, comp = route.compatible(d, ownExtra(route, d));
    const open = fitCountText(route, d, comp);
    const notice = ui.notice ? 'As flat-out beliefs, these answers cannot all be right. ' : '';
    if (!ui.question) return announce(`Debate finished. ${app.withShift(`${notice}All ${debateProgress(route, d).m} claims answered. ${open}`)}`);
    announce(app.withShift(`${notice}${app.claimStep()} ${open}`));
  },

  // "Claim 3 of 16: <text>" for the open claim of the debate.
  claimStep() {
    const d = ui.debate, i = claimOrder(d).indexOf(ui.question) + 1;
    return `Claim ${i} of ${d.claims.length}: ${claimText(ui.question)}`;
  },

  // After a clash closes (resolved, or undone): the alert region empties, so the same clash is said
  // again if it comes back; the focus goes to the Accept button of the claim on the page (a debate's
  // question, a claim card). text: said in the polite region when the next page says nothing.
  clashClosed(text) {
    document.getElementById('alert').textContent = '';
    const c = pageKind(app.path) === 'claim' ? ui.selected : pageKind(app.path) === 'debate' ? ui.question : null;
    const button = c && [...panel.querySelectorAll('button.acc')].find(b => b.getAttribute('aria-label') === 'Accept: ' + claimText(c));
    button?.focus();
    if (text) announce(text);
  },

  // A change that may need resolving: back() restores the answers, done() goes on.
  begin(c, label, back, done) {
    ui.pending = { c, label, changes: [], back, done, last: null };
  },

  // Records the old credence, sets the new one, then goes on or shows the clash.
  // also: a change made to resolve a clash; the answer is then marked as adjusted.
  change(c, p, also = false) {
    ui.pending.changes.push([c, route.answerOf(c), route.adjusted.has(c)]);
    app.setCredence(c, p);
    if (also) {
      route.adjusted.add(c);
      route.save();
    }
    const k = route.incoherent(c) || route.incoherent(ui.pending.c);
    if (k) return app.incoherent(k, also);
    const done = ui.pending.done, clashed = ui.pending.last !== null;
    app.afterChange(ui.pending.changes);
    ui.pending = null;
    ui.clash = null;
    ui.lead = clashed ? 'Clash resolved.' : null;
    done();
    if (clashed) app.clashClosed(ui.lead);
    ui.lead = null;
  },

  setCredence(c, p) {
    route.set(c, p);
    route.save();
  },

  // also: the clash follows a change made to resolve another one (or the same, if not yet resolved).
  incoherent(k, also) {
    const key = [...k.ids].sort().join(), state = !also ? '' : key === ui.pending.last ? 'still' : 'also';
    Object.assign(ui.pending, { last: key, open: false });
    ui.clash = k.ids;
    SOUND.clash();
    app.show(incoherentView(ATLAS, route, k, state));
    ui.pending.open = true;  // any other page now leaves the clash (app.show: leaveClash)
    document.getElementById('alert').textContent = '';
    alertText(`${clashHead(route, k, state)} ${plain(clashChain(ATLAS, k, route).replace(/<\/li>/g, '. ')).replace(/\s+/g, ' ').trim()}`);
  },

  // Changes one answer of the incoherent conflict; continues once nothing clashes.
  resolve(c, p) {
    app.change(c, p, true);
  },

  // Restores every change since the answer that led to the clash; the clash closes. Returns the changes.
  dropPending() {
    const { changes } = ui.pending;
    for (const [c, p, adjusted] of [...changes].reverse()) {
      route.restore(c, p);
      if (adjusted) route.adjusted.add(c);
    }
    route.recompute();
    route.save();
    Object.assign(ui, { pending: null, clash: null, notice: null });
    return changes;
  },

  // Undoes every change since the answer that led to the clash.
  undoAnswer() {
    const { back } = ui.pending, changes = app.dropPending();
    back();
    const step = pageKind(app.path) === 'debate' && ui.question && panel.querySelector('.stepper [aria-current]') ? ' ' + app.claimStep() : '';
    app.clashClosed(changes.length ? `Last answer undone.${step}` : 'Nothing changed.');
  },

  // The clash page left without a choice (Back, Escape, a link; round 40: the clashing answer stayed
  // and showed later as open contradictions): the answer that led to it is undone. Whether any was.
  leaveClash() {
    const n = app.dropPending().length;
    document.getElementById('alert').textContent = '';
    if (n) toast('Last answer undone.');
    return n > 0;
  },

  // A contradiction badge (view.js contradictionBadge): the clash screen of its contradiction (key: its
  // answers, «accept:C,reject:D»), to give one up; back or away, nothing changes. Own statements: My view.
  openContradiction(key) {
    if (!key) return app.openView();
    const items = key.split(',').map(x => ({ c: x.slice(x.indexOf(':') + 1), neg: x.startsWith('reject:') })), again = app.view;
    app.begin(items[0].c, 'Back', () => again(), () => again());
    app.incoherent(route.conflict(items), false);
  },

  // From the claim card's buttons (go) and range input. Opened from a debate's question page
  // (app.aboutClaim), a button answers as the question page does and goes on; the range input saves
  // at once and stays (a drag or arrow keys), with «Next open claim →» under it (result.js credenceBlock).
  setExact(c, p, go = false) {
    if (go && ui.asked === c && ui.debate?.claims.includes(c)) {
      ui.question = c;
      return app.answer(p);
    }
    app.begin(c, 'Back to the claim', () => app.showClaim(c), () => {
      SOUND.accept();
      app.showClaim(c);
      announce(app.withShift(`Answered: ${answerWord(route, c)}.`));
    });
    app.change(c, p);
  },

  // Opens the clash behind a rejected claim that the other answers entail (result view).
  fixTension(c) {
    app.begin(c, 'Back to the results', () => app.finish(), () => app.finish());
    app.incoherent(route.incoherent(c), false);
  },

  // The result page; changes held back for other debates show on it once.
  finish() {
    SOUND.done();
    app.show(resultView(ATLAS, route, ui.debate), () => app.show(resultView(ATLAS, route, ui.debate)), '#/debate/' + ui.debate.id);
    ui.laterShifts = null;
    syncGroup(ui.debate);  // groups.js: this view's answers join the open link, or update it
  },

  showClaim(c) {
    ui.selected = c;
    app.show(claimView(ATLAS, route, c), null, '#/claim/' + c);
  },

  back() {
    ui.selected = null;
    app.view();
  },

  // ⋯ → Positions: the «N positions still open» line of a question page opens; else the overview.
  showPositions(id) {
    const b = panel.querySelector('[data-positions]');
    if (!b) return app.openOverview(id);
    if (b.getAttribute('aria-expanded') === 'false') toggleNuance(b);
    b.focus();
    b.scrollIntoView({ block: 'start' });
  },

  // ⋯ → Questions for discussion: the debate's seminar questions in a sheet.
  openQuestions(id) {
    openSheet('Questions for discussion', `<ol class="steps">${seminarQuestions(ATLAS, byId[id]).map(q => `<li>${prose(q)}</li>`).join('')}</ol>`);
  },

  // ⋯ → Copy link: the debate's link (its preview page); if copying fails, the link in a field.
  copyLink(id) {
    const link = stubUrl(id), field = () => openSheet('Link', `<input class="search send-field" readonly aria-label="The link" value="${esc(link)}" onfocus="this.select()">`);
    if (!navigator.clipboard) return field();
    navigator.clipboard.writeText(link).then(() => toast('Link copied.'), field);
  },

  withdraw(c) {
    const old = route.answerOf(c);
    route.withdraw(c);
    route.save();
    app.afterChange([[c, old]]);
    app.showClaim(c);
    announce(app.withShift('Answer withdrawn.'));
  },
};
