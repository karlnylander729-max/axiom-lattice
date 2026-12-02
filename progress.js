// Progress through the debates and the history of changes, kept in this browser:
// - progress marks on debate names (✓ or "3 of 7"), and the Continue line of the home page;
// - the debates the visitor opened, with the time of the last visit (atlasOpened);
// - the last changes of answers (atlasChanges), and the message when an answer changes
//   the position reached in a debate;
// - why no position fits, when the answers exclude every position of a debate.

const CHANGES_MAX = 20;

// Progress of route r in debate d, counted on every claim the debate asks (including
// claims it shares with other debates), so "complete" means nothing is left to answer:
// {n: answered, m: all}.
// Round 45: an optional claim (optionalClaim) counts in neither.
function debateProgress(r, d) {
  const asked = d.claims.filter(c => !optionalClaim(r, c));
  return { n: asked.filter(c => r.decided(c)).length, m: asked.length };
}

// Round 45: an if-claim whose "if" part the other answers rule out (Route.ifRuledOut), with no answer: optional.
// Its question page says so (panel.js optionalLine), «Next ›» skips it (app.next), and no count waits for it.
const optionalClaim = (r, c) => !r.decided(c) && r.ifRuledOut(c);

// "3 of 5 answered", or "complete".
const debateProgressText = ({ n, m }) => n === m ? 'complete' : `${n} of ${m} answered`;

// The one rule of a finished debate (result page, stepper, debate lists): route r decided every
// claim debate d asks, shared claims too (debateProgress; an undecided answer counts as decided), except
// optional ones (round 45).
const debateFinished = (r, d) => d.claims.every(c => r.decided(c) || optionalClaim(r, c));

// Whether route r has an answer on any claim of debate d (also claims shared with other debates).
const hasAnyAnswer = (r, d) => d.claims.some(c => r.decided(c));

// After a debate's name in a list (field and hub pages, search, chips, Continue): finished, a ✓
// (screen readers: "finished"); started, a quiet "3 of 7"; no answers, nothing.
function progressBadge(r, d) {
  const g = debateProgress(r, d);
  if (!g.n) return '';
  if (g.n === g.m) return ' <span class="badge done"><span aria-hidden="true">✓</span><span class="sr-only">, finished</span></span>';
  return ` <span class="badge count"><span aria-hidden="true">${g.n} of ${g.m}</span><span class="sr-only">, ${debateProgressText(g)}</span></span>`;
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

// The one landing sentence of route r in debate d (round 36), for the result page, comparisons, Class
// view, the thread payoff, My view and the home Continue card:
// - a contradiction in its answers there: "Contains a contradiction";
// - a named position held, or matched with nothing more: "Matches «X»";
// - the same answers with extra unforced rejections (namedMatch, round 20: no change advice):
//   "Closest to «X»: the same answers, except this view also rejects «A»";
// - answers that differ: "Closest to «X» (2 answers differ)", never a match (round 22);
// - open positions: "Consistent with N positions"; no named position in d: the unnamed variant
//   (short: "Unnamed variant (gives up N claims)"), else "No named position".
function landingText(r, d, short = false) {
  if (hasContradiction(r, d)) return 'Contains a contradiction';
  const s = standing(r, d), x = namedMatch(r, d);
  if (s.here?.named) return `Matches ${quoted(positionHead(s.here))}`;
  if (x) return matchText(x);
  if (s.comp.length > 1) return `Consistent with ${positionCount(s.comp)}`;
  if (d.positions.some(p => p.named)) return matchText(nearestPositions(r, d)[0]);
  if (!s.here) return 'No named position';
  return short ? `Unnamed variant (gives up ${countText(s.here.drop.length, 'claim', 'claims')})` : positionHead(s.here);
}

// Whether route r's answers in debate d contain a contradiction: this browser's view with its own
// statements (view.js debateContradictions), another view by its answers alone.
const hasContradiction = (r, d) => typeof route !== 'undefined' && r === route ? debateContradictions(resultViewOf(r), d).length > 0
  : heldContradictions(r).some(k => k.some(x => d.claims.includes(x.c)));

// The extras line under a landing that matches a named position (result.js extrasHTML); else ''.
function landingExtras(r, d) {
  const x = namedMatch(r, d);
  return x ? extrasHTML(x) : '';
}

// After an answer, the count the live region says: "2 of 5 positions (1 of 3 named views) fit the
// answers."; the same count as «Compatible positions». A view with the same answers as a named
// position plus extra rejections (namedMatch) gets its landing (round 36): "0 of 5 positions (0 of 3
// named views) fit the answers. Closest to «X»: the same answers, except this view also rejects «A»."
function fitCountText(r, d, comp) {
  const x = namedMatch(r, d), count = `${positionCount(comp, d.positions)} fit the answers.`;
  return x?.also.length ? `${count} ${matchText(x)}.` : count;
}

// Continue for a returning visitor (one quiet line): the unfinished debate opened last; else the next
// debate after the one opened last (nextDebate, the rule of the result page). Nothing before a debate
// was opened. «Continue: X» for a debate opened before, «Next: X» for one never opened (round 39: it
// can have answers through shared claims). Then a comparison stored in this browser (comparisonRow).
// Finished debates show a ✓ in the debate lists and in My view.
function continueBlock(r) {
  const played = debateSplit(r).played;
  const x = played.find(d => !debateFinished(r, d)) || (played[0] && nextDebate(ATLAS, r, played[0]));
  const word = x && Object.hasOwn(loadOpened(), x.id) ? 'Continue' : 'Next';
  const go = x ? `<div class="quiet-row"><button type="button" class="quiet continue" onclick="app.openDebate('${x.id}')">${word}: ${esc(x.title)}${progressBadge(r, x)}</button></div>` : '';
  return go + comparisonRow();
}

// Home's quiet line under the fields (index.html #homeNote): Continue and a stored comparison for a
// returning visitor. A first visit gets nothing here by design: home has no intro line (the search
// says what to do).
const homeNote = r => continueBlock(r);

// After a reload: "Compare with <name>" for the comparison stored in this browser; '' when there is
// none, or while it is open (the Comparison block of the home page shows it then).
function comparisonRow() {
  const x = !ui.other && storedComparison();
  if (!x) return '';
  const label = 'Compare with ' + inSentence(x.label);
  return `<div class="quiet-row compare-again"><button type="button" class="quiet" onclick="app.reopenComparison()">${esc(label)} ›</button></div>`;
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

// The named position route r holds or matches in debate d (namedMatch: with extra rejections), or
// null: {p, text: its name in quotes (else ''), also: the tail of a landing with extra rejections
// (matchTail: "the same answers, except this view also rejects «A»"; else '')}.
function placeWord(r, d) {
  const here = standing(r, d).here, x = namedMatch(r, d);
  if (x) return { p: x.p, text: matchName(x), also: matchTail(x) };
  return here?.named ? { p: here, text: quoted(positionLabel(ATLAS, here)), also: '' } : { p: null, text: '', also: '' };
}

// The debates where the answers came to match a named position, or stopped matching one:
// [{d, from, to, also, done}], from and to a named position's quoted name or '' (placeWord); also:
// the extra rejections of the new match; done of of: the claims of d answered of those it asks (debateProgress).
function debateShifts(r, changes) {
  const old = routeBefore(r, changes), ids = new Set(changes.map(([c]) => c));
  return ATLAS.debates.filter(d => d.claims.some(c => ids.has(c))).map(d => {
    const a = placeWord(old, d), b = placeWord(r, d), g = debateProgress(r, d);
    return a.p === b.p || a.text === b.text ? null : { d, from: a.text, to: b.text, also: b.also, done: g.n, of: g.m };
  }).filter(Boolean);
}

// The wording follows progress. Debate fully answered: "These answers now match «Name» in
// «debate»." (with extra rejections: "These answers now come closest to «Name» in «debate»: the
// same answers, except this view also rejects «A».") or "These answers no longer match a named position in «debate»." Not yet: "«Name» is
// the only named position still open in «debate» (2 of 6 answered)." or "«Name» is no longer the
// only named position open in «debate» (2 of 6 answered)."
function shiftSentence(x) {
  const n = x.of, where = quoted(x.d.title);
  if (x.done === n && x.to && x.also) return `These answers now come closest to ${x.to} in ${where}: ${x.also}.`;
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
  const list = near[0]?.p.named && near[0].diff.length === 1 && !near[0].denies.length ? near.filter(x => x.diff.length === 1).map(x => ({ c: x.diff[0], p: x.p })) : [];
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
  // While a debate is answered, changes in other debates wait for its result page (laterShifts), and
  // a change in the debate itself shows only once it is fully answered (the result page): a notice
  // such as "«X» is the only named position still open…" does not interrupt the questions (round 31).
  afterChange(changes) {
    logChanges(route, changes);
    forgetUndo();
    const answering = ui.pending?.answering, shifts = debateShifts(route, changes);
    const later = answering ? shifts.filter(x => x.d !== ui.debate) : [];
    const unfinished = x => answering && x.d === ui.debate && x.done < x.of;
    later.forEach(app.holdShift);
    // Less is more: the debate's own result page shows its landing, so its change is said, not shown.
    const own = x => answering && x.d === ui.debate && !unfinished(x);
    ui.shift = shifts.filter(x => !later.includes(x) && !unfinished(x) && !own(x)).map(shiftSentence).join(' ') || null;
    ui.shiftQuiet = shifts.filter(own).map(shiftSentence).join(' ') || null;
  },

  // Keeps a change in another debate for the result page: the first "from", the latest "to".
  holdShift(x) {
    const held = ui.laterShifts || (ui.laterShifts = {});
    held[x.d.id] = { ...x, from: held[x.d.id]?.from ?? x.from };
  },

  // The block of a position change for the page now shown; the text waits for withShift.
  shiftBlock() {
    const text = ui.shift;
    ui.shiftSaid = [text, ui.shiftQuiet].filter(Boolean).join(' ') || null;
    ui.shift = ui.shiftQuiet = null;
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
