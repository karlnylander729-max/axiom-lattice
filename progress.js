// Progress through the debates and the history of changes, kept in this browser:
// - progress badges "n/m" on debate chips, and the Continue block of the home page;
// - the debates the visitor opened, with the time of the last visit (atlasOpened);
// - the last changes of answers (atlasChanges), and the message when an answer changes
//   the position reached in a debate;
// - why no position fits, when the answers exclude every position of a debate.

const CHANGES_MAX = 20;

// Progress of route r in debate d, counted on every claim the debate asks (including
// claims it shares with other debates), so "complete" means nothing is left to answer:
// {n: answered, m: all}.
function debateProgress(r, d) {
  return { n: d.claims.filter(c => r.decided(c)).length, m: d.claims.length };
}

// "3 of 5 answered", or "complete".
const debateProgressText = ({ n, m }) => n === m ? 'complete' : `${n} of ${m} answered`;

// A badge "n/m" after a debate's name, when some of its claims have answers; the words for screen readers.
function progressBadge(r, d) {
  const g = debateProgress(r, d);
  if (!g.n) return '';
  return ` <span class="badge${g.n === g.m ? ' full' : ''}"><span aria-hidden="true">${g.n}/${g.m}</span><span class="sr-only">, ${debateProgressText(g)}</span></span>`;
}

// A big question's badge "n/m" over the distinct claims of its debates (claims): its title and
// screen-reader words say "distinct claims", as debates share claims. '' without answers.
function hubBadge(r, claims) {
  const g = debateProgress(r, { claims }), words = `${g.n} of ${g.m} distinct claims answered`;
  if (!g.n) return '';
  return ` <span class="badge${g.n === g.m ? ' full' : ''}" title="${words}"><span aria-hidden="true">${g.n}/${g.m}</span><span class="sr-only">, ${words}</span></span>`;
}

// A chip that opens debate d, with its progress badge.
const debateChip = (r, d) => `<button type="button" class="chip" data-debate="${d.id}" onclick="app.openDebate('${d.id}')">${esc(d.title)}${progressBadge(r, d)}</button>`;

// ---- The debates the visitor opened ----

// {debate id: time of the last visit} (app.openDebate). The first load takes the older record of
// touched debates (atlasTouched) as its start.
function loadOpened() {
  try { return JSON.parse(localStorage.atlasOpened || localStorage.atlasTouched || '{}') || {}; } catch (e) { return {}; }
}

function markOpened(id) {
  localStorage.atlasOpened = JSON.stringify({ ...loadOpened(), [id]: Date.now() });
}

// After a view replaces this browser's view: the debates in which it answered claims of the debate's own.
function openedFromAnswers(r) {
  const now = Date.now();
  localStorage.atlasOpened = JSON.stringify(Object.fromEntries(homeAnswered(r).map(d => [d.id, now])));
}

// The debates in which route r answered claims of the debate's own (home claims).
const homeAnswered = r => ATLAS.debates.filter(d => d.claims.some(c => ATLAS.claims[c].home === d.id && r.decided(c)));

// The debates with answers, split: played (opened by the visitor; for a view from a link, the debates
// in which it answered claims of their own) and spillover (answers only through claims shared with
// other debates). mine: route r is this browser's view. {played, spill}, most recent visit first.
function debateSplit(r, mine = true) {
  const t = mine ? loadOpened() : {}, own = new Set(homeAnswered(r).map(d => d.id));
  const answered = ATLAS.debates.filter(d => debateProgress(r, d).n)
    .sort((x, y) => (t[y.id] || 0) - (t[x.id] || 0) || x.title.localeCompare(y.title));
  const played = d => mine ? Object.hasOwn(t, d.id) : own.has(d.id);
  return { played: answered.filter(played), spill: answered.filter(d => !played(d)) };
}

// Where route r lands in debate d: a named position's base name, an unnamed position's "Unnamed variant:
// gives up «A»; «B»" (short: "Unnamed variant (gives up N claims)", for lists that only point the
// way), "Consistent with N positions", or "Closest to: X (N answers differ)".
function landingText(r, d, short = false) {
  const s = standing(r, d);
  if (s.here && short && !s.here.named) return `Unnamed variant (gives up ${countText(s.here.drop.length, 'claim', 'claims')})`;
  if (s.here) return positionHead(s.here);
  if (s.comp.length) return `Consistent with ${positionCount(s.comp)}`;
  const near = nearestPositions(r, d)[0];
  return near ? matchText(near) : 'No position fits';
}

// The extras line under a landing that matches a named position (result.js extrasHTML); else ''.
function landingExtras(r, d) {
  const s = standing(r, d), near = !s.here && !s.comp.length && d.claims.some(c => r.decided(c)) ? closestPosition(r, d) : null;
  return near && !near.diff.length ? extrasHTML(near) : '';
}

// The Continue block: a comparison stored in this browser (comparisonRow); the debates the visitor
// opened, the unfinished first ("n of m answered", Resume), then the finished ones ("Done:
// <position>"), each by last visit; then the next debate after the one opened last (nextRow).
function continueBlock(r) {
  const played = debateSplit(r).played, done = d => debateProgress(r, d).n === debateProgress(r, d).m;
  const list = [...played.filter(d => !done(d)), ...played.filter(done)], compared = comparisonRow();
  if (!list.length && !compared) return '';
  const item = d => done(d) ? continueRow(d, `Done: ${landingText(r, d, true)}`, 'Open')
    : continueRow(d, debateProgressText(debateProgress(r, d)), 'Resume');
  return section('Continue', compared + list.slice(0, 6).map(item).join('') + moreFold(list.slice(6), item) + nextRow(r, played));
}

// After a reload: "Compare with <name>" for the comparison stored in this browser; '' when there is
// none, or while it is open (the Comparison block of the home page shows it then).
function comparisonRow() {
  const x = !ui.other && storedComparison();
  if (!x) return '';
  const label = 'Compare with ' + inSentence(x.label);
  return `<div class="row continue compare-again"><span>${esc(label)}</span>
  <button type="button" onclick="app.reopenComparison()" aria-label="${esc(label)}">Open</button></div>`;
}

// One row of the Continue block: the title, a short state, and a button that opens the debate.
// The state is plain text (no term buttons in a small line).
const continueRow = (d, state, verb) => `<div class="row continue"><span>${esc(d.title)} <span class="muted state">${esc(state)}</span></span>
  <button type="button" onclick="app.openDebate('${d.id}')" aria-label="${esc(verb + ': ' + d.title)}">${verb}</button></div>`;

// The next debate after the one opened last (result.js nextDebate, the rule of the result page).
function nextRow(r, played) {
  const x = played.length ? nextDebate(ATLAS, r, played[0]) : null;
  return x ? continueRow(x, `Next after ${quoted(played[0].title)}`, 'Start') : '';
}

// «Start here» with the suggested first debate, until there is any answer.
function startButton(r) {
  if (Object.keys(r.p).length) return '';
  const first = ATLAS.debates.find(d => d.id === FIRST_DEBATE);
  return `<div class="btns"><button class="acc" onclick="app.openDebate('${first.id}')">Start here: ${esc(first.title)}</button></div>`;
}

// ---- Changes of answers ----

const loadChanges = () => { try { const x = JSON.parse(localStorage.atlasChanges || '[]'); return Array.isArray(x) ? x : []; } catch (e) { return []; } };

// An answer of route r on claim c as set() takes it (DROP, a credence, or undefined) in words.
const valueWord = (v, c) => v === undefined ? 'no answer' : v === DROP ? dropWord(c) : credText(v);

// Records changes [[claim, old value]] of route r: the newest first, at most CHANGES_MAX.
function logChanges(r, changes) {
  const at = new Date().toISOString().slice(0, 10);
  const items = changes.map(([c, old]) => ({ c, from: valueWord(old, c), to: valueWord(r.answerOf(c), c), at }))
    .filter(x => x.from !== x.to).reverse();
  localStorage.atlasChanges = JSON.stringify([...items, ...loadChanges()].slice(0, CHANGES_MAX));
}

function changesBlock() {
  const list = loadChanges().filter(x => Object.hasOwn(ATLAS.claims, x.c));
  return section('Recent changes', list.length ? `<ul class="changes">${list.map(x => `<li>${pageLink(`#/claim/${x.c}`, `app.showClaim('${x.c}')`, esc(claimText(x.c)))}
    <span class="muted">${esc(x.from)} → ${esc(x.to)} · ${esc(x.at)}</span></li>`).join('')}</ul>` : '<div class="muted">No changes yet.</div>');
}

// ---- A change of position ----

// Route r as it was before changes [[claim, old value]].
function routeBefore(r, changes) {
  const old = new Route(ATLAS);
  old.p = { ...r.p };
  old.drops = new Set(r.drops);
  for (const [c, v] of [...changes].reverse()) old.restore(c, v);
  old.recompute();
  return old;
}

// Where route r stands in debate d: the position it holds (or null) and, for a named one, its
// name in quotes (else '').
function placeWord(r, d) {
  const here = standing(r, d).here;
  return { here, text: here?.named ? quoted(positionLabel(ATLAS, here)) : '' };
}

// The debates where the answers came to match a named position, or stopped matching one:
// [{d, from, to, done}], from and to a named position's quoted name or '' (placeWord); done: the
// number of d's claims answered.
function debateShifts(r, changes) {
  const old = routeBefore(r, changes), ids = new Set(changes.map(([c]) => c));
  return ATLAS.debates.filter(d => d.claims.some(c => ids.has(c))).map(d => {
    const a = placeWord(old, d), b = placeWord(r, d), done = d.claims.filter(c => r.decided(c)).length;
    return a.here === b.here || a.text === b.text ? null : { d, from: a.text, to: b.text, done };
  }).filter(Boolean);
}

// The wording follows progress. Debate fully answered: "These answers now match «Name» in
// «debate»." or "These answers no longer match a named position in «debate»." Not yet: "«Name» is
// the only named position still open in «debate» (2 of 6 answered)." or "«Name» is no longer the
// only named position open in «debate» (2 of 6 answered)."
function shiftSentence(x) {
  const n = x.d.claims.length, where = quoted(x.d.title);
  if (x.done === n) return x.to ? `These answers now match ${x.to} in ${where}.` : `These answers no longer match a named position in ${where}.`;
  const count = `(${x.done} of ${n} answered)`;
  return x.to ? `${x.to} is the only named position still open in ${where} ${count}.`
    : `${x.from} is no longer the only named position open in ${where} ${count}.`;
}

const positionShifts = (r, changes) => debateShifts(r, changes).map(shiftSentence).join(' ');

// ---- When the answers exclude every position ----

// "A or B": the items joined with commas and a last "or".
const orText = items => items.length > 1 ? `${items.slice(0, -1).join(', ')} or ${items[items.length - 1]}` : items.join('');

// The named positions one answer away from route r in d, by the one matching rule (result.js
// positionDiff, nearestPositions): [{c, p}], c the answer that differs. Empty when the nearest
// named positions differ on more answers, or on none. Versions of one name with the same answer: once.
function landingChanges(r, d) {
  const near = nearestPositions(r, d);
  const list = near[0]?.p.named && near[0].diff.length === 1 ? near.map(x => ({ c: x.diff[0], p: x.p })) : [];
  return list.filter((x, i) => list.findIndex(y => y.c === x.c && y.p.name === x.p.name) === i);
}

const ZERO_HEAD = 'These answers match no named position.';

// "These answers match no named position. The closest named positions differ from this view on one
// answer: «A» (to reach «Name») or «B» (…)." Informational, never advice to change a view.
// item(x): the claim as text or a button. No claim listed when no named position is one answer away.
function zeroText(r, d, extra, item) {
  const list = landingChanges(r, d);
  if (!list.length) return ZERO_HEAD;
  return `${ZERO_HEAD} The closest named ${list.length === 1 ? 'position differs' : 'positions differ'} from this view on one answer: ${orText(list.map(x => `${item(x)} (to reach ${esc(quoted(positionHead(x.p)))})`))}.`;
}

const zeroPositionsText = (r, d, extra) => plain(zeroText(r, d, extra, x => quoted(claimShort(x.c))));

// The same text; each claim is a button that opens it (the claim card, to change the answer).
// A view that matches a named position with extra unforced rejections gets the match (matchText)
// instead: no change is needed.
function zeroPositionsBlock(r, d, extra) {
  const near = closestPosition(r, d);
  if (near && !near.diff.length) return `<div class="def zero match">${prose(matchText(near))}.${extrasHTML(near)}</div>`;
  const open = x => `<button type="button" class="linklike" onclick="app.showClaim('${x.c}')" aria-label="${esc('Open the claim: ' + claimText(x.c))}">${esc(quoted(claimShort(x.c)))}</button>`;
  return `<div class="alert soft zero">${zeroText(r, d, extra, open)}</div>`;
}

// ---- Controller ----

Object.assign(app, {
  // After changes [[claim, old value]] that hold: the log, the end of
  // Undo, and the message when a debate's position changed (shown and said with the next page).
  // While a debate is answered, changes in other debates wait for its result page (laterShifts).
  afterChange(changes) {
    logChanges(route, changes);
    forgetUndo();
    const shifts = debateShifts(route, changes), later = ui.pending?.answering ? shifts.filter(x => x.d !== ui.debate) : [];
    later.forEach(app.holdShift);
    ui.shift = shifts.filter(x => !later.includes(x)).map(shiftSentence).join(' ') || null;
  },

  // Keeps a change in another debate for the result page: the first "from", the latest "to".
  holdShift(x) {
    const held = ui.laterShifts || (ui.laterShifts = {});
    held[x.d.id] = { ...x, from: held[x.d.id]?.from ?? x.from };
  },

  // The block of a position change for the page now shown; the text waits for withShift.
  shiftBlock() {
    const text = ui.shift;
    ui.shift = null;
    ui.shiftSaid = text;
    return text ? `<div class="alert soft shift">${esc(text)}</div>` : '';
  },

  // text, after the position change just shown (said once).
  // A lead (ui.lead, «Clash resolved.») comes first; it is then said (app.clashClosed sees it gone).
  withShift(text) {
    const said = [ui.lead, ui.shiftSaid].filter(Boolean).join(' ');
    ui.shiftSaid = ui.lead = null;
    return said ? `${said} ${text}` : text;
  },

  // From My view's «Change answer»: a new answer, checked for coherence; then My view again.
  quickAnswer(c, p) {
    app.begin(c, 'Back to my view', () => app.openView(), () => {
      app.openView();
      announce(app.withShift(`Answered: ${answerWord(route, c)}.`));
    });
    app.change(c, p);
  },
});
