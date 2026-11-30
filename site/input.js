// Pointer input (mouse and touch): drag to pan, scroll to zoom, click or tap a label or a dot.
let drag = null;

// The claim dot nearest a canvas point (close level only: the dots show there), or null.
function nearestClaim(px, py) {
  let best = null, bestDist = 14 * map.dpr;
  if (map.level() !== 'close') return null;
  for (const c in map.pos.claim) {
    const p = map.screen(map.pos.claim[c]), dist = Math.hypot(p.x - px, p.y - py);
    if (dist < bestDist) { bestDist = dist; best = c; }
  }
  return best;
}

function click(e) {
  const px = e.offsetX * map.dpr, py = e.offsetY * map.dpr;
  const label = map.hits.find(h => px >= h.x0 && px <= h.x1 && py >= h.y0 && py <= h.y1);
  if (label) return label.onClick();
  const c = nearestClaim(px, py);
  if (c) return app.showClaim(c);
  const d = map.hexAt(px, py);  // a debate's hex opens it (not again when it is open already)
  if (d && d !== ui.debate) ui.openDebate(d.id);
}

map.canvas.onpointerdown = e => {
  drag = { x: e.clientX, y: e.clientY, cx: map.cam.x, cy: map.cam.y, moved: false };
  map.flight = null;
  if (e.pointerType === 'touch') hoverTip(e);
};

// ---- The tooltip of a debate on the map: its name and its question ----
// On hover at every zoom, on a tap, and on keyboard focus of a debate chip (data-debate) in the panel.

const MAP_HINT = 'Hover or tap a hexagon to see its question · drag to move · scroll to zoom';
// On the pages of a debate or a claim the map shows claim dots; a tap on a dot opens its claim.
const CLAIMS_HINT = 'Tap a dot to open its claim · drag to move · scroll to zoom';

// The map hint for the page shown (app.show).
function showHint() {
  const text = ui.debate || ui.selected ? CLAIMS_HINT : MAP_HINT, hint = document.getElementById('hint');
  if (hint && hint.textContent !== text) hint.textContent = text;
}
const mapTip = Object.assign(document.createElement('div'), { id: 'maptip', hidden: true });
mapTip.setAttribute('role', 'tooltip');
document.body.append(mapTip);
document.getElementById('hint')?.replaceChildren(MAP_HINT);

// The debate at a point of the canvas (canvas pixels): its label, one of its claim dots, or its
// hex. null when there is none.
function debateAt(px, py) {
  const label = map.hits.find(h => h.id && px >= h.x0 && px <= h.x1 && py >= h.y0 && py <= h.y1);
  if (label) return byId[label.id];
  const c = nearestClaim(px, py);
  return c ? byId[ATLAS.claims[c].home] : map.hexAt(px, py);
}

// Shows the tooltip of debate d at (x, y) in page pixels, with its Send button; null hides it.
// Shown for d, it stays where it is, so the pointer can reach the button.
let tipHide = 0;
function showTip(d, x, y) {
  clearTimeout(tipHide);
  if (d && !mapTip.hidden && mapTip.dataset.debate === d.id) return;
  mapTip.hidden = !d;
  mapTip.dataset.debate = d?.id || '';
  if (!d) return;
  mapTip.innerHTML = `<b>${esc(d.title)}</b><span>${esc(plain(prose(d.question)))}</span><span class="btns">${sendButton(d)}</span>`;
  const w = mapTip.offsetWidth, h = mapTip.offsetHeight;
  mapTip.style.left = Math.max(4, Math.min(x + 14, innerWidth - w - 4)) + 'px';
  mapTip.style.top = Math.max(4, Math.min(y + 14, innerHeight - h - 4)) + 'px';
}

// Hides the tooltip after a short while, unless the pointer or the focus is on it by then.
function hideTipSoon() {
  clearTimeout(tipHide);
  tipHide = setTimeout(() => mapTip.matches(':hover') || mapTip.contains(document.activeElement) || showTip(null), 400);
}

// The pointer over the canvas: the tooltip of the debate under it.
function hoverTip(e) {
  const d = debateAt(e.offsetX * map.dpr, e.offsetY * map.dpr);
  if (d) showTip(d, e.clientX, e.clientY);
  else hideTipSoon();
}

map.canvas.addEventListener('pointermove', e => { if (!drag) hoverTip(e); });
map.canvas.addEventListener('pointerleave', e => mapTip.contains(e.relatedTarget) || showTip(null));
mapTip.addEventListener('pointerleave', hideTipSoon);

// Keyboard focus on a debate chip: the tooltip at the debate's place on the map, when the map shows it.
document.addEventListener('focusin', e => {
  if (mapTip.contains(e.target)) return;
  const d = byId[e.target.dataset?.debate];
  if (!d || !map.canvas.offsetParent || !map.onScreen(map.pos.debate[d.id])) return showTip(null);
  const p = map.screen(map.pos.debate[d.id]), box = map.canvas.getBoundingClientRect();
  showTip(d, box.left + p.x / map.dpr, box.top + p.y / map.dpr);
});
document.addEventListener('focusout', e => mapTip.contains(e.relatedTarget) || mapTip.contains(e.target) || showTip(null));

window.onpointermove = e => {
  if (!drag) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if (Math.abs(dx) + Math.abs(dy) > 3) drag.moved = true;
  map.cam.x = drag.cx - dx / map.cam.s;
  map.cam.y = drag.cy - dy / map.cam.s;
};

window.onpointerup = e => {
  if (drag && !drag.moved && e.target === map.canvas) click(e);
  drag = null;
};

map.canvas.onwheel = e => {
  e.preventDefault();
  map.flight = null;
  const mx = e.offsetX - map.W / map.dpr / 2, my = e.offsetY - map.H / map.dpr / 2;
  const wx = mx / map.cam.s + map.cam.x, wy = my / map.cam.s + map.cam.y;
  map.cam.s = Math.min(8, Math.max(0.7 * map.fit(), map.cam.s * Math.exp(-e.deltaY * 0.0015)));
  map.cam.x = wx - mx / map.cam.s;
  map.cam.y = wy - my / map.cam.s;
};

function loop() {
  map.draw();
  map.canvas.style.cursor = drag ? 'grabbing' : 'grab';
  requestAnimationFrame(loop);
}

window.onresize = () => { showMap(); map.resize(); };

// ---- The theme: the system's (prefers-color-scheme) unless chosen in the View menu ----
// The choice is remembered in this browser (atlasTheme: 'light', 'dark', or '' for the system's).
// Projector mode always uses the light theme (Parchment).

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

// Shows or hides the map: as the Map button chose; before any choice, hidden on a phone
// (700px wide or less) on a debate's pages: its claims, its clashes and its result page.
function showMap() {
  const asking = (!!(ui.debate && ui.question) || pageKind(app.path) === 'debate') && matchMedia('(max-width: 700px)').matches;
  const hidden = mapChoice === null ? asking : !mapChoice;
  if (hidden === document.body.classList.contains('nomap')) return;
  document.body.classList.toggle('nomap', hidden);
  document.getElementById('mapToggle').setAttribute('aria-pressed', String(!hidden));
  map.resize();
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

// The View button: opens or closes the theme choice (and, on phones, the projector button).
function toggleViewMenu() {
  const open = document.getElementById('tools').classList.toggle('open');
  document.getElementById('viewMenu').setAttribute('aria-expanded', String(open));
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

route.load();
showProjector();
map.resize();
map.cam.s = map.fit();
Object.assign(map.cam, map.centre());
app.home();
const shared = parseShared(location.hash), thread = parseThread(location.hash);
if (thread) app.openThread(thread);
else if (shared.route) app.loadShared(shared);
else app.openDeepLink(location.hash);
nav.ready = true;
window.addEventListener('popstate', () => app.openPath(location.hash));
document.addEventListener('keydown', onEscape);
requestAnimationFrame(loop);
