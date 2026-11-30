// End-of-debate view and the claim card.
// Order: what is accepted and what follows come first;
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

// A position's name in the one position format (positionHTML).
const positionNameHTML = (atlas, p) => `<div class="pos-big">${positionHTML(atlas, p)}</div>`;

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

// The one matching rule between a view and a position p of d: {p, diff, also, open}.
// diff: the answers that differ: the view accepts a claim p gives up, or says that a claim p keeps
// is false (a material rejection: it asserts the opposite of what p holds). also: the claims p
// keeps that the view rejects as principles (Reject on a non-literal claim, Route.asPrinciple):
// they assert nothing, so the view is p minus them, and accepting them again gives p back. open:
// claims p keeps that the view leaves undecided. Positions are maximal consistent sets, so a view
// that also drops an unforced principle is p "and also rejects …", not a different position.
function positionDiff(route, d, p) {
  const keeps = d.claims.filter(c => !p.drop.includes(c)), firm = c => route.decided(c) && route.p[c] !== 0.5;
  const accepts = d.claims.filter(c => firm(c) && route.accepted.has(c) && p.drop.includes(c));
  const denies = keeps.filter(c => route.rejected.has(c) && !route.asPrinciple(c));
  const also = keeps.filter(c => route.rejected.has(c) && route.asPrinciple(c));
  return { p, diff: [...accepts, ...denies], also, open: keeps.filter(c => route.p[c] === 0.5) };
}

// The named positions of d nearest to the answers (all positions when none is named), by the
// matching rule (positionDiff): fewest answers that differ, then fewest extra rejections and open
// claims. On a tie, positions that give up what the view rejects come first, then shorter drop
// sets. [{p, diff, also, open, fits, matches, sameAlso}], at most 3; on a match (no answer differs),
// matches: the positions that match as closely (a view with few answers fits several), fits: their
// number, sameAlso: whether they all leave the view the same extra rejections.
function nearestPositions(route, d) {
  const kept = x => x.diff.filter(c => route.rejected.has(c)).length, more = x => x.also.length + x.open.length;
  const named = d.positions.filter(p => p.named), pool = named.length ? named : d.positions;
  const list = pool.map(p => positionDiff(route, d, p))
    .sort((x, y) => x.diff.length - y.diff.length || more(x) - more(y) || kept(x) - kept(y) || x.p.drop.length - y.p.drop.length);
  const fit = list.filter(x => !x.diff.length && more(x) === more(list[0])), matches = fit.map(x => x.p);
  const sameAlso = fit.every(x => x.also.join() === fit[0].also.join());
  return list.filter(x => x.diff.length === list[0].diff.length).slice(0, 3).map(x => ({ ...x, fits: matches.length, matches, sameAlso }));
}

// The note shown once per page where a nearest named position or an unnamed one stands for a view.
const UNNAMED_NOTE = 'Named positions are only the views the atlas has names for; an unnamed position can be just as reasonable.';
const unnamedNote = show => show ? `<div class="muted small unnamed-note">${UNNAMED_NOTE}</div>` : '';

// On a debate's own pages the unnamed note gives way to this one: there offNamed means that no
// position at all (named or not) fits the answers.
const NONE_FIT_NOTE = 'No position in the atlas fits these answers; the list of positions is not complete.';
const debateNote = (r, d) => offNamed(r, d) ? `<div class="muted small unnamed-note">${NONE_FIT_NOTE}</div>` : '';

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
  return list[0] && (list[0].diff.length <= 2 || list.length === 1) ? list[0] : null;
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
// differs, round 20: no change advice); else "Closest to «Name» (N answers differ)".
function matchHead(x) {
  if (x.diff.length) return `Closest to ${quoted(positionHead(x.p))} ${x.also.length ? keyDifferText(x) : differText(x)}`;
  return `${x.also.length ? 'Closest to' : 'Matches'} ${matchName(x)}`;
}

// After a "Closest to" head with no answer that differs: "the same answers, except this view also
// rejects «A»" (the short handle, claimHandle: the full claim is in the fold; past two claims, their
// number; several equal matches with other extras: none is named); '' otherwise.
function matchTail(x) {
  if (x.diff.length || !x.also.length) return '';
  const what = x.fits > 1 && !x.sameAlso ? 'more claims than they do' : x.also.length > 2 ? countText(x.also.length, 'more claim', 'more claims') : x.also.map(c => quoted(claimHandle(c))).join(' and ');
  return `the same answers, except this view also rejects ${what}`;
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
// there is none. Extra rejections are in the headline's tail (matchTail) and its fold (closestHTML).
function extrasLine(x) {
  return x.open.length ? `This view leaves ${countText(x.open.length, 'claim', 'claims')} open.` : '';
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
// variants: only their number.
function matchesText(ps) {
  if (!ps[0].named) return `${ps.length} positions`;
  const parts = ps.map(p => p.name.split('; ')), shared = parts[0].filter(t => parts.every(x => x.includes(t)));
  const rest = [...new Set(parts.map(x => x.filter(t => !shared.includes(t)).join('; ')))].filter(Boolean);
  const say = t => quoted(sentenceCase(t));
  if (!rest.length) return `${ps.length} forms of ${say(shared.join('; '))}`;
  if (!shared.length || rest.length < 2) return orText([...new Set(ps.map(positionHead))].map(quoted));
  return `${ps.length} named positions that share ${say(shared.join('; '))}: ${orText(rest.map(say))}`;
}

const nearestRows = (route, d) => nearestPositions(route, d).map(x => row('◇', 'muted', prose(nearestText(route, x)))).join('');

// A close named position as the headline (matchHead, big: the name only): "Matches «Name»",
// "Closest to «Name»" or "Closest to «Name» (1 answer differs)"; the tail as one short line under
// it ("The same answers, except this view also rejects «A»."); the version small; the extras line
// (extrasHTML); its plain line; and the answers that differ, or the extra rejections in full, in one
// closed fold (round 36: never a whole conditional in the big headline).
function closestHTML(route, x) {
  const plainLine = x.p.plain ? `<div class="pos-plain">${prose(x.p.plain)}</div>` : '', tail = matchTail(x);
  const why = c => row('◇', 'muted', `This view ${answerVerb(route, c)} ${claimMention(c)}. The position ${x.p.drop.includes(c) ? 'gives it up' : 'holds it'}.`);
  const whyAlso = c => row('◇', 'muted', `This view does not accept ${prose(quoted(claimText(c)))}. The position holds it.`);
  const also = x.diff.length || x.fits > 1 && !x.sameAlso ? '' : x.also.map(whyAlso).join('');
  return `<div class="name closest">${prose(matchHead(x))}</div>${tail ? `<div class="match-tail">${prose(capital(tail))}.</div>` : ''}
    ${x.fits > 1 ? '' : versionTag(x.p)}${extrasHTML(x)}${plainLine}${details(x.diff.map(why).join('') + also, 'Where this view differs')}`;
}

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
// longer follow (every clash that forces them holds it); on a tie, the most confident. {c, n} or null.
function dependsMost(atlas, route, d) {
  const forced = Object.values(forcingClashes(atlas, route, d)), n = c => forced.filter(ks => ks.every(k => k.includes(c))).length;
  const c = byConfidence(route, d.claims.filter(x => route.accepted.has(x))).sort((x, y) => n(y) - n(x))[0];
  return c && n(c) ? { c, n: n(c) } : null;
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

// True when the positions that give up a claim (gives) are at least half the named positions of d
// or at least a third of all: only then is the claim "under the most pressure".
function underPressure(d, gives) {
  const named = d.positions.filter(p => p.named).length, n = gives.filter(p => p.named).length;
  return named > 0 && 2 * n >= named || 3 * gives.length >= d.positions.length;
}

// The one key-claim sentence, in plain words, with the answer's real state word: "This view depends
// most on «X» (accepted): without it, 3 of its rejections no longer follow." Without such a claim,
// the accepted claim under the most pressure (underPressure) when there is one; else ''.
// {c, html}: the claim and the sentence, or null.
function keyClaim(atlas, route, d) {
  const dep = dependsMost(atlas, route, d), word = c => `${claimMention(c)} (${credText(route.p[c])})`;
  if (dep) {
    const tail = dep.n === 1 ? 'one of its rejections no longer follows' : `${dep.n} of its rejections no longer follow`;
    return { c: dep.c, html: `This view depends most on ${word(dep.c)}: without it, ${tail}.` };
  }
  const x = mostGivenUp(route, d);
  if (!x || !underPressure(d, x.gives)) return null;
  return { c: x.c, html: `${word(x.c)} is under the most pressure in this debate: ${x.gives.length} of ${countText(d.positions.length, 'position', 'positions')} give up this claim.` };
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
  if (here) return here.named ? positionNameHTML(atlas, here) : unnamedLead(atlas, route, d, here);
  if (s.comp.length) return `<div class="name">No single position yet</div>${openText(s)}`;
  if (near) return closestHTML(route, near);
  return head || '<div class="name">No named position</div>';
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
// (below 50%), not answered (no answer, or undecided); then the positions' sources that no claim
// reading gives (positionReadings, with titles). Sources to read, not a list of allies.
function readingsFold(atlas, route, d) {
  const has = d.claims.filter(c => atlas.reasons?.[c]?.read), item = c => `<div class="def">${claimMention(c)}: ${esc(atlas.reasons[c].read)}</div>`;
  const groups = [['Accepted claims', has.filter(c => route.accepted.has(c))], ['Rejected claims', has.filter(c => route.rejected.has(c))],
    ['Not answered or undecided', has.filter(c => !route.accepted.has(c) && !route.rejected.has(c))]];
  const claimsPart = groups.filter(([, cs]) => cs.length).map(([k, cs]) => `<h3 class="k">${k}</h3>${cs.map(item).join('')}`).join('');
  const pos = positionReadings(d), posPart = pos.length ? `<h3 class="k">Sources of the positions</h3>${pos.map(x => `<div class="def">${esc(x)}</div>`).join('')}` : '';
  return details(claimsPart + posPart, 'Readings');
}

// The lead of the end of a debate, the one position block of the page: the debate's open
// contradictions, the position (an unnamed one or none under the nearest named position) with
// what goes with it (positionExtras), the key claim (keyClaim), the closest alternative.
// send: the name field and Send of the result page, right under the headline (round 31: on a phone
// it was more than a screen below).
function payoffCard(atlas, route, d, send = '') {
  const s = standing(route, d, ownExtra(route, d)), here = s.here, name = positionLead(atlas, route, d, s);
  const contra = contradictionBlock(debateContradictions(resultViewOf(route), d), nameA(), true), key = keyClaim(atlas, route, d);
  return `<div class="def payoff">${contra}${name}${send}${positionExtras(atlas, route, d)}${key ? `<div class="key-claim">${key.html}</div>` : ''}
    ${here ? alternativeText(atlas, d, here) : ''}${debateNote(route, d)}${readingNotes(d)}${readingsFold(atlas, route, d)}</div>`;
}

// The positions to compare with: each named view once as a chip; its other versions, and the
// unnamed variants (long, by what they give up), in closed folds. Without named positions, every variant shows.
function positionChips(atlas, d) {
  const one = p => chip(positionLabel(atlas, p), `app.compareWithPosition('${d.id}', ${d.positions.indexOf(p)})`);
  const [shown, folded] = namedFirst(d.positions, d.positions.length), word = folded.length === 1 ? 'variant' : 'variants';
  const groups = nameGroups(shown), firsts = groups.length ? groups.map(g => g.p) : shown, versions = groups.flatMap(g => g.versions);
  return `<div class="chips">${firsts.map(one).join('')}</div>${moreFold(versions, one, versions.length === 1 ? 'version' : 'versions')}${moreFold(folded, one, word)}`;
}

// The one next-debate rule (result page and home Continue): the unfinished debate after d, first
// from a big question that holds d, then by most shared basic statements, then most answered; or null.
function nextDebate(atlas, route, d) {
  const own = new Set(d.atoms), open = x => x !== d && debateProgress(route, x).n < x.claims.length;
  const shared = x => x.atoms.filter(a => own.has(a)).length, hub = new Set(HUBS.filter(h => h[2].includes(d.id)).flatMap(h => h[2]));
  return atlas.debates.filter(open).sort((x, y) => hub.has(y.id) - hub.has(x.id) || shared(y) - shared(x)
    || debateProgress(route, y).n - debateProgress(route, x).n || x.title.localeCompare(y.title))[0] || null;
}

// "Next: <debate> (n of m already answered)", a button near the top of the result page; for a
// debate never opened, "(n of m answered through shared claims)".
function nextBlock(atlas, route, d) {
  const x = nextDebate(atlas, route, d);
  if (!x) return '';
  const g = debateProgress(route, x), how = Object.hasOwn(loadOpened(), x.id) ? 'already answered' : 'answered through shared claims';
  const done = g.n ? ` (${g.n} of ${g.m} ${how})` : '';
  return `<div class="btns next-debate"><button class="acc" onclick="app.openDebate('${x.id}')">Next: ${esc(x.title)}${done}</button></div>`;
}

// The view of the result page: route with this browser's concepts and own statements.
const resultViewOf = route => ({ route, concepts, own: typeof myStatements === 'undefined' ? [] : myStatements });

// After a debate opened from a shared link: the way to the comparison, up front.
const sharedButton = () => ui.other && ui.otherShared
  ? '<div class="btns"><button class="acc big" onclick="app.compare()">See how the two views compare</button></div>' : '';

// Under the headline of the lead card: one compact row with the optional name (the name of My view)
// and Send (thread.js): the answers to this debate, to anyone to compare views, or to a teacher for
// Class view. With a thread, the thread's payoff at the top holds this row instead.
function shareAnswersBlock(r, d) {
  return `<div class="def share-answers">${sendRow(r, d, 'Send')}
    <div class="muted">The name shows with the answers. Whoever opens the link answers the same debate and sees where the views differ.</div></div>`;
}

// Claims named more than once on the page go by their short handles after the first (claimMention).
function resultView(atlas, route, d) {
  mentioned = new Set();
  try {
    return resultHTML(atlas, route, d);
  } finally {
    mentioned = null;
  }
}

function resultHTML(atlas, route, d) {
  const tense = tensions(route, d), flag = c => tense.some(t => t.c === c) ? ' <span class="e">⚠ entailed (see below)</span>' : '';
  const list = (set, mark, cls, name) => {
    const cs = d.claims.filter(c => set.has(c));
    return cs.map(c => row(mark, cls, `${prose(claimText(c))} <span class="muted"${answerTitle(route, c)}>${answerWord(route, c)}</span>${flag(c)}`)).join('') + preciseListFold(cs, name);
  };
  const undecided = new Set(d.claims.filter(c => route.p[c] === 0.5)), order = claimOrder(d), count = set => d.claims.filter(c => set.has(c));
  const acc = count(route.accepted), rej = count(route.rejected);
  const thread = threadPayoff(route, d);
  return `${debateBack(d, '#/debate/' + d.id)}<h1 class="name">${esc(d.title)}${contradictionBadge(debateContradictions(resultViewOf(route), d))}</h1>
    ${thread}${section('Where this view lands', payoffCard(atlas, route, d, thread ? '' : shareAnswersBlock(route, d)))}${nextBlock(atlas, route, d)}${sharedButton()}
    ${section(acc.length ? `Accepted: ${countText(acc.length, 'claim', 'claims')}` : 'Accepted', list(route.accepted, '●', 'a', 'Accepted') || '<div class="muted">none</div>')}
    ${section('Entailed', entailedRows(atlas, newEntailed(atlas, route, d), route, d))}
    ${section(rej.length ? `Rejected: ${rejectCount(route, rej)}` : 'Rejected', list(route.rejected, '○', 'r', 'Rejected') || '<div class="muted">none</div>')}
    ${section('Undecided', list(undecided, '◌', 'muted', 'Undecided'))}
    ${section('Entailed, yet not accepted', tensionRows(atlas, route, tense))}
    ${ui.other && !ui.otherShared ? `<div class="btns"><button onclick="app.compare()">Compare with ${esc(inSentence(otherName()))}</button></div>` : ''}
    ${foldedSection('Compare with a position', positionChips(atlas, d), 'Show the positions')}
    ${seminarBlock(atlas, d)}
    ${relatedBlock(atlas, d, route)}${laterShiftsBlock()}
    ${section('This debate', `${proseBlock(d.question, 'q')}${debateTools(d, true, false)}
      <div class="btns"><button onclick="app.ask('${order[order.length - 1]}')">← Previous claim</button></div>`)}`;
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

// Credence controls on the claim card: the five buttons and a range input in 5% steps.
function credenceBlock(route, c) {
  const p = route.decided(c) ? percent(route.p[c]) : 50;
  const withdraw = linkButton(`app.withdraw('${c}')`, 'withdraw');
  const status = route.decided(c) ? `Answered: ${route.dropped(c) ? answerWord(route, c) : `${credText(route.p[c])} (${p}%)${adjustedMark(route, c)}`} · ${withdraw}` : 'Not answered';
  return `<div class="muted">${status}</div>
    <div class="btns wrap">${levelButtons(q => `app.setExact('${c}', ${q})`, c)}</div>${LEVEL_NOTE}
    <div class="row">${slider(p, 0, `onchange="app.setExact('${c}', this.value / 100)"`)}</div>`;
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
    ${reasonsFold(atlas, c, true)}
    <div class="muted">An underlined word opens its definition.</div>
    ${section('Reading from the structure', teleBlock(`<div class="muted">${segsHTML(x.readsSegs)}</div>`))}
    <div class="muted">${READING_NOTE}</div>
    ${section('Statements in it', teleBlock([...new Set(atomsIn(parse(x.formula)))].map(a => row('·', 'muted', atomHTML(a))).join('')))}
    <div class="muted">"base notions" opens the first-order definition of a statement.</div>
    ${leanBlock(x)}
    ${x.sources ? section('Discussed in', `<div class="muted">${esc(x.sources)}</div>`) : ''}
    ${section('Debate', `<div class="chips">${debateChip(route, debate)}</div><div class="btns">${sendButton(debate)}</div>`)}
    <div class="btns"><button onclick="app.back()">Back</button></div>`;
}
