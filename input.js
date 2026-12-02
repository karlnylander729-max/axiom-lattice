// Home is the search (index.html #home: the field, the fields' links, Continue and Party); every other
// page is the panel, one centred column (style.css «Search-first home»).

// ---- The menus: the ⋯ of a debate page (panel.js toggleMenu) and the search's matches ----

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

// Round 46: while a word's definition is open, a tap on an answer or «Next ›» only closes it. On a phone a tall
// popover (readings open) can leave an edge of Accept in view, and a tap meant to close it answered the claim.
document.addEventListener('click', e => {
  if (!document.querySelector('.word-pop') || !e.target.closest?.('.answer-pair, .nuance-row, .step-next')) return;
  e.stopPropagation();
  e.preventDefault();
  closeMenus();
}, true);

window.onresize = () => fitThreadTables();

// ---- Home or a page (app.show) ----
// body.home (style.css): home shows the search, the fields' links and Continue; a page hides them and
// the panel is the page. Continue (progress.js homeNote) is worked out again each time home shows.
function showHome(home) {
  document.getElementById('homeNote').innerHTML = home ? homeNote(route) : '';
  document.body.classList.toggle('home', home);
}

// ---- The search: debates, terms, positions and claims (panel.js homeResults) ----
// The matches show in a list under the field as it is typed in, in place of the fields' links and
// Continue (round 39: not on focus, so one Escape from a match closes them: the focus goes back to the
// field). ↓ goes into them, ↑ ↓ move between them, Enter opens the first; Escape closes them (the menus'
// rule above). A match opens its page and empties the field. Debates rank by everyday phrasings too
// (panel.js searchDebates, argMatch).

const searchList = document.getElementById('searchResults');

// Round 45: the field is in the page before the scripts (index.html has no inline handlers: typing before they
// loaded threw «searchInput is not defined» and was lost). The listeners start here; once the first page is up,
// the search runs on what was typed meanwhile.
const searchBox = document.getElementById('searchBox');
searchBox.addEventListener('input', () => searchInput(searchBox));
searchBox.addEventListener('keydown', e => searchKey(e));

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

// ---- The theme: always the system's (prefers-color-scheme); projector mode uses the light theme ----
// (blue/lavender on white). A theme once chosen in the old Menu (localStorage.atlasTheme) is dropped.

delete localStorage.atlasTheme;

function showTheme() {
  const light = !!sessionStorage.atlasProjector || matchMedia('(prefers-color-scheme: light)').matches;
  document.body.classList.toggle('light', light);
  document.body.classList.toggle('dark', !light);  // style.css: the OS theme applies only before this
}

matchMedia('(prefers-color-scheme: light)').addEventListener?.('change', showTheme);

// Calculemus, the builder (with its analyses) and My concepts take a wider column at 1200px and
// more (style.css body.wide).
const WIDE_PAGES = /^#(\/(compare|build|mine|analysis)|analyze=)/;
const showWide = path => document.body.classList.toggle('wide', WIDE_PAGES.test(path || ''));

// Projector mode: the panel's text 1.4 times as large, in the light theme. No button: the address
// #/projector turns it on, #/projector/off turns it off (app.js ROUTES). Round 46 (security L5): it lasts
// for this visit only (this tab, reloads too; sessionStorage), so a prank link cannot leave a visitor in
// it; the old remembered setting is dropped.
delete localStorage.atlasProjector;

function setProjector(on) {
  sessionStorage.atlasProjector = on ? '1' : '';
  showProjector();
}

function showProjector() {
  const on = !!sessionStorage.atlasProjector;
  document.body.classList.toggle('projector', on);
  showTheme();
}

// The saved view loads once every script is in: Route.load needs sat.js and engine.js; the
// concepts need the whole of concepts.js; the own statements need the concepts (round 33).
// The stub page's ?loading= (index.html) has done its job: a reload shows the plain loading line.
if (new URLSearchParams(location.search).has('loading')) history.replaceState(history.state, '', location.pathname + location.hash);
route.load();
loadSavedConcepts();
myStatements = loadOwn(concepts);
showProjector();
document.getElementById('fieldLinks').innerHTML = fieldLinks();
app.home();

// The page of the address the site loads with. Security review (2026-12-01): a link that fails to open
// (broken or crafted) shows home with the incomplete-link line; Back, Forward and Escape still work.
function openFirst(hash) {
  try {
    const shared = parseShared(hash), thread = parseThread(hash), invite = parseParty(hash), group = parseGroup(hash);
    if (group) app.openGroup(group);
    else if (invite) app.openInvite(invite);
    else if (thread) app.openThread(thread);
    else if (shared.route) app.loadShared(shared);
    else app.openDeepLink(hash);
  } catch (e) {
    console.error(e);
    app.openIncomplete();
  }
}
openFirst(location.hash);
nav.ready = true;
if (searchBox.value.trim() && document.body.classList.contains('home')) searchInput(searchBox);  // typed while loading
window.addEventListener('popstate', () => app.openPath(location.hash));
document.addEventListener('keydown', onEscape);
