// End-of-debate view and the claim card.
// Order (the owner, 2026-11-26): what is accepted and what follows come first;
// the position's name and its neighbours go at the bottom.

function adjacent(d, here) {
  const only = (a, b) => a.drop.filter(x => !b.drop.includes(x));
  const dist = p => only(p, here).length + only(here, p).length;
  return d.positions.filter(p => p !== here).sort((a, b) => dist(a) - dist(b)).slice(0, 4)
    .map(p => ({ p, rejects: only(p, here), accepts: only(here, p) }));
}

// Claims go by their short handles once shown on the page (claimMention).
function adjacentRows(atlas, list) {
  return list.map(x => `<div class="def">${positionHTML(atlas, x.p)}
    ${x.rejects.map(c => row('○', 'r', claimMention(c))).join('')}
    ${x.accepts.map(c => row('●', 'a', claimMention(c))).join('')}</div>`).join('');
}

// A section of the result page folded closed: its heading, then the fold with a plain summary
// (a heading inside a summary is hidden from some screen readers).
const foldedSection = (title, body, label) => body
  ? `<h2 class="k">${title}</h2><details class="folded"><summary>${label}</summary>${body}</details>` : '';

// A position held, as the landing: its name (base name, its version small) and its one-line summary;
// its sources and what it gives up are under «All answers and details» (positionMore).
const positionNameHTML = (atlas, p) => p.named
  ? `<div class="pos-big"><span class="pos-name">${prose(baseName(p))}</span>${versionTag(p)}${p.plain ? `<span class="pos-plain">${prose(p.plain)}</span>` : ''}</div>`
  : `<div class="pos-big">${positionHTML(atlas, p)}</div>`;

// The rest of a named position held: side claims, sources, what it gives up; '' for others.
const positionMore = p => p?.named ? `<div class="pos-more">${positionBody({ ...p, plain: '' })}</div>` : '';

// Under the position in the lead card: the own-statements toggle, then what goes with the
// position: its adjacent positions (folded), the open positions, or the single changes of answer
// that reach a named position (zeroPositionsBlock) and, far from all, the nearest named positions.
// Under a close named position nothing more: its headline and its fold already say how it differs.
function positionExtras(atlas, route, d) {
  const extra = ownExtra(route, d), s = standing(route, d, extra), toggle = countOwnBlock(extra);
  if (s.here) return toggle + foldedSection('Adjacent positions', adjacentRows(atlas, adjacent(d, s.here)), 'Show the adjacent positions');
  if (!d.claims.some(c => route.decided(c))) return toggle + compatibleRows(route, d, s.comp);
  if (s.comp.length) return toggle + positionRows(s.comp);
  if (closestPosition(route, d)) return toggle;
  return toggle + noPositionText(route, d, extra);
}

// Why no named position fits, in plain words (the zero block says "no named position" once), and
// the closest named positions with the answers that differ.
function noPositionText(route, d, extra) {
  const fits = d.positions.some(p => !p.drop.some(x => route.accepted.has(x)));
  const why = fits ? 'These answers reject more than consistency forces. Each named position gives up only what its accepted claims force it to give up.'
    : 'The accepted claims cannot all be true together, and each named position is consistent.';
  return `${zeroPositionsBlock(route, d, extra)}<div class="muted">${why} The closest named positions:</div>${nearestRows(route, d)}`;
}

// The view's answer on c as a verb: "accepts", "leans against", "does not accept" (a dropped principle).
function answerVerb(route, c) {
  if (route.dropped(c)) return 'does not accept';
  const p = route.p[c];
  return p > 0.8 ? 'accepts' : p > 0.5 ? 'leans towards' : p === 0.5 ? 'is undecided on' : p >= 0.2 ? 'leans against' : 'rejects';
}

// The claims some named position of d gives up (its cores, also lines and what its holders also
// reject: the claims named views are about), cached per debate.
const NAMED_CLAIMS = new Map();
function namedClaims(d) {
  if (!NAMED_CLAIMS.has(d)) NAMED_CLAIMS.set(d, new Set(d.positions.filter(p => p.named).flatMap(p => p.drop)));
  return NAMED_CLAIMS.get(d);
}

// The named core of position p in d (2026-12-03): what p gives up, and the claims it keeps that some
// named view of d is about (namedClaims) and that no version of p's own view (the same name) gives up.
// A claim the versions of one view differ on is no part of what the name says (Phelps keeps
// self-ownership, and a version of his view rejects it): p keeps it only by consistency, so p does not
// hold it, it only does not rule it out. Without named positions in d, every claim.
function namedCore(d, p) {
  const about = namedClaims(d), versions = d.positions.filter(q => q.named && q.name === p.name);
  if (!about.size) return new Set(d.claims);
  return new Set(d.claims.filter(c => p.drop.includes(c) || about.has(c) && !versions.some(q => q.drop.includes(c))));
}

// The one matching rule between a view and a position p of d: {p, core, diff, denies, also, open}.
// diff: the answers that differ: the view accepts a claim p gives up, or says that a claim of p's named
// core (namedCore) is false (a material rejection). also: the claims p keeps that the view rejects as
// principles (Reject on a non-literal claim, Route.asPrinciple): they assert nothing, so the view is p
// minus them; and (2026-12-03) the claims p keeps only by consistency that the view says are false: p
// does not hold them, so they are no answer that differs. open: claims of p's named core that the view
// leaves undecided, idle if-claims left out (Route.ifRuledOut: their "if" part is ruled out).
// Positions are maximal consistent sets, so a view that also drops an unforced principle is p "and also
// rejects …", not a different position.
// Round 44: a view that accepts nothing p gives up and denies at most 2 claims p holds (it rejects
// more than its accepted claims force: the meritocrat who also rejects QUALBASES read «No listed
// position fits») has those denials in also and in denies, not in diff. A denial still keeps the view
// from a match (round 20): its head is «Closest to», its tail «…, which the position holds».
// Round 45: an accepted if-claim whose "if" part this view rules out (crux.js weighs, for this view alone) is no
// answer that differs (an idle one rejected is already in also: Route.asPrinciple, so never in diff).
function positionDiff(route, d, p) {
  const core = namedCore(d, p), keeps = d.claims.filter(c => !p.drop.includes(c)), firm = c => route.decided(c) && route.p[c] !== 0.5;
  const accepts = d.claims.filter(c => firm(c) && route.accepted.has(c) && p.drop.includes(c) && weighs([route], c));
  const said = keeps.filter(c => route.rejected.has(c) && !route.asPrinciple(c)), denies = said.filter(c => core.has(c));
  const also = [...keeps.filter(c => route.rejected.has(c) && route.asPrinciple(c)), ...said.filter(c => !core.has(c))];
  const open = keeps.filter(c => core.has(c) && route.p[c] === 0.5 && !route.ifRuledOut(c));
  const extra = !accepts.length && denies.length <= MAX_DENIES;
  return extra ? { p, core, diff: [], denies, also: [...also, ...denies], open } : { p, core, diff: [...accepts, ...denies], denies: [], also, open };
}

// At most this many denials make a view near a position (closestPosition: at most 2 answers differ).
const MAX_DENIES = 2;

// The answers that differ from x's position in all: the answers in diff and the near denials.
const offCount = x => x.diff.length + x.denies.length;

// The named positions of d nearest to the answers (all positions when none is named), by the
// matching rule (positionDiff): fewest answers that differ (offCount: on named-core claims only, so a
// position that agrees on what its name is about beats one that does not, 2026-12-03), then fewest
// other extra rejections and open claims. On a tie, positions that keep fewer claims the view rejects
// outright (below 20%) come first, then those that give up what the view rejects, then shorter drop
// sets. [{p, diff, also, open, fits, matches, sameAlso, sameGap}], at most 3; on a match (no answer
// differs), matches: the positions that match as closely (a view with few answers fits several), fits:
// their number, sameAlso: whether they all leave the view the same extra rejections.
// 2026-12-03 (C1): a position with no answer that differs and as many differences (gapCount) as the first
// is as close, also when the first differs only by a principle rejected and it by a denial (Friedman:
// the poverty view and the state-pays view) and it gives up no accepted claim, not even an idle if-claim
// (round 20: Lewis is not as close to classical compatibilism); sameGap: all have as many differences.
function nearestPositions(route, d) {
  const kept = x => x.denies.length + x.diff.filter(c => route.rejected.has(c)).length, more = x => x.also.length + x.open.length;
  const rest = x => more(x) - x.denies.length, outright = x => d.claims.filter(c => !x.p.drop.includes(c) && route.p[c] < 0.2 && !route.dropped(c)).length;
  const named = d.positions.filter(p => p.named), pool = named.length ? named : d.positions;
  const list = pool.map(p => positionDiff(route, d, p))
    .sort((x, y) => offCount(x) - offCount(y) || rest(x) - rest(y) || outright(x) - outright(y) || kept(x) - kept(y) || x.p.drop.length - y.p.drop.length);
  const top = list[0], same = x => offCount(x) === offCount(top) && more(x) === more(top), equal = x => gapCount(top) > 0 && gapCount(x) === gapCount(top) && !x.p.drop.some(c => route.accepted.has(c));
  const fit = list.filter(x => !x.diff.length && (same(x) || !top.diff.length && equal(x))), matches = fit.map(x => x.p);
  const sameAlso = fit.every(x => x.also.join() === fit[0].also.join()), sameGap = fit.every(x => gapCount(x) === gapCount(top));
  return list.filter(x => offCount(x) === offCount(top)).slice(0, 3).map(x => ({ ...x, fits: matches.length, matches, sameAlso, sameGap }));
}

// The differences of a view from a position (positionDiff x), as the fold under the headline counts them:
// the answers that differ, the rejected claims of its named core, the claims of its named core left open.
const gapCount = x => x.diff.length + x.also.filter(c => x.core.has(c)).length + x.open.length;

// The note shown once per page where a nearest named position or an unnamed one stands for a view.
const UNNAMED_NOTE = 'Named positions are only the views that have a common name; an unnamed position can be just as reasonable.';
const unnamedNote = show => show ? `<div class="muted small unnamed-note">${UNNAMED_NOTE}</div>` : '';

// On a debate's own pages the unnamed note gives way to this one when no position at all (named or not)
// keeps every accepted claim (round 44: before, any view off the named positions read it, also one that
// only rejects more than a position needs; the positions are every maximal consistent set, so the list
// is complete). A view off the named positions that some position covers gets no note here: the
// no-match sentence and the closest positions say how it differs.
const NONE_FIT_NOTE = 'No listed position fits these answers: no position keeps all the accepted claims.';
const noneKeeps = (r, d) => !d.positions.some(p => !p.drop.some(c => r.accepted.has(c)));
const debateNote = (r, d) => offNamed(r, d) && noneKeeps(r, d) ? `<div class="muted small unnamed-note">${NONE_FIT_NOTE}</div>` : '';

// True when route r has answers in d but holds no named position there, no positions stay open, and
// no named position matches (the view is unnamed, or only "closest"): the page then shows a nearest
// named position or an unnamed one (debates without names: false).
function offNamed(r, d) {
  const s = standing(r, d);
  return d.positions.some(p => p.named) && d.claims.some(c => r.decided(c)) && !s.here?.named && !s.comp.length
    && nearestPositions(r, d)[0].diff.length > 0;
}

// The nearest named position when it is close: at most 2 answers differ, or no other is as near.
// {p, diff} or null (the view is far from every named position).
function closestPosition(route, d) {
  const list = nearestPositions(route, d);
  return list[0] && (offCount(list[0]) <= 2 || list.length === 1) ? list[0] : null;
}

// "(1 answer differs)", "(2 answers differ)"; '' when none does.
const differText = x => x.diff.length ? `(${countText(x.diff.length, 'answer differs', 'answers differ')})` : '';

// With extra rejections too (round 38: two views both "1 answer differs" yet far apart): "(1 key
// answer differs; 2 more rejected)", so the count does not look like the whole difference.
const keyDifferText = x => `(${countText(x.diff.length, 'key answer differs', 'key answers differ')}; ${x.also.length} more rejected)`;

// Each list labelled: " Differs on: «A»; «B». Also rejects: «C». Leaves open: «D»." (the claims
// that differ, then the extras); '' when there is nothing. Claims by claimShort: never cut.
const extrasText = x => [['Differs on', x.diff], ['Also rejects', x.also], ['Leaves open', x.open]].filter(([, cs]) => cs.length)
  .map(([head, cs]) => ` ${head}: ${cs.map(c => quoted(claimShort(c))).join('; ')}.`).join('');

// "Agent-causal libertarianism (1 answer differs). Differs on: «A»." with any extras (extrasText).
const nearestText = (route, x) => `${positionLabel(ATLAS, x.p)} ${differText(x)}`.trim() + (x.diff.length ? '.' : '') + extrasText(x);

// The one headline of a view against a named position x (positionDiff), base name only (round 36):
// "Matches «Name»" when no answer differs and the view rejects nothing more (several equal matches:
// matchesText); "Closest to «Name»" when it also rejects principles the position keeps (no answer
// differs, round 20: no change advice); "Consistent with «Name»" when it only leaves claims of the
// position's named core undecided (2026-12-03: the match is not the view's own); else "Closest to
// «Name» (N answers differ)".
// Several views as close with extra rejections and no shared part (C1): "Equally close to «A» and «B»".
function matchHead(x) {
  if (x.diff.length) return `Closest to ${quoted(positionHead(x.p))} ${x.also.length ? keyDifferText(x) : differText(x)}`;
  if (x.also.length && x.fits > 1 && namesOnly(x.matches)) return `Equally close to ${tieHeads(x.matches).length > 3 ? matchesText(x.matches) : andText(tieHeads(x.matches))}`;
  return `${x.also.length ? 'Closest to' : x.open.length ? 'Consistent with' : 'Matches'} ${matchName(x)}`;
}

// Claims by their short handles: "«A»", "«A» and «B»"; past two, their number ("3 claims").
const handlesText = cs => cs.length > 2 ? countText(cs.length, 'claim', 'claims') : cs.map(c => quoted(claimHandle(c))).join(' and ');

// After a "Closest to" head with no answer that differs: "the same answers, except this view also
// rejects «A»" (the short handle, claimHandle: the full claim is in the fold; past two claims, their
// number; several equal matches with other extras: none is named); '' otherwise. Round 44: when the view
// says a kept claim is false (denies), not "the same answers" but "this view also rejects «A», which the
// position holds" (round 20: a denial is no form of the position).
// 2026-12-03: with no extra rejection, the claims of the named core left undecided: "this view is undecided
// on «A»"; «which the position holds» only for claims of its named core («; the position holds «B»» when
// some rejected claims are kept only by consistency).
function matchTail(x) {
  if (x.diff.length) return '';
  if (!x.also.length) return x.open.length ? `this view is undecided on ${handlesText(x.open)}` : '';
  const several = x.fits > 1 && !x.sameAlso, n = x.also.length;
  if (several && x.sameGap && gapCount(x)) return `this view differs from each of them on ${countText(gapCount(x), 'claim', 'claims')}`;
  const what = n > 2 ? countText(n, 'more claim', 'more claims') : x.also.map(c => quoted(claimHandle(c))).join(' and ');
  if (!x.denies.length) return `the same answers, except this view also rejects ${several ? 'more claims than they do' : what}`;
  const holds = x.fits > 1 ? 'they hold' : 'the position holds', held = x.also.filter(c => x.core.has(c));
  if (several) return `this view also rejects claims that ${holds}`;
  return held.length === n ? `this view also rejects ${what}, which ${holds}` : `this view also rejects ${what}; ${holds} ${handlesText(held)}`;
}

// The one landing sentence against x: the head, then the tail after a colon. Its extra open claims
// go on a second line (extrasLine).
const matchText = x => matchHead(x) + (matchTail(x) ? ': ' + matchTail(x) : '');

// The position(s) a match names: «Name», or several equal matches (matchesText).
const matchName = x => x.fits > 1 ? matchesText(x.matches) : quoted(positionHead(x.p));

// The one landing of route r in debate d when it is a match (round 35): r holds no named position of
// d, no positions stay open, and the nearest named position differs on no answer (positionDiff). That
// position {p, diff, also, open, fits, matches}, else null. Banners, live regions, the result page,
// Class view and comparisons all use it, so none says "no longer match" where another says "Matches".
function namedMatch(r, d) {
  const s = standing(r, d);
  if (s.here?.named || s.comp.length > 1 || !d.positions.some(p => p.named) || !d.claims.some(c => r.decided(c))) return null;
  const x = nearestPositions(r, d)[0];
  return x.diff.length ? null : x;
}

// A position in a headline: a named one by its base name, an unnamed one by what it gives up.
const positionHead = p => p.named ? baseName(p) : positionLabel(ATLAS, p);

// The short second line under a headline, one sentence: "This view leaves 1 claim open."; '' when
// there is none, or when the headline's tail already says it (matchTail: "this view is undecided on «A»").
// Extra rejections are in the headline's tail (matchTail) and its fold (closestHTML).
function extrasLine(x) {
  return x.open.length && (x.diff.length || x.also.length) ? `This view leaves ${countText(x.open.length, 'claim', 'claims')} open.` : '';
}

// The second line as a toggle: the claims behind it (claimShort, never cut). '' when there is none.
function extrasHTML(x) {
  if (!extrasLine(x)) return '';
  const items = (head, cs) => cs.length ? `<div>${head}: ${cs.map(c => prose(quoted(claimShort(c)))).join('; ')}</div>` : '';
  return `<details class="extras small muted"><summary>${esc(extrasLine(x))} <span class="show">(show)</span></summary>${items('Leaves open', x.open)}</details>`;
}

// Several positions that match as closely, with no arbitrary first: their shared part first when
// their names share one ("2 named positions that share «C»: «A» or «B»"; one name: "4 forms of
// «A»"), else every name ("«A» or «B»"). Names split at "; " (one part per main view). Unnamed
// variants: only their number. C4 (2026-12-03): past three names, only their number («Closest to 5 named
// positions that share «C»», «Equally close to 12 named positions»); the names are under «Show them» (tieNames).
function matchesText(ps) {
  if (!ps[0].named) return `${ps.length} positions`;
  const { shared, rest } = tieShape(ps), say = t => quoted(sentenceCase(t)), heads = tieHeads(ps);
  if (!rest.length) return `${ps.length} forms of ${say(shared)}`;
  if (namesOnly(ps)) return heads.length > 3 ? `${heads.length} named positions` : orText(heads);
  return `${rest.length > 3 ? rest.length : ps.length} named positions that share ${say(shared)}${rest.length > 3 ? '' : ': ' + orText(rest.map(say))}`;
}

// The part of their names that named positions ps share ('' if none; names split at "; "), and the
// other parts of each name, once each.
function tieShape(ps) {
  const parts = ps.map(p => p.name.split('; ')), shared = parts[0].filter(t => parts.every(x => x.includes(t)));
  return { shared: shared.join('; '), rest: [...new Set(parts.map(x => x.filter(t => !shared.includes(t)).join('; ')))].filter(Boolean) };
}

// Whether a tie of named positions goes by every name (no shared part, or one name over the shared part).
const namesOnly = ps => ps[0].named && (s => s.rest.length && (!s.shared || s.rest.length < 2))(tieShape(ps));

// Each name of a tie once, quoted: "«A»", "«B»".
const tieHeads = ps => [...new Set(ps.map(positionHead))].map(quoted);

// "A and B": the items joined with commas and a last "and".
const andText = items => items.length > 1 ? `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}` : items.join('');

const nearestRows = (route, d) => nearestPositions(route, d).map(x => row('◇', 'muted', prose(nearestText(route, x)))).join('');

// A close named position as the headline (matchHead, big: the name only): "Matches «Name»",
// "Closest to «Name»" or "Closest to «Name» (1 answer differs)"; the tail as one short line under
// it ("The same answers, except this view also rejects «A»."); the version small; the extras line
// (extrasHTML); its plain line (several equal matches: tieHTML); and the answers that differ, or the
// extra rejections in full, in one closed fold (round 36: never a whole conditional in the big headline).
// Less is more: the headline and the position's one line show; the tail, the version, the extras and
// the answers that differ open in place under «1 difference from this position».
// 2026-12-03: «The position holds it» only for claims of its named core; a claim it keeps only by
// consistency «does not rule it out» and is no difference in the count.
// C3 (2026-12-03): the count is the number of rows and open claims (on a tie, «… from these positions»);
// a claim the position keeps only by consistency is no difference and gets no row, unless nothing else
// differs («About this match»: round 44, the fold then says what the view also rejects).
function closestHTML(route, x) {
  const tail = matchTail(x), several = x.fits > 1, rows = several ? severalRows(route, x) : singleRows(x);
  const why = c => row('◇', 'muted', `This view ${answerVerb(route, c)} ${claimMention(c)}. The position ${x.p.drop.includes(c) ? 'gives it up' : 'holds it'}.`);
  const held = rows.filter(h => h.held), n = x.diff.length + held.length + x.open.length, from = several ? 'these positions' : 'this position';
  const also = (n ? held : rows).map(h => row('◇', 'muted', `This view ${answerVerb(route, h.c)} ${prose(quoted(claimText(h.c)))}. ${h.text}`)).join('');
  const inner = `${tail ? `<div class="match-tail">${prose(capital(tail))}.</div>` : ''}${several ? '' : versionTag(x.p)}${extrasHTML(x)}${x.diff.map(why).join('')}${also}`;
  const label = n ? countText(n, `difference from ${from}`, `differences from ${from}`) : 'About this match';
  const more = inner.trim() ? `<div class="quiet-row">${revealButton('landing-diff', label)}</div><div class="nuance landing-diff" id="landing-diff" hidden>${inner}</div>` : '';
  const lead = several ? tieHTML(route, x) : x.p.plain ? `<div class="pos-plain">${prose(x.p.plain)}</div>` : '';
  return `<div class="name closest">${prose(x.diff.length ? closestHead(x) : matchHead(x))}</div>${lead}${more}`;
}

// The extra rejections of one position x as fold rows: [{c, held, text}] («The position holds it.» for
// claims of its named core, else «The position does not rule it out.»).
const singleRows = x => x.also.map(c => ({ c, held: x.core.has(c), text: x.core.has(c) ? 'The position holds it.' : 'The position does not rule it out.' }));

// Several positions that match as closely (2026-12-03: no arbitrary first): only the plain line of
// what they share (sharedPlain), then the claims they differ on: "The answers leave open: «A»; «B»."
// (those this view has no firm answer on), else "They differ on: «A»; «B»."; past three claims, their
// number ("The answers leave open: 6 claims on which they differ.").
function tieHTML(route, x) {
  const d = ATLAS.debates.find(e => e.positions.includes(x.p)), ps = x.matches, shared = sharedPlain(ps);
  const split = d.claims.filter(c => ps.some(p => p.drop.includes(c)) && ps.some(p => !p.drop.includes(c)));
  const open = split.filter(c => !route.decided(c) || route.p[c] === 0.5);
  const list = cs => cs.length > 3 ? countText(cs.length, 'claim', 'claims') + ' on which they differ' : cs.map(c => quoted(claimHandle(c))).join('; ');
  const line = open.length ? `The answers leave open: ${list(open)}.` : split.length ? `They differ on: ${list(split)}.` : '';
  return tieNames(ps) + (shared ? `<div class="pos-plain">${prose(shared)}</div>` : '') + (line ? `<div class="muted tie-open">${prose(line)}</div>` : '');
}

// C4 (2026-12-03): the names a compact tie headline leaves out (matchesText: past three), in a closed fold
// «Show them»; '' otherwise.
function tieNames(ps) {
  const { shared, rest } = tieShape(ps), names = namesOnly(ps) ? tieHeads(ps) : rest.map(t => quoted(sentenceCase(t)));
  if (!ps[0].named || names.length < 4 || !shared && !namesOnly(ps)) return '';
  return `<details class="tie-names small"><summary>Show them</summary>${names.map(t => row('·', 'muted', prose(t))).join('')}</details>`;
}

// The plain line of what positions ps share: the whole line when they all have it, else the lines of
// the main views (export plainParts; one view: its name and plain line) that every one of them holds; '' if none.
function sharedPlain(ps) {
  if (ps.every(p => p.plain === ps[0].plain)) return ps[0].plain || '';
  const parts = p => p.plainParts || [[p.name, p.plain]];
  return parts(ps[0]).filter(([n]) => ps.every(p => parts(p).some(([m]) => m === n))).map(([, t]) => t).filter(Boolean).join(' ');
}

// Several equal matches (round 44: the fold said nothing when their extra rejections differ): each claim
// this view rejects and some of them keep, as fold rows [{c, held, text}]: held when some of them hold it
// in their named core («They hold it.», «One of them holds it.» among several views, «Some of them hold
// it.»), else «(Some of them) do not rule it out.» (2026-12-03).
function severalRows(route, x) {
  const d = ATLAS.debates.find(e => e.positions.includes(x.p)), xs = x.matches.map(p => positionDiff(route, d, p));
  const views = ys => new Set(ys.map(y => y.p.name)).size, keep = c => xs.filter(y => y.also.includes(c)), by = c => keep(c).filter(y => y.core.has(c));
  const loose = c => keep(c).length === xs.length ? 'They do not rule it out.' : 'Some of them do not rule it out.';
  const held = c => by(c).length === xs.length ? 'They hold it.' : views(xs) > 1 && views(by(c)) === 1 ? 'One of them holds it.' : 'Some of them hold it.';
  return [...new Set(xs.flatMap(y => y.also))].map(c => ({ c, held: by(c).length > 0, text: by(c).length ? held(c) : loose(c) }));
}

// Round 43: the result page's headline names the position only; the fold under it counts every difference
// («(2 key answers differ; 3 more rejected)» above «6 differences from this position» gave two counts).
const closestHead = x => `Closest to ${quoted(positionHead(x.p))}`;

// Accepted claims of d, most confident first; rejected claims, most firmly rejected first.
const byConfidence = (route, list) => [...list].sort((x, y) => Math.abs(route.p[y] - 0.5) - Math.abs(route.p[x] - 0.5));

// For each rejected claim of d that the other answers force: the clashes that force it. A clash
// (an atlas conflict within d) forces a rejection when every claim in it is answered, that one is
// rejected and the others are accepted. {claim: [conflicts]}.
function forcingClashes(atlas, route, d) {
  const inD = new Set(d.claims), out = {};
  for (const k of atlas.conflicts) {
    if (!k.every(c => inD.has(c) && route.decided(c)) || k.some(c => route.p[c] === 0.5)) continue;
    const rej = k.filter(c => route.rejected.has(c));
    if (rej.length === 1) (out[rej[0]] ||= []).push(k);
  }
  return out;
}

// What the view depends on most: the accepted claim without which the most of its rejections no
// longer follow (every clash that forces them holds it); the most confident first. {c, n, rejects:
// those rejections, ties: every accepted claim with as many (C2, 2026-12-03: a tie is said, never
// broken), sameRejects: they all carry the same rejections} or null.
function dependsMost(atlas, route, d) {
  const forced = Object.entries(forcingClashes(atlas, route, d)), by = c => forced.filter(([, ks]) => ks.every(k => k.includes(c))).map(([y]) => y);
  const order = byConfidence(route, d.claims.filter(x => route.accepted.has(x))).sort((x, y) => by(y).length - by(x).length), c = order[0];
  if (!c || !by(c).length) return null;
  const ties = order.filter(x => by(x).length === by(c).length);
  return { c, n: by(c).length, rejects: by(c), ties, sameRejects: ties.every(x => by(x).join() === by(c).join()) };
}

// The position that stands for the view in d: the one it holds, else the nearest named one.
const viewPosition = (route, d) => standing(route, d).here || nearestPositions(route, d)[0]?.p;

// 2026-12-03: an accepted claim outside the named core of the view's position (namedCore) only forces
// rejections; the view is not grounded in it. C2: "Together with this view's other answers, accepting
// «X» commits it to rejecting «Y»." (not "is what makes": that read as enough on its own); tied claims
// with the same rejections: "accepting «X» and «Y»".
function forcingText(route, dep) {
  const verb = dep.ties.some(c => route.p[c] <= 0.8) ? 'leaning towards' : 'accepting', n = dep.rejects.length;
  const what = n > 2 ? countText(n, 'claim', 'claims') : mentionList(dep.rejects);
  return `Together with this view's other answers, ${verb} ${andText(dep.ties.map(claimMention))} commits it to rejecting ${what}.`;
}

// Several accepted claims that each carry as many rejections (dependsMost ties, at most 3): "This view
// depends equally on «X» (accepted) and «Y» (accepted): without any one of them, …".
function equallyText(route, dep, tail) {
  const word = c => `${claimMention(c)} (${credText(route.p[c])})`;
  return `This view depends equally on ${andText(dep.ties.map(word))}: without any one of them, ${tail}.`;
}

// Rejected claims of the debate that the other answers entail:
// [{c, support, k}], k the conflict if incoherent. Never listed silently as both.
function tensions(route, d) {
  return d.claims.filter(c => route.rejected.has(c) && !route.asPrinciple(c)).map(c => {
    const support = route.support(c, true);
    const k = support && route.conflict([{ c, neg: true }, ...support]);
    return support && { c, support, k: k.doubts < 100 ? k : null };
  }).filter(Boolean);
}

function tensionRows(atlas, route, list) {
  return list.map(t => `<div class="alert ${t.k ? '' : 'soft'}">${claimMention(t.c)} is ${credText(route.p[t.c])},
    yet these answers entail it:<br>${t.support.map(x => '· ' + citeText(atlas, route, x)).join('<br>')}
    <div class="muted">${t.k ? 'This is incoherent: the answers are too confident for this.'
      : 'The answers contradict each other. The degrees of belief leave enough doubt, but the contradiction stays open.'}</div>
    ${t.k ? `<div class="btns"><button onclick="app.fixTension('${t.c}')" ${about('Resolve', t.c)}>Resolve</button></div>` : ''}</div>`).join('');
}

// The accepted claim of d that the most positions give up: {c, gives: those positions}, or null when
// no position gives up an accepted claim.
function mostGivenUp(route, d) {
  const gives = c => d.positions.filter(p => p.drop.includes(c));
  const c = byConfidence(route, d.claims.filter(x => route.accepted.has(x))).sort((x, y) => gives(y).length - gives(x).length)[0];
  return c && gives(c).length ? { c, gives: gives(c) } : null;
}

// The accepted claim of d that the most named views give up (2026-12-03: the versions of one view count
// once, namedViews; without named positions, positions): {c, n, total, word} or null.
function mostGivenUpViews(route, d) {
  const named = d.positions.some(p => p.named), count = ps => named ? namedViews(ps) : ps.length, gives = c => count(d.positions.filter(p => p.drop.includes(c)));
  const c = byConfidence(route, d.claims.filter(x => route.accepted.has(x))).sort((x, y) => gives(y) - gives(x))[0];
  return c && gives(c) ? { c, n: gives(c), total: count(d.positions), word: named ? ['named view', 'named views'] : ['position', 'positions'] } : null;
}

// True when the positions that give up a claim (gives) are at least half the named positions of d
// or at least a third of all: only then is the claim "under the most pressure".
function underPressure(d, gives) {
  const named = d.positions.filter(p => p.named).length, n = gives.filter(p => p.named).length;
  return named > 0 && 2 * n >= named || 3 * gives.length >= d.positions.length;
}

// The one key-claim sentence, in plain words, with the answer's real state word: "This view depends
// most on «X» (accepted): without it, 3 of its rejections no longer follow." When X is outside the named
// core of the view's position: "Accepting «X» is what makes this view reject «Y»." (forcingText). Without such a claim,
// the accepted claim under the most pressure (underPressure) when there is one; else ''.
// {c, html}: the claim and the sentence, or null.
// C2 (2026-12-03): tied claims (dependsMost ties) are all named, «equally» (equallyText), or with the same
// rejections outside the named core, together (forcingText); else (or past three) no such sentence.
function keyClaim(atlas, route, d) {
  const dep = dependsMost(atlas, route, d), word = c => `${claimMention(c)} (${credText(route.p[c])})`;
  const html = dep && dep.ties.length <= 3 && dependsText(route, d, dep, word);
  if (html) return { c: dep.c, html };
  const x = mostGivenUp(route, d);
  if (!x || !underPressure(d, x.gives)) return null;
  return { c: x.c, html: `${word(x.c)} is under the most pressure in this debate: ${x.gives.length} of ${countText(d.positions.length, 'position', 'positions')} give up this claim.` };
}

// The key-claim sentence of keyClaim for dependsMost dep (at most 3 ties). Claims that act together (one,
// or tied with the same rejections and the same answer word): forcingText when one of them is outside the
// named core of the view's position, else "This view depends most on «X» (accepted): without it, …" (tied:
// equallyText); other ties: equallyText within the named core, else '' (no such sentence).
function dependsText(route, d, dep, word) {
  const core = namedCore(d, viewPosition(route, d)), firm = c => route.p[c] > 0.8;
  const together = dep.ties.length === 1 || dep.sameRejects && new Set(dep.ties.map(firm)).size === 1;
  if (!dep.ties.every(c => core.has(c))) return together ? forcingText(route, dep) : '';
  const tail = dep.n === 1 ? 'one of its rejections no longer follows' : `${dep.n} of its rejections no longer follow`;
  return dep.ties.length > 1 ? equallyText(route, dep, tail) : `This view depends most on ${word(dep.c)}: without it, ${tail}.`;
}

// The headline of an unnamed position or no position: "Closest to «Name» (N answers differ)", or the
// close match (closestHTML); '' when the debate names no position.
function nearestNamedHTML(route, d) {
  if (!d.positions.some(p => p.named)) return '';
  const x = nearestPositions(route, d)[0];
  return x.diff.length ? `<div class="name nearest-named">${prose(matchHead(x))}</div>${versionTag(x.p)}` : closestHTML(route, x);
}

// An unnamed variant below the headline: "Unnamed variant: gives up «A»; «B»", each claim in full.
const variantLineHTML = p => `<div class="pos-label variant-line">Unnamed variant: gives up ${p.drop.map(c => prose(quoted(claimText(c)))).join('; ')}</div>`;

// A view that is exactly an unnamed variant while every named position differs (round 22): the
// headline is the closest named position with the number of answers that differ (round 36: "Closest
// to «X» (2 answers differ)"), so a far named position never reads as a match. The claims the variant
// gives up: in a closed fold.
function variantLeadHTML(route, d, here) {
  const x = nearestPositions(route, d)[0], gives = here.drop.map(c => row('○', 'r', prose(quoted(claimText(c))))).join('');
  return `<div class="name variant-lead">${prose(matchHead(x))}</div>
    <details class="variant-gives"><summary>Show the ${countText(here.drop.length, 'claim', 'claims')} this view gives up</summary>${gives}</details>`;
}

// The lead of an own unnamed position: the variant first (variantLeadHTML) when every named
// position differs; under the closest named position ("Closest to «Name»: the same answers, …") when one fits.
function unnamedLead(atlas, route, d, here) {
  if (!d.positions.some(p => p.named)) return positionNameHTML(atlas, here);
  return nearestPositions(route, d)[0].diff.length ? variantLeadHTML(route, d, here) : nearestNamedHTML(route, d) + variantLineHTML(here);
}

// The position part of the lead card: a named position as the headline; an unnamed one as above
// (unnamedLead); open positions; a close named position; or none.
function positionLead(atlas, route, d, s) {
  const here = s.here, near = closestPosition(route, d), head = nearestNamedHTML(route, d);
  if (here) return here.named ? positionNameHTML(atlas, here) + undecidedHTML(route, d, here) : unnamedLead(atlas, route, d, here);
  if (s.comp.length) return `<div class="name">No single position yet</div>${openText(s)}`;
  if (near) return closestHTML(route, near);
  return head || '<div class="name">No named position</div>';
}

// Under a named position held while the view leaves claims of its named core undecided (2026-12-03: the
// match is not the view's own): "This view is undecided on «A»." (matchTail); else ''.
function undecidedHTML(route, d, p) {
  const tail = matchTail(positionDiff(route, d, p));
  return tail ? `<div class="match-tail">${prose(capital(tail))}.</div>` : '';
}

// A named position p held, as the landing sentence: "Matches «X»", or "Consistent with «X»: this view is
// undecided on «A»" (matchText) when the view leaves claims of p's named core undecided (2026-12-03).
function holdText(r, d, p) {
  const x = positionDiff(r, d, p);
  return x.open.length ? matchText({ ...x, fits: 1, matches: [p] }) : `Matches ${quoted(positionHead(p))}`;
}

// The adjacent position, described by how it differs from this view (never as advice to change).
// Round 37: the position's name, not "it", leads the sentence; an unnamed one is "A view without a name".
function alternativeText(atlas, d, here) {
  const near = adjacent(d, here)[0];
  if (!near) return '';
  const give = near.rejects.length ? `gives up ${mentionList(near.rejects)}` : '';
  const take = near.accepts.length ? `${give ? ' and ' : ''}accepts ${mentionList(near.accepts)}` : '';
  const who = near.p.named ? esc(quoted(baseName(near.p))) : 'A view without a name';
  return `<div class="alt-line"><b>Closest alternative:</b> ${who} ${give}${take}, unlike this view.</div><div class="alt-pos">${positionHTML(atlas, near.p)}</div>`;
}

// Readings for every claim of the debate (reasons data), grouped: accepted (above 50%), rejected
// (below 50%), not answered (no answer, or undecided); then every source of the positions, once
// (positionReadings, with titles), named holders too. Sources to read, not a list of allies.
function readingsFold(atlas, route, d) {
  const has = d.claims.filter(c => atlas.reasons?.[c]?.read), item = c => `<div class="def">${claimMention(c)}: ${esc(atlas.reasons[c].read)}</div>`;
  const groups = [['Accepted claims', has.filter(c => route.accepted.has(c))], ['Rejected claims', has.filter(c => route.rejected.has(c))],
    ['Not answered or undecided', has.filter(c => !route.accepted.has(c) && !route.rejected.has(c))]];
  const claimsPart = groups.filter(([, cs]) => cs.length).map(([k, cs]) => `<h3 class="k">${k}</h3>${cs.map(item).join('')}`).join('');
  const pos = positionReadings(d), posPart = pos.length ? `<h3 class="k">Sources of the positions</h3>${pos.map(x => `<div class="def">${esc(x)}</div>`).join('')}` : '';
  return details(claimsPart + posPart, 'Readings');
}

// The end of a debate (less is more): the stepper with this view's answers, the landing (the debate's
// open contradictions, then the position as the 20px headline with its one line), Send to a friend
// (the primary; send: false under a thread, which has its own), Next, and «All answers and details».
function resultLead(atlas, route, d, send) {
  return claimStepper(route, d) + payoffCard(atlas, route, d, send);
}

// The landing block of the result page (resultLead), without the stepper.
function payoffCard(atlas, route, d, send = false) {
  const s = standing(route, d, ownExtra(route, d)), contra = contradictionBlock(debateContradictions(resultViewOf(route), d), nameA(), true);
  const share = send ? `<div class="lead-action">${sendSheet(route, d, SEND_FRIEND, 'primary')}</div>` : '';
  return `<div class="payoff">${contra}${finishedLine(route, d)}${positionLead(atlas, route, d, s)}${share}${ui.other ? sharedButton() : ''}${nextBlock(atlas, route, d)}
    <div class="quiet-row">${revealButton('details-' + d.id, 'All answers and details')}</div>
    <div class="nuance result-details" id="details-${d.id}" hidden>${resultDetails(atlas, route, d, s)}</div></div>`;
}

// The small line above the landing: "Finished ✓ · 5 of 5 claims answered" (debateFinished), else
// "3 of 5 claims answered" with «Answer the rest ›» (the first open claim, app.next).
// Round 46: finished with optional claims left (the stepper still shows their dots), "Finished ✓ · 13 claims
// answered, 3 optional skipped": «13 of 13» under 16 dots did not add up.
function finishedLine(route, d) {
  const g = debateProgress(route, d), count = `${g.n} of ${g.m} claims answered`, skipped = d.claims.length - g.m;
  const done = skipped ? `${g.n} claims answered, ${skipped} optional skipped` : count;
  if (g.n === g.m) return `<div class="finished-line">Finished <span class="tick" aria-hidden="true">✓</span> · ${done}</div>`;
  return `<div class="finished-line">${count} · <button type="button" class="quiet rest" onclick="app.next()">Answer the rest ›</button></div>`;
}

// Under «All answers and details»: the key claim, the answers, one «Precise wording» for all, the
// readings, the positions around this view, the positions to compare with, related debates and the
// changes in other debates.
function resultDetails(atlas, route, d, s) {
  const key = keyClaim(atlas, route, d), decided = d.claims.filter(c => route.decided(c));
  return `${key ? `<div class="key-claim">${key.html}</div>` : ''}${answerLists(atlas, route, d)}${preciseListFold(decided, 'the answers')}
    ${readingNotes(d)}${readingsFold(atlas, route, d)}${positionMore(s.here)}${positionExtras(atlas, route, d)}${s.here ? alternativeText(atlas, d, s.here) : ''}${debateNote(route, d)}
    ${foldedSection('Compare with a position', positionChips(atlas, d), 'Show the positions')}${relatedBlock(atlas, d, route)}${laterShiftsBlock()}`;
}

// The answers of d in groups (accepted, entailed, rejected, undecided, entailed yet not accepted), each
// under a small label; ● and ○ say the answer, so a row adds a word only for a lean or a changed answer.
function answerLists(atlas, route, d) {
  const tense = tensions(route, d), flag = c => tense.some(t => t.c === c) ? ' <span class="e">⚠ entailed (see below)</span>' : '';
  const word = c => ['accepted', 'rejected'].includes(answerWord(route, c)) ? '' : ` <span class="muted"${answerTitle(route, c)}>${answerWord(route, c)}</span>`;
  const tag = c => route.adjusted.has(c) && !word(c) ? ' <span class="muted small">(changed to resolve a clash)</span>' : '';
  const list = (set, mark, cls) => d.claims.filter(c => set.has(c)).map(c => row(mark, cls, `${prose(claimText(c))}${word(c)}${tag(c)}${flag(c)}`)).join('');
  const group = (title, body) => body ? `<h3 class="sub">${title}</h3>${body}` : '';
  const undecided = new Set(d.claims.filter(c => route.p[c] === 0.5));
  return group('Accepted', list(route.accepted, '●', 'a')) + group('Entailed', entailedRows(atlas, newEntailed(atlas, route, d), route, d))
    + group('Rejected', list(route.rejected, '○', 'r')) + group('Undecided', list(undecided, '◌', 'muted')) + group('Entailed, yet not accepted', tensionRows(atlas, route, tense));
}

// The positions to compare with: each named view once as a chip; its other versions, and the
// unnamed variants (long, by what they give up), in closed folds. Without named positions, every variant shows.
function positionChips(atlas, d) {
  const one = p => chip(positionLabel(atlas, p), `app.compareWithPosition('${d.id}', ${d.positions.indexOf(p)})`);
  const [shown, folded] = namedFirst(d.positions, d.positions.length), word = folded.length === 1 ? 'variant' : 'variants';
  const groups = nameGroups(shown), firsts = groups.length ? groups.map(g => g.p) : shown, versions = groups.flatMap(g => g.versions);
  return `<div class="chips">${firsts.map(one).join('')}</div>${moreFold(versions, one, versions.length === 1 ? 'version' : 'versions')}${moreFold(folded, one, word)}`;
}

// The one next-debate rule (result page): the unfinished debate after d, first
// from a big question that holds d, then by most shared basic statements, then most answered; or null.
function nextDebate(atlas, route, d) {
  const own = new Set(d.atoms), open = x => x !== d && !debateFinished(route, x);
  const shared = x => x.atoms.filter(a => own.has(a)).length, hub = new Set(HUBS.filter(h => h[2].includes(d.id)).flatMap(h => h[2]));
  return atlas.debates.filter(open).sort((x, y) => hub.has(y.id) - hub.has(x.id) || shared(y) - shared(x)
    || debateProgress(route, y).n - debateProgress(route, x).n || x.title.localeCompare(y.title))[0] || null;
}

// "Next: <debate>", the secondary button of the result page (no count: less is more).
function nextBlock(atlas, route, d) {
  const x = nextDebate(atlas, route, d);
  return x ? `<div class="btns next-debate"><button onclick="app.openDebate('${x.id}')">Next: ${esc(x.title)}</button></div>` : '';
}

// The view of the result page: route with this browser's concepts and own statements.
const resultViewOf = route => ({ route, concepts, own: typeof myStatements === 'undefined' ? [] : myStatements });

// After a debate opened from a shared link: the way to the comparison, up front.
// A comparison open: «Compare with …», a second secondary next to Next.
const sharedButton = () => ui.otherShared ? '<div class="btns"><button onclick="app.compare()">See how the two views compare</button></div>'
  : `<div class="btns"><button onclick="app.compare()">Compare with ${esc(inSentence(otherName()))}</button></div>`;

// Claims named more than once on the page go by their short handles after the first (claimMention).
function resultView(atlas, route, d) {
  mentioned = new Set();
  try {
    return resultHTML(atlas, route, d);
  } finally {
    mentioned = null;
  }
}

// With a thread, the comparison leads, and this view's own result waits under «This view's result».
function resultHTML(atlas, route, d) {
  const thread = threadPayoff(route, d), lead = resultLead(atlas, route, d, !thread);
  const own = `<div class="quiet-row">${revealButton('own-result', "This view's result")}</div><div class="nuance own-result" id="own-result" hidden>${lead}</div>`;
  return `${pageHead(debateBack(d, '#/debate/' + d.id), debateMenu(d))}<h1 class="name">${esc(d.title)}${contradictionBadge(debateContradictions(resultViewOf(route), d))}</h1>
    ${thread ? thread + own : lead}`;
}

// Position changes in other debates, held back while this debate was answered (progress.js afterChange).
// Changes in debates the visitor opened show; the others wait in a closed fold with their number.
function laterShiftsBlock() {
  const list = Object.values(ui.laterShifts || {}).filter(x => x.from !== x.to), opened = loadOpened();
  const seen = list.filter(x => Object.hasOwn(opened, x.d.id)), rest = list.filter(x => !seen.includes(x)), rows = xs => xs.map(x => row('·', 'muted', esc(shiftSentence(x)))).join('');
  const head = seen.length ? `<b>Changes in other debates</b>${rows(seen)}` : '';
  const fold = rest.length ? `<details class="later-rest"><summary class="muted">${seen.length ? 'Changes in debates not opened yet' : 'Changes in other debates'} (${rest.length})</summary>${rows(rest)}</details>` : '';
  return list.length ? `<div class="def later-shifts">${head}${fold}</div>` : '';
}

// Answer controls on the claim card: the five answers, in words (2026-12-02: no percentages, no range input).
// Opened from a debate's question page (app.aboutClaim): the buttons go on to the next open claim, and
// once answered «Next open claim →» goes on (nextOpenRow).
function credenceBlock(route, c) {
  const withdraw = linkButton(`app.withdraw('${c}')`, 'withdraw');
  const status = route.decided(c) ? `Answered: ${answerWord(route, c)} · ${withdraw}` : 'Not answered';
  const call = q => `app.setExact('${c}', ${q}, true)`;
  return `<div class="muted">${status}</div>${answerPair(route, c, call)}${answerMore(route, c, call)}${nextOpenRow(route, c)}`;
}

// Under the answers of a claim card opened from a debate's question page: the way on once the claim
// has an answer. '' elsewhere.
function nextOpenRow(route, c) {
  if (ui.asked !== c) return '';
  return route.decided(c) ? '<div class="btns"><button class="next-open" onclick="app.next()">Next open claim →</button></div>' : '';
}

// The note under a claim's reading. The reading follows the claim's structure; each
// statement's text is a gloss of its own definition, and the two can differ.
const READING_NOTE = 'Generated from the claim\'s structure. Each statement\'s own definition is under «base notions».';

// What the Lean 4 proof check of a claim shows, per kind (depth.py). No kind means "verified true".
const LEAN_LABELS = {
  proven: 'Lean 4 proof check: proved from its definitions',
  independent: 'Lean 4 proof check: independent (there is a model where it holds and one where it fails)',
  consistent: 'Lean 4 proof check: consistent (there is a model where it holds)',
};
const LEAN_NOTE = 'The Lean 4 proof check uses its own simplified model of the terms. It is not the same formalization as «Show the logic».';

function leanBlock(x) {
  const label = LEAN_LABELS[x.kind];
  if (!label || !x.proof) return '';
  return section('Lean 4 proof check', `<div class="muted">${esc(label)}.</div>
    <details><summary class="muted">About this check</summary><div class="muted">${esc(LEAN_NOTE)}</div>
    <div class="muted mono">${esc(x.proof)}</div></details>`);
}

function claimView(atlas, route, c) {
  const x = atlas.claims[c];
  const debate = atlas.debates.find(d => d.id === x.home), here = ui.debate?.claims.includes(c) ? ui.debate : debate;
  return `<h1 class="k">Claim</h1>${claimHTML(c)}
    ${credenceBlock(route, c)}${contestBlock(route, here, c)}${capAlert(atlas, route, c)}${rejectLine(atlas, c)}
    ${details(section('Built from', builtFrom(atlas, c), 3), 'How this claim is built', 'How this claim is built: ' + claimText(c))}
    ${section('Reading from the structure', teleBlock(`<div class="muted">${segsHTML(x.readsSegs)}</div>`))}
    <div class="muted">${READING_NOTE}</div>
    ${section('Statements in it', teleBlock([...new Set(atomsIn(parse(x.formula)))].map(a => row('·', 'muted', atomHTML(a))).join('')))}
    <div class="muted">"base notions" opens the first-order definition of a statement.</div>
    ${leanBlock(x)}
    ${x.sources ? section('Discussed in', `<div class="muted">${esc(x.sources)}</div>`) : ''}
    ${section('Debate', `<div class="chips">${debateChip(route, debate)}</div><div class="btns">${sendButton(debate)}</div>`)}
    <div class="btns"><button onclick="app.back()">Back</button></div>`;
}
