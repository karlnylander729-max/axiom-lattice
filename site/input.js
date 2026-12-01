// The board (map.js): a click or tap on a tile opens its debate (with a party overlay, a split tile
// opens the difference view); a field's header opens its field. Hover or keyboard focus on a tile
// shows its tooltip; the arrow keys move between the tiles.
partyTools();  // the overlay chip (party.js)

map.el.addEventListener('click', e => {
  const head = e.target.closest('.fh-btn'), t = e.target.closest('.tile');
  if (head) return app.openField(head.dataset.field);
  if (!t) return;
  const id = t.dataset.debate;
  clearTimeout(hoverWait);
  showTip(null);
  rove(t);
  if (overlaySplit(id)) return app.openDifference(id);  // a split tile of a party overlay (party.js)
  if (ui.debate?.id !== id) app.openDebate(id);
});

// The tile that takes the Tab stop of the board (roving tabindex).
function rove(t) {
  map.el.querySelectorAll('.tile[tabindex="0"]').forEach(b => { b.tabIndex = -1; });
  t.tabIndex = 0;
}

// The tile below (dir 1) or above (dir -1) tile t: the nearest by rows first, then sideways.
function tileAbove(all, t, dir) {
  const a = t.getBoundingClientRect(), mid = r => r.left + r.width / 2;
  let best = null, score = Infinity;
  for (const b of all) {
    const r = b.getBoundingClientRect(), dy = (r.top - a.top) * dir, s = dy + 0.5 * Math.abs(mid(r) - mid(a));
    if (dy > 1 && s < score) [best, score] = [b, s];
  }
  return best;
}

// The tile a key moves to from tile t: ← → in board order, ↑ ↓ by place, Home and End; else none.
function tileFrom(t, key) {
  const all = [...map.el.querySelectorAll('.tile')], i = all.indexOf(t);
  const moves = { ArrowRight: () => all[i + 1], ArrowLeft: () => all[i - 1], Home: () => all[0], End: () => all.at(-1),
    ArrowDown: () => tileAbove(all, t, 1), ArrowUp: () => tileAbove(all, t, -1) };
  return moves[key]?.();
}

map.el.addEventListener('keydown', e => {
  const t = e.target.closest?.('.tile'), next = t && tileFrom(t, e.key);
  if (!next) return;
  e.preventDefault();
  rove(next);
  next.focus();
});

// ---- The menus: the site's Menu (index.html) and the ⋯ of a debate page (panel.js toggleMenu) ----

const MENU_ACTIONS = { hubs: () => app.openHubs(), view: () => app.openView(), party: () => app.openParty(), legend: () => openSheet('Map legend', mapLegend()),
  class: () => app.openClass(), lab: () => app.openLab() };

// An item of the Menu: the menu closes, then the item acts.
function menuItem(name) {
  closeMenus();
  MENU_ACTIONS[name]();
}

// Escape closes an open menu and puts the focus on its button (and does nothing else: a11y.js
// onEscape would close the panel); a click outside a menu closes it.
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const b = closeMenus();
  if (!b) return;
  b.focus();
  e.preventDefault();
  e.stopImmediatePropagation();
});
document.addEventListener('click', e => e.target.closest?.('.popover, [aria-controls]') || closeMenus());

// ---- The tooltip of a tile: the debate's name and question, Open and Send ----
// On hover (after a short pause), on keyboard focus of a tile, and on keyboard focus of a debate chip
// (data-debate) in the panel: its tile then scrolls into view and is highlighted.

const mapTip = Object.assign(document.createElement('div'), { id: 'maptip', hidden: true });
mapTip.setAttribute('role', 'tooltip');
document.body.append(mapTip);

// Shows the tooltip of debate d under (or, without room, over) box, a tile's DOMRect; null hides it.
// Shown for d, it stays where it is, so the pointer can reach its buttons.
let tipHide = 0;
function showTip(d, box) {
  clearTimeout(tipHide);
  if (d && !mapTip.hidden && mapTip.dataset.debate === d.id) return;
  mapTip.hidden = !d;
  mapTip.dataset.debate = d?.id || '';
  if (!d) return;
  const open = `<button type="button" onclick="showTip(null); ui.openDebate('${d.id}')" aria-label="${esc('Open: ' + d.title)}">Open</button>`;
  mapTip.innerHTML = `<b>${esc(d.title)}</b><span>${esc(plain(prose(d.question)))}</span><span class="btns">${open}${sendButton(d)}</span>`;
  const w = mapTip.offsetWidth, h = mapTip.offsetHeight, below = box.bottom + 6 + h <= innerHeight - 4;
  mapTip.style.left = Math.max(4, Math.min(box.left, innerWidth - w - 4)) + 'px';
  mapTip.style.top = (below ? box.bottom + 6 : Math.max(4, box.top - 6 - h)) + 'px';
}

// Hides the tooltip after a short while, unless the pointer or the focus is on it by then.
function hideTipSoon() {
  clearTimeout(tipHide);
  tipHide = setTimeout(() => mapTip.matches(':hover') || mapTip.contains(document.activeElement) || showTip(null), 400);
}

// Hover is for a mouse or a pen (touch opens on a tap). The first tooltip waits 300 ms, so a pointer
// crossing the board does not flash them; once one shows, the next follows at once.
// Round 39: when the board lays out again (map.laidAt: the panel slid in or out), another tile can
// come under a pointer that did not move. No tooltip then until the pointer moves to a new place.
let hoverWait = 0, movedAt = 0, pointerAt = '';
const tipFor = t => showTip(byId[t.dataset.debate], t.getBoundingClientRect());
const stillSinceLayout = () => map.laidAt > movedAt;
function hoverTile(t) {
  clearTimeout(hoverWait);
  clearTimeout(tipHide);
  hoverWait = setTimeout(() => stillSinceLayout() || tipFor(t), mapTip.hidden ? 300 : 0);
}
map.el.addEventListener('pointerover', e => {
  const t = e.target.closest?.('.tile');
  if (t && e.pointerType !== 'touch' && !stillSinceLayout()) hoverTile(t);
});
// A move to a new place ends the wait; a tile under the pointer then gets its tooltip.
document.addEventListener('pointermove', e => {
  const at = e.clientX + ' ' + e.clientY, was = stillSinceLayout(), t = e.target.closest?.('#map .tile');
  if (at === pointerAt) return;
  pointerAt = at;
  movedAt = performance.now();
  if (was && t && e.pointerType !== 'touch') hoverTile(t);
});
map.el.addEventListener('pointerout', e => {
  const t = e.target.closest?.('.tile');
  if (!t || t.contains(e.relatedTarget)) return;
  clearTimeout(hoverWait);
  hideTipSoon();
});
mapTip.addEventListener('pointerleave', hideTipSoon);

// Keyboard focus on a tile or on a debate chip: the tooltip at the tile, when the board shows.
// Not when the focus comes back from the closed panel (returnTo).
let quietFocus = false;
document.addEventListener('focusin', e => {
  if (quietFocus || mapTip.contains(e.target)) return;
  const id = e.target.dataset?.debate, t = map.tiles[id], chip = t && e.target !== t;
  map.spot(chip ? id : null);
  if (!t || !t.offsetParent) return showTip(null);
  if (chip) map.reveal([id], false);
  showTip(null);
  tipFor(t);
});
document.addEventListener('focusout', e => {
  if (mapTip.contains(e.relatedTarget) || mapTip.contains(e.target)) return;
  map.spot(null);
  showTip(null);
});

// Focus on a control of the board or the bar from script (the panel closed): no tooltip, no jump;
// a tile takes the board's Tab stop.
function returnTo(el) {
  if (el.classList.contains('tile')) rove(el);
  quietFocus = true;
  el.focus({ preventScroll: true });
  quietFocus = false;
}

window.onresize = () => { showMap(); map.resize(); fitThreadTables(); };

// ---- One surface at a time: home is the board; every other page slides the panel in ----

// Home or a page (app.show): body.home (style.css: on home the board takes the full width and the
// panel slides away; a page slides it in from the right). The board lays out for its new width.
// The bar's quiet line (Continue, or what the site does) shows on home only.
function showHome(home) {
  document.getElementById('barNote').innerHTML = home ? barNote(route) : '';
  if (home === document.body.classList.contains('home')) return;
  document.body.classList.toggle('home', home);
  map.resize();
  map.refocus();
}

// ---- The search in the bar: debates, terms, positions, claims and base notions (panel.js homeResults) ----
// The matches drop down under the field as it is typed in (round 39: not on focus, so one Escape from
// a match closes them: the focus goes back to the field). ↓ goes into them, ↑ ↓ move between them,
// Enter opens the first; Escape closes them (the menus' rule above). A match opens its page in the
// panel and empties the field.
// On a phone's home (style.css) the field is large under Menu and the matches sit in the flow under it,
// above the board. Debates rank by everyday phrasings too (panel.js searchDebates, argMatch).

const searchList = document.getElementById('searchResults');

function searchInput(box) {
  const q = box.value;
  searchList.innerHTML = homeResults(ATLAS, q, route);
  searchList.hidden = !q.trim();
  box.setAttribute('aria-expanded', String(!searchList.hidden));
  announceMatches('searchResults');
}

// The keys in the field: ↓ to the first match, Enter opens it.
function searchKey(e) {
  const first = searchList.hidden ? null : searchList.querySelector('.pick');
  if (!first || (e.key !== 'ArrowDown' && e.key !== 'Enter')) return;
  e.preventDefault();
  if (e.key === 'Enter') first.click(); else first.focus();
}

// ↑ ↓ between the matches (↑ from the first: back to the field); a match chosen closes the list.
searchList.addEventListener('keydown', e => {
  const picks = [...searchList.querySelectorAll('.pick')], i = picks.indexOf(e.target);
  if (i < 0 || (e.key !== 'ArrowDown' && e.key !== 'ArrowUp')) return;
  e.preventDefault();
  const step = e.key === 'ArrowDown' ? 1 : -1;
  (picks[i + step] || (step < 0 ? document.getElementById('searchBox') : null))?.focus();
});
searchList.addEventListener('click', e => {
  if (!e.target.closest('.pick')) return;
  closeMenus();
  document.getElementById('searchBox').value = '';
});

// ---- The theme: the system's (prefers-color-scheme) unless chosen in the View menu ----
// The choice is remembered in this browser (atlasTheme: 'light', 'dark', or '' for the system's).
// Projector mode always uses the light theme (blue/lavender on white).

function setTheme(value) {
  localStorage.atlasTheme = value;
  showTheme();
}

function showTheme() {
  const chosen = localStorage.atlasTheme, system = matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  applyTheme(localStorage.atlasProjector ? 'light' : chosen === 'light' || chosen === 'dark' ? chosen : system);
  document.getElementById('themeSelect').value = chosen === 'light' || chosen === 'dark' ? chosen : '';
}

matchMedia('(prefers-color-scheme: light)').addEventListener?.('change', showTheme);

// The Map button's choice (true: show, false: hide); null before the first press.
let mapChoice = null;

// The Map button hides or shows the map (at every width); aria-pressed says whether it shows.
function toggleMap() {
  mapChoice = document.body.classList.contains('nomap');
  showMap();
}

// Shows or hides the map: home always shows it (home is the board); else as the Map button chose;
// before any choice, hidden on a phone (700px wide or less) on a debate's pages: its claims, its
// clashes and its result page.
function showMap() {
  const asking = (!!(ui.debate && ui.question) || pageKind(app.path) === 'debate') && matchMedia('(max-width: 700px)').matches;
  const hidden = document.body.classList.contains('home') ? false : mapChoice === null ? asking : !mapChoice;  // home is the board
  document.getElementById('mapToggle').setAttribute('aria-pressed', String(!hidden));  // index.html may set nomap before the scripts (round 34)
  document.getElementById('mapItem').setAttribute('aria-pressed', String(!hidden));
  if (hidden === document.body.classList.contains('nomap')) return;
  document.body.classList.toggle('nomap', hidden);
  map.resize();
  map.refocus();  // a map hidden until now had no size: fit its last focus again (round 31)
}

// Calculemus, the builder (with its analyses) and My concepts take a wider panel at 1200px and
// more (style.css body.wide). The map then fits its last focus into the narrower space.
const WIDE_PAGES = /^#(\/(compare|build|mine|analysis)|analyze=)/;
function showWide(path) {
  const wide = WIDE_PAGES.test(path || '');
  if (wide === document.body.classList.contains('wide')) return;
  document.body.classList.toggle('wide', wide);
  map.resize();
  map.refocus();
}

// The Menu button (index.html): opens or closes the Menu.
function toggleViewMenu() {
  toggleMenu(document.getElementById('viewMenu'));
}

// Projector mode: no map, the panel at full width with larger text. Remembered in this browser.
function toggleProjector() {
  localStorage.atlasProjector = localStorage.atlasProjector ? '' : '1';
  showProjector();
}

function showProjector() {
  const on = !!localStorage.atlasProjector;
  document.body.classList.toggle('projector', on);
  document.getElementById('projectorToggle').setAttribute('aria-pressed', String(on));
  showTheme();
  map.resize();
}

// The saved view loads once every script is in: Route.load needs sat.js and engine.js; the
// concepts need the whole of concepts.js; the own statements need the concepts (round 33).
// The stub page's ?loading= (index.html) has done its job: a reload shows the plain loading line.
if (new URLSearchParams(location.search).has('loading')) history.replaceState(history.state, '', location.pathname + location.hash);
route.load();
loadSavedConcepts();
myStatements = loadOwn(concepts);
showProjector();
map.resize();
app.home();
const shared = parseShared(location.hash), thread = parseThread(location.hash), invite = parseParty(location.hash), group = parseGroup(location.hash);
if (group) app.openGroup(group);
else if (invite) app.openInvite(invite);
else if (thread) app.openThread(thread);
else if (shared.route) app.loadShared(shared);
else app.openDeepLink(location.hash);
nav.ready = true;
window.addEventListener('popstate', () => app.openPath(location.hash));
document.addEventListener('keydown', onEscape);
setInterval(() => map.render(), 250);  // the lamps follow answers, opened debates and the party
