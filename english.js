// The controlled-English layer (en.js, written by cnl/site_export.py). It loads the first
// time a fold that needs it opens, so the first page load does not grow. A fold body holds
// placeholders: data-en="<claim id>" (the claim's sentence and formula) and
// data-en-k="<ids joined by |>" (what an atlas conflict needs in the controlled English).
let EN_STATE = null; // null, 'loading' or 'ready'
const EN_WAITING = [];

function loadEnglish(then) {
  if (EN_STATE === 'ready') return then();
  EN_WAITING.push(then);
  if (EN_STATE === 'loading') return;
  EN_STATE = 'loading';
  const s = document.createElement('script');
  s.src = 'en.js';
  s.onload = () => { EN_STATE = 'ready'; EN_WAITING.splice(0).forEach(f => f()); };
  s.onerror = () => { EN_STATE = null; EN_WAITING.length = 0; };
  document.head.appendChild(s);
}

const englishSlot = c => `<div class="en small" data-en="${esc(c)}"></div>`;
const englishNeedsSlot = ids => `<div class="en small" data-en-k="${esc(ids.slice().sort().join('|'))}"></div>`;

// A claim: its controlled-English sentence and the formula it compiles to; or, when the
// grammar cannot state it yet, a note that says so.
function englishHTML(c) {
  const row = ATLAS_EN.claims[c];
  if (row) return `<div>In controlled English: ${esc(row[0])}</div><div class="muted">Compiles to: <code>${esc(row[1])}</code></div>`;
  const home = ATLAS.claims[c]?.home;
  return ATLAS_EN.debates[home]?.unsupported?.[c] ? '<div class="muted">The controlled English cannot state this claim yet.</div>' : '';
}

// An atlas conflict: the logic (pack names) and the unstated premises (sentences) it needs, once the claims are
// written in the controlled English. Empty when it needs nothing beyond its claims.
function englishNeedsHTML(key) {
  const need = ATLAS_EN.needs[key];
  if (!need || !need.length) return '';
  const line = n => ATLAS_EN.packs[n] ? `${esc(ATLAS_EN.packs[n])} (logic: ${esc(n)})` : `${esc(n)} (unstated premise)`;
  return `<div>Written in the controlled English, this clash also needs:</div><ul>${need.map(n => `<li>${line(n)}</li>`).join('')}</ul>`;
}

function fillEnglish(root) {
  root.querySelectorAll('[data-en]').forEach(el => { el.innerHTML = englishHTML(el.dataset.en); });
  root.querySelectorAll('[data-en-k]').forEach(el => { el.innerHTML = englishNeedsHTML(el.dataset.enK); });
}

// A fold that opens with placeholders inside loads the layer, then fills them.
document.addEventListener('toggle', e => {
  const d = e.target;
  if (d.open && d.querySelector?.('[data-en], [data-en-k]')) loadEnglish(() => fillEnglish(d));
}, true);
