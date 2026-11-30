// Pointer input (mouse and touch): drag to pan, scroll, pinch or the + and − buttons to zoom, click
// or tap a label, a dot or a hex.
let drag = null;
// The pointers down on the canvas ({id: {x, y}}) and the pinch, or null: {src, d}. src: what drives
// it ('pointer', 'touch' or 'gesture', round 37); d: the last distance between the two fingers
// (gesture: the last scale). One source drives a pinch; the others wait until it ends.
const pointers = new Map();
let pinch = null;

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

// A click (mouse) or a tap (touch) at a canvas point. A field name opens its field; a claim dot its
// claim; a click on a debate name opens it. With a party overlay, a click or tap on a split (crimson)
// debate opens the difference view. A debate: a tap shows its tooltip with Open and Send
// (round 31: a small hex is easy to miss); a click on its small hex at the far zoom flies toward
// it; else the click opens it (not again when it is open already).
function click(e) {
  const px = e.offsetX * map.dpr, py = e.offsetY * map.dpr;
  const label = map.hits.find(h => px >= h.x0 && px <= h.x1 && py >= h.y0 && py <= h.y1), d = debateAt(px, py);
  if (label && !label.id) return label.onClick();
  if (d && overlaySplit(d.id)) return app.openDifference(d.id);  // a split hex of a party overlay (party.js)
  if (label && e.pointerType !== 'touch') return label.onClick();
  const c = nearestClaim(px, py);
  if (c) return app.showClaim(c);
  if (e.pointerType === 'touch') return showTip(d, e.clientX, e.clientY);
  if (d && map.level() === 'out') return map.fly(map.pos.debate[d.id], 0.5);
  if (d && d !== ui.debate) ui.openDebate(d.id);
}

// A press on the canvas first takes the focus from a button (+, −, Next after Explore nearby):
// else the browser does so after the tap, and the focusout hides the new tooltip (round 32).
// A primary pointer starts a new gesture: pointers still listed are stale (an up or a cancel the page
// never got, round 37: a stale pointer turned the next one-finger drag into a pinch).
map.canvas.onpointerdown = e => {
  seeHint();
  if (document.activeElement !== document.body && !mapTip.contains(document.activeElement)) document.activeElement?.blur();
  if (e.isPrimary) endPointers();
  pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  map.flight = null;
  if (pointers.size === 1) drag = { x: e.clientX, y: e.clientY, cx: map.cam.x, cy: map.cam.y, moved: false };
  if (pointers.size === 2 && !pinch) gestureEvents ? drag = null : startPinch('pointer', pointerDist());
};

// The distance between the first two pointers and their midpoint: [d, x, y] in page pixels.
function pointerDist() {
  const [a, b] = [...pointers.values()];
  return [Math.hypot(a.x - b.x, a.y - b.y) || 1, (a.x + b.x) / 2, (a.y + b.y) / 2];
}

// A pinch from src starts at distance (or scale) d; no tap or drag until it ends.
function startPinch(src, [d]) {
  pinch = { src, d };
  drag = null;
  showTip(null);
}

// One step of a pinch from src: the scale follows d (the distance between the fingers, or the
// gesture's scale) around the point (x, y) in page pixels. A pinch starts here when none runs.
function pinchStep(src, [d, x, y]) {
  if (!pinch) return startPinch(src, [d]);
  if (pinch.src !== src) return;
  const box = map.canvas.getBoundingClientRect();
  zoomAt(x - box.left, y - box.top, d / pinch.d);
  pinch.d = d;
}

// Forgets every pointer and any pinch (a primary pointer comes before the touch and gesture events
// of its gesture, so a pinch still running is stale too).
function endPointers() {
  pointers.clear();
  drag = null;
  pinch = null;
}

// A pointer gone without a click (cancel, lost capture): no stale entry stays behind.
function dropPointer(e) {
  pointers.delete(e.pointerId);
  drag = null;
  if (pinch?.src === 'pointer' && pointers.size < 2) pinch = null;
}

// Zooms by factor k around a point of the canvas (CSS pixels from its top left), so that point
// stays where it is (wheel, pinch, the + and − buttons). The scale stays between 0.9 × fit and 8
// (the far zoom stops near the fit: no small map afloat in empty space).
function zoomAt(ox, oy, k) {
  map.flight = null;
  const mx = ox - map.W / map.dpr / 2, my = oy - map.H / map.dpr / 2;
  const wx = mx / map.cam.s + map.cam.x, wy = my / map.cam.s + map.cam.y;
  map.cam.s = Math.min(8, Math.max(0.9 * map.fit(), map.cam.s * k));
  map.cam.x = wx - mx / map.cam.s;
  map.cam.y = wy - my / map.cam.s;
}

// The + and − buttons: zoom around the middle of the canvas. A small pair at the bottom right of the
// map (hidden with the map, and on phones: pinch); the keys + and − zoom too.
function zoomBy(k) {
  zoomAt(map.W / map.dpr / 2, map.H / map.dpr / 2, k);
  seeHint();
}
const zoomBtns = Object.assign(document.createElement('div'), { id: 'zoomBtns' });
zoomBtns.innerHTML = `<button type="button" id="zoomIn" aria-label="Zoom in on the map" onclick="zoomBy(1.6)">+</button>
  <button type="button" id="zoomOut" aria-label="Zoom out on the map" onclick="zoomBy(1 / 1.6)">−</button>`;
document.getElementById('map').after(zoomBtns);
partyTools();  // the overlay chip (party.js)

// + and − on the page (not in a field) zoom the map while it shows.
document.addEventListener('keydown', e => {
  if (!['+', '-', '−'].includes(e.key) || e.target.closest?.('input, textarea, select') || !map.canvas.offsetParent) return;
  zoomBy(e.key === '+' ? 1.6 : 1 / 1.6);
});

// ---- The menus: the site's Menu (index.html) and the ⋯ of a debate page (panel.js toggleMenu) ----

const MENU_ACTIONS = { hubs: () => app.openHubs(), view: () => app.openView(), party: () => app.openParty(), legend: () => openSheet('Map legend', mapLegend()),
  class: () => app.openClass(), lab: () => app.openLab() };

// An item of the Menu: the menu closes, then the item acts.
function menuItem(name) {
  closeMenus();
  MENU_ACTIONS[name]();
}

// Escape closes an open menu and puts the focus on its button; a click outside a menu closes it.
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const b = closeMenus();
  if (b) { b.focus(); e.preventDefault(); }
});
document.addEventListener('click', e => e.target.closest?.('.popover, [aria-controls]') || closeMenus());

// ---- The tooltip of a debate on the map: its name and its question ----
// On hover at every zoom, on a tap, and on keyboard focus of a debate chip (data-debate) in the panel.

// Touch screens (pointer: coarse) tap and pinch; other devices click and scroll (round 37).
const TOUCH_SCREEN = matchMedia('(pointer: coarse)').matches;
const MAP_HINT = TOUCH_SCREEN ? 'Hover or tap a hexagon to see its question · drag to move · scroll, pinch or +/− to zoom'
  : 'Hover or click a hexagon to see its question · drag to move · scroll or +/− to zoom';
// On the pages of a debate or a claim the map shows claim dots; a tap on a dot opens its claim.
const CLAIMS_HINT = TOUCH_SCREEN ? 'Tap a dot to open its claim · drag to move · scroll, pinch or +/− to zoom'
  : 'Click a dot to open its claim · drag to move · scroll or +/− to zoom';

// The map hint for the page shown (app.show): on the first visit only (localStorage.atlasHintSeen);
// it fades after the first press, wheel or zoom on the map (seeHint).
function showHint() {
  const text = ui.debate || ui.selected ? CLAIMS_HINT : MAP_HINT, hint = document.getElementById('hint');
  if (hint && hint.textContent !== text) hint.textContent = text;
  hint?.classList.toggle('seen', !!localStorage.atlasHintSeen);
}

function seeHint() {
  if (localStorage.atlasHintSeen) return;
  localStorage.atlasHintSeen = '1';
  document.getElementById('hint')?.classList.add('seen');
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

// Shows the tooltip of debate d at (x, y) in page pixels, with Open and its Send button; null hides it.
// Shown for d, it stays where it is, so the pointer can reach the button.
let tipHide = 0;
function showTip(d, x, y) {
  clearTimeout(tipHide);
  if (d && !mapTip.hidden && mapTip.dataset.debate === d.id) return;
  mapTip.hidden = !d;
  mapTip.dataset.debate = d?.id || '';
  if (!d) return;
  const open = `<button type="button" onclick="showTip(null); ui.openDebate('${d.id}')" aria-label="${esc('Open: ' + d.title)}">Open</button>`;
  mapTip.innerHTML = `<b>${esc(d.title)}</b><span>${esc(plain(prose(d.question)))}</span><span class="btns">${open}${sendButton(d)}</span>`;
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
  map.hover = d?.id || null;  // its name and (close in) its claims show (draw.js)
  if (d) showTip(d, e.clientX, e.clientY);
  else hideTipSoon();
}

// Hover is for a mouse or a pen; touch shows the tooltip on a tap only (click), and leaving the
// canvas after a tap does not hide it.
map.canvas.addEventListener('pointermove', e => { if (!drag && !pinch && e.pointerType !== 'touch') hoverTip(e); });
map.canvas.addEventListener('pointerleave', e => { map.hover = null; e.pointerType === 'touch' || mapTip.contains(e.relatedTarget) || showTip(null); });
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

// A drag pans the map; the tooltip hides when a drag starts. With two pointers down: the pinch.
window.onpointermove = e => {
  if (pointers.has(e.pointerId)) pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pinch) return pinch.src === 'pointer' && pointers.size === 2 && pinchStep('pointer', pointerDist());
  if (!drag) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if (!drag.moved && Math.abs(dx) + Math.abs(dy) > 3) {
    drag.moved = true;
    if (!mapTip.contains(document.activeElement)) showTip(null);
  }
  map.cam.x = drag.cx - dx / map.cam.s;
  map.cam.y = drag.cy - dy / map.cam.s;
};

window.onpointerup = e => {
  if (drag && !drag.moved && !pinch && e.target === map.canvas) click(e);
  pointers.delete(e.pointerId);
  drag = null;
  if (!pointers.size && pinch?.src === 'pointer') pinch = null;
};
window.onpointercancel = dropPointer;
map.canvas.addEventListener('lostpointercapture', dropPointer);

// ---- WebKit and touch pinches (round 37: DuckDuckGo on phones) ----
// iOS browsers (WebKit, also DuckDuckGo on an iPhone) send gesture events with a scale; preventDefault
// keeps the page from zooming, on the map only (the page itself can still zoom). Android WebViews may cancel pointer
// events on a pinch: two-finger touch events then drive it.

// The finger midpoint of a gesture event: its client point, else the middle of the canvas.
function gesturePoint(e) {
  const box = map.canvas.getBoundingClientRect();
  return Number.isFinite(e.clientX) && e.clientX ? [e.clientX, e.clientY] : [box.left + box.width / 2, box.top + box.height / 2];
}

// Once a gesture event came (iOS: on every pinch, after the pointer events), gestures own the scale:
// a gesture takes over a pinch that pointers or touches started, and later two-pointer and touch
// pinches wait for the gesture events (no double zoom).
let gestureEvents = false;
function onGesture(e) {
  e.preventDefault();
  gestureEvents = true;
  if (e.type === 'gestureend') {
    if (pinch?.src === 'gesture') pinch = null;
  } else if (e.scale > 0) {
    if (pinch?.src !== 'gesture') startPinch('gesture', [e.scale]);
    else pinchStep('gesture', [e.scale, ...gesturePoint(e)]);
  }
}
['gesturestart', 'gesturechange', 'gestureend'].forEach(t => map.canvas.addEventListener(t, onGesture, { passive: false }));

// Two touches: [distance, x, y] in page pixels.
function touchDist(ts) {
  const [a, b] = ts;
  return [Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY) || 1, (a.clientX + b.clientX) / 2, (a.clientY + b.clientY) / 2];
}

// A touch pinch ends when fewer than two fingers stay.
function onTouch(e) {
  if (e.touches.length === 2) {
    e.preventDefault();
    if (!gestureEvents) pinchStep('touch', touchDist(e.touches));
  } else if (e.touches.length < 2 && pinch?.src === 'touch') pinch = null;
}
['touchstart', 'touchmove', 'touchend', 'touchcancel'].forEach(t => map.canvas.addEventListener(t, onTouch, { passive: false }));

// A wheel notch zooms by about 14% at most (round 31: mouse wheels send large steps; far to close
// took six notches). Trackpads send small steps and zoom smoothly.
map.canvas.onwheel = e => {
  e.preventDefault();
  seeHint();
  const dy = Math.max(-120, Math.min(120, e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY));
  zoomAt(e.offsetX, e.offsetY, Math.exp(-dy * 0.0012));
};

function loop() {
  map.draw();
  map.canvas.style.cursor = drag ? 'grabbing' : 'grab';
  requestAnimationFrame(loop);
}

window.onresize = () => { showMap(); map.resize(); fitThreadTables(); };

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

// Shows or hides the map: as the Map button chose; before any choice, hidden on a phone
// (700px wide or less) on a debate's pages: its claims, its clashes and its result page.
function showMap() {
  const asking = (!!(ui.debate && ui.question) || pageKind(app.path) === 'debate') && matchMedia('(max-width: 700px)').matches;
  const hidden = mapChoice === null ? asking : !mapChoice;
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
map.cam.s = map.fit();
Object.assign(map.cam, map.centre());
app.home();
const shared = parseShared(location.hash), thread = parseThread(location.hash), invite = parseParty(location.hash);
if (invite) app.openInvite(invite);
else if (thread) app.openThread(thread);
else if (shared.route) app.loadShared(shared);
else app.openDeepLink(location.hash);
nav.ready = true;
window.addEventListener('popstate', () => app.openPath(location.hash));
document.addEventListener('keydown', onEscape);
requestAnimationFrame(loop);
