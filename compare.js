// Crux finder and Calculemus views, and their controller. Side A is this browser's view
// (its name, else "This view"); side B is a shared view (its name, else "The shared view")
// or a named position (calculemus.js).

const nameA = () => myViewName || 'This view';
const otherName = () => ui.otherLabel || 'The shared view';

// A side's name inside a sentence: the default names start in lower case.
const inSentence = n => /^(This view|The shared view|The position «|The unnamed variant )/.test(n) ? n[0].toLowerCase() + n.slice(1) : n;

// One side's stance on a claim in the fold and the brief, exact: "This view: rejected as a principle".
const stance = (side, r, c) => `${side}: ${r.decided(c) ? exactWord(r, c) : 'no answer'}`;
const stances = (res, c) => `${stance(nameA(), res.a, c)} · ${stance(otherName(), res.b, c)}`;

// A crux with a deeper cause: more than one claim, or a rejection forced by other answers.
const deep = (res, g) => g.length > 1 || g.some(c => res.forced.has(c));

// A list of claims in quotes: "«A», «B» and «C»".
const claimList = cs => listText(cs.map(x => quoted(claimText(x))), cs.length);

// The line under a claim of a crux that says how it relates to the others (cruxRoles in crux.js).
function roleLine(c, role) {
  const say = text => `<div class="muted">${esc(text)}</div>`;
  if (role.role === 'linked') return say(`Linked to this crux through ${claimList(role.to)}. No other answer forces this one, so it is not a root.`);
  const together = role.with.length ? say(`Stands or falls together with ${claimList(role.with)}: on each side, these answers force one another.`) : '';
  if (role.role !== 'follows') return together;
  return say(`The disagreement about ${quoted(claimText(c))} follows from the disagreement about ${claimList(role.from)}.`) + together;
}

const ROLE_TAG = { root: 'root', together: 'root', follows: 'follows', linked: 'linked' };
const ROLE_RANK = { root: 0, together: 0, follows: 1, linked: 2 };

// One claim of a crux: the claim, the stances, its role, and the debate tools.
function cruxClaim(calc, roles, c) {
  const role = roles[c];
  return `<div class="def">${claimLine(c)}
    <div class="muted">${esc(stances(calc.res, c))} · ${ROLE_TAG[role.role]}</div>
    ${roleLine(c, role)}${role.role === 'follows' ? '' : reasonsFold(ATLAS, c)}${argumentFold(calc, c)}</div>`;
}

// The claims of crux group g in the order shown: roots, then the claims that follow, then linked ones.
const roleOrder = (g, roles) => [...g].sort((x, y) => ROLE_RANK[roles[x].role] - ROLE_RANK[roles[y].role]);

function cruxBox(calc, i, n) {
  const group = calc.res.groups[i], roles = cruxRoles(calc.res, group);
  const note = group.some(c => roles[c].role === 'together')
    ? 'Roots first: no answer outside them forces them. Roots that force one another stand or fall together.'
    : 'Roots first: answers not forced by other answers. The rest follow from them.';
  return `<li class="def"><b>Crux ${n}</b>
    <div class="muted">${note}</div>${roleOrder(group, roles).map(c => cruxClaim(calc, roles, c)).join('')}
    ${atlasClashes(calc.atlas[i], calc)}${noteField(calc, group, `Notes for crux ${n}: ${claimText(group[0])}`)}</li>`;
}

// Disagreements with no deeper cause: one view accepts what the other rejects, and that is all.
function directRows(calc) {
  const res = calc.res;
  return res.groups.filter(g => !deep(res, g)).map(g => g[0])
    .map(c => row('≠', 'r', `${claimLine(c, ` <span class="muted">${esc(stances(res, c))}</span>`)}${reasonsFold(ATLAS, c)}
      ${argumentFold(calc, c)}${noteField(calc, [c], 'Notes on: ' + claimText(c))}`)).join('');
}

function sharedGround(calc) {
  const both = calc.res.bothAccept, own = calc.sharedOwn;
  const res = calc.res, mark = c => adjustedMark(res.a, c) || adjustedMark(res.b, c);
  const one = c => row('●', 'a', claimLine(c, mark(c) ? ` <span class="muted">${mark(c).trim()}</span>` : ''));
  return both.slice(0, 8).map(one).join('') + moreFold(both.slice(8), one) + own.map(x => row('◆', 'a', `${esc(x.text)} <span class="muted">own statement of both views</span>`)).join('');
}

// ---- Arguing from shared ground (calculemus.js) ----

// The steps of an argument; premise ids are part keys.
function argumentSteps(arg, names) {
  const byKey = new Map(arg.premises.map(x => [x.key, x]));
  const why = s => s.why === 'premise' ? `premise: ${esc(quoted(byKey.get(s.id).text))}` : `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  return `<ol class="steps">${arg.steps.map(s => `<li>${calcEnglish(s.tree, names)} <span class="muted">— ${why(s)}</span></li>`).join('')}</ol>`;
}

// What one side would need the other to grant, in words.
function needsText(side, list) {
  const name = side === 'A' ? nameA() : otherName();
  if (!list) return `${name} asserts this answer directly: no other premise ${inSentence(name)} holds entails it.`;
  return `${name} would need the other view to grant ${listText(list.map(x => quoted(x.text)), list.length)}.`;
}

// The first sentence of an argument from shared ground. When a view drops c as a principle,
// shared premises that make c true in this case do not settle the principle.
function argumentLead(calc, c, arg) {
  const q = quoted(claimText(c)), dropped = calc.res.a.asPrinciple(c) || calc.res.b.asPrinciple(c);
  if (arg.positive && dropped) return `From premises both views accept, ${q} holds in this case. That does not make it a principle, so it does not settle the disagreement.`;
  return `From premises both views accept, ${arg.positive ? `${q} follows` : `${q} is false`}.`;
}

// The "Argue from shared ground" fold for claim c.
function argumentFold(calc, c) {
  const arg = sharedArgument(calc, c);
  const body = arg.steps
    ? `<div>${esc(argumentLead(calc, c, arg))}</div>${argumentSteps(arg, calc.names)}`
    : `<div>No argument from shared ground alone: every route needs a premise the other view does not accept.</div>
      <div class="muted">${esc(needsText('A', arg.needs.A))}</div><div class="muted">${esc(needsText('B', arg.needs.B))}</div>`;
  return details(body, 'Argue from shared ground', 'Argue from shared ground: ' + claimText(c));
}

// ---- Notes per crux (stored in this browser) ----

// A short hash of a string (djb2), in base 36.
function shortHash(text) {
  let h = 5381;
  for (let i = 0; i < text.length; i++) h = (h * 33 ^ text.charCodeAt(i)) >>> 0;
  return h.toString(36);
}

const NOTE_MAX = 2000;
const noteKey = (calc, ids) => shortHash(`${calc.codes.join('#')}#${[...ids].sort().join()}`);
const loadNotes = () => { try { return JSON.parse(localStorage.atlasNotes || '{}'); } catch (e) { return {}; } };
const noteOf = (calc, ids) => String(loadNotes()[noteKey(calc, ids)] || '');

// label: the field's accessible name, which says which crux or claim it is for.
function noteField(calc, ids, label) {
  return `<textarea class="text note" maxlength="${NOTE_MAX}" placeholder="Notes for this crux" aria-label="${esc(label)}"
    onchange="app.saveNote('${noteKey(calc, ids)}', this.value)">${esc(noteOf(calc, ids))}</textarea>`;
}

// ---- Lead, counts and positions ----

// The roles of the claims in the shown cruxes (the deep groups), in one list.
const shownRoles = (res, deepIdx) => deepIdx.flatMap(i => Object.values(cruxRoles(res, res.groups[i])));

// The claims in the shown cruxes (the deep groups).
const cruxClaims = (res, deepIdx) => deepIdx.flatMap(i => res.groups[i]);

// The lead under the counts, in the same unit (claims): how many claims in cruxes are roots,
// how many follow from them, and how many are only linked.
function leadLine(res, deepIdx) {
  if (!res.groups.length) return 'The two views do not split on any atlas claim.';
  if (!deepIdx.length) return 'Every disputed claim is a direct disagreement.';
  const roles = shownRoles(res, deepIdx), count = (...r) => roles.filter(x => r.includes(x.role)).length;
  const n = count('root', 'together'), f = count('follows'), l = count('linked'), all = roles.length;
  const together = count('together') ? ' Some roots force one another: they stand or fall together.' : '';
  const rest = f ? ` ${countText(f, 'claim follows', 'claims follow')} from the roots.` : '';
  const tied = l ? ` ${countText(l, 'claim is', 'claims are')} only linked: rejected with no answer forcing ${l === 1 ? 'it' : 'them'}.` : '';
  return `${n} of the ${countText(all, 'claim', 'claims')} in cruxes ${n === 1 ? 'is a root' : 'are roots'}: no answer outside the roots forces ${n === 1 ? 'it' : 'them'}.${together}${rest}${tied}`;
}

// The top crux (the first deep group; groups sort by weight) and its roots, from cruxRoles: the one
// source for the headline, the split line and the fold. null when no crux has a deeper cause.
function topCrux(res) {
  const g = res.groups.find(x => deep(res, x));
  if (!g) return null;
  const roles = cruxRoles(res, g), roots = g.filter(c => roles[c].role === 'root' || roles[c].role === 'together');
  return { g, roles, roots, together: roots.some(c => roles[c].role === 'together') };
}

// The claims both views answered.
const sharedCount = res => Object.keys(res.a.p).filter(c => res.b.decided(c)).length;

// Where the top crux starts, and how its other claims relate: "The disagreement starts at «X».
// The rest follows from it."
function startText(top, others) {
  const handles = listText(top.roots.map(c => quoted(claimShort(c))), top.roots.length), many = top.roots.length > 1;
  const start = `starts at ${handles}${top.together ? ', which stand or fall together' : ''}.`;
  const rest = top.g.filter(c => !top.roots.includes(c)), it = many ? 'them' : 'it';
  const follows = rest.some(c => top.roles[c].role === 'follows'), linked = rest.some(c => top.roles[c].role === 'linked');
  const tail = !rest.length ? '' : follows && linked ? ` The rest follows from ${it} or is tied to ${it}.`
    : follows ? ` The rest follows from ${it}.` : ` The rest is tied to ${it}.`;
  const apart = others ? ` ${countText(others, 'other disagreement stands', 'other disagreements stand')} apart from it.` : '';
  return `The ${others ? 'main ' : ''}disagreement ${start}${tail}${apart}`;
}

// The headline of the comparison, in plain words: how many shared claims the views disagree on,
// then where the top crux starts (its roots; topCrux).
function headline(res) {
  const who = `${nameA()} and ${inSentence(otherName())}`, n = res.diff.length, m = sharedCount(res);
  if (!m) return `${who} have answered no claim in common yet.`;
  if (!n) return `${who} agree on ${m === 1 ? 'the 1 shared claim' : `all ${m} shared claims`}.`;
  const lead = `${who} disagree on ${n} of ${countText(m, 'shared claim', 'shared claims')}.`, top = topCrux(res);
  if (!top) return `${lead} ${n === 1 ? 'No other answer forces it.' : 'Each stands alone: no answer forces another.'}`;
  return `${lead} ${startText(top, res.groups.length - 1)}`;
}

// The smallest clash behind the top crux, in one sentence (inside the fold): the smallest atlas
// conflict that splits the views and holds one of the crux's roots, so it never names other claims.
function splitLine(res) {
  const top = topCrux(res), s = top && minimalSplit(res, top.roots);
  if (!s) return '';
  const handles = cs => listText(cs.map(c => quoted(claimShort(c))), cs.length);
  const given = s.shared.length ? `, given ${countText(s.shared.length, 'premise', 'premises')} both accept` : '';
  const premises = s.shared.length ? details(`<ul>${s.shared.map(c => `<li>${esc(quoted(claimText(c)))}</li>`).join('')}</ul>`,
    'The premises both accept', 'The premises both accept') : '';
  return `<div class="split">${esc(`The smallest clash behind it: ${handles(s.a)} (${inSentence(nameA())}) against ${handles(s.b)} (${inSentence(otherName())})${given}.`)}</div>${premises}`;
}

// "3 disputed claims (2 in 1 crux, 1 direct disagreement) · 1 crux from own statements · 12 claims shared".
// Every count of disagreement counts claims, except the own cruxes and the different concepts.
function countsLine(calc, deepIdx) {
  const res = calc.res, inCrux = cruxClaims(res, deepIdx).length, direct = res.groups.length - deepIdx.length;
  const split = inCrux + direct ? ` (${inCrux} in ${countText(deepIdx.length, 'crux', 'cruxes')}, ${countText(direct, 'direct disagreement', 'direct disagreements')})` : '';
  const own = calc.own.clashes.length ? ` · ${countText(calc.own.clashes.length, 'crux', 'cruxes')} from own statements` : '';
  const words = calc.concepts?.length ? ` · ${countText(calc.concepts.length, 'different concept or postulate', 'different concepts or postulates')}` : '';
  const shared = res.bothAccept.length + calc.sharedOwn.length;
  return `${countText(inCrux + direct, 'disputed claim', 'disputed claims')}${split}${own}${words} · ${countText(shared, 'claim', 'claims')} shared`;
}

// One sentence on screen for the unit the counts use.
const DIRECT_NOTE = 'A direct disagreement is a claim one view accepts and the other rejects, where no other answer forces either side.';

// A view's place in debate d: its named position, the open positions, or the nearest ones.
function placeText(r, d) {
  const s = standing(r, d);
  if (s.here) return positionHead(s.here);
  if (s.comp.length) return `consistent with ${positionCount(s.comp)}`;
  const near = closestPosition(r, d);
  if (near) return matchText(near).replace(/^./, t => t.toLowerCase());
  const list = nearestPositions(r, d), names = [...new Set(list.map(x => quoted(positionHead(x.p))))];
  return `no exact position; closest to ${orText(names)} ${differText(list[0])}`;
}

// The side of a view in debate d when d groups its named positions into families (export field
// family; free will only): the family of its position, else the family most of its nearest named
// positions share ("Side: compatibilist (2 of 3 nearest)"). '' without families.
function familySide(r, d) {
  if (!d.positions.some(p => p.family) || !d.claims.some(c => r.decided(c))) return '';
  const here = standing(r, d).here;
  if (here?.family) return `Side: ${here.family}`;
  const fams = nearestPositions(r, d).map(x => x.p.family).filter(Boolean), n = f => fams.filter(x => x === f).length;
  const top = [...new Set(fams)].sort((x, y) => n(y) - n(x));
  if (!top.length) return '';
  if (top.length > 1 && n(top[0]) === n(top[1])) return `Side: unclear (nearest: ${top.map(f => `${n(f)} ${f}`).join(', ')})`;
  return `Side: ${top[0]} (${n(top[0])} of ${fams.length} nearest)`;
}

// One view's place in debate d as a row: a position it holds in the one position format (positionHTML).
function placeRow(name, r, d) {
  const here = standing(r, d).here, side = familySide(r, d), sideLine = side ? `<div class="muted small side">${esc(side)}</div>` : '';
  return (here ? `<div class="place">${esc(name)}:${positionHTML(ATLAS, here)}</div>` : `<div>${esc(name)}: ${esc(placeText(r, d))}</div>`) + sideLine;
}

// The named position of each view in the debates both views answered in full.
function bothPositions(a, b) {
  const done = (r, d) => d.claims.every(c => r.decided(c));
  const both = ATLAS.debates.filter(d => done(a, d) && done(b, d)), off = both.some(d => offNamed(a, d) || offNamed(b, d));
  const rows = both.map(d => `<div class="def"><b>${esc(d.title)}</b>
    ${placeRow(nameA(), a, d)}${placeRow(otherName(), b, d)}</div>`).join('');
  return section('Positions', rows && rows + unnamedNote(off));
}

// The cruxes as one numbered list: atlas cruxes, then cruxes from own statements.
function cruxList(calc, deepIdx) {
  const atlas = deepIdx.map((i, n) => cruxBox(calc, i, n + 1)).join('');
  return `<ol class="cruxes">${atlas}${ownCruxItems(calc, deepIdx.length + 1)}</ol>${ownCruxNote(calc)}`;
}

// The open contradictions of view v (named name), in the one wording of every page; '' for none.
const contradictionLine = (v, name) => contradictionBlock(viewContradictions(v), name);

// The disputed claims as a compact table: the plain sentence and each view's stance. A dropped
// principle reads "rejected"; its hover note gives the exact meaning (answerTitle).
// On narrow screens each row stacks: the claim, then "Anna: … · Ben: …" (style.css, data-who).
function denseTable(res) {
  const claims = res.groups.flat();
  if (!claims.length) return '';
  const cell = (r, c, who) => `<td class="answer" data-who="${esc(who)}"${answerTitle(r, c)}>${r.decided(c) ? answerWord(r, c) : 'no answer'}</td>`;
  const rows = claims.map(c => `<tr><th scope="row">${esc(claimText(c))}</th>${cell(res.a, c, nameA())}${cell(res.b, c, otherName())}</tr>`).join('');
  return `<table class="dense"><caption class="muted">Disputed claims</caption>
    <thead><tr><th scope="col" class="claim-col">Claim</th><th scope="col">${esc(nameA())}</th><th scope="col">${esc(otherName())}</th></tr></thead>
    <tbody>${rows}</tbody></table>`;
}

// The question claim of each debate with a disputed claim, where both views answered it: the
// debate's first claim of its own (its main question).
function questionClaims(res) {
  const lead = d => d.claims.find(c => ATLAS.claims[c].home === d.id);
  return ATLAS.debates.filter(d => d.claims.some(c => res.diff.includes(c))).map(lead)
    .filter(c => c && res.a.decided(c) && res.b.decided(c));
}

// "Anna: «main claim» — rejected. Ben: accepted."
const questionLine = (res, c) => `<div class="def">${esc(`${nameA()}: ${quoted(claimText(c))} — ${answerWord(res.a, c)}. ${otherName()}: ${answerWord(res.b, c)}.`)}</div>`;
const questionLines = res => questionClaims(res).map(c => questionLine(res, c)).join('');

// What the colours of the map mean in a comparison (draw.js compareStyle).
function compareLegend() {
  const dot = (color, ring) => `<span class="dot" style="${ring ? `border: 2px solid ${color}` : `background: ${color}`}"></span>`;
  const item = (d, text) => `<span class="key">${d} ${esc(text)}</span>`;
  return `<div class="legend compare-legend muted">Map: ${item(dot(COLORS.gold), `only ${inSentence(nameA())} accepts`)}
    ${item(dot(COLORS.blue), `only ${inSentence(otherName())} accepts`)}
    ${item(dot(INK.now), 'both accept')}${item(dot(COLORS.red, true), 'disputed')}</div>`;
}

// How the comparison was worked out, in a closed fold: the name of the method, the counts, the roles
// of the claims (roots, follows, linked), the smallest clash, the cruxes and the direct disagreements.
function workedOutFold(calc, deepIdx) {
  const res = calc.res, cruxes = deepIdx.length + calc.own.clashes.length, direct = directRows(calc);
  const body = `<div class="muted small">Calculemus (Latin for 'let us calculate')</div>
    <div>${countsLine(calc, deepIdx)}</div><div class="muted">${leadLine(res, deepIdx)} ${DIRECT_NOTE}</div>${splitLine(res)}
    ${cruxes ? section('Cruxes', `<div class="muted">Disagreements with a deeper cause: other answers force them.
      The largest gaps in credence come first. Each crux ends with what settles it.</div>${cruxList(calc, deepIdx)}`, 3) : ''}
    ${direct || !cruxes ? section('Direct disagreements', `<div class="muted">One view accepts what the other rejects, with no deeper cause.</div>
      ${direct || '<div class="muted">None.</div>'}`, 3) : ''}`;
  return `<details class="fold worked-out"><summary class="muted">How this was worked out</summary>${body}</details>`;
}

// a, b: views {route, concepts, own} (viewui.js). One plain headline (headline), the claim table,
// then the mechanics in a closed fold; then the concepts, the shared ground, the positions and the summaries.
function compareView(a, b, calc = calculemus(a, b)) {
  const res = calc.res, deepIdx = res.groups.map((g, i) => i).filter(i => deep(res, res.groups[i]));
  return `${back('Atlas', 'app.home()')}
    <h1 class="name">Where the two views differ</h1>
    <div class="q headline">${esc(headline(res))}</div>${compareLegend()}
    ${contradictionLine(a, nameA())}${contradictionLine(b, otherName())}${denseTable(res)}
    ${workedOutFold(calc, deepIdx)}
    ${conceptDiffSection(calc)}
    ${section('Shared ground', sharedGround(calc) || '<div class="muted">Nothing shared yet.</div>')}
    ${bothPositions(a.route, b.route)}
    ${section('The two views', questionLines(res) + details(`<div class="def"><b>${esc(nameA())}.</b> ${esc(viewSummary(a, nameA(), questionClaims(res)))}</div>
      <div class="def"><b>${esc(otherName())}.</b> ${esc(viewSummary(b, otherName(), questionClaims(res)))}</div>`, 'Both summaries'))}
    <div class="btns"><button onclick="app.downloadBrief()">Export brief</button><button onclick="app.printBrief()">Print brief</button></div>
    ${details(`<div class="muted">${countText(res.bothReject.length, 'claim', 'claims')} rejected by both · ${countText(res.oneSided.length, 'claim', 'claims')} answered by one view only</div>`)}
    <div class="btns"><button onclick="app.endCompare()">End comparison</button></div>`;
}

// ---- Different concepts and postulates (calculemus.js conceptDiffs) ----

const DIFF_STATUS = { differ: 'different meanings in the two views', here: 'only in this view', there: 'only in the other view',
  open: `may differ: no difference in models with up to ${MAX_THINGS} things, not proved` };
const DIFF_LEAD = { we: 'Said of «we», it', something: 'If something fits it, that', holds: 'If it holds, it', itself: 'It' };

// What an item settles on one side (e), in words.
function effectText(e) {
  if (!e) return 'It makes no statement to check: it has more than one free variable.';
  const claims = cs => listText(cs.map(c => quoted(claimText(c))), 4);
  const parts = [e.follows.length ? 'entails ' + claims(e.follows) : '', e.rulesOut.length ? 'rules out ' + claims(e.rulesOut) : ''].filter(Boolean);
  const cut = e.unchecked ? ` ${countText(e.unchecked, 'claim', 'claims')} not checked: time limit.` : '';
  return `${DIFF_LEAD[e.of]} ${parts.length ? parts.join(' and ') : 'settles none of the claims the views answered'}.${cut}`;
}

// An item's name: "Definition «good»", "Postulate: every thing x is such that …".
const diffName = x => x.kind === 'postulate' ? `Postulate: ${x.label}` : `${sentenceCase(x.kind)} ${quoted(x.label)}`;

function diffRow(x) {
  const side = (name, e) => `<div class="muted">${esc(name)}: ${esc(effectText(e))}</div>`;
  return row(x.status === 'differ' ? '≠' : '·', x.status === 'differ' ? 'r' : 'muted', `<b>${esc(diffName(x))}</b>
    <span class="muted">· ${DIFF_STATUS[x.status]}</span>${x.status !== 'there' ? side(nameA(), x.here) : ''}${x.status !== 'here' ? side(otherName(), x.there) : ''}`);
}

// The definitions, basic concepts and postulates where the two views differ, and what each changes.
function conceptDiffSection(calc) {
  if (!calc.concepts?.length) return '';
  return section('Different concepts and postulates', `<div class="muted">Definitions match by name, basic concepts by text,
    postulates by formula. Each line says what the item settles among the claims either view answered.</div>
    ${calc.concepts.map(diffRow).join('')}`);
}

// The same in the brief.
function briefConcepts(calc) {
  if (!calc.concepts?.length) return [];
  const side = (name, e) => `  - ${name}: ${effectText(e)}`;
  return ['## Different concepts and postulates', '', ...calc.concepts.flatMap(x => [`- ${diffName(x)} (${DIFF_STATUS[x.status]})`,
    ...(x.status !== 'there' ? [side(nameA(), x.here)] : []), ...(x.status !== 'here' ? [side(otherName(), x.there)] : [])]), ''];
}

// Debates in which the shared view answered claims of that debate itself (home debate), with
// spill: true when it holds a single answer there (likely given in another debate).
function sharedDebates(other) {
  const own = d => d.claims.filter(c => ATLAS.claims[c].home === d.id && other.decided(c)).length;
  const all = d => d.claims.filter(c => other.decided(c)).length;
  return ATLAS.debates.filter(d => own(d)).map(d => ({ d, n: own(d), spill: all(d) < 2 }));
}

// What a shared view holds, without the parts it has none of: "Ben has 8 answers and 2 definitions."
function sharedContents(other, them) {
  const c = ui.otherConcepts, counts = [[Object.keys(other.p).length, 'answer', 'answers'], [ui.otherOwn.length, 'own statement', 'own statements'],
    [c.defs.length, 'definition', 'definitions'], [c.atoms.length, 'basic concept', 'basic concepts'], [c.posts.length, 'postulate', 'postulates']];
  const parts = counts.filter(([n]) => n).map(([n, one, many]) => countText(n, one, many));
  return parts.length ? `${them} has ${listText(parts, parts.length)}.` : `${them} has no answers yet.`;
}

// The page of an incoming link (other: the shared route; mine: this browser's route). The sharer's
// answers stay in a closed fold until this view has answered a claim the sharer answered; until
// then Compare now is off, with the reason.
function incomingView(other, mine) {
  const them = otherName(), who = inSentence(them), overlap = Object.keys(other.p).filter(c => mine.decided(c)).length;
  const sharedChip = ({ d }) => chip(`${d.title} (${debateProgressText(debateProgress(other, d))})`, `app.openDebate('${d.id}')`);
  const shared = sharedDebates(other), spill = shared.filter(x => x.spill);
  const debates = shared.filter(x => !x.spill).map(sharedChip).join('') + (spill.length
    ? `<details class="more spill"><summary class="muted">${countText(spill.length, 'debate', 'debates')} with one answer, likely given in another debate</summary>${spill.map(sharedChip).join('')}</details>` : '');
  const summary = `<div class="def">${esc(viewSummary(otherView(), them))}</div>`;
  const compare = overlap ? '<button class="acc big" onclick="app.compare()">Compare now</button>'
    : `<button class="acc big" disabled aria-describedby="noOverlap">Compare now</button>`;
  const why = overlap ? '' : `<div id="noOverlap" class="muted">Compare opens once ${esc(inSentence(nameA()))} answers a claim that ${esc(who)} answered.</div>`;
  return `${back('Atlas', 'app.home()')}<h1 class="k">Shared view</h1>
    <div class="q">A view was shared. Answer the same debates, then compare.</div>
    <div class="muted">Two views: ${esc(inSentence(nameA()))} (the answers in this browser) and ${esc(who)} (the answers from the link).
      ${esc(sharedContents(other, them))}</div>
    ${section(`Debates ${esc(who)} answered`, `<div class="chips">${debates || '<span class="muted">None.</span>'}</div>`)}
    ${overlap ? section('Summary', summary) : details(summary, esc(`See ${ui.otherName ? ui.otherName + "'s" : "the shared view's"} answers`))}
    <div class="btns wrap">${compare}<button onclick="app.presentShared()">${esc(sharedPresentLabel())}</button></div>${why}
    <div class="btns"><button class="secondary" onclick="app.adoptShared()">Make this my view</button></div>
    <div class="muted">«Make this my view» replaces the answers, view, concepts and name in this browser with the shared ones. Undo stays available.</div>`;
}

function shareView(link) {
  return `${back('Atlas', 'app.home()')}<h1 class="k">Share this view</h1>
    <div class="muted">Send this link. Whoever opens it can answer the same debates, then compare. The link carries the answers,
      the own statements, My concepts and the view's name.</div>
    <textarea id="shareLink" class="link" readonly aria-label="Share link" onclick="this.select()">${esc(link)}</textarea>
    <div class="btns"><button class="acc" onclick="app.copyLink()">Copy</button><span id="copied" class="muted"></span></div>`;
}

// ---- Share links ----

// The hash of a shared view: #route=…&concepts=…&view=…&name=… (empty parts left out).
function shareHash(r, conceptCode, ownCode, name) {
  const parts = [['route', encodeRoute(r)], ['concepts', conceptCode], ['view', ownCode], ['name', name]];
  return '#' + parts.filter(([, v]) => v).map(([k, v]) => `${k}=${encodeURIComponent(v)}`).join('&');
}

// The parts of a shared view's hash: {route, concepts, view, name}; route '' if there is none.
function parseShared(hash) {
  const q = new URLSearchParams(hash.replace(/^#/, ''));
  return { route: q.get('route') || '', concepts: q.get('concepts') || '', view: q.get('view') || '',
    name: cleanText(q.get('name'), NAME_MAX) };
}

// ---- The comparison open now, kept in this browser (atlasComparing) so a reload can show it again ----

// The other side from a shared link: shared is parseShared of the link's hash.
function setShared(shared) {
  ui.other = decodeRoute(shared.route);
  ui.otherConcepts = decodeConcepts(shared.concepts);
  ui.otherOwn = decodeOwn(ui.otherConcepts, shared.view);
  ui.otherLabel = shared.name || 'The shared view';
  ui.otherName = shared.name;
  ui.otherHash = shareHash(ui.other, shared.concepts, shared.view, shared.name);
  ui.otherShared = true;
  ui.otherPosition = null;
}

// The other side as position i of debate d.
function setPosition(d, i) {
  ui.other = positionRoute(d, d.positions[i]);
  ui.otherConcepts = null;
  ui.otherOwn = [];
  ui.otherLabel = positionPhrase(d.positions[i]);
  ui.otherName = '';
  ui.otherShared = false;
  ui.otherPosition = { debate: d.id, i };
}

// Stores the comparison open now: a shared view by its hash, a position by its debate and index.
function storeComparison() {
  const x = ui.otherShared ? { hash: ui.otherHash } : ui.otherPosition;
  if (x) localStorage.atlasComparing = JSON.stringify({ ...x, label: otherName() });
}

// The stored comparison {hash} or {debate, i}, with its label; null when there is none (or it is broken).
function storedComparison() {
  try {
    const x = JSON.parse(localStorage.atlasComparing || 'null');
    return x && (x.hash && parseShared(x.hash).route || byId[x.debate]?.positions[x.i]) ? x : null;
  } catch (e) { return null; }
}

// Sets the other side from the stored comparison. False when there is none.
function restoreComparison() {
  const x = storedComparison();
  if (!x) return false;
  if (x.hash) setShared(parseShared(x.hash));
  else setPosition(byId[x.debate], x.i);
  return true;
}

// ---- The brief (Markdown) ----

// The items of an <ol> as numbered plain lines.
const stepLines = html => [...html.matchAll(/<li>([\s\S]*?)<\/li>/g)].map((m, i) => `${i + 1}. ${plain(m[1]).replace(/\s+/g, ' ').trim()}`);

function briefReasons(c) {
  const r = ATLAS.reasons?.[c] || {};
  return [['Why accept', r.for], ['Why reject', r.against], ['Readings', r.read]].filter(([, t]) => t).map(([k, t]) => `- ${k}: ${t}`);
}

function briefArgument(calc, c) {
  const arg = sharedArgument(calc, c);
  if (arg.steps) return [`Argument from shared ground: ${argumentLead(calc, c, arg)}`, ...stepLines(argumentSteps(arg, calc.names))];
  return ['Argument from shared ground: none from shared ground alone.', `- ${needsText('A', arg.needs.A)}`, `- ${needsText('B', arg.needs.B)}`];
}

function briefClaim(calc, c) {
  const res = calc.res;
  const g = res.groups.find(x => x.includes(c)), role = cruxRoles(res, g)[c].role;
  return [`### ${quoted(claimText(c))}`, `${stances(res, c)} · ${ROLE_TAG[role]}`,
    ...briefReasons(c), ...briefArgument(calc, c), ''];
}

function briefClash(calc, k) {
  const steps = k.exact ? stepLines(calcSteps(k, calc.names)) : ['(bounded search; not a proof)'];
  return ['Clash:', ...k.parts.map(x => `- ${partWho(x)}${x.why ? ` (rationale: ${x.why})` : ''}`), 'The calculation:', ...steps, ''];
}

const briefNote = (calc, ids) => noteOf(calc, ids) ? [`Notes: ${noteOf(calc, ids)}`, ''] : [];

// The cruxes and direct disagreements of the brief.
function briefCruxes(calc, deepIdx) {
  const res = calc.res, out = [];
  deepIdx.forEach((i, n) => {
    out.push(`## Crux ${n + 1}`, '', ...roleOrder(res.groups[i], cruxRoles(res, res.groups[i])).flatMap(c => briefClaim(calc, c)));
    calc.atlas[i].filter(k => !k.restates).forEach(k => out.push(...briefClash(calc, k)));
    out.push(...briefNote(calc, res.groups[i]));
  });
  calc.own.clashes.forEach((k, j) => out.push(`## Crux ${deepIdx.length + j + 1} (own statements)`, '', ...briefClash(calc, k), ...briefNote(calc, k.parts.map(x => x.key))));
  const direct = res.groups.filter(g => !deep(res, g));
  if (direct.length) out.push('## Direct disagreements', '', ...direct.flatMap(g => [...briefClaim(calc, g[0]), ...briefNote(calc, g)]));
  return out;
}

// The whole brief: both summaries, each crux with its claims, reasons, readings,
// calculations, the shared-ground argument and the notes, then the shared ground.
function briefMarkdown(calc, a, b) {
  const res = calc.res, deepIdx = res.groups.map((g, i) => i).filter(i => deep(res, res.groups[i]));
  const shared = [...res.bothAccept.map(c => `- ${quoted(claimText(c))}`), ...calc.sharedOwn.map(x => `- ${quoted(x.text)} (own statement of both views)`)];
  const split = plain(splitLine(res).replace(/<details[\s\S]*$/, ''));
  return [`# Comparison: ${inSentence(nameA())} and ${inSentence(otherName())}`, '', headline(res), '', ...(split ? [split, ''] : []), countsLine(calc, deepIdx), leadLine(res, deepIdx), '',
    '## The two views', '', ...questionClaims(res).map(c => plain(questionLine(res, c))), '',
    `**${nameA()}.** ${viewSummary(a, nameA(), questionClaims(res))}`, '', `**${otherName()}.** ${viewSummary(b, otherName(), questionClaims(res))}`, '',
    ...briefCruxes(calc, deepIdx), ...briefConcepts(calc), '## Shared ground', '', ...(shared.length ? shared : ['Nothing shared yet.']), '',
    ...briefOwn(a, nameA()), ...briefOwn(b, otherName())].join('\n');
}

// The own statements of view v with their credences and rationales, or nothing.
function briefOwn(v, name) {
  if (!v.own.length) return [];
  const line = s => `- ${quoted(ownText(v.concepts, s))} (${pct(s.p)})${s.why ? `. Rationale: ${s.why}` : ''}`;
  return [`## Own statements of ${name}`, '', ...v.own.map(line), ''];
}

function briefView(text) {
  return `${back('Comparison', 'app.compare()')}<h1 class="k">Brief</h1>
    <div class="btns"><button class="acc" onclick="window.print()">Print</button><button onclick="app.downloadBrief()">Download Markdown</button></div>
    <div class="brief">${briefHTML(text)}</div>`;
}

// After a link is copied: what to do with it.
const COPIED_NOTE = 'Copied. Send it to anyone to compare views. They open it and press «Compare now».';

// The link to this view: its answers, own statements, concepts and name.
const viewLink = () => location.href.split('#')[0] + shareHash(route, encodeConcepts(concepts), encodeOwn(myStatements), myViewName);

Object.assign(app, {
  share() {
    app.show(shareView(viewLink()), null, '#/share');
  },

  // The result page's «Send these answers (copy link)»: the share sheet on touch screens (phones,
  // tablets) where the browser has one; else (desktop Chrome has one too), or when sharing fails, a copy of the link.
  copyAnswers() {
    const link = viewLink();
    if (!navigator.share || !matchMedia('(pointer: coarse)').matches) return app.copyAnswersLink(link);
    navigator.share({ title: 'Atlas of arguments: answers', url: link })
      .catch(e => e.name === 'AbortError' || app.copyAnswersLink(link));
  },

  // Copies the link of the answers. If copying fails: the link in a field to select and copy.
  copyAnswersLink(link) {
    const box = document.getElementById('answersLink'), done = COPIED_NOTE;
    const ok = () => { box.textContent = done; announce(done); };
    const fail = () => {
      box.innerHTML = `<label for="answersField">Copy this link:</label>
        <input id="answersField" class="search" readonly value="${esc(link)}" onfocus="this.select()">`;
      announce('Copy the link from the field.');
    };
    if (navigator.clipboard) navigator.clipboard.writeText(link).then(ok, fail);
    else fail();
  },

  // The clipboard API, or (without it, or if it fails) select and copy.
  copyLink() {
    const box = document.getElementById('shareLink'), done = ok => {
      document.getElementById('copied').textContent = ok ? COPIED_NOTE : 'Select the link and copy it.';
      announce(ok ? COPIED_NOTE : 'Select the link and copy it.');
    };
    const fallback = () => { box.select(); done(document.execCommand('copy')); };
    if (navigator.clipboard) navigator.clipboard.writeText(box.value).then(() => done(true), fallback);
    else fallback();
  },

  // shared: parseShared of the link's hash.
  loadShared(shared) {
    setShared(shared);
    app.showShared();
  },

  showShared() { app.show(incomingView(ui.other, route), () => app.showShared(), '#/shared'); },

  compare() {
    Object.assign(ui, { debate: null, question: null, selected: null });
    if (ui.otherShared) rememberCompared(ui.otherName, ui.otherHash);
    storeComparison();
    ui.crux = new Set(disagreements(route, ui.other));
    map.focusOn([...ui.crux]);
    ui.calc = calculemus(myView(), otherView());
    app.show(compareView(myView(), otherView(), ui.calc), () => app.compare(), '#/compare');
  },

  saveNote(key, text) {
    const notes = loadNotes();
    if (text.trim()) notes[key] = String(text).slice(0, NOTE_MAX); else delete notes[key];
    localStorage.atlasNotes = JSON.stringify(notes);
  },

  brief() { return briefMarkdown(ui.calc || calculemus(myView(), otherView()), myView(), otherView()); },

  downloadBrief() { downloadMarkdown(app.brief(), 'comparison-brief.md'); },

  printBrief() { app.show(briefView(app.brief()), null, '#/brief'); },

  compareWithPosition(debateId, i) {
    setPosition(byId[debateId], i);
    app.compare();
  },

  // The comparison stored in this browser (storeComparison), opened again: after a reload.
  reopenComparison() {
    if (restoreComparison()) app.compare();
    else app.home();
  },

  endCompare() {
    Object.assign(ui, { other: null, otherConcepts: null, otherOwn: null, crux: null, calc: null, otherShared: false, otherPosition: null });
    delete localStorage.atlasComparing;
    history.replaceState(null, '', location.href.split('#')[0]);
    app.home();
  },
});
