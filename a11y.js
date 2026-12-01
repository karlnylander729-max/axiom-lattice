// Accessibility helpers: the two live regions, focus after a page change, and the Escape key.
// The panel carries all the information.

// Whether the main pointer is a finger (a touch screen): Send's share sheet, no keyboard opened by a focus.
const touchScreen = () => matchMedia('(pointer: coarse)').matches;

// Says text in the polite live region (#announce). The same text twice is still said again.
function announce(text) {
  const box = document.getElementById('announce');
  if (box) box.textContent = box.textContent === text ? text + ' ' : text;
}

// A short line at the bottom of the screen for a moment (a copied link), said in the live region too.
function toast(text) {
  let el = document.getElementById('toast');
  if (!el) document.body.append(el = Object.assign(document.createElement('div'), { id: 'toast' }));
  el.textContent = text;
  el.classList.add('on');
  clearTimeout(el.timer);
  el.timer = setTimeout(() => el.classList.remove('on'), 2500);
  announce(text);
}

// Says text in the alert region (#alert), at once.
function alertText(text) {
  const box = document.getElementById('alert');
  if (box) box.textContent = box.textContent === text ? text + ' ' : text;
}

// The number of search results (sel) in the element with this id, said in the live region.
function announceMatches(id, sel = '.pick') {
  if (!document.getElementById(id).innerHTML.trim()) return;
  const n = document.querySelectorAll(`#${id} > ${sel}`).length;
  announce(n ? countText(n, 'match', 'matches') + '.' : 'No matches.');
}

// What identifies a panel control across a new rendering of the same page: its id, else
// its tag, its action and its text. null when the focus is not in the panel.
function focusKey(el) {
  if (!el || el === document.body || !panel.contains(el) || el.tagName === 'H1') return null;
  if (el.id) return { id: el.id };
  const act = el.getAttribute('onclick') || el.getAttribute('oninput') || el.getAttribute('onchange') || '';
  return { tag: el.tagName, act, text: el.textContent.trim() };
}

// The control of the new rendering that key names, or null.
function findByKey(key) {
  if (!key) return null;
  if (key.id) return document.getElementById(key.id);
  const act = el => el.getAttribute('onclick') || el.getAttribute('oninput') || el.getAttribute('onchange') || '';
  return [...panel.querySelectorAll(key.tag)].find(el => act(el) === key.act && el.textContent.trim() === key.text) || null;
}

// Focus on the page's main heading. It takes focus from script only (tabindex -1).
function focusHeading() {
  const h = panel.querySelector('h1');
  if (!h) return;
  h.tabIndex = -1;
  h.focus({ preventScroll: true });
}

// What Escape closes from el: [close, the control that opened it], or null. In order: an open
// definition (from its word or from inside it), the Nuance choices, a fold.
function escapeTarget(el) {
  const box = el.closest('.tx > [id^="tele"]'), word = box && panel.querySelector(`[aria-controls="${box.id}"]`);
  if (word) return [() => tele(word), word];
  if (el.matches('.w[aria-expanded="true"]')) return [() => tele(el), el];
  const nuance = el.closest('.nuance') || document.getElementById(el.getAttribute('aria-controls') || '-');
  const opener = nuance && panel.querySelector(`[aria-controls="${nuance.id}"]`);
  if (opener && !nuance.hidden && nuance.classList.contains('nuance')) return [() => toggleNuance(opener), opener];
  const fold = el.closest('details[open]'), summary = fold?.querySelector(':scope > summary');
  return summary ? [() => { fold.open = false; }, summary] : null;
}

// Escape closes what holds the focus (escapeTarget) and puts the focus on its control; with nothing
// to close there, it leaves the page: home (app.home puts the focus in the search). Not from a
// sheet or a text field (Escape keeps its own meaning there), and not when a menu took it (input.js).
function onEscape(e) {
  if (e.key !== 'Escape' || e.defaultPrevented) return;
  const target = panel.contains(e.target) && escapeTarget(e.target);
  if (target) {
    target[0]();
    target[1].focus();
    return e.preventDefault();
  }
  if (app.path === '#/home' || e.target.closest?.('dialog, textarea, select, input:not([type="checkbox"], [type="radio"], [type="range"])')) return;
  e.preventDefault();
  app.home();
}
