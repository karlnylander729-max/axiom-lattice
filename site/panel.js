// Panel views: pure functions from state to HTML. Buttons call `app`.
// Voice: neutral. The panel reports the state of the atlas, never "you".

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
// The site's public name: the home page's h1, tab titles, share titles, citations.
const SITE_TITLE = 'A White Whale';
// The name of home in back links («← Search»): home is the search.
const HOME_NAME = 'Search';

// A section: its title as a heading (h2; h3 inside another section), then its body.
const section = (title, body, level = 2) => body ? `<h${level} class="k">${title}</h${level}>${body}` : '';
// The list marks ● ○ ◇ ◆ · only decorate (the headings say what a list holds): hidden from screen readers.
const row = (mark, cls, html) => `<div class="row"><span class="m ${cls}"${mark && '●○◇◆·'.includes(mark) ? ' aria-hidden="true"' : ''}>${mark}</span><span>${html}</span></div>`;
const chip = (label, call) => `<button type="button" class="chip" onclick="${call}">${esc(label)}</button>`;
// The back link: quiet text at the top left ("← Search").
const back = (label, call) => `<div class="backrow"><button type="button" class="quiet back" onclick="${call}">← ${esc(label)}</button></div>`;
// The head of a debate page: the back link at the left; at the right, its tools (Send, the ⋯ menu).
const pageHead = (backHTML, tools) => `<div class="pagehead">${backHTML}<div class="head-tools">${tools}</div></div>`;
// A quiet text button that shows or hides the box with id `box` in place (toggleNuance). open: shown at first.
const revealButton = (box, label, open = false, attrs = '') =>
  `<button type="button" class="quiet reveal" aria-expanded="${open}" aria-controls="${box}" onclick="toggleNuance(this)"${attrs}>${label}</button>`;
// A link to a page with a hash route (app.js ROUTES): keyboard and new tabs work; a click opens it in place.
const pageLink = (path, call, html, attrs = '') => `<a class="more" href="${path}" onclick="${call}; return false"${attrs}>${html}</a>`;
// An action that looks like a text link.
const linkButton = (call, html, attrs = '') => `<button type="button" class="linklike" onclick="${call}"${attrs}>${html}</button>`;
const pct = p => percent(p) + '%';
// aria: a name for the summary that says what it belongs to (repeated summaries).
const details = (body, label = 'Details', aria = '') => body
  ? `<details class="fold"><summary class="muted"${aria ? ` aria-label="${esc(aria)}"` : ''}>${label}</summary>${body}</details>` : '';

// ---- Menus and sheets ----

// Opens or closes the popover menu of button b (its aria-controls); one menu at a time. Open, the
// focus goes to its first item. Escape and a click elsewhere close it (input.js).
function toggleMenu(b) {
  const box = document.getElementById(b.getAttribute('aria-controls')), open = box.hidden;
  closeMenus();
  box.hidden = !open;
  b.setAttribute('aria-expanded', String(open));
  if (open) box.querySelector('button, select')?.focus();
}

// Closes every open popover menu and word definition; returns the button of the last one closed (or null).
function closeMenus() {
  let last = null;
  for (const b of document.querySelectorAll('[aria-controls][aria-expanded="true"]')) {
    const box = document.getElementById(b.getAttribute('aria-controls'));
    if (!box?.classList.contains('popover')) continue;
    box.hidden = true;
    if (box.classList.contains('word-pop')) {  // a word's definition (telescope.js wordPop) goes
      box.remove();
      b.removeAttribute('aria-describedby');
    }
    b.setAttribute('aria-expanded', 'false');
    last = b;
  }
  return last;
}

// The ✕ of a sheet.
const closeX = call => `<button type="button" class="icon close-x" onclick="${call}" aria-label="Close">✕</button>`;

// A sheet (a dialog; from the bottom on phones) with a title and html: questions for discussion.
function openSheet(title, html) {
  let el = document.getElementById('infoSheet');
  if (!el) {
    el = Object.assign(document.createElement('dialog'), { id: 'infoSheet', className: 'sheet' });
    el.setAttribute('aria-labelledby', 'infoTitle');
    document.body.append(el);
  }
  el.innerHTML = `<div class="party-head"><h2 class="name" id="infoTitle">${esc(title)}</h2>${closeX("this.closest('dialog').close()")}</div>${html}`;
  if (!el.open) el.showModal();
}

// The plain sentence of claim c (plain/ in the export), else its precise wording.
const claimText = c => ATLAS.plain?.[c] || ATLAS.claims[c].claim;
const preciseFold = c => details(teleBlock(segsHTML(ATLAS.claims[c].segs)) + formulaBlock(c), 'Precise wording', 'Precise wording of: ' + claimText(c));

// The atlas formula of claim c, and for each of its statements the definition over base notions:
// in readable words (fol.js folReadable) and as a formula. Kept per claim.
const FORMULA_BLOCKS = new Map();
function formulaBlock(c) {
  if (!FORMULA_BLOCKS.has(c)) {
    const f = ATLAS.claims[c].formula, atoms = [...new Set(atomsIn(parse(f)))];
    FORMULA_BLOCKS.set(c, `<div class="formula small"><div class="muted">Formula: <code>${esc(f)}</code></div>${atoms.map(atomDefRow).join('')}</div>`);
  }
  return FORMULA_BLOCKS.get(c);
}

// One statement of a formula: its letter, its text, then its definition (or that it has none yet).
// Then its notes (export atomNotes: a strength note, possible cases, "we"), each as "Note: …".
function atomDefRow(a) {
  const t = atomDefinition(a) && unshadowVars(atomDefinition(a)), head = `<code>${esc(a)}</code>: ${esc(ATLAS.atoms[a])}`;
  const once = n => (ATLAS.onceNotes || []).includes(n) ? ' once' : '';
  const notes = (ATLAS.atomNotes?.[a] || []).map(n => `<div class="small atom-note${once(n)}">Note: ${esc(n)}</div>`).join('');
  if (!t) return `<div class="def">${head}<div class="muted">Not yet defined from base notions.</div>${notes}</div>`;
  return `<div class="def">${head}<div>Defined as: ${esc(folReadable(t))}.</div><div class="muted"><code>${esc(folText(t))}</code></div>${notes}</div>`;
}

// A note marked "once" (export onceNotes: the «we» note) shows under its first atom on a page
// only: later copies are removed from the page's HTML.
function onceNotes(html) {
  const seen = new Set();
  return html.replace(/<div class="small atom-note once">[^<]*<\/div>/g, m => seen.has(m) ? '' : (seen.add(m), m));
}

// Claim c as a main text: the plain sentence first, then the precise wording with its
// definition links in a small fold. Without a plain sentence: the precise wording.
function claimHTML(c, cls = 'claim') {
  if (!ATLAS.plain?.[c]) return teleBlock(segsHTML(ATLAS.claims[c].segs), cls);
  return `<div class="${cls} plain">${prose(ATLAS.plain[c])}</div>${preciseFold(c)}`;
}

// Claim c in a list: the plain sentence, then `after` (a stance), then the fold.
// One «Precise wording» fold for a list of claims (name: the list's heading), not one per answer:
// each claim with a plain sentence, then its precise wording and formula. '' when none has one.
const preciseListFold = (cs, name) => details(cs.filter(c => ATLAS.plain?.[c]).map(c => `<div class="def"><b>${esc(claimText(c))}</b>
  ${teleBlock(segsHTML(ATLAS.claims[c].segs))}${formulaBlock(c)}</div>`).join(''), 'Precise wording', `Precise wording: ${name}`);
const claimLine = (c, after = '') => `${prose(claimText(c))}${after}${ATLAS.plain?.[c] ? preciseFold(c) : ''}`;

// Answer buttons: Accept and Reject, then the in-between degrees in a quiet row under them
// (round 41: always shown). Credences stay behind the words (accept = 90%, reject = 10%).
// Reject sends DROP: for a principle (not a literal), "does not accept it". Under
// More options, a principle also gets "Believe it is false in this case" (10%, material).
const LEVELS = [[0.9, 'Accept', 'acc'], [0.7, 'Lean towards', 'acc'], [0.5, 'Undecided', ''],
                [0.3, 'Lean against', 'rej'], [0.1, 'Reject', 'rej']];
const NUANCES = LEVELS.slice(1, 4);
const isPrinciple = c => !isLiteral(parse(ATLAS.claims[c].formula));
// The name of a button for claim c: "Reject: <plain claim>".
const about = (label, c) => `aria-label="${esc(label + ': ' + claimText(c))}"`;
const falseButton = (call, c) => isPrinciple(c)
  ? `<div><button class="rej quiet false-case" onclick="${call(0.1)}" ${about('Believe it is false in this case', c)}>Believe it is false in this case</button></div>` : '';
// The answer pair: Accept and Reject, two equal choices (no colour hints at a right answer). The
// button of the answer given shows pressed (accent fill): accepted at 80% or more, rejected at 20% or
// less or as a principle (stepState).
function answerPair(route, c, call) {
  const on = side => route.decided(c) && stepState(route, c) === side;
  return `<div class="answer-pair"><button class="acc" aria-pressed="${on('accepted')}" onclick="${call(0.9)}" ${about('Accept', c)}>Accept</button>
    <button class="rej" aria-pressed="${on('rejected')}" onclick="${call(`'${DROP}'`)}" ${about('Reject', c)}>Reject</button></div>`;
}

// The nuance row (round 41: a visitor did not know the in-between answers existed behind More options):
// «Lean towards · Undecided · Lean against» right under the pair, always shown, quiet and smaller. The
// answer given shows pressed (round 42: accent text on a soft tint, quieter than the pair's fill). The dots
// between the answers are drawn by CSS (a «·» glyph sat under the buttons' middle).
function nuanceRow(route, c, call) {
  const on = p => route.decided(c) && !route.dropped(c) && route.p[c] === p;
  const one = ([p, label]) => `<button type="button" class="quiet" aria-pressed="${on(p)}" onclick="${call(p)}" ${about(label, c)}>${label}</button>`;
  return `<div class="nuance-row" role="group" aria-label="In between">${NUANCES.map(one).join('<span class="sep" aria-hidden="true"></span>')}</div>`;
}

// Under the pair: the nuance row, then one quiet row: «More options» (the rarer extras: «Believe it is
// false in this case» for a principle, then, on the question page, the parts, «Disagree with a word?»
// and the link note; none: no More options) and «Why accept or reject?», each opening its box in place.
function answerMore(route, c, call, extra = '') {
  const more = falseButton(call, c) + extra, why = whyBox(c);
  const row = (more ? revealButton('more-' + c, 'More options') : '') + (why ? revealButton('why-' + c, 'Why accept or reject?') : '');
  return `${nuanceRow(route, c, call)}${row ? `<div class="quiet-row">${row}</div>` : ''}
    ${more ? `<div class="nuance" id="more-${c}" hidden>${more}</div>` : ''}${why ? `<div class="nuance why" id="why-${c}" hidden>${why}</div>` : ''}`;
}

// A credence slider in 5% steps from min to 100, with its value shown after it.
// attrs: more attributes (onchange, id); label: its accessible name.
const slider = (p, min, attrs = '', label = 'Credence') => `<input type="range" min="${min}" max="100" step="5" value="${p}"
  aria-label="${esc(label)}" aria-valuetext="${p} percent" oninput="showPercent(this)" ${attrs}><span>${p}%</span>`;

function showPercent(input) {
  input.nextElementSibling.textContent = input.value + '%';
  input.setAttribute('aria-valuetext', input.value + ' percent');
}

// Shows or hides the box of a reveal button (revealButton: its aria-controls; else the next element).
// «More options» reads «Fewer options» while open.
function toggleNuance(button) {
  let top = button;
  while (top.parentElement) top = top.parentElement;  // also in a page not yet in the document
  const id = button.getAttribute('aria-controls'), box = id ? top.querySelector('#' + CSS.escape(id)) : button.nextElementSibling;
  box.hidden = !box.hidden;
  button.setAttribute('aria-expanded', String(!box.hidden));
  if (/^(More|Fewer) options$/.test(button.textContent)) button.textContent = box.hidden ? 'More options' : 'Fewer options';
}

// Shown once, inside More options (less is more: not under every claim).

// A credence in words when it is one of the five steps, else as a percentage.
const STEP_WORDS = { 90: 'accepted', 70: 'leaning towards', 50: 'undecided', 30: 'leaning against', 10: 'rejected' };
const credText = p => STEP_WORDS[percent(p)] || pct(p);

// An if-claim: a conditional. Only for these does a dropped principle read "rejected as a principle".
const isIfClaim = c => parse(ATLAS.claims[c].formula)[0] === 'imp';

// The exact word for a dropped principle: "rejected as a principle" for an if-claim, else "rejected".
// It shows in hover notes (answerTitle), Details, clash screens and the brief.
const exactDropWord = c => isIfClaim(c) ? 'rejected as a principle' : 'rejected';

// The plain word for a dropped principle: "rejected", the same as a material rejection.
const dropWord = () => 'rejected';

// What a dropped claim's plain "rejected" means, for its hover note.
const dropNote = c => isIfClaim(c) ? 'Rejected as a principle: not accepted as a general rule. No claim that it fails in this case.'
  : 'Not accepted as a principle. No claim that it fails in this case.';

// The hover note (title attribute) of an answer in words: the exact meaning of a dropped claim; else ''.
const answerTitle = (r, c) => r.dropped(c) ? ` title="${esc(dropNote(c))}"` : '';

// " (changed to resolve a clash)" for an answer set from a coherence prompt, else ''.
const adjustedMark = (r, c) => r.adjusted.has(c) ? ' (changed to resolve a clash)' : '';

// A named position's stance (crux.js positionRoute): "accepts" or "rejects", never "100%" / "0%".
// exact: a dropped if-claim "rejects as a principle".
const positionWord = (r, c, exact) => r.p[c] ? 'accepts' : exact && r.dropped(c) && isIfClaim(c) ? 'rejects as a principle' : 'rejects';

// The answer of route r on claim c in plain words; an answer set from a coherence prompt is marked.
const answerWord = (r, c) => r.position ? positionWord(r, c) : (r.dropped(c) ? dropWord(c) : credText(r.p[c])) + adjustedMark(r, c);

// The same with the exact word for a dropped if-claim (exactDropWord).
const exactWord = (r, c) => r.position ? positionWord(r, c, true) : (r.dropped(c) ? exactDropWord(c) : credText(r.p[c])) + adjustedMark(r, c);

// A first-order tree reads in the controlled English of fol.js.
function english(atlas, n) {
  if (isFol(n)) return folEnglish(unshadowVars(n), true);
  if (n[0] === 'atom') return atomHTML(n[1]);
  const wrap = x => ['atom', 'not'].includes(x[0]) ? english(atlas, x) : `(${english(atlas, x)})`;
  if (n[0] === 'not') return `not: ${wrap(n[1])}`;
  if (n[0] === 'imp') return `if ${wrap(n[1])}, then ${wrap(n[2])}`;
  return `${wrap(n[1])} ${n[0]} ${wrap(n[2])}`;
}

// A propositional tree in plain words; basic concepts by their text (names: id → text).
function calcEnglish(t, names = {}) {
  if (t[0] === 'atom') return esc(ATLAS.atoms[t[1]] ?? names[t[1]] ?? t[1]);
  const wrap = x => ['atom', 'not'].includes(x[0]) ? calcEnglish(x, names) : `(${calcEnglish(x, names)})`;
  if (t[0] === 'not') return `not: ${wrap(t[1])}`;
  if (t[0] === 'imp') return `if ${wrap(t[1])}, then ${wrap(t[2])}`;
  return `${wrap(t[1])} ${t[0]} ${wrap(t[2])}`;
}

// A raw formula, folded away behind "Show the logic".
const logicFold = text => `<details><summary class="muted">Show the logic</summary><div class="muted mono">${esc(text)}</div></details>`;

// Why accept, why reject and readings for claim c (the «Why accept or reject?» box), or ''.
function whyBox(c) {
  const r = ATLAS.reasons?.[c], part = (title, text) => text ? `<div class="why-part"><b>${title}.</b> ${prose(text)}</div>` : '';
  return r ? part('Why accept', r.for) + part('Why reject', r.against) + part('Readings', r.read) : '';
}

// Why accept, why reject and readings for claim c (reasons/ in the export), or ''.
function reasonsFold(atlas, c, open = false) {
  const r = atlas.reasons?.[c];
  if (!r) return '';
  const part = (title, text) => text ? `<div class="def"><b>${title}.</b> ${prose(text)}</div>` : '';
  return `<details class="reasons" ${open ? 'open' : ''}><summary class="muted" ${about('Why accept and reject', c)}>Why accept · Why reject · Readings</summary>
    ${part('Why accept', r.for)}${part('Why reject', r.against)}${part('Readings', r.read)}</details>`;
}

// What rejecting a conditional or a "not both" commits to, as the parts that must
// then all hold; null for other claims.
function rejectParts(t) {
  const both = x => x[0] === 'and' ? [...both(x[1]), ...both(x[2])] : [x];
  const neg = x => x[0] === 'not' ? x[1] : ['not', x];
  if (t[0] === 'imp') return [...both(t[1]), neg(t[2])];
  if (t[0] === 'not' && t[1][0] === 'and') return both(t[1]);
  return null;
}

// For a principle: what Reject means, and what "false in this case" commits to
// (for a conditional or a "not both", the parts that must then all hold); else ''.
function rejectLine(atlas, c) {
  const t = parse(atlas.claims[c].formula), parts = rejectParts(t);
  if (isLiteral(t)) return '';
  const words = (parts || []).map(x => calcEnglish(x));
  const text = words.length > 1 ? `${words.slice(0, -1).join(', ')}, and ${words[words.length - 1]}` : words[0];
  const material = parts ? ` False in this case means: ${text}.` : '';
  return `<div class="muted reject-line">Rejecting this means: not accepting it as a principle.
    To say it fails in this case, use More options.${material}</div>`;
}

// If-claim part answers: "The link holds, but a part is wrong". The parts of if-claim c: each
// conjunct of its "if", then its "then" part (the conclusion).
const PART_CHOICE = 'The link holds, but a part is wrong';
function ifParts(c) {
  const t = parse(ATLAS.claims[c].formula), both = x => x[0] === 'and' ? [...both(x[1]), ...both(x[2])] : [x];
  return [...both(t[1]).map(x => ({ t: x })), { t: t[2], conclusion: true }];
}

// The claim that holds part t, other than self: its formula is exactly t, or its negation. The
// debate d's claims first, then any claim. {c, p}: p is the answer that says the part is wrong
// (DROP for a claim that states the part, 0.9 for one that states its negation); null when none.
let FORMULA_KEYS = null;
function partClaim(t, d, self) {
  FORMULA_KEYS ??= Object.keys(ATLAS.claims).map(c => [c, JSON.stringify(parse(ATLAS.claims[c].formula))]);
  const yes = JSON.stringify(t), no = JSON.stringify(t[0] === 'not' ? t[1] : ['not', t]);
  const pool = [...FORMULA_KEYS.filter(([c]) => d.claims.includes(c)), ...FORMULA_KEYS];
  const hit = pool.find(([c, k]) => c !== self && (k === yes || k === no));
  return hit ? { c: hit[0], p: hit[1] === yes ? DROP : 0.9 } : null;
}

// One part as a button (its claim by claimShort), or as plain text when no claim holds it.
function partItem(d, c, part) {
  const hit = partClaim(part.t, d, c), lead = part.conclusion ? 'Conclusion: ' : '';
  if (!hit) return `<div class="muted part-none">${lead}${calcEnglish(part.t)} (no separate claim)</div>`;
  const text = lead + claimShort(hit.c), arg = hit.p === DROP ? `'${DROP}'` : hit.p;
  const does = `accept the link and ${hit.p === DROP ? 'reject' : 'accept'} this claim`;
  return `<div><button type="button" class="part" data-claim="${hit.c}" onclick="app.partAnswer('${hit.c}', ${arg})"
    aria-label="${esc(text + ' (' + does + ')')}">${esc(text)}</button></div>`;
}

// Under the answer buttons of an if-claim c in debate d: the parts choice and the hint; '' for other claims.
function partsBlock(d, c) {
  if (!isIfClaim(c)) return '';
  return `<div class="if-parts"><button type="button" class="quiet" aria-expanded="false" onclick="toggleNuance(this)" ${about(PART_CHOICE, c)}>${PART_CHOICE}</button>
    <div class="parts" hidden><div class="muted">Which part is wrong?</div>${ifParts(c).map(x => partItem(d, c, x)).join('')}
    <div class="part-confirm"></div></div></div>`;
}

// A claim that no position of debate d drops (d.links): a muted note with the debate where it can
// bite, linked to that debate's overview; '' for other claims.
function linkNote(atlas, d, c) {
  const x = d.links?.[c], to = x && atlas.debates.find(e => e.id === x.debate);
  if (!to) return '';
  const where = pageLink(`#/overview/${to.id}`, `app.openOverview('${to.id}')`, esc(quoted(to.title)));
  return `<div class="muted small link-note">Link to ${where}: ${esc(x.text)}</div>`;
}

// Whether claim x is already on the side of answer p: rejected for DROP, accepted for 0.9.
const partSide = (route, x, p) => p === DROP ? route.p[x] < 0.5 : route.p[x] > 0.5;

// The in-line question before a part answer replaces an answer on the other side.
function partConfirmHTML(route, x, p) {
  const was = route.dropped(x) ? dropWord(x) : credText(route.p[x]), arg = p === DROP ? `'${DROP}'` : p;
  return `<div class="def" role="group" aria-label="Confirm the change">This changes the answer to ${esc(quoted(claimShort(x)))} from ${was} to ${p === DROP ? 'rejected' : 'accepted'}.
    <div class="btns"><button class="acc-part" onclick="app.applyPart('${x}', ${arg})" ${about('Change the answer', x)}>Change the answer</button>
    <button onclick="closePartConfirm(this)" ${about('Keep the old answer', x)}>Keep the old answer</button></div></div>`;
}

// Closes the in-line question; the focus goes back to the part's button.
function closePartConfirm(button) {
  const box = button.closest('.part-confirm'), x = box.dataset.claim;
  box.innerHTML = '';
  box.parentElement.querySelector(`button.part[data-claim="${x}"]`)?.focus();
}

// A claim in a position label: its short handle in quotes (terms.js claimHandle).
const handleQuote = c => quoted(claimHandle(c));

// A claim's short handle in quotes as HTML, as in "Gives up: «A» and «B»" under a named position. A handle shorter than the claim is
// a mention button (terms.js mentionButton; round 37: a title was out of reach on touch screens).
const handleHTML = c => claimHandle(c) === claimText(c) ? prose(quoted(claimText(c))) : mentionButton(c);

// A text with its first letter in capitals.
const sentenceCase = t => t ? t[0].toUpperCase() + t.slice(1) : t;

// An unnamed variant as text, never a truncated claim as a name: "Unnamed variant: gives up «A»; «B»"
// (each claim in full).
const variantText = p => 'Unnamed variant: gives up ' + p.drop.map(c => quoted(claimText(c))).join('; ');

// A named position's heading: its name (sentence case), then " – " and what tells it apart from
// the other named positions of its debate with the same name (positionSuffix), if any.
const positionTitle = p => sentenceCase(p.name) + (positionSuffix(p) ? ' – ' + positionSuffix(p) : '');

// What tells a named position apart when another of its debate has the same name (derivedSuffixes).
// '' for a unique name, and for a position outside the atlas.
let suffixCache = null;
function positionSuffix(p) {
  if (!suffixCache) {
    suffixCache = new WeakMap();
    ATLAS.debates.forEach(d => derivedSuffixes(d).forEach((t, q) => suffixCache.set(q, t)));
  }
  return suffixCache.get(p) || '';
}

// For each named position of d that shares its name: the data field suffix when the export gives
// one in that group (the first position keeps the bare name); else the "also" lines (texts) that
// not every position with that name has, joined with "; ". A Map from position to text.
function derivedSuffixes(d) {
  const out = new Map(), lines = p => [].concat(p.also || []).filter(Boolean).map(x => typeof x === 'string' ? x : x.text);
  const named = d.positions.filter(p => p.named);
  for (const name of new Set(named.map(p => p.name))) {
    const same = named.filter(p => p.name === name);
    if (same.length < 2) continue;
    const shared = lines(same[0]).filter(t => same.every(q => lines(q).includes(t))), given = same.some(q => q.suffix);
    same.forEach(p => out.set(p, given ? p.suffix || '' : lines(p).filter(t => !shared.includes(t)).join('; ')));
  }
  return out;
}

// A position's name as text: a named position by its heading (positionTitle); an unnamed
// variant by what it gives up, in full (variantText).
const positionName = (atlas, p) => p.named ? positionTitle(p) : variantText(p);

// A position for display as text: the same as its short name.
const positionLabel = (atlas, p) => positionName(atlas, p);

// "The position «Name»", or for an unnamed variant "The unnamed variant that gives up «A»; «B»"
// (claims in full, no nested quotes).
const positionPhrase = p => p.named ? `The position ${quoted(positionTitle(p))}`
  : 'The unnamed variant that gives up ' + p.drop.map(c => quoted(claimText(c))).join('; ');

// A position's sources as one line: a string as it is; a list [{view, sources}] (one item per main
// view) as "view: sources · view: sources", never one merged list. '' when none.
const sourcesText = s => typeof s === 'string' ? labelLast(s) : (s || []).map(x => `${x.view}: ${labelLast(x.sources)}`).join(' · ');

// A source string with a part in the form "Label: Names" ("GRW: Ghirardi, Rimini & Weber 1986")
// reads "Names (Label)" after "Held by / see:". A label has no digits; the names have a year.
const labelLast = s => s.split('; ').map(x => x.replace(/^([^:\d]+): (.*\d.*)$/, '$2 ($1)')).join('; ');

// "Held by / see: Lewis 1981" (a string, or a list with one view), or "Held by / see — interactionism:
// Descartes 1641 · …" (a list of several views: the view names only then).
const heldByText = s => !sourcesText(s) ? '' : Array.isArray(s) && s.length === 1 ? `Held by / see: ${labelLast(s[0].sources)}`
  : `Held by / see${Array.isArray(s) ? ' — ' : ': '}${sourcesText(s)}`;

// The sources line of position p: heldByText, but a position that joins several main views
// (export combines) and cites more than one says "Combines views — a: X · b: Y": no one source
// holds the whole combination.
const holderText = p => p.combines && Array.isArray(p.sources) && p.sources.length > 1
  ? `Combines views — ${sourcesText(p.sources)}` : heldByText(p.sources);

// A named view may leave out claims its holders reject although keeping them is consistent
// (export REJECTS: the position's extra list). givenUp: the drop without them, what the view gives
// up for consistency; holdersRejectText: "Holders also reject: «A»; «B»" (claims by claimShort, or
// in full with full = true), or ''.
// A named view may also leave a dropped claim open (export SUSPENDS: the position's suspends list):
// its holders neither accept it nor its negation. leavesOpenText: "Leaves open (neither accepts nor
// denies): «A»", or ''.
const givenUp = p => p.drop.filter(c => !(p.extra || []).includes(c) && !(p.suspends || []).includes(c));
const holdersRejectText = (p, full = false) => (p.extra || []).length
  ? `Holders also reject: ${p.extra.map(c => quoted(full ? claimText(c) : claimShort(c))).join('; ')}` : '';
const leavesOpenText = (p, full = false) => (p.suspends || []).length
  ? `Leaves open (neither accepts nor denies): ${p.suspends.map(c => quoted(full ? claimText(c) : claimShort(c))).join('; ')}` : '';

// A position as HTML, the same format everywhere. A named position: its name as the headline,
// its plain line (what it holds) below, then "Gives up: «…»" in small muted text. An unnamed
// variant: "Rejects: «…»" as its label (variantHTML). Terms are definition buttons.
function positionHTML(atlas, p, lead) {
  if (!p.named) return variantHTML(p, lead);
  return `<span class="pos-name">${prose(baseName(p))}</span>${versionTag(p)}${positionBody(p)}`;
}

// A named position under its name: its plain line, any side claims, its sources and what it gives up.
function positionBody(p) {
  const plainLine = p.plain ? `<span class="pos-plain">${prose(p.plain)}</span>` : '';
  const also = fieldLine(p.also) ? `<span class="pos-plain muted">Also: ${prose(fieldLine(p.also))}</span>` : '';
  const held = holderText(p) ? `<span class="pos-held muted small">${esc(holderText(p))}</span>` : '';
  return `${plainLine}${also}${held}${givesUpHTML(p)}`;
}

// A named position's base name (sentence case), without the version suffix: the headline everywhere.
const baseName = p => sentenceCase(p.name);

// Under a base name, small: which version of that name this position is ("Version: + …"); '' for
// the first (bare) form.
const versionTag = p => positionSuffix(p) ? `<span class="pos-version muted small">Version: + ${esc(positionSuffix(p))}</span>` : '';

// "Gives up: «A», «B»", any "Holders also reject: …" and any "Leaves open …", small and muted.
function givesUpHTML(p) {
  const small = t => t ? `<span class="pos-gives muted small">${esc(t)}</span>` : '';
  return `<span class="pos-gives muted small">Gives up: ${listText(givenUp(p).map(handleHTML), givenUp(p).length)}</span>${small(holdersRejectText(p))}${small(leavesOpenText(p))}`;
}

// The named positions of a list grouped by name, in order of first appearance: [{p, versions}],
// p the first form of the name in the list, versions the other positions with that name.
function nameGroups(list) {
  const groups = new Map();
  list.filter(p => p.named).forEach(p => groups.has(p.name) ? groups.get(p.name).versions.push(p) : groups.set(p.name, { p, versions: [] }));
  return [...groups.values()];
}

// What tells a version apart from the first form of its name: its suffix, else the claims it gives
// up that the first form keeps.
const versionLabel = (p, first) => positionSuffix(p) || ('gives up ' + p.drop.filter(c => !first.drop.includes(c)).map(c => quoted(claimShort(c))).join('; '));

// The other versions of a name as one collapsed line: "Versions: + A · + B · …" (each part of the
// suffixes once); open, each version by its suffix, which opens to what it gives up. '' for none.
function versionsHTML(first, versions) {
  if (!versions.length) return '';
  const parts = [...new Set(versions.flatMap(p => versionLabel(p, first).split('; ')))];
  const one = p => `<details class="version"><summary>+ ${esc(versionLabel(p, first))}</summary>${givesUpHTML(p)}</details>`;
  return `<details class="versions"><summary class="muted small">Versions: ${esc(parts.map(t => '+ ' + t).join(' · '))}</summary>
    <div class="muted small">${countText(versions.length, 'other version', 'other versions')} of ${esc(quoted(baseName(first)))}:</div>${versions.map(one).join('')}</details>`;
}

// An unnamed variant: a small muted "A view without a name:", then "rejects «A», «B»" in normal
// weight (named positions alone are bold), its machine name in small muted text. lead: the claims
// named first (variantLeads); past them, the rest and the machine name sit in a closed "and N more" fold.
function variantHTML(p, lead = p.drop.slice(0, 2)) {
  const tag = `<span class="machine-name muted small">(listed as: ${prose(p.name)})</span>`, rest = p.drop.filter(c => !lead.includes(c));
  const label = `<span class="pos-label variant"><span class="variant-tag">A view without a name:</span> rejects ${rest.length ? lead.map(handleHTML).join(', ') : listText(lead.map(handleHTML), lead.length)}</span>`;
  if (!rest.length) return `${label} ${tag}`;
  const more = rest.map(c => `<span class="pos-gives muted">${handleHTML(c)}</span>`).join('');
  return `${label} <details class="more variant-more"><summary class="muted">and ${rest.length} more</summary>${more}${tag}</details>`;
}

// The number of named views in a list: distinct names (the versions of a name count once).
const namedViews = xs => new Set(xs.filter(p => p.named).map(p => p.name)).size;

// A count of positions with the named views: "109 positions (4 named views)"; a part of all:
// "5 of 109 positions (2 of 4 named views)". Without named positions: "23 positions".
function positionCount(list, all = list) {
  const n = namedViews(all), part = list.length !== all.length;
  const total = `${part ? list.length + ' of ' : ''}${countText(all.length, 'position', 'positions')}`;
  return n ? `${total} (${part ? namedViews(list) + ' of ' : ''}${countText(n, 'named view', 'named views')})` : total;
}

// A heading with the same counts: "Positions (109, 4 named views)", "Compatible positions (5 of 109,
// 2 of 4 named views)"; without named positions "Positions (23)".
function positionsHeading(title, list, all = list) {
  const n = namedViews(all), part = list.length !== all.length;
  const named = n ? `, ${part ? namedViews(list) + ' of ' : ''}${countText(n, 'named view', 'named views')}` : '';
  return `${title} (${part ? list.length + ' of ' : ''}${all.length}${named})`;
}

// The rest of a list past its first items, as "+ N more" that opens on click.
const moreFold = (rest, html, word = 'more') => rest.length
  ? `<details class="more"><summary class="muted">+ ${rest.length} ${word}</summary>${rest.map(html).join('')}</details>` : '';

// Positions with the named (classic) ones first: [shown, folded]. The combination variants
// fold away; without a named position, the first `limit` variants show.
function namedFirst(list, limit) {
  const named = list.filter(p => p.named), rest = list.filter(p => !p.named);
  return named.length ? [named, rest] : [rest.slice(0, limit), rest.slice(limit)];
}

// The positions of d the answers leave open; here: the one they pick out, else null;
// split: the claims whose answers differ across the open positions.
function standing(route, d, extra) {
  const comp = route.compatible(d, extra);
  const split = d.claims.filter(c => comp.some(p => p.drop.includes(c)) && comp.some(p => !p.drop.includes(c)));
  return { comp, here: comp.length === 1 ? comp[0] : null, split };
}

// Several open positions: their number and the claims that would split them.
function openText(s) {
  return `<div>Consistent with ${positionCount(s.comp)}. The answers do not pick one out.</div>
    <div class="muted">Claims that would split them: ${mentionList(s.split)}.</div>`;
}

// The other debates that share the most atoms with d (top 4): [{d, n}].
function relatedDebates(atlas, d) {
  const own = new Set(d.atoms);
  return atlas.debates.filter(x => x !== d).map(x => ({ d: x, n: x.atoms.filter(a => own.has(a)).length }))
    .filter(x => x.n).sort((x, y) => y.n - x.n || x.d.title.localeCompare(y.d.title)).slice(0, 4);
}

// A related debate as a button with its count in the words of Next (round 36: one count form on
// the result page): "Moral luck (3 of 12 answered)", "Moral luck (complete)"; no count without answers.
function relatedChip(route, d) {
  const g = debateProgress(route, d), count = g.n ? ` (${debateProgressText(g)})` : '';
  return `<button type="button" class="chip" data-debate="${d.id}" onclick="app.openDebate('${d.id}')">${esc(d.title + count)}</button>`;
}

function relatedBlock(atlas, d, route) {
  const list = relatedDebates(atlas, d).map(x => relatedChip(route, x.d)).join('');
  return section('Related debates', list && `<div class="muted">Debates that share basic statements with this one.</div>
    <div class="chips related">${list}</div>`);
}

// Home search: debates, glossary terms, positions and claims that match q (termPicks and positionPicks,
// terms.js). No base notions: they belong to the Lab, which no link opens. r: the route for the debates'
// progress badges.
function homeResults(atlas, q, r = null) {
  if (!q.trim()) return '';
  const pick = (call, html) => `<button class="pick" onclick="${call}" type="button">${html}</button>`;
  const debates = searchDebates(atlas, q)
    .map(d => pick(`app.openDebate('${d.id}')`, `<b>${esc(d.title)}</b>${r ? progressBadge(r, d) : ''}<span class="muted"> · debate</span><span class="pick-q">${esc(d.question)}</span>`));
  const claims = searchClaims(atlas, q)
    .map(c => pick(`app.showClaim('${c}')`, `${esc(claimText(c))}<span class="muted"> · claim</span>`));
  return [...debates, ...termPicks(q), ...positionPicks(q), ...claims].join('') || '<div class="muted">No matches.</div>';
}

// Search score of a text for the home search: 1000 for the whole phrase, else the number of
// query words that start a word of the text («time» does not match «sometimes»). Small words
// count only when the query has nothing else. full: the score of a text with every word.
function wordScore(q) {
  const phrase = q.trim().toLowerCase(), all = phrase.split(/\s+/).filter(Boolean);
  const words = all.some(w => !STOP_WORDS.has(w)) ? all.filter(w => !STOP_WORDS.has(w)) : all;
  const res = words.map(w => new RegExp(`(?<![\\p{L}\\p{N}])${w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`, 'u'));
  const score = text => { const t = text.toLowerCase(); return t.includes(phrase) ? 1000 : res.filter(re => re.test(t)).length; };
  return Object.assign(score, { full: words.length });
}

// Whether q names a debate: some debate title holds the whole query.
const namesDebate = (atlas, q) => atlas.debates.some(d => d.title.toLowerCase().includes(q.trim().toLowerCase()));

// The words of debate d beyond its title and question: its intro, its claims (precise and plain) and
// the glossary terms it uses (debateTerms, terms.js). Kept per debate.
const DEBATE_WORDS = new Map();
function debateWords(atlas, d) {
  if (!DEBATE_WORDS.has(d.id)) {
    const claims = d.claims.map(c => `${atlas.claims[c].claim} ${atlas.plain?.[c] || ''}`);
    DEBATE_WORDS.set(d.id, [d.summary, ...claims, ...debateTerms(d)].join(' '));
  }
  return DEBATE_WORDS.get(d.id);
}

// The number of neighbouring pairs of query words (stop words skipped) that a text holds in order,
// at most 2 words apart: «kill one to save five» finds «kills one person» and «to save five».
function pairScore(q) {
  const words = q.trim().toLowerCase().split(/\s+/).filter(w => w && !STOP_WORDS.has(w));
  const esc1 = w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const res = words.slice(1).map((w, i) => new RegExp(`(?<![\\p{L}\\p{N}])${esc1(words[i])}[\\p{L}]*(?:\\P{L}+\\p{L}+){0,2}?\\P{L}+${esc1(w)}`, 'u'));
  return text => { const t = text.toLowerCase(); return res.filter(re => re.test(t)).length; };
}

// A debate's title, question, keywords (a `keywords` field, a string or a list, when the export has one)
// and everyday phrasings (phrasings.py).
const debateHead = d => `${d.title} ${d.question} ${[].concat(d.keywords || [], d.phrasings || []).join(' ')}`;

// The debates that match q, at most 5: titles with the whole query first, then the debates whose head
// (title, question, keywords, phrasings: argMatch) holds at least half the query words: 100 per word,
// 300 for the closest single line, 400 when a line holds the query (or the query a line); plus 150 per
// pair of query words found together anywhere in the debate (pairScore); else only the number of query
// words the whole debate holds. When some debate scores 100 or more, a debate must hold every query word
// to stay: «kill one to save five» shows the ethics debates, not Time travel for its one «kill». When q
// names a debate (a title holds it), the others stay only when their head holds every query word
// (round 44: «free will» listed Capitalism and socialism for «the free market»). Round 45: generic words alone
// keep no debate (weakOnly).
function searchDebates(atlas, q) {
  const score = wordScore(q), pairs = pairScore(q), phrase = q.trim().toLowerCase(), full = score.full;
  const query = argLine(q), ixs = atlas.debates.map(argIndex), known = new Set(ixs.flatMap(ix => [...ix.stems]));
  const named = namesDebate(atlas, q), every = i => query.words.every(w => argHit(w, ixs[i], known) > 0), weak = weakOnly(atlas, query, ixs, known);
  const rank = (d, i) => {
    if (d.title.toLowerCase().includes(phrase)) return 1e6;
    if (named && !every(i) || weak(i)) return 0;
    const m = argMatch(ixs[i], query, known), all = `${debateHead(d)} ${debateWords(atlas, d)}`;
    const head = m.hits >= query.words.length / 2 ? 100 * m.hits + 300 * m.sim + (m.phrase ? 400 : 0) : 0;
    return head + 150 * pairs(all) + Math.min(score(head ? debateWords(atlas, d) : all), full);
  };
  const ranked = atlas.debates.map((d, i) => [d, rank(d, i)]), top = Math.max(0, ...ranked.map(([, k]) => k));
  const min = named ? 100 * full : top >= 100 ? full : 1;
  return ranked.filter(([, k]) => k >= min).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([d]) => d);
}

// Round 45: a query word in the heads of this many debates or more says little alone («change», «meaning», «wrong»).
const GENERIC_HEADS = 10;

// Which debates match a query of two topic words or more by one generic word alone (weak(i), debate i): all, when
// the other words are in no debate at all («tariff change» listed Fatalism for «change»); else, when some debate's
// head holds every query word, those whose head holds just one generic word («climate change»). A query of small
// words only (argContent kept them) is left as it is.
function weakOnly(atlas, query, ixs, known) {
  const hit = (w, i) => argHit(w, ixs[i], known) > 0, generic = w => ixs.filter((ix, i) => hit(w, i)).length >= GENERIC_HEADS;
  const nowhere = w => !atlas.debates.some((d, i) => hit(w, i) || wordScore(w)(debateWords(atlas, d)));
  if (query.words.length < 2 || query.words.some(w => STOP_WORDS.has(w) || ARG_FILLER.has(w)) || query.words.every(generic)) return () => false;
  if (query.words.every(w => nowhere(w) || generic(w))) return () => true;
  const full = ixs.some((ix, i) => query.words.every(w => hit(w, i)));
  return i => { const hits = query.words.filter(w => hit(w, i)); return full && hits.length === 1 && generic(hits[0]); };
}

// ---- Argument search: a query in everyday words finds its debate ----

// The words of a text: lower case, no accents, no apostrophes («isn't» → «isnt», «Gödel» → «godel»).
const argWords = t => t.toLowerCase().normalize('NFD').replace(/[\p{M}'’]/gu, '').split(/[^\p{L}\p{N}]+/u).filter(Boolean);

// Casual words that say nothing about the topic (beyond STOP_WORDS): negations and fillers.
const ARG_FILLER = new Set(['isnt', 'arent', 'dont', 'doesnt', 'cant', 'cannot', 'wont', 'didnt', 'aint', 'wasnt', 'no',
  'just', 'really', 'actually', 'even', 'me', 'us', 'them', 'im', 'ok']);
function argContent(words) {
  const content = words.filter(w => !STOP_WORDS.has(w) && !ARG_FILLER.has(w));
  return content.length ? content : words;
}

// A light stem: common endings off, twice, keeping 3 letters («machines», «machine» → «machin»).
const ARG_ENDS = ['ations', 'ation', 'ings', 'ing', 'ness', 'ies', 'ied', 'es', 'ed', 'ly', 's', 'e', 'y'];
function argStem(w) {
  for (let i = 0; i < 2; i++) {
    const end = ARG_ENDS.find(x => w.endsWith(x) && w.length - x.length >= 3);
    if (end) w = w.slice(0, -end.length);
  }
  return w;
}

// Whether a and b differ by at most one letter: one added, dropped, changed, or two neighbours swapped.
function oneEdit(a, b) {
  if (a === b) return true;
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (a[i] === b[i]) i++;
  if (a.length !== b.length) return (a.length < b.length ? a.slice(i) === b.slice(i + 1) : a.slice(i + 1) === b.slice(i));
  return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
}

// A text to match: its words joined (text), its topic words (words) and their stems.
function argLine(t) {
  const all = argWords(t), words = argContent(all);
  return { text: all.join(' '), words, stems: new Set(words.map(argStem)) };
}

// Debate d's lines (title, question, keywords, phrasings) and all their words and stems.
function argIndex(d) {
  const lines = [d.title, d.question, ...[].concat(d.keywords || [], d.phrasings || [])].map(argLine);
  return { lines, words: [...new Set(lines.flatMap(l => l.words))], stems: new Set(lines.flatMap(l => [...l.stems])) };
}

// How well query word w matches ix (an index or a line): 1 for the same stem, 0.8 when w starts a word
// (while typing), 0.6 for a typo: w has 5 letters or more, no debate has its stem, and a word is one edit away.
function argHit(w, ix, known) {
  if (ix.stems.has(argStem(w))) return 1;
  if (w.length >= 3 && ix.words.some(x => x.startsWith(w))) return 0.8;
  return w.length >= 5 && !known.has(argStem(w)) && ix.words.some(x => oneEdit(w, x)) ? 0.6 : 0;
}

// The match of query q with a debate's index ix: hits (the sum of argHit), sim (the best line: its hits
// over the larger word count of the query and the line), phrase (a line holds the whole query, or the
// query holds a line of two words or more).
function argMatch(ix, q, known) {
  const hits = l => q.words.reduce((n, w) => n + argHit(w, l, known), 0);
  const sim = Math.max(...ix.lines.map(l => hits(l) / Math.max(1, q.words.length, l.stems.size)));
  const phrase = ix.lines.some(l => ` ${l.text}`.includes(` ${q.text}`) || l.stems.size > 1 && ` ${q.text} `.includes(` ${l.text} `));
  return { hits: hits(ix), sim, phrase };
}

// The claims that match q, at most 8: the whole phrase first, then most words. When q names a
// debate, claims that match only some of its words drop out.
function searchClaims(atlas, q) {
  const score = wordScore(q), min = namesDebate(atlas, q) ? score.full : 1;
  const text = c => `${atlas.claims[c].claim} ${atlas.plain?.[c] || ''}`;
  return Object.keys(atlas.claims).map(c => [c, score(text(c))]).filter(([, k]) => k >= min)
    .sort((a, b) => b[1] - a[1]).slice(0, 8).map(([c]) => c);
}

// Big questions in everyday words: [key, question, debates]. The page #/hubs lists them (overview.js
// hubsView; no link leads there); each opens a hub page (hubView) with the debates that bear on the question.
const HUBS = [
  ['freewill', 'Do we have free will?', ['freewill', 'moral_luck', 'punishment', 'ought_can', 'libet']],
  ['god', 'Does God exist?', ['theology', 'ontological', 'sufficient_reason', 'finetuning', 'moral_argument', 'wager']],
  ['animals', 'Do animals matter?', ['animals', 'environment', 'population']],
  ['goodlife', 'What makes a life good?', ['wellbeing', 'hedonism', 'meaning_of_life', 'death']],
  ['knowledge', 'What is knowledge?', ['knowledge_analysis', 'justification', 'epistemology', 'skeptic_responses']],
  ['morality', 'Is morality objective?', ['metaethics', 'euthyphro', 'normative', 'particularism']],
  ['person', 'Who is a person over time?', ['identity', 'survival', 'persistence']]];

// The debates of a hub that the atlas has: the shorter debates (fewer claims) first; HUBS lists no
// deliberate order beyond that.
const hubDebates = (atlas, ids) => ids.map(id => atlas.debates.find(d => d.id === id)).filter(Boolean)
  .sort((x, y) => x.claims.length - y.claims.length);

// "5 claims" after a debate's name in hub and field lists.
const claimCount = d => `<span class="muted small claim-count">${countText(d.claims.length, 'claim', 'claims')}</span>`;

// A row per big question, with its progress at the right ("5/29", only when some claim has an answer);
// the badge counts the distinct claims answered over all the hub's debates (hubBadge).
function questionCards(atlas, route) {
  const card = ([key, q, ds]) => `<li><button type="button" class="qcard" onclick="app.openHub('${key}')"><span>${esc(q)}</span>${hubBadge(route, [...new Set(ds.flatMap(d => d.claims))])}</button></li>`;
  return HUBS.map(([key, q, ids]) => [key, q, hubDebates(atlas, ids)]).filter(([, , ds]) => ds.length).map(card).join('');
}

// The teacher's workflow on the Class view page, folded closed under its heading: four steps, then a 45-minute lesson plan.
function lessonBox() {
  return `<div class="lesson"><h2 class="k">Run a lesson</h2><details class="folded"><summary>Show the steps and a lesson plan</summary><ol class="steps">
    <li>Open a debate. Press «Send» and send the link to the class.</li>
    <li>The students answer the claims of the debate.</li>
    <li>On the result page, each student types a name and presses «Send». The students send their links back.</li>
    <li>Paste the links into Class view.</li></ol>
    <div class="muted">A 45-minute lesson:</div><ul class="plan">
    <li>5 minutes: show the debate's overview. Read out one of its questions for discussion.</li>
    <li>15 minutes: the students answer the claims. When answers clash, the site asks which one to give up. Ask the class for their reasons.</li>
    <li>5 minutes: the students send their links. Paste them into Class view.</li>
    <li>15 minutes: pair work. Class view pairs students who disagree on the most divided claims. Each pair argues one claim.</li>
    <li>5 minutes: show the positions reached. Close with a second question for discussion.</li></ul></details></div>`;
}

// While a comparison is open: the way back to it, and the way to end it.
const comparisonBlock = () => ui.other ? section('Comparison', `<div class="btns wrap">
  <button class="acc" onclick="app.compare()">Compare with ${esc(inSentence(otherName()))}</button>
  <button onclick="app.endCompare()">End comparison</button></div>`) : '';

// The home page is the search (index.html #home: the field and the fields' links; input.js showHome). The
// panel holds only the sr-only title and passing notes (Undo, an open comparison; app.js puts a changed
// position or a cut-off link above it).
function homeView() {
  return `<h1 class="site sr-only">${SITE_TITLE}</h1>${undoBlock()}${comparisonBlock()}`;
}

// Home's fields under the search: one tinted row per field (style.css .ft0–.ft8), its name only.
// A row opens the field's page of tiles (fieldView).
function fieldLinks() {
  const row = (f, i) => `<li><a class="field-block ft${i}" href="#/field/${encodeURIComponent(f)}" onclick="app.openField(ATLAS.fields[${i}]); return false">${esc(f)}</a></li>`;
  return `<ul class="field-blocks">${ATLAS.fields.map(row).join('')}</ul>`;
}

// A debate as a static tile: a link that opens it; a finished debate (progress.js debateFinished) has a ✓;
// a started one a thin bar along its foot, as long as the share answered (style.css .tile .bar).
function debateTile(route, d) {
  const g = debateProgress(route, d), done = debateFinished(route, d), started = g.n > 0 && !done;
  const mark = done ? '<span class="sr-only">, finished</span><span class="tick" aria-hidden="true">✓</span>'
    : started ? `<span class="sr-only">, ${g.n} of ${g.m} answered</span><span class="bar" aria-hidden="true" style="--p: ${(g.n / g.m).toFixed(2)}"></span>` : '';
  return `<li><a class="tile${done ? ' done' : started ? ' started' : ''}" href="#/debate/${d.id}" data-debate="${d.id}" onclick="app.openDebate('${d.id}'); return false"><span class="tname">${esc(d.title)}</span>${mark}</a></li>`;
}

// The tiles of field f, tinted with the field's colour.
const fieldTiles = (atlas, route, f) =>
  `<ul class="tiles ft${atlas.fields.indexOf(f)}">${atlas.debates.filter(d => d.field === f).map(d => debateTile(route, d)).join('')}</ul>`;

// The atlas (#/atlas, also the older #/map): every debate as a tile, in one block per field under the
// field's name (style.css «Atlas»). No home link leads here since the field blocks; old links still do.
function mapView(atlas, route) {
  const block = (f, i) => `<section class="fb" aria-labelledby="fh${i}"><h2 class="fh" id="fh${i}">${esc(f)}</h2>${fieldTiles(atlas, route, f)}</section>`;
  return `${back(HOME_NAME, 'app.home()')}<h1 class="sr-only">Atlas</h1><div class="board">${atlas.fields.map(block).join('')}</div>`;
}

// The name of a page a debate was opened from ({path}, app.js app.from): «Search» (home), a big question, the shared view («Ria's view»), the title of an overview's debate, a field or a term.
function pageName({ path }) {
  const [name, arg] = path.slice(2).split('/').map(decodeURIComponent);
  if (name === 'home') return HOME_NAME;
  if (name === 'hub') return HUBS.find(h => h[0] === arg)[1];
  if (name === 'hubs') return 'Big questions';
  if (name === 'atlas') return 'Atlas';
  if (name === 'shared') return ui.otherName ? `${ui.otherName}'s view` : 'The shared view';
  if (name === 'debate') return ATLAS.debates.find(d => d.id === arg).title;
  return name === 'overview' ? ATLAS.debates.find(d => d.id === arg).title : arg;
}

// The back button of a debate page (path: its route): to the page it was opened from, with that
// page's name; else to its field.
function debateBack(d, path) {
  const from = app.from?.[path];
  return from ? back(pageName(from), `app.returnFrom('${path}')`) : back(d.field, `app.openField('${d.field}')`);
}

// A field's page: its name and its debates as tiles, as in the atlas but for this field only.
function fieldView(atlas, route, f) {
  return `${back(HOME_NAME, 'app.home()')}<h1 class="name field-title">${esc(f)}</h1><div class="field-board">${fieldTiles(atlas, route, f)}</div>`;
}

// The lines that follow from the accepted claims, in claim wording only (entailedText): lines
// that only restate a rejection of route, and lines no claim states, stay hidden.
function entailedRows(atlas, ent, route, d) {
  if (ent === null) return row('!', 'r', 'The accepted claims contradict each other, so nothing follows here.');
  const denied = new Set([...route.rejected].map(c => atlas.claims[c].formula));
  const lines = ent.filter(([a, v]) => !denied.has(v ? '¬' + a : a)).map(x => entailedText(atlas, d, x)).filter(Boolean);
  return lines.length ? lines.map(t => row('⇒', 'e', t)).join('') : '';
}

// An entailed value [atom, true/false] as a claim: the claim (of d first) that states it, or
// "«claim» is false" for the claim that states the opposite; null when no claim states either.
function entailedText(atlas, d, [a, v]) {
  const ids = [...d.claims, ...Object.keys(atlas.claims)], find = f => ids.find(c => atlas.claims[c].formula === f);
  const same = find(v ? a : '¬' + a), other = same ? null : find(v ? '¬' + a : a);
  return same ? prose(claimText(same)) : other ? `${prose(quoted(claimText(other)))} is false` : null;
}

// Atom values the accepted claims of d fix, without those an accepted claim states outright.
function newEntailed(atlas, route, d) {
  const ent = route.entailed(d), said = new Set([...route.accepted].map(c => atlas.claims[c].formula));
  return ent && ent.filter(([a, v]) => !said.has((v ? '' : '¬') + a));
}

// Named positions first; the variants under "+ N variants".
// Named positions first, each name once (its other versions on one collapsed line, versionsHTML);
// the variants under "+ N variants".
function positionRows(list, limit = 6) {
  const leads = variantLeads(list), [shown, folded] = namedFirst(list, limit);
  const named = nameGroups(shown).map(g => row('◇', 'muted', positionHTML(ATLAS, g.p) + versionsHTML(g.p, g.versions))).join('');
  const more = folded.length ? `<details class="more"><summary class="muted">+ ${countText(folded.length, 'variant', 'variants')}</summary>${variantRows(folded, leads)}</details>` : '';
  return (named || variantRows(shown, leads)) + more;
}

// The claims that open the label of each unnamed variant of a list: its first two, unless another
// variant also gives up both. Then two claims picked one by one, each the claim of its own that the
// fewest of the variants still sharing the lead give up, in the order of its drop. A Map from
// position to claims. Variants that still open alike share one row (variantRows).
function variantLeads(list) {
  const vs = list.filter(p => !p.named);
  return new Map(vs.map(p => [p, variantLead(p, vs)]));
}

function variantLead(p, vs) {
  const others = lead => vs.filter(q => q !== p && lead.every(c => q.drop.includes(c)));
  if (!others(p.drop.slice(0, 2)).length) return p.drop.slice(0, 2);
  const lead = [];
  while (lead.length < Math.min(2, p.drop.length)) {
    const twins = others(lead), left = p.drop.filter(c => !lead.includes(c)), n = c => twins.filter(q => q.drop.includes(c)).length;
    lead.push(left.reduce((a, c) => n(c) < n(a) ? c : a));
  }
  return p.drop.filter(c => lead.includes(c));
}

// Unnamed variants as rows, one per lead (variantLeads): a variant alone as itself; several that
// open alike as one row "N views without a name: reject «A» and «B», each with more", their other
// claims in a closed fold, one line each. So no two rows read the same.
function variantRows(vs, leads) {
  const groups = new Map();
  vs.forEach(p => { const k = leads.get(p).join(); groups.set(k, [...(groups.get(k) || []), p]); });
  return [...groups.values()].map(g => row('◇', 'muted', g.length === 1 ? positionHTML(ATLAS, g[0], leads.get(g[0])) : twinsHTML(g, leads.get(g[0])))).join('');
}

function twinsHTML(g, lead) {
  const one = p => `<div class="pos-gives muted">+ ${p.drop.filter(c => !lead.includes(c)).map(handleHTML).join(', ')}</div>`;
  return `<span class="pos-label variant"><span class="variant-tag">${g.length} views without a name:</span> reject ${listText(lead.map(handleHTML), 2)}, each with more</span>
    <details class="more variant-more"><summary class="muted">show the ${g.length}</summary>${g.map(one).join('')}</details>`;
}

// The compatible positions of d. Before any answer in d, no list (the heading gives the counts);
// the list waits behind «Show all».
function compatibleRows(route, d, comp) {
  if (d.claims.some(c => route.decided(c))) return positionRows(comp);
  return `<div>No answers yet. All remain possible.</div>` + details(positionRows(comp, Infinity), 'Show all');
}

// The real state of the answer on claim c: "accepted", "leaning against 30%", "rejected as a principle".
function stateText(route, c) {
  const p = route.p[c], n = pct(p);
  if (route.dropped(c)) return exactDropWord(c);
  if (p === 0.5) return 'undecided';
  if (p >= 0.9) return p === 0.9 ? 'accepted' : `accepted, ${n}`;
  if (p <= 0.1) return p === 0.1 ? 'rejected' : `rejected, ${n}`;
  return p > 0.5 ? `leaning towards ${n}` : `leaning against ${n}`;
}

// One answer of a conflict or a bound, in words: "«claim» (accepted)", with its real state.
function answerText(atlas, route, x) {
  return claimLine(x.c, ` <span class="muted">(${stateText(route, x.c)})</span>`);
}

// An answer cited as a reason, on the side it counts for: "Not: «claim» (leaning against 30%)"
// when its negation does the work.
const citeText = (atlas, route, x) => (x.neg ? 'Not: ' : '') + answerText(atlas, route, x);

// Coherence bounds on an unanswered claim, shown when they bind: one sentence for the
// bound (or the range), then the answers behind each side. The arithmetic sits in Details.
// Before any nuance (only Accept and Reject so far), no percentages: plainBound. An idle if-claim
// (Route.idleReason) gets a notice first, answered or not (information, never a clash). On debate d's question
// page (d given) a rejected "if" part gets only the quiet optionalLine (round 45); the claim card keeps the note.
const capAlert = (atlas, route, c, d = null) => (d && optionalLine(route, d, c) || idleNote(route, c)) + (route.decided(c) ? '' : boundBox(atlas, route, c));

// Round 45, the owner's words: «Optional: you rejected «X».» under an if-claim whose "if" part this view's
// other answers rule out (Route.ifRuledOut). X: a rejected answer (a lean against too, as in idleReason) that
// rules it out alone (a conjunct of a conjunctive "if" part), the first in d's order; else one of a smallest
// set that does. '' when no rejection takes part (accepted claims alone: the full note, ruledOutNote).
function optionalLine(route, d, c) {
  if (!route.ifRuledOut(c)) return '';
  const base = route.ifBase(c), ante = route.trees[c][1], order = claimOrder(d), at = x => order.indexOf(x.c) + 1 || Infinity;
  const alone = base.filter(x => x.neg && !satisfiable([ante, route.signed(x)])).sort((x, y) => at(x) - at(y));
  const x = alone[0] || quickCore(base, y => route.signed(y), [ante]).find(y => y.neg);
  return x ? `<div class="optional-line muted small">Optional: you rejected ${esc(quoted(claimHandle(x.c)))}.</div>` : '';
}

// The notice on an idle if-claim: ruledOutNote when the other answers rule out its "if" part,
// thenSettledNote when they make its "then" part true; else ''.
function idleNote(route, c) {
  const why = route.idleReason(c);
  return why === 'if' ? ruledOutNote(route, c) : why === 'then' ? thenSettledNote() : '';
}

// "Rejecting «A» rules out the "if" part. So this if-claim holds here in any case. …"
function ruledOutNote(route, c) {
  const by = quickCore(route.ifBase(c), x => route.signed(x), [route.trees[c][1]]), names = by.map(x => prose(handleQuote(x.c)));
  const lead = by.every(x => x.neg) ? `Rejecting ${listText(names, 2)}` : by.every(x => !x.neg) ? `Accepting ${listText(names, 2)}`
    : `The answers on ${listText(names, 2)}`;
  // A gerund subject is singular ("Rejecting «A» and «B» rules out"); "The answers" is plural (round 36).
  return `<div class="def bound ruled-out">${lead} ${lead.startsWith('The answers') ? 'rule' : 'rules'} out the "if" part. So this if-claim holds here in any case.
    Any answer on it is about the link as a principle. No answer on it clashes with the other answers.</div>`;
}

// The other answers make the "then" part true: information only, no demand.
const thenSettledNote = () => `<div class="def bound then-settled">The other answers already make the «then» part true, so this if-claim holds here in any case.
    The question is whether the link holds as a principle. No answer on it clashes with the other answers.</div>`;

function boundBox(atlas, route, c) {
  const b = route.bounds(c);
  if (b.cap >= 100 && b.floor <= 0) return '';
  if (!usesNuance(route)) return plainBound(atlas, route, c, b);
  const given = xs => xs.map(x => '· ' + citeText(atlas, route, x)).join('<br>');
  const why = (head, xs, neg) => xs ? `<div>${head}<br>${given(xs)}${boundWhy(route, c, xs, neg)}</div>` : '';
  const vac = b.floor > 0 ? vacuousText(atlas, c, b.floorBy) : '';
  const both = b.cap < 100 && b.floor > 0;
  const capWhy = why(b.cap === 0 && !both ? 'The answers so far rule this out:' : `Above ${b.cap}%, it cannot be true together with these answers:`, b.capBy, false);
  const floorWhy = vac ? `<div>${vac}</div>` : why(b.floor === 100 && !both ? 'The answers so far entail this:' : `Below ${b.floor}%, it does not fit these answers, which together entail it:`, b.floorBy, true);
  return `<div class="def bound">${vac && !both ? '' : boundSentence(b)}${b.cap < 100 ? capWhy : ''}${b.floor > 0 ? floorWhy : ''}
    ${details(`<div class="muted">${boundSums(route, b)}</div>`)}</div>`;
}

// Whether route r has an answer other than Accept (90%) or Reject (10%, or a dropped principle):
// a step of More options, a credence, or an answer changed to resolve a clash.
const usesNuance = r => Object.keys(r.p).some(c => !r.dropped(c) && r.p[c] !== 0.9 && r.p[c] !== 0.1);

// The bounds without percentages, for answers given with Accept and Reject only: which of the two
// would clash with the answers so far. Accept clashes when the cap is below 90%, Reject when the floor is above 10%.
function plainBound(atlas, route, c, b) {
  const answers = xs => listText(xs.map(x => `${x.neg ? 'the rejection of ' : ''}${prose(handleQuote(x.c))}`), xs.length);
  const vac = b.floor > 0 ? vacuousText(atlas, c, b.floorBy) : '';
  const acc = b.cap < 90 ? `<div>Accepting this would clash with ${answers(b.capBy)}.${boundWhy(route, c, b.capBy, false)}</div>` : '';
  const rej = vac ? `<div>${vac}</div>` : b.floor > 10 ? `<div>Rejecting this would clash with ${answers(b.floorBy)}.${boundWhy(route, c, b.floorBy, true)}</div>` : '';
  return acc || rej ? `<div class="def bound">${acc}${rej}</div>` : '';
}

// The bound in one sentence: a range when both sides bind; none when the plain cases say it all.
function boundSentence(b) {
  const lead = 'Given the other answers, a belief in this claim';
  if (b.cap < 100 && b.floor > 0) {
    return b.floor > b.cap ? `<div>No degree of belief in this claim fits the other answers: they ask for at least ${b.floor}% and at most ${b.cap}%.</div>`
      : `<div>${lead} between ${b.floor}% and ${b.cap}% fits them. A belief outside that range would not fit them.</div>`;
  }
  if (b.cap > 0 && b.cap < 100) return `<div>${lead} above ${b.cap}% would not fit them.</div>`;
  if (b.floor > 0 && b.floor < 100) return `<div>${lead} below ${b.floor}% would not fit them.</div>`;
  return '';
}

// The arithmetic of the bounds: the chances that each cited answer is wrong add up to the room left.
function boundSums(route, b) {
  const sum = xs => xs.length > 1 ? xs.map(x => route.doubtOf(x) + '%').join(' + ') + ' =' : '';
  const cap = b.cap < 100 ? `<div>Upper bound: the chances that the cited answers are wrong (on the side cited) add up to ${sum(b.capBy)} ${b.cap}%. So at most ${b.cap}% for this claim.</div>` : '';
  const floor = b.floor > 0 ? `<div>Lower bound: the chances that the cited answers are wrong (on the side cited) add up to ${sum(b.floorBy)} ${100 - b.floor}%. So at least ${b.floor}% for this claim.</div>` : '';
  return cap + floor;
}

// For an if-claim that holds only because the answers in `by` make its "if" part false (rejections)
// or its "then" part true (acceptances): a sentence that says so, and what Reject means; else ''.
function vacuousText(atlas, c, by) {
  const t = parse(atlas.claims[c].formula), w = t[0] === 'imp' && ifThenWorlds(atlas, t, by);
  const negs = by.filter(x => x.neg), poss = by.filter(x => !x.neg), names = xs => listText(xs.map(x => prose(handleQuote(x.c))), 2);
  const lead = !w ? '' : negs.length && !w.ifHolds && w.thenFails ? `Rejecting ${names(negs)}`
    : poss.length && w.ifHolds && !w.thenFails ? `Accepting ${names(poss)}` : '';
  return lead ? `${lead} already makes this if-claim hold here. The question is whether the link holds as a principle.
    <div class="muted reject-note">Rejecting this means: not accepting it as a principle.</div>` : '';
}

// Over the worlds where the answers `by` all hold: whether the "if" part of conditional t can hold
// and whether its "then" part can fail. {ifHolds, thenFails}, or null with too many statements.
function ifThenWorlds(atlas, t, by) {
  const trees = by.map(x => x.neg ? ['not', parse(atlas.claims[x.c].formula)] : parse(atlas.claims[x.c].formula));
  const atoms = [...new Set([...atomsIn(t), ...trees.flatMap(atomsIn)])];
  if (atoms.length > 16) return null;  // answers from several debates: too many worlds to check
  let ifHolds = false, thenFails = false;
  for (let m = 0; m < 1 << atoms.length; m++) {
    const w = Object.fromEntries(atoms.map((a, k) => [a, !!(m >> k & 1)]));
    if (!trees.every(x => evaluate(x, w))) continue;
    ifHolds ||= evaluate(t[1], w);
    thenFails ||= !evaluate(t[2], w);
  }
  return { ifHolds, thenFails };
}

// Non-blocking: firm answers that cannot all be right, though the credences are coherent.
function noticeBlock(atlas, route) {
  const k = ui.notice;
  if (!k) return '';
  const items = k.items.map(x => '· ' + citeText(atlas, route, x)).join('<br>');
  return `<div class="alert soft"><b>As flat-out beliefs, these answers cannot all be right:</b><br>${items}
    <div class="muted">The degrees of belief leave room for doubt, as in the lottery paradox. ${LOWER_NOTE}
    <details><summary>Why</summary>The chances that each answer is wrong add up to ${k.doubts}%. Coherence needs at least 100%.</details></div></div>`;
}

// Simple claims first, then the conditionals that connect them. Round 45: an if-claim never comes before a
// claim of d whose answer alone can rule out its "if" part (settlesIf), so that answer is asked first; else the
// order stays. Only the asking order: answers and links name claims by id. Kept per debate.
const CLAIM_ORDERS = new Map();
function claimOrder(d) {
  if (CLAIM_ORDERS.has(d.id)) return CLAIM_ORDERS.get(d.id);
  const simple = c => /^¬?[A-Za-z]+$/.test(ATLAS.claims[c].formula), left = [...d.claims.filter(simple), ...d.claims.filter(c => !simple(c))];
  const before = new Map(left.map(c => [c, left.filter(x => settlesIf(x, c))])), out = [];
  while (left.length) {
    const i = left.findIndex(c => before.get(c).every(x => out.includes(x)));
    out.push(left.splice(Math.max(i, 0), 1)[0]);  // a cycle (none in the data): the first left
  }
  CLAIM_ORDERS.set(d.id, out);
  return out;
}

// Whether an answer on claim x alone can rule out the "if" part of if-claim c: accepting x, or rejecting x where a
// rejection says x is false (no if-claim: Reject drops it, a lean against doubts the link; Route.signed).
function settlesIf(x, c) {
  const t = parse(ATLAS.claims[c].formula), u = parse(ATLAS.claims[x].formula);
  if (x === c || t[0] !== 'imp') return false;
  return !satisfiable([t[1], u]) || u[0] !== 'imp' && !satisfiable([t[1], ['not', u]]);
}

// The parts of a claim as letters A, B, C, and (in Details) how they combine:
// "if (A and B), then not C". '' for a claim that is one statement.
function builtFrom(atlas, c) {
  const tree = parse(atlas.claims[c].formula), atoms = [...new Set(atomsIn(tree))];
  if (tree[0] === 'atom') return '';
  const letter = a => 'ABCDEFGHIJ'[atoms.indexOf(a)];
  const shape = n => {
    if (n[0] === 'atom') return letter(n[1]);
    const wrap = x => ['atom', 'not'].includes(x[0]) ? shape(x) : `(${shape(x)})`;
    if (n[0] === 'not') return `not ${wrap(n[1])}`;
    if (n[0] === 'imp') return `if ${wrap(n[1])}, then ${wrap(n[2])}`;
    return `${wrap(n[1])} ${n[0]} ${wrap(n[2])}`;
  };
  const rows = atoms.map(a => row(letter(a), 'muted', atomHTML(a))).join('');
  return teleBlock(rows) + details(`<div class="muted">The claim reads exactly: <b>${shape(tree)}</b>.</div>`);
}

// ---- Positions from the view's own statements (view.js ownEntailments) ----

// The claims of d the view's own statements and links settle, when the toggle is on; else null.
function ownExtra(route, d) {
  if (!ui.countOwn) return null;
  return ownEntailments({ route, concepts, own: typeof myStatements === 'undefined' ? [] : myStatements }, d);
}

// Whether the view has own statements or link statements for the toggle to count.
const hasOwnParts = () => (typeof myStatements !== 'undefined' && myStatements.length > 0) || concepts.premises().length > 0;

// The toggle, and what it adds to the position filter; '' when the view has nothing of its own to count.
function countOwnBlock(extra) {
  if (!hasOwnParts()) return '';
  const box = `<label class="muted"><input type="checkbox" ${extra ? 'checked' : ''} onchange="app.toggleCountOwn()">
    Also count what this view's own statements imply</label>`;
  if (!extra) return box + '<div class="muted">Positions use only answered claims.</div>';
  const said = (set, verb) => set.size ? `<div class="muted">${verb}: ${listText([...set].map(c => esc(quoted(claimText(c)))), set.size)}.</div>` : '';
  const none = extra.inconsistent ? 'The own statements and links contradict each other, so they are not counted.'
    : 'The own statements and links settle no open claim of this debate.';
  const found = said(extra.accepted, 'Also counted as accepted (entailed)') + said(extra.rejected, 'Also counted as rejected (ruled out)');
  return box + `<div class="muted">Positions use the answered claims and what the view's own statements and links prove.</div>` +
    (found || `<div class="muted">${none}</div>`);
}

// After every 5 answers in debate d: where the view stands so far. Does not block answering.
// The positions themselves are listed once, under «Compatible positions».
function midwayCard(atlas, route, d) {
  const g = debateProgress(route, d), n = g.n, left = g.m - g.n;  // round 45: optional claims are not left
  if (!n || n % 5 || !left) return '';
  const s = standing(route, d), x = namedMatch(route, d);  // a match with extra rejections (round 35)
  const body = x ? `<div>${prose(matchText(x))}.</div>` : s.here ? `<div>Only ${prose('t' + positionPhrase(s.here).slice(1))} fits the answers so far.</div>`
    : s.comp.length ? openText(s) : '<div class="muted">No named position fits all the answers so far.</div>';
  return `<div class="midway"><b>Where this view stands so far</b>${body}
    <div class="muted">${countText(left, 'claim', 'claims')} left.</div></div>`;
}

// Claim c as the one thing on the question page: its plain sentence with its terms and disputed words
// as definition buttons (terms.js askSegs; else its precise wording with its definition links), 20px.
// The precise wording is on the claim card (More about this claim).
const askedClaim = c => ATLAS.plain?.[c] ? `<div class="claim ask plain">${segsHTML(askSegs(c))}</div>` : teleBlock(segsHTML(ATLAS.claims[c].segs), 'claim ask');

// The first claim's lead: the debate's question, then «Background» that shows its summary in place.
const debateLede = d => `${proseBlock(d.question, 'q lede')}<div class="quiet-row">${revealButton('bg-' + d.id, 'Background')}</div>
  <div class="nuance background" id="bg-${d.id}" hidden>${proseBlock(d.summary, 'muted')}</div>`;

function questionView(atlas, route, d, c) {
  const i = claimOrder(d).indexOf(c), extra = ownExtra(route, d), comp = route.compatible(d, extra), call = p => `app.answer(${p})`;
  const more = partsBlock(d, c) + contestBlock(route, d, c);
  const send = sendSheet(route, d);  // argument search: Send on every question page again (Send now before answers)
  return `${noticeBlock(atlas, route)}${pageHead(debateBack(d, '#/debate/' + d.id), send + debateMenu(d, c))}
    ${threadHeader(route, d)}<h1 class="name">${esc(d.title)}${contradictionBadge(debateContradictions(resultViewOf(route), d))}</h1>
    ${i === 0 ? debateLede(d) : ''}${claimStepper(route, d, c)}
    ${askedClaim(c)}${capAlert(atlas, route, c, d)}
    ${answerPair(route, c, call)}${answerMore(route, c, call, more + linkNote(atlas, d, c))}
    ${midwayCard(atlas, route, d)}${openPositions(route, d, comp, extra)}`;
}

// One quiet line under the answers once the debate has answers: "4 of 5 positions still open ›". It
// opens in place: what follows (entailed), the toggle for own statements, then the compatible positions
// (each by its name; its summary on a tap). No position left: why, and the changes that reach one.
function openPositions(route, d, comp, extra) {
  if (!d.claims.some(c => route.decided(c))) return '';
  const ent = section('Entailed', entailedRows(ATLAS, newEntailed(ATLAS, route, d), route, d), 3);
  const none = comp.length ? '' : zeroPositionsBlock(route, d, extra) + debateNote(route, d);
  const line = comp.length ? `${comp.length} of ${countText(d.positions.length, 'position', 'positions')} still open` : 'No position fits these answers';
  return `<div class="quiet-row open-line">${revealButton('open-' + d.id, line, false, ' data-positions')}</div>
    <div class="nuance open-positions" id="open-${d.id}" hidden>${ent}${none}${countOwnBlock(extra)}${compactRows(comp)}</div>`;
}

// Positions in a short list: each named view once, by its name, its summary and sources in a fold;
// the unnamed variants under «+ N variants».
function compactRows(list) {
  const groups = nameGroups(list), variants = list.filter(p => !p.named), leads = variantLeads(list);
  const one = g => `<details class="pos-compact"><summary>${prose(baseName(g.p))}</summary>${positionBody(g.p)}${versionsHTML(g.p, g.versions)}</details>`;
  const rest = variants.length ? variantRows(variants, leads) : '';
  if (!groups.length) return rest;
  return groups.map(one).join('') + (rest ? `<details class="more"><summary class="muted">+ ${countText(variants.length, 'variant', 'variants')}</summary>${rest}</details>` : '');
}

// ---- Claim stepper (question and result pages): one dot per claim of the debate ----
// Each dot is a button that opens its claim; its state shows by colour and by a second cue
// (fill, cross, half fill, dotted or double ring), and is in its name ("Claim 3: rejected").

// The state of claim c: answered as accepted (80% or more), rejected (20% or less, or a dropped
// principle) or leaning (between, undecided too); open as settled (the other firm answers entail
// it, as for an idle if-claim), ruled-out (they entail its negation) or open.
function stepState(route, c) {
  if (route.decided(c)) {
    const p = route.p[c];
    return route.dropped(c) || p <= 0.2 ? 'rejected' : p >= 0.8 ? 'accepted' : 'leaning';
  }
  if (route.support(c, false, true)) return 'ruled-out';
  return route.support(c, true, true) ? 'settled' : 'open';
}

// The state of claim c in words, for its dot's name: the answer (stateText), else the open state.
const OPEN_WORDS = { open: 'open', settled: 'open; the other answers make it true', 'ruled-out': 'open; the other answers rule it out' };
const stepWords = (route, c, s) => route.decided(c) ? stateText(route, c) : OPEN_WORDS[s];


// Round 43: which in-between answer a leaning dot holds (all three drew the same half-filled dot): towards (the
// lower half in the accent, as before), even (undecided: a bar across the middle) or against (the lower half grey).
const leanClass = (route, c, s) => s !== 'leaning' ? '' : route.p[c] > 0.5 ? ' lean-for' : route.p[c] < 0.5 ? ' lean-against' : ' lean-even';

// Dots only: a small dot per claim of debate d in claimOrder, no visible text. The row's name says
// "Claim 2 of 5" (c: the claim shown; none on the result page); each dot names its claim and state.
// ← and → on a dot step through the claims. The dots are one Tab stop (round 40: each was one): the
// current dot, else the first; the arrows move between them. A finished debate: a small ✓ after the
// dots. A claim with an answer, or an optional one (round 45): «Next ›» at the right end. Round 42: a debate of more than STEP_ROW claims
// wraps on a phone into two even rows (--cols), so «Next ›» keeps one line beside them. Round 43: from 11 claims
// (12 with ✓ and «Next ›» wrapped 11 + 1 at 390px).
const STEP_ROW = 10;
function claimStepper(route, d, c = null) {
  const order = claimOrder(d), i = order.indexOf(c), stop = i < 0 ? order[0] : c;
  const dot = (x, k) => {
    const s = stepState(route, x), cur = x === c;
    return `<button type="button" class="step ${s}${leanClass(route, x, s)}${cur ? ' cur' : ''}"${cur ? ' aria-current="step"' : ''} tabindex="${x === stop ? 0 : -1}" onclick="app.ask('${x}')"
      title="${esc(claimText(x))}" aria-label="${esc(`Claim ${k + 1}: ${stepWords(route, x, s)}`)}"></button>`;
  };
  const name = c ? `Claim ${i + 1} of ${order.length}` : 'Claims of this debate';
  const next = c && (route.decided(c) || optionalClaim(route, c)) ? '<button type="button" class="quiet step-next" onclick="app.next()">Next ›</button>' : '';
  const done = debateFinished(route, d) ? `<span class="steps-done" role="img" aria-label="All ${debateProgress(route, d).m} claims answered">✓</span>` : '';
  const cols = order.length > STEP_ROW ? ` style="--cols: ${Math.ceil(order.length / 2)}"` : '';
  return `<nav class="stepper" aria-label="${name}"><div class="steps"${cols} onkeydown="stepKey(event)">${order.map(dot).join('')}</div>${done}${next}</nav>`;
}

// ← and → on a dot of the stepper: the claim before or after it, and the focus on its dot.
function stepKey(e) {
  const dots = [...e.currentTarget.children], i = dots.indexOf(document.activeElement), j = i + (e.key === 'ArrowRight') - (e.key === 'ArrowLeft');
  if (i < 0 || j === i || j < 0 || j >= dots.length) return;
  e.preventDefault();
  dots[j].click();
  panel.querySelectorAll('.stepper .step')[j]?.focus();
}

// The credence that moves answer x of an incoherent conflict k just far enough to make
// k coherent, in percent; null when that is no new step (0-100, not 90 or 10).
function enoughFor(route, k, x) {
  const now = percent(route.p[x.c]), gap = 100 - k.doubts, enough = x.neg ? now + gap : now - gap;
  return enough >= 0 && enough <= 100 && enough !== 90 && enough !== 10 ? enough : null;
}

// The credence that makes k coherent while x keeps its side (accepted stays above 50%,
// rejected below), or null.
function softer(route, k, x) {
  const enough = enoughFor(route, k, x);
  return enough !== null && (x.neg ? enough < 50 : enough > 50) ? enough : null;
}

// Answers as quoted claims: "«A», «B» and «C»". says: rejections read as not-«C».
const quoteItems = (xs, says = false) => listText(xs.map(x => prose((says && x.neg ? 'not-' : '') + quoted(claimText(x.c)))), xs.length);

// "«A» entails «C»", "«A», «B» and «C» together entail «D»", or (no rejection
// among them) "«A» and «B» cannot all be true".
function entailText(atlas, k) {
  const negs = k.items.filter(x => x.neg), rest = k.items.filter(x => !x.neg);
  if (negs.length !== 1 || !rest.length) return `${quoteItems(k.items)} cannot all be true.`;
  return `${quoteItems(rest)} ${rest.length > 1 ? 'together entail' : 'entails'} ${quoteItems(negs)}.`;
}

// Whether the answers of conflict k, each on the side the visitor holds (undecided ones left
// out), are logically consistent. Then only the degrees of belief clash, not the answers.
function credalOnly(route, k) {
  return satisfiable(k.items.filter(x => route.p[x.c] !== 0.5).map(x => route.signed(route.held(x.c))));
}

const capital = s => s[0].toUpperCase() + s.slice(1);

// The clash as one list: each answer on its own line with its real state, and (act) its actions
// inline. Without act (the alert region): one short sentence on why they clash after the list.
// Answers that are consistent but too confident get the credence wording (credenceChain).
function clashChain(atlas, k, route, act = null) {
  if (credalOnly(route, k)) return credenceChain(route, k, act);
  const held = k.items.map(x => route.held(x.c)), negs = held.filter(x => x.neg), rest = held.filter(x => !x.neg);
  const lead = k.items.length > 4 ? `These ${k.items.length} answers of this view cannot all be true. Pick one to give up:` : 'Pick one to give up:';
  const item = x => `<li>${capital(stateText(route, x.c))}: ${prose(quoted(claimText(x.c)))}${act ? act(k.items.find(y => y.c === x.c)) : ''}</li>`;
  const why = act ? '' : ` <div class="muted">${clashWhy(route, k)}</div>`;
  return `<div>${lead}</div> <ul class="clash-list">${[...rest, ...negs].map(item).join('')}</ul>${why}`;
}

// Why the answers of a logical clash k cannot all be right, in one sentence.
function clashWhy(route, k) {
  const held = k.items.map(x => route.held(x.c)), negs = held.filter(x => x.neg), rest = held.filter(x => !x.neg);
  const firm = k.items.every(x => route.p[x.c] >= 0.9 || route.p[x.c] <= 0.1);
  if (negs.length !== 1 || !rest.length || !firm) return 'These cannot all be true.';
  return rest.length > 1 ? 'The accepted claims together entail the rejected one.' : 'The accepted claim entails the rejected one.';
}

// ---- Why these cannot all hold: a derivation in plain words (derive.js clashDerivation) ----
// A premise {tree, id, neg, text, note, hypo}: tree as held; id an atlas claim (else text and note,
// "own statement" or "link statement"); neg a rejection; hypo an answer only supposed (a bound:
// "Suppose «X» is accepted").

// A statement in a derivation as {html, neg, claim}: the claim that states it or its opposite
// (claimMention: in full the first time in the steps, then its handle); else its plain words.
function stepPart(t, ids) {
  const hit = partClaim(t, { claims: ids }, null), neg = hit ? hit.p !== DROP : t[0] === 'not';
  return { neg, claim: !!hit, html: hit ? claimMention(hit.c) : calcEnglish(neg ? t[1] : t) };
}

// One part in words (round 38: «X» is false, not not-«X»): "«X» is false", "it is false that …";
// marked (a list with a false part): a true part as "«X» is true", so each part reads alone.
const factText = (s, marked) => s.neg ? (s.claim ? `${s.html} is false` : `it is false that ${s.html}`) : marked && s.claim ? `${s.html} is true` : s.html;

// The parts of a conjunction.
const conjuncts = t => t[0] === 'and' ? [...conjuncts(t[1]), ...conjuncts(t[2])] : [t];

// Statements ts as one list: "«A» and «B»", or with a false part "«A» is true and «B» is false".
function stepList(ts, ids) {
  const ps = ts.flatMap(conjuncts).map(t => stepPart(t, ids)), marked = ps.length > 1 && ps.some(x => x.neg);
  return listText(ps.map(x => factText(x, marked)), 9);
}

// An if-claim's parts. Accepted: ": if «A» and «B», then «C»". Rejected (neg): what must then all
// hold: "«A» is true, «B» is true and «C» is false". '' for other claims.
function ifStepText(c, neg, ids) {
  const t = c ? parse(ATLAS.claims[c].formula) : null;
  if (t?.[0] !== 'imp') return '';
  return neg ? stepList([t[1], plainPremise(notTree(t[2]))], ids) : `: if ${stepList([t[1]], ids)}, then ${stepList([t[2]], ids)}`;
}

// One premise as a step; last: it closes the clash ("But …"). A rejected one: "«X» is rejected, so it
// is false." (an if-claim: "so «A» is true and «C» is false").
function premiseStep(p, ids, last) {
  const label = p.id ? claimMention(p.id) : prose(quoted(p.text)), parts = ifStepText(p.id, p.neg, ids);
  const but = last ? 'But ' : '', kind = p.id ? '' : ` (${p.note})`, so = `so ${parts || 'it is false'}`;
  if (p.neg && p.tree?.[0] === 'imp') return doubtStep(p, label, ids, last);
  if (p.hypo) return p.neg ? `Suppose ${label} is rejected, ${so}.` : `Suppose ${label} is accepted${parts}.`;
  if (p.neg) return `${but}${label}${kind} is rejected, ${so}.`;
  return last ? `But ${label}${kind} is accepted${parts}.` : `${label} (${p.id ? 'accepted' : p.note})${parts}.`;
}

// A doubted link (Route.doubtedLink) as a step: "«X» is doubted, so: if «A», then «C» is false."
function doubtStep(p, label, ids, last) {
  const t = p.tree, link = `if ${stepList([t[1]], ids)}, then ${stepList([t[2]], ids)}`;
  return `${p.hypo ? 'Suppose ' : last ? 'But ' : ''}${label} is doubted, so: ${link}.`;
}

// Round 44: what leaning against an if-claim says, once on a clash that holds one (LINK_DOUBT_NOTE).
const LINK_DOUBT_NOTE = 'Leaning against an if-claim doubts the link: if the first part holds, the last part more likely fails. It does not say that the first part holds.';
const linkDoubtNote = (route, k) => k.items.some(x => x.neg && route.doubtedLink(x.c)) ? `<div class="muted link-doubt">${LINK_DOUBT_NOTE}</div>` : '';

// The steps of a derivation as list items; the last one ends in the clash.
function clashStepItems(premises, r, ids) {
  const from = s => s.from.length ? ` (from steps ${listText(s.from.map(String), 9)})` : '';
  const items = r.steps.map((s, i) => 'premise' in s ? premiseStep(premises[s.premise], ids, i === r.steps.length - 1 && i > 0)
    : `So ${stepList([s.tree], ids)}${from(s)}.`);
  items[items.length - 1] += ` Steps ${r.pair[0]} and ${r.pair[1]} cannot both hold.`;
  return items;
}

// Why the premises cannot all hold, as an ordered list: at most CLASH_STEPS steps, the rest in a fold
// "and N more steps". When the simple rules stall: the premises, then the full check. Each claim
// shows in full the first time in the steps, then by its handle (round 38).
const CLASH_STEPS = 6;
function clashStepsHTML(premises, shown = []) {
  const ids = premises.map(p => p.id).filter(Boolean), r = clashDerivation(premises.map(p => p.tree)), page = mentioned;
  mentioned = new Set(shown);
  try {
    return stepsList(r ? clashStepItems(premises, r, ids)
      : [...premises.map(p => premiseStep(p, ids, false)), 'A check of every case shows that these cannot all hold together.']);
  } finally {
    mentioned = page;
  }
}

// The steps as an ordered list of at most CLASH_STEPS items; the rest in a fold, numbered on.
function stepsList(items) {
  const li = xs => xs.map(x => `<li>${x}</li>`).join('');
  const rest = items.length - CLASH_STEPS, n = rest > 0 ? CLASH_STEPS : items.length;
  const more = rest > 0 ? details(`<ol class="clash-steps" start="${n + 1}">${li(items.slice(n))}</ol>`, `and ${countText(rest, 'more step', 'more steps')}`) : '';
  return `<ol class="clash-steps">${li(items.slice(0, n))}</ol>${more}`;
}

// The premises of a logical clash k of route: each answer on its held side (undecided ones left out).
const clashPremises = (route, k) => k.items.filter(x => route.p[x.c] !== 0.5).map(x => route.held(x.c))
  .map(x => ({ tree: route.signed(x), id: x.c, neg: x.neg }));

// The section on a clash screen: the heading, then the steps.
const CLASH_WHY = 'Why these cannot all hold';
// shown: claims the page already shows in full (the clash cards): the steps name them by their handles.
const clashWhyBlock = (premises, shown = []) => `<div class="clash-why">${section(CLASH_WHY, clashStepsHTML(premises, shown), 3)}</div>`;

// The same, folded (bounds, My view): closed until opened.
const clashWhyFold = (premises, label = CLASH_WHY) => details(clashStepsHTML(premises), label);

// The parts of a view's contradiction k (view.js conflictOf) as premises.
const partPremises = k => k.parts.map(x => ['accept', 'reject'].includes(x.kind) ? { tree: x.tree, id: x.id, neg: x.kind === 'reject' }
  : { tree: x.tree, text: x.text, note: x.kind === 'link' ? 'link statement' : 'own statement' });

// Why the answers `by` (cited sides) rule out claim c on side neg (a bound): the answers, then c as supposed.
const boundWhy = (route, c, by, neg) => clashWhyFold([...by.map(x => ({ tree: route.signed(x), id: x.c, neg: x.neg })),
  { tree: route.signed({ c, neg }), id: c, neg, hypo: true }]);

// A credence clash in which one answer is too weak: the other answers (by), on the sides held,
// entail the held side (x) of the one answer of k that is on the far side, so a belief in x
// below floor does not fit. An undecided answer (50%) is on neither side, so its item is the far one
// when it is the only such item; x is then the side that follows. {x, by, floor, belief} in percents, or null.
function shortfall(route, k) {
  const far = k.items.filter(x => route.p[x.c] === 0.5 || x.neg !== route.held(x.c).neg);
  if (far.length !== 1) return null;
  const by = k.items.filter(x => x !== far[0]).map(y => ({ ...y, link: y.neg && route.doubtedLink(y.c) })), x = { c: far[0].c, neg: !far[0].neg };
  return { x, by, floor: 100 - by.reduce((s, y) => s + route.doubtOf(y), 0), belief: 100 - route.doubtOf(x) };
}

// An answer in the visitor's terms: "«X» (rejected at 90%)": the belief in the side held.
const heldText = (route, x) => `${quoted(claimText(x.c))} (${x.neg ? 'rejected' : 'accepted'} at ${100 - route.doubtOf(x)}%)`;

// The held side as a phrase: "«C»", "that «C» is false", or for a doubted link "the doubt about «C»".
const sideText = x => x.link ? `the doubt about ${quoted(claimText(x.c))}` : x.neg ? `that ${quoted(claimText(x.c))} is false` : quoted(claimText(x.c));

// "The belief in «C» is 70%.", or "The belief that «C» is false is 70%."
const beliefText = s => `The belief ${s.x.neg ? `that ${quoted(claimText(s.x.c))} is false` : `in ${quoted(claimText(s.x.c))}`} is ${s.belief}%.`;

// The shortfall in one or two plain sentences, with every number as the visitor gave it.
function shortfallText(route, s) {
  const by = listText(s.by.map(y => heldText(route, y)), s.by.length);
  return `${by} ${s.by.length > 1 ? 'together entail' : 'entails'} ${sideText(s.x)}. So a belief in it below ${s.floor}% does not fit.
    The belief in it is ${s.belief}%.`;
}

// Consistent answers whose degrees of belief do not fit: the doubts, plainly, and the rule.
// With one answer too weak (shortfall), the numbers are the visitor's own: belief and doubt per answer.
function credenceChain(route, k, act = null) {
  const s = shortfall(route, k), acts = c => act ? act(k.items.find(y => y.c === c)) : '';
  if (wordAnswers(route)) return wordsChain(route, k, s, act);
  if (s) {
    const item = x => `<li>${prose(quoted(claimText(x.c)))}: ${stateText(route, x.c)}. ${x.neg ? 'Belief that it is false:' : 'Belief:'} ${100 - route.doubtOf(x)}%, doubt ${route.doubtOf(x)}%.${acts(x.c)}</li>`;
    return `<div>${prose(shortfallText(route, s))}</div><div>Pick what to adjust:</div>
      <ul class="clash-list">${[...s.by, s.x].map(item).join('')}</ul>`;
  }
  const doubt = x => `Chance that it is ${x.neg ? 'true' : 'false'}: ${route.doubtOf(x)}%`;
  const item = x => `<li>${prose(quoted(claimText(x.c)))}: ${stateText(route, x.c)}. ${doubt(x)}.${acts(x.c)}</li>`;
  return `<div>${quoteItems(k.items, true)} cannot all be true. So the doubts in this group must add up to at least 100%.</div>
    <div>Here they add up to ${k.doubts}%. Pick what to adjust:</div>
    <ul class="clash-list">${k.items.map(item).join('')}</ul>`;
}

// True when every answer of route is one of the five word steps (or a rejected principle): the
// visitor chose no number, so a clash speaks in words and keeps the numbers in Details.
const wordAnswers = route => Object.keys(route.p).every(c => route.dropped(c) || WORD_STEPS.some(([v]) => v === percent(route.p[c])));

// A credence clash after word answers only: no percentages. With one answer too weak (shortfall s):
// "Given «A» and that «B» is false, «C» follows. Accept it, or soften one of them.", then (act) «Accept it»
// first (rejectIt for a claim that follows false); else the answers cannot all be true, so one of them
// must be softer. Each answer by its word; act: the buttons of an answer.
function wordsChain(route, k, s, act) {
  const word = c => route.dropped(c) ? exactDropWord(c) : credText(route.p[c]);
  const acts = c => act ? act(k.items.find(y => y.c === c)) : '';
  const item = x => `<li>${capital(word(x.c))}: ${prose(quoted(claimText(x.c)))}${acts(x.c)}</li>`;
  if (!s) return `<div>${quoteItems(k.items, true)} cannot all be true. The answers are too sure for that. Soften one of them.</div>
    <ul class="clash-list">${k.items.map(item).join('')}</ul>`;
  const first = act ? `<div class="btns">${followButton(s.x)}</div>` : '';
  return `<div class="follows">${prose(followsText(route, s))} ${s.x.neg ? 'Reject' : 'Accept'} it, or soften one of them.</div>${first}
    <ul class="clash-list">${[...s.by, s.x].map(item).join('')}</ul>`;
}

// The entailment of a shortfall in one plain sentence: "Given «A» and that «B» is false, «C» follows." Round 45: by
// the strength of the premises: all firm (accepted, rejected, a dropped principle), «C» follows (or it follows that
// «C» is false); with a lean among them, it follows that «C» is likely true (or likely false). The floor of a
// shortfall is then still above 50%: the side that follows is the one held (or undecided), and its belief is short of it.
function followsText(route, s) {
  const firm = s.by.every(y => route.dropped(y.c) || route.p[y.c] >= 0.9 || route.p[y.c] <= 0.1), claim = quoted(claimText(s.x.c));
  const said = firm ? (s.x.neg ? `it follows that ${claim} is false` : `${claim} follows`) : `it follows that ${claim} is likely ${s.x.neg ? 'false' : 'true'}`;
  return `Given ${listText(s.by.map(sideText), s.by.length)}, ${said}.`;
}

// The first action of a shortfall: take the side that follows (x): «Accept it», or «Reject it».
const followButton = x => x.neg
  ? `<button class="rej" onclick="app.resolve('${x.c}', '${DROP}')" ${about('Reject it', x.c)}>Reject it</button>`
  : `<button class="acc" onclick="app.resolve('${x.c}', 0.9)" ${about('Accept it', x.c)}>Accept it</button>`;

// For a rejected answer, what its percentage means: the credence left for its negation.
function negNote(atlas, route, x) {
  const p = percent(route.p[x.c]);
  return `<div>${esc(quoted(claimText(x.c)))} is ${credText(route.p[x.c])} (${p}%): that leaves ${100 - p}% for its negation.
    So the chance that this rejection is wrong is ${p}%.</div>`;
}

// The exact credences behind the "Make this less certain" buttons.
function enoughNote(route, k) {
  return k.items.filter(x => softer(route, k, x) !== null).map(x =>
    `<div>Make this less certain: ${esc(quoted(claimText(x.c)))} goes to ${softer(route, k, x)}% (just enough).</div>`).join('');
}

// The Details fold: the logic, the probability rule, the numbers, the exact values of the
// buttons, and (atlas conflicts) a shorter clash it rests on.
// credal: the answers are consistent; only their degrees of belief clash.
function whyFold(atlas, route, k, credal = false) {
  const s = credal && shortfall(route, k);
  if (s) return details(`<div class="muted">${shortfallSums(route, s)}</div>`);
  const parts = k.items.map(x => `${esc(quoted(claimText(x.c)))} ${route.doubtOf(x)}%`).join(' + ');
  const say = credal ? 'The answers themselves can all be right. Their degrees of belief cannot: they leave too little room for doubt.'
    : 'Taken together, these answers say each is very likely, yet they cannot all be true. At least one must be less likely.';
  return details(`<div class="muted">${credal ? '' : `<div>${clashWhy(route, k)}</div>`}<div>${entailText(atlas, k)}</div>
    <div>${say}</div>
    <div>Rule of probability: when ${credal ? 'statements cannot all be true, the chances that each is false' : 'answers cannot all be right, the chances that each is wrong'} must add up to at least 100%.
    For an accepted claim, that chance is 100% minus its credence. For a rejected claim, it is the credence itself.</div>
    <div>Here: ${parts} = ${k.doubts}%.</div>${k.items.filter(x => x.neg).map(x => negNote(atlas, route, x)).join('')}
    ${credal ? '' : enoughNote(route, k)}${baseNote(atlas, k)}</div>`);
}

// The arithmetic of a shortfall, in the visitor's terms: 100% minus the doubts of the answers that entail it.
function shortfallSums(route, s) {
  const doubts = s.by.map(y => `${route.doubtOf(y)}%`).join(' − ');
  return `<div>Rule of probability: when answers entail a claim, the belief in the claim must be at least 100% minus the doubts of those answers.
    The doubt in an answer is 100% minus the belief in it.</div>
    <div>Here: 100% − ${doubts} = ${s.floor}%. ${esc(beliefText(s))}</div>`;
}

// For an atlas conflict that rests on a shorter one: the claims some of these entail.
function baseNote(atlas, k) {
  const bases = k.atlas ? atlas.conflictBases[atlas.conflicts.indexOf(k.atlas)] : [];
  const simpler = i => atlas.conflicts[i].filter(x => !k.ids.includes(x)).map(x => esc(quoted(claimText(x)))).join(' and ');
  return bases.length ? `<div>Some of these claims entail ${bases.map(simpler).join(', or ')}.
    A shorter clash uses that claim directly.</div>` : '';
}

// The title of a clash. state: '' (first clash), 'also' (another clash follows a change), 'still' (the change was not enough).
const CLASH_HEADS = { '': 'These answers cannot all hold.', also: 'That clash is resolved. This also clashes with other answers.',
  still: 'The change was not enough. These answers still cannot all hold.' };
const CREDENCE_HEADS = { '': 'These degrees of belief do not fit together.',
  also: 'That clash is resolved. These degrees of belief also do not fit together.',
  still: 'The change was not enough. These degrees of belief still do not fit together.' };

// The title of conflict k in state (as in CLASH_HEADS).
const clashHead = (route, k, state = '') => (credalOnly(route, k) ? CREDENCE_HEADS : CLASH_HEADS)[state];

// For consistent answers that are too confident: the credence that just fits for answer x, as a
// button. After word answers only (every answer a word step), the nearest word step that fits ("Change to:
// lean against", the exact % in its title); else «Change to N% (chance it is true)». A note when x
// alone cannot fix the group.
function adjustButton(route, k, x) {
  const now = percent(route.p[x.c]), gap = 100 - k.doubts, enough = x.neg ? now + gap : now - gap;
  if (enough < 0 || enough > 100) return '<span class="muted">Changing this one alone is not enough.</span>';
  const step = wordAnswers(route) ? wordStep(enough, x.neg) : null;
  const label = step ? `Change to: ${step[1]}` : `Change to ${enough}% (chance it is true)`, to = step ? step[0] : enough;
  return `<button onclick="app.resolve('${x.c}', ${to / 100})" title="${to}%" ${about(label, x.c)}>${label}</button>${principleButton(route, k, x)}`;
}

// The word steps of the answer buttons: [percent, words].
const WORD_STEPS = [[90, 'accept'], [70, 'lean towards'], [50, 'undecided'], [30, 'lean against'], [10, 'reject']];

// The word step nearest to a credence that still fits: at most `enough` for an accepted claim, at
// least `enough` for a rejected one (neg). null when no step fits.
const wordStep = (enough, neg) => neg ? [...WORD_STEPS].reverse().find(([v]) => v >= enough) || null
  : WORD_STEPS.find(([v]) => v <= enough) || null;

// For an if-claim whose belief is too low: also «Reject it as a principle». A dropped principle
// asserts nothing, so the clash goes.
function principleButton(route, k, x) {
  const s = shortfall(route, k);
  if (!s || s.x.c !== x.c || s.x.neg || !isIfClaim(x.c)) return '';
  return ` <button class="rej" onclick="app.resolve('${x.c}', '${DROP}')" ${about('Reject it as a principle', x.c)}>Reject it as a principle</button>`;
}

// The debate in which claim c is answered, if known: the current debate when it holds c, else
// c's home debate.
const answeredIn = (atlas, c) => ui.debate?.claims.includes(c) ? ui.debate.id : atlas.claims[c].home;

// The clash screen. One thing to do: give one answer up. A quiet «← Undo last answer» at the top («← Back»
// when it opened from a contradiction badge, with no answer to undo);
// the headline; then each answer as a card that gives it up (a logical clash), or the adjust choices
// (degrees of belief that do not fit); «Why?» opens the steps (claims by their short handles, as the
// cards show them in full) and the numbers. The debate of each answer shows only when they come from
// more than one debate.
function incoherentView(atlas, route, k, state = '') {
  const credal = credalOnly(route, k), home = c => answeredIn(atlas, c), mixed = new Set(k.items.map(x => home(x.c))).size > 1;
  const title = c => mixed ? ` <span class="muted">(${esc(atlas.debates.find(d => d.id === home(c)).title)})</span>` : '';
  const act = x => `${title(x.c)}<span class="btns wrap inline">${adjustButton(route, k, x)}</span>`;
  const body = credal ? `<div class="chain">${clashChain(atlas, k, route, act)}</div>` : clashCards(route, k, title);
  const why = (credal ? '' : clashWhyBlock(clashPremises(route, k), k.items.map(x => x.c))) + softerList(route, k, credal) + whyFold(atlas, route, k, credal);
  return `${back(ui.pending?.changes.length ? 'Undo last answer' : 'Back', 'app.undoAnswer()')}
    <div class="alert"><h1 class="clash-head">${clashHead(route, k, state)}</h1>${body}${linkDoubtNote(route, k)}
    <div class="quiet-row">${revealButton('clash-why', 'Why?')}</div><div class="nuance" id="clash-why" hidden>${why}</div></div>`;
}

// The answers of a logical clash k as cards, accepted ones first: each a whole button that gives it up
// (rejects an accepted claim, accepts a rejected one). title: the debate after the claim, or ''.
function clashCards(route, k, title) {
  const held = k.items.map(x => route.held(x.c)), order = [...held.filter(x => !x.neg), ...held.filter(x => x.neg)];
  const card = x => {
    const to = x.neg ? '0.9' : `'${DROP}'`, label = x.neg ? 'Accept instead' : 'Give up', tag = x.neg ? '<span class="muted small"> (rejected)</span>' : '';
    return `<button type="button" class="clash-card ${x.neg ? 'acc' : 'rej'}" onclick="app.resolve('${x.c}', ${to})" ${about(label, x.c)}>
      <span class="card-claim">${esc(capital(claimText(x.c)))}${tag}${title(x.c)}</span><span class="give">${label}</span></button>`;
  };
  return `<div class="give-one">Give one up:</div>
    <div class="clash-cards">${order.map(card).join('')}</div>`;
}

// Inside «Why?» of a logical clash: the answers that can also be made just less certain, each a button.
function softerList(route, k, credal) {
  const xs = credal ? [] : k.items.filter(x => softer(route, k, x) !== null);
  if (!xs.length) return '';
  const one = x => `<div>${claimMention(x.c)} <button onclick="app.resolve('${x.c}', ${softer(route, k, x) / 100})" ${about('Make this less certain', x.c)}>Make this less certain</button></div>`;
  return `<div class="softer"><div class="muted">Or keep it, less certain. ${LOWER_NOTE}</div>${xs.map(one).join('')}</div>`;
}
