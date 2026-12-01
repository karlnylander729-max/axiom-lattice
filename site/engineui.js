// Analysis view and controller for the statement builder.

// With the route in use, a result shows its floor: "at least X%" (omitted at 0% or below).
// The conflict item's floor is for the negation of the statement.
function floorText(an, item) {
  const f = an.floor(item.assumptions || item.support);
  const what = item.assumptions ? ' for the negation of the statement' : '';
  return an.base.length && f > 0 ? ` <span class="muted">at least ${f}%${what}</span>` : '';
}

// items: every result with a support, so "Show steps" can find it by index.
// job: how the analysis was asked for (app.showAnalysis); it gives the citation and the permalink.
function analysisView(an, items, shown, job) {
  const add = (text, item) => resultItem(text + floorText(an, item), item, items.push(item) - 1);
  const status = an.status(), already = an.alreadyFollows();
  let body = already ? section('Already follows from this view', add('', { support: already, target: an.s, says: 'follows' })) : '';
  if (status === 'clash') {
    const core = an.clashCore();
    body += section('Already ruled out by this view', add('', { support: [STATEMENT, ...core], target: notTree(an.s), assumptions: core, says: 'contradiction' }));
  }
  body += `<div class="muted">${STATUS[status]}</div>`;
  if (status === 'contingent') {
    const atoms = an.forcedAtoms(), { entailed, excluded, byDefault } = an.claimEffects();
    const atomText = r => `${r.value ? '' : 'Not: '}${atomHTML(r.atom)}`;
    body += section('Follows', atoms.map(r => add(atomText(r), r)).join('') +
      entailed.map(r => add(claimLine(r.claim), r)).join('') || '<div class="muted">Nothing beyond the statement itself.</div>');
    body += section('Rules out', excluded.map(r => add(claimLine(r.claim), r)).join('') || '<div class="muted">No claim of the debates.</div>');
    body += section(DEFAULT_TITLE, byDefault.length ? `<div class="muted">${DEFAULT_NOTE}</div>` +
      byDefault.map(r => add(`${claimLine(r.claim)}<div class="muted">The condition that fails: ${english(ATLAS, r.target[1])}</div>`, r)).join('') : '');
  }
  body += section('Positions', debateFitRows(an.positions()));
  const mine = status === 'tautology' ? `<div class="muted">${NO_ADD_NOTE}</div>` : job?.linked ? LINKED_NOTE : assertBlock();
  return `${back('Builder', 'app.openBuilder()')}<h1 class="k">Statement</h1>
    ${teleBlock(`<div class="claim">${english(ATLAS, shown)}</div>`)}${section('True by logic?', logicTruthRow(an.s))}${body}
    ${postulatesLink()}${mine}${job ? citeBlock(plain(english(ATLAS, shown)), job, 'exact check by truth tables') : ''}`;
}

// ---- True by logic? (propositional statements: a truth table) ----

const TABLE_ROWS_MAX = 16;   // a truth table this long is shown row by row
const ATOMS_MAX = 16;        // past this many statements, no table is built
const NO_ADD_NOTE = 'Not offered for «Add to my view»: a statement true by logic alone says nothing about the world.';

// Every assignment of true and false to the atoms, as {atom: value}; all true first.
function assignments(atoms) {
  const n = atoms.length;
  return [...Array(2 ** n).keys()].map(k => Object.fromEntries(atoms.map((a, i) => [a, !((k >> (n - 1 - i)) & 1)])));
}

// "«D» is false and «L» is true".
const assignmentText = (atoms, w) =>
  listText(atoms.map(a => `${quoted(concepts.text(a) ?? a)} is ${w[a] ? 'true' : 'false'}`), atoms.length);

// The «True by logic?» row: a truth table for a tautology, else an assignment that makes it false.
function logicTruthRow(s) {
  const atoms = [...new Set(atomsIn(s))];
  if (atoms.length > ATOMS_MAX) return '<div class="muted">Too many statements for a truth table here.</div>';
  const rows = assignments(atoms), bad = rows.find(w => !evaluate(s, w));
  if (bad) return row('○', 'muted', esc(`Not true by logic: it fails when ${assignmentText(atoms, bad)}.`));
  const table = rows.length <= TABLE_ROWS_MAX
    ? `<ol class="steps">${rows.map(w => `<li>${esc(assignmentText(atoms, w))}: true.</li>`).join('')}</ol>` : '';
  return row('✓', 'a', esc(`True by logic: each of the ${rows.length} ways to make its ${countText(atoms.length, 'statement', 'statements')} true or false makes it true.`)) +
    (table ? `<details class="proof"><summary class="muted">The truth table (${rows.length} rows)</summary>${table}</details>` : '');
}

// ---- First-order statements: bounded model search (bounded.js) ----

const thingsText = n => `${n} thing${n === 1 ? '' : 's'}`;
const modelBox = (m, focus, open) => `<details ${open ? 'open' : ''}><summary class="muted">The example</summary>${modelHTML(m, focus)}</details>`;

// No model (or countermodel) up to the bound, in words. reached < MAX_THINGS: the time ran out.
function noneText(r, what) {
  const upTo = r.reached ? `with up to ${thingsText(r.reached)}` : 'of any size';
  const cut = r.reached < MAX_THINGS ? ` The time limit stopped the search before ${thingsText(r.reached + 1)}.` : '';
  return `No ${what} ${upTo}.${cut}`;
}

function consistencyRow(r, focus, against = '') {
  if (r.model) return row('✓', 'a', `Consistent${against}: an example with ${thingsText(r.model.size)} makes it true.`) + modelBox(r.model, focus);
  if (r.proof) return row('✕', 'r', `Inconsistent${against}: the statement leads to a contradiction. Proved.`) + proofFold(r.proof, REFUTE_NOTE);
  return row('?', 'e', `${noneText(r, 'example that makes it true')} Finding none is not a proof.`);
}

// True by default: a conditional that holds only because its condition fails.
const DEFAULT_TITLE = 'True by default (the condition fails)';
const DEFAULT_NOTE = 'Each of these says «if …, then …». The statement rules out the if-part, so the claim holds whatever the then-part says.';

// ---- Meaning postulates in site text: no internal names ----

const postulateName = p => p[0].replace(/_/g, ' ');

// The postulates that the proofs use (each once; a row is one object, see allPostulates).
function postulatesIn(proofs) {
  const seen = new Set();
  proofs.flat().forEach(st => { if (st.origin?.kind === 'postulate') seen.add(st.origin.p); });
  return [...seen];
}

// model: the kind of model the page shows ('counterexample', 'example' or none). Every such
// model satisfies the meaning postulates, so the note says so whether or not a proof uses one.
function postulateRows(list, model) {
  const note = model ? `<div class="muted">The ${model} satisfies the meaning postulates; facts they bring in are folded.</div>` : '';
  if (!list.length) return '<div class="muted">None. No proof above uses a meaning postulate.</div>' + note;
  return `<div class="muted">Only the postulates that a proof above uses.</div>` + list.map(p => {
    const why = cleanReason(p[3]);
    return row(p.visitor ? '◆' : '·', 'muted', `<b>${esc(postulateName(p))}</b>: ${esc(p[2])}${why ? ` <span class="muted">(${esc(why)})</span>` : ''}`);
  }).join('') + note;
}

// The kind of model an analysis page shows: a counterexample wins over an example.
function shownModel(state) {
  if (state.valid?.countermodel) return 'counterexample';
  return state.cons?.model || state.route?.model ? 'example' : null;
}

// ---- The meaning postulates page ----

function postulateItem(p) {
  const shown = folShown(p[1]), why = cleanReason(p[3]);
  return `<div class="def"><b>${esc(postulateName(p))}</b>${teleBlock(`<div>${shown.english}</div>`)}
    ${why ? `<div class="muted">Reason: ${esc(why)}</div>` : ''}${logicFold(shown.text)}</div>`;
}

// from: the name of the page it was opened from (its back button).
function postulatesView(from = 'Back') {
  const mine = concepts.postulateRows().map(r => `<div class="def"><b>Visitor's postulate</b><div>${esc(r.p[2])}</div></div>`).join('');
  return `${back(from, 'app.back()')}<h1 class="k">Rules of meaning</h1>
    <div class="muted">${FOL.postulates.length} rules of meaning (meaning postulates). Each fixes how base notions relate, by the meanings of the words.
      Proofs may use them. Every example and counterexample satisfies them.</div>
    ${FOL.postulates.map(postulateItem).join('')}
    ${section('My postulates', `<div class="muted">Postulates added in this browser (My concepts). Analyses and comparisons use them too.</div>
      ${mine || '<div class="muted">None yet.</div>'}<div class="btns"><button onclick="app.newPost()">Add a postulate</button></div>`)}`;
}

// The page route of an analysis: a permalink's own hash, else #/analysis (app.js ROUTES).
const analysisPath = job => job.linked ? '#analyze=' + job.code : '#/analysis';

const postulatesLink = () => `<div class="btns"><button onclick="app.openPostulates()">Rules of meaning</button></div>`;

// The name of a premise of a proof (origin from FolAnalysis.premises or the prover).
function originText(o) {
  if (o.kind === 'statement') return 'the statement';
  if (o.kind === 'claim') return 'premise: ' + supportText(o.id);
  if (o.kind === 'postulate' && o.p.visitor) return `Visitor's postulate: ${o.p[2]}`;
  if (o.kind === 'postulate') return `meaning postulate: ${postulateName(o.p)}`;
  if (o.kind === 'equality') return 'a rule of equality';
  if (o.kind === 'definition' && o.atom) return `definition of «${plain(english(ATLAS, ['atom', o.atom])).replace(/\.$/, '')}»`;
  if (o.kind === 'definition') return `definition of «${o.concept[0]}» as «${FOL.concepts[o.concept[0]][o.concept[1]][0]}»`;
  if (o.kind === 'goal') return 'the opposite of what is to be shown';
  return o.label ?? 'premise';
}

// The instantiations of a step: ", taking x = sk1 in 3". The variable has its name in
// that step's reading (readable variables).
function takingText(proof, st) {
  const one = x => `${readableVars(proof[x.step - 1].tree).name(x.v)} = ${folTerm(x.t)} in ${x.step}`;
  return st.inst?.length ? `, taking ${listText(st.inst.map(one), st.inst.length)}` : '';
}

// How a clause comes from the premise above it (prover.js proofSteps).
const HOW = { and: 'by ∧-elimination (one part of the «and»)', form: 'the same, rewritten' };
const PROOF_NOTE = 'The proof assumes the opposite of what is to be shown and derives a contradiction.';
const REFUTE_NOTE = 'The proof assumes the statement and derives a contradiction.';

// A proof (prover.js) as numbered steps in plain words. The last step is the contradiction.
// note: what the proof assumes (PROOF_NOTE or REFUTE_NOTE).
function proofHTML(proof, note = PROOF_NOTE) {
  const why = st => st.origin ? originText(st.origin) : st.how ? `from ${st.from[0]}, ${HOW[st.how]}`
    : (st.from.length > 1 ? `from ${st.from.join(' and ')}` : `from ${st.from[0]} (two parts merge)`) + takingText(proof, st);
  const text = st => st.tree ? folEnglish(readableVars(st.tree).tree) : 'Contradiction';
  const has = name => proof.some(st => JSON.stringify(st.lits).includes(`"${name}`)), sk = has(SKOLEM), part = has(PART);
  return `<div class="muted">${note}</div>
    <ol class="steps">${proof.map(st => `<li>${esc(text(st))} <span class="muted">— ${esc(why(st))}</span></li>`).join('')}</ol>
    ${sk ? `<div class="muted">${SKOLEM}1, ${SKOLEM}2, … name things that a «some» part says exist.</div>` : ''}
    ${part ? `<div class="muted">${PART}1, ${PART}2, … name parts of a long formula. Each holds only where its part holds.</div>` : ''}`;
}

const proofFold = (proof, note) => `<details class="proof"><summary class="muted">The proof (${countText(proof.length, 'step', 'steps')})</summary>${proofHTML(proof, note)}</details>`;

// The verdict of decide (prover.js) on a goal. said: {proved, not} sentences for the two definite outcomes.
// explain: model → why the goal fails in it (failureHTML), or none.
function verdictRow(r, focus, said, explain) {
  if (r.proof) return row('✓', 'a', `${said.proved} Proved.`) + proofFold(r.proof);
  if (r.countermodel) {
    return row('○', 'muted', `${said.not} A counterexample with ${thingsText(r.countermodel.size)} shows it.`) +
      (explain ? explain(r.countermodel) : '') + modelBox(r.countermodel, focus, !explain);
  }
  return row('?', 'e', `${noneText(r, 'counterexample')} No proof found either: not proved.`);
}

// shown: the statement with its definitions kept (for the counterexample in words).
function validityRow(r, s, focus, shown) {
  const not = s[0] === 'imp' ? 'The then-part does not follow from the if-part.' : 'Not true by logic and the meaning postulates alone.';
  const explain = shown ? m => failureHTML(m, shown, concepts) : null;
  return verdictRow(r, focus, { proved: 'True by logic and the meaning postulates.', not }, explain);
}

// Atlas claims with their proofs; a claim without a proof is a bounded result.
function effectRows(list) {
  return list.map(x => `<div class="def">${claimLine(x.claim)}${x.proof ? proofFold(x.proof) : ''}</div>`).join('');
}

function defaultRows(list) {
  return list.map(x => `<div class="def">${claimLine(x.claim)}
    <div class="muted">The condition that fails: ${folEnglish(readableVars(x.condition).tree, true)}</div>
    ${proofFold(x.proof)}</div>`).join('');
}

// No model of the statement (alone, or with the accepted claims): consequences would follow by
// explosion, so none are listed. A proof of the inconsistency stands in their place.
function noModelHTML(state) {
  const r = state.cons && !state.cons.model ? state.cons : state.route;
  const with_ = r === state.cons ? '' : ' with the accepted claims';
  if (r.proof) return row('✕', 'r', `Inconsistent${with_}: the statement leads to a contradiction, so consequences are not listed.`) + proofFold(r.proof, REFUTE_NOTE);
  return `<div class="muted">No model found${with_}. The statement may clash with ${with_ ? 'the accepted claims, ' : ''}the rules of meaning or own postulates, so consequences are not listed.</div>`;
}

// No model found for the statement, or for it with the accepted claims (state as in folSteps).
const noModel = state => (state.cons && !state.cons.model) || (state.route && !state.route.model);

// Proved, bounded and by-default results of FolAnalysis.effects, in their groups.
// fx.stopped: the visitor stopped the checks. state (optional): the page state, for the
// note on why no atlas claim is settled (noConnectionHTML).
function effectSections(fx, state) {
  const proved = l => l.filter(x => x.proof), bounded = l => l.filter(x => !x.proof);
  const maybe = `<div class="muted">No counterexample with up to ${thingsText(MAX_THINGS)}, and the statement is needed for that. No proof found: not proved.</div>`;
  const level = state?.sub ? 3 : 2, group = (title, list, pre = '') => section(title, list.length ? pre + effectRows(list) : '', level);
  const none = !fx.follows.length && !fx.rulesOut.length && !fx.byDefault.length
    ? '<div class="muted">No claim of the debates found that it settles.</div>' + (state?.an ? noConnectionHTML(state.an, state.name) : '') : '';
  const cut = fx.checked < fx.total ? (fx.stopped ? ' before the stop' : ' before the time limit') : '';
  return group('Follows (proved)', proved(fx.follows)) + group('Rules out (proved)', proved(fx.rulesOut)) +
    section(DEFAULT_TITLE, fx.byDefault.length ? `<div class="muted">${DEFAULT_NOTE}</div>${defaultRows(fx.byDefault)}` : '', level) +
    group('May follow (not proved)', bounded(fx.follows), maybe) + group('May rule out (not proved)', bounded(fx.rulesOut), maybe) + none +
    `<div class="muted">Checked ${fx.checked} of ${fx.total} debate claims that share its statements or base notions${cut}.
      ${fx.unsettled ? `For ${fx.unsettled} of them, no result found needs the statement.` : ''}</div>`;
}

// ---- No connection (relate.js noConnection) ----

// A base notion as its words: «is continuous with».
const notionWord = n => `«${((FOL.preds[n] ?? FOL.funcs[n])?.[1] ?? n).replace(/\{\d\}/g, ' ').replace(/\s+/g, ' ').trim()}»`;
const notionList = (list, max = 4) => listText(list.map(notionWord), max);

// Which base notions of the most related debate the statement never touches, whether anything
// can reach its claims, and the ways to add a link. an: the FolAnalysis; name: the definition's
// name, or none (the statement itself).
function noConnectionHTML(an, name) {
  const x = noConnection(an);
  if (!x) return '';
  const who = name ? `«${name[0].toUpperCase()}${name.slice(1)}»` : 'The statement', title = `«${x.debate.title}»`;
  const why = !x.reached.length ? 'No meaning postulate links them, so no consequence can reach those claims.'
    : `Shared notions or meaning postulates link it to ${x.reached.length} of those ${x.debate.claims.length} claims. The search found no consequence for them within its limits.`;
  return `<div class="def no-link"><div>${esc(who)} uses ${esc(notionList(x.mine, 6))}. The claims of ${esc(title)} use ${esc(notionList(x.theirs))}.</div>
    <div>${esc(why)}</div>
    <div class="btns wrap"><button onclick="app.linkFromAnalysis()">Add a link statement</button><button onclick="app.newPost()">Add a postulate</button></div></div>`;
}

// ---- Citing an analysis ----

const today = () => new Date().toISOString().slice(0, 10);
const LINKED_NOTE = '<div class="muted">This analysis comes from a link. It uses the definitions and postulates of the link; My concepts in this browser stay as they were.</div>';

// The permalink code: base64url of {t: tokens, c: the concepts (definitions, basic concepts, postulates),
// b: the route code of the accepted claims the analysis used}. base: the analysis's premise ids.
function analysisCode(tokens, base, r) {
  const used = new Route(ATLAS);
  base.filter(c => Object.hasOwn(ATLAS.claims, c)).forEach(c => { used.p[c] = r.p[c]; });
  return toB64url({ t: tokens.map(tokenCode), c: concepts.pack(), b: encodeRoute(used) });
}

// {tokens, concepts, route} from a permalink code, or null when it does not decode.
function decodeAnalysis(code) {
  try {
    const o = fromB64url(code);
    return { tokens: codeTokens(o.t), concepts: Concepts.unpack(o.c), route: decodeRoute(String(o.b ?? '')) };
  } catch (e) { return null; }
}

const permalink = code => location.href.split('#')[0] + '#analyze=' + code;

// The citation as plain text: atlas version, statement, date, search bounds and the permalink.
function citationText(statement, job, bounds) {
  const v = ATLAS.version;
  return `${SITE_TITLE}, version ${v.hash} (${v.date}). Analysis of «${statement}». Checked on ${today()}; ${bounds}. ${permalink(job.code)}`;
}

// The citation block of an analysis page. bounds: how far the checks go, in words.
function citeBlock(statement, job, bounds) {
  const v = ATLAS.version;
  return section('Cite this analysis', `<div class="muted">${SITE_TITLE} version ${esc(v.hash)} (${esc(v.date)}), checked on ${today()}, ${esc(bounds)}.</div>
    <textarea id="citeText" class="link" readonly aria-label="Citation" onclick="this.select()">${esc(citationText(statement, job, bounds))}</textarea>
    <div class="btns"><button onclick="app.copyCitation()">Copy citation</button><a href="${esc(permalink(job.code))}">Permalink</a>
      <span id="citeCopied" class="muted"></span></div>`);
}

const FOL_BOUNDS = `search up to ${MAX_THINGS} things, time cap ${ANALYSIS_CAP_MS / 1000} s`;

// ---- Analysis pages in small steps (Chunked, bounded.js) ----
// A page first shows its parts as "Checking …"; its steps then fill them one by one.
// state: {an?, shown?, cons, valid, route, fx, matrix: {id: m}, now: the part last filled}.

const WAIT = '<div class="muted wait">Checking …</div>';

// The steps of the first-order analysis: each fills a part of state and yields its element id.
function* folSteps(state, defs) {
  const an = state.an;
  state.cons = an.consistency();
  yield 'foCons';
  state.valid = an.validity();
  yield 'foValid';
  if (an.base.length) { state.route = an.withRoute(); yield 'foRoute'; }
  yield* effectPart(state);
  for (const id of defs) yield* matrixPart(state, id);
}

// What the statement settles, claim by claim; with no model of it, the one line of noModelHTML.
function* effectPart(state) {
  if (noModel(state)) { yield 'foEffects'; return; }
  for (const fx of state.an.effectSteps()) { state.fx = fx; yield 'foEffects'; }
}

function* matrixPart(state, id) {
  for (const m of matrixSteps(concepts, id)) { state.matrix[id] = m; yield 'foDef-' + id; }
}

// The HTML of one part of an analysis page.
function drawPart(state, key) {
  const focus = state.an?.focus;
  if (key === 'foCons') return consistencyRow(state.cons, focus);
  if (key === 'foValid') return validityRow(state.valid, state.an.s, focus, state.shown);
  if (key === 'foRoute') return consistencyRow(state.route, focus, ' with these claims');
  if (key === 'foEffects') return noModel(state) ? noModelHTML(state) : effectSections(state.fx, state);
  if (key === 'foPost') return postulateRows(postulatesIn(statementProofs(state)), shownModel(state));
  const id = key.slice('foDef-'.length);
  return matrixHTML(concepts.def(id).name, state.matrix[id]);
}

// The proofs found for the statement itself: truth by logic and the atlas claims.
function statementProofs(state) {
  const fx = state.fx ?? { follows: [], rulesOut: [], byDefault: [] };
  return [state.cons, state.route, state.valid, ...fx.follows, ...fx.rulesOut, ...fx.byDefault].filter(x => x?.proof).map(x => x.proof);
}

// The progress line while the steps run: "Checked 12 of 73 debate claims …".
function progressText(state) {
  if (state.now === 'foEffects' && state.fx) return `Checked ${state.fx.checked} of ${state.fx.total} debate claims …`;
  if (state.now?.startsWith('foDef-')) {
    const m = state.matrix[state.now.slice('foDef-'.length)];
    return `Compared ${m.rows.length + m.skipped} of ${m.total} ${m.vs ? 'relations' : 'definitions of contested concepts'} …`;
  }
  return 'Checking consistency and truth by logic …';
}

// "Stopped at the time limit: 12 of 73 debate claims checked." (state as in progressText).
function capText(state) {
  const m = state.now?.startsWith('foDef-') && state.matrix[state.now.slice('foDef-'.length)];
  if (m) return `Stopped at the time limit: ${m.rows.length + m.skipped} of ${m.total} definitions checked.`;
  if (state.fx) return `Stopped at the time limit: ${state.fx.checked} of ${state.fx.total} debate claims checked.`;
  return 'Stopped at the time limit: 0 debate claims checked.';
}

// The progress line once a run ends: empty, or why it ended early.
function endText(job, state) {
  if (job.stopped) return '<span class="muted">Stopped. The results above are those found before the stop.</span>';
  return job.capped ? `<span class="muted">${esc(capText(state))}</span>` : '';
}

// job: as in analysisView (citation, permalink; a linked analysis offers no «Add to my view»).
function folAnalysisView(an, shown, defs = [], job) {
  const claims = an.base.map(c => `<div class="def">${esc(supportText(c))}</div>`).join('');
  return `${back('Builder', 'app.openBuilder()')}<h1 class="k">Statement</h1>
    ${teleBlock(`<div class="claim">${english(ATLAS, shown)}</div>`)}
    <div class="alert soft">The browser looks for a proof (resolution) and for a counterexample with up to ${thingsText(MAX_THINGS)}.
      «Proved» means a proof was found. A counterexample is real. With neither, the result stays open.</div>
    <div id="progress" class="progress" tabindex="-1"></div>
    ${section('Consistency', `<div id="foCons">${WAIT}</div>`)}
    ${section('Truth by logic', `<div id="foValid">${WAIT}</div>`)}
    ${an.base.length ? section('With the accepted claims', `<div id="foRoute">${WAIT}</div>` + claims) : ''}
    <div id="foEffects"></div>
    ${defs.length ? section('Definitions it uses', defs.map(usedDefBlock).join('')) : ''}
    ${section('Rules of meaning used', `<div id="foPost">${WAIT}</div>`)}${postulatesLink()}${job?.linked ? LINKED_NOTE : assertBlock()}
    ${job ? citeBlock(plain(english(ATLAS, shown)), job, FOL_BOUNDS) : ''}`;
}

// ---- A definition against the contested concepts (relate.js) ----

const RELATION_WORDS = {
  equivalent: 'equivalent', entails: 'entails', 'is entailed by': 'is entailed by',
  incompatible: 'incompatible', independent: 'independent', open: 'open (not proved either way)',
};

// One verdict of a cell, in words. goal: the shown tree of what is checked (for a counterexample).
function cellVerdict(r, what, goal, c) {
  if (!r) return '';
  const head = `<div class="muted"><b>${esc(what)}</b></div>`;
  if (r.proof) return head + row('✓', 'a', 'Proved.') + proofFold(r.proof);
  if (r.countermodel) {
    return head + row('○', 'muted', `Not so: a counterexample with ${thingsText(r.countermodel.size)}.`) +
      failureHTML(r.countermodel, goal, c) + modelBox(r.countermodel, folNames(shownLift(goal, c)), false);
  }
  return head + row('?', 'e', `${noneText(r, 'counterexample')} No proof found either: not proved.`);
}

// The three goals of a cell as shown trees: the definition said of x (by its reading) and the concept.
function cellGoals(id, name, i) {
  const x = ['var', 'x'], d = ['pred', id, [x]], u = ['use', name, i, x];
  return { forward: ['forall', 'x', ['imp', d, u]], backward: ['forall', 'x', ['imp', u, d]], apart: ['forall', 'x', ['not', ['and', d, u]]] };
}

// One row of a concept matrix: the contested concept definition, the relation, its proofs or counterexamples.
function conceptCell(m) {
  const it = fillTemplate(defReading(m.c.def(m.id)), ['x']);
  return x => {
    const label = FOL.concepts[x.name][x.i][0], them = `x fits «${x.name}» as «${label}»`, g = cellGoals(m.id, x.name, x.i);
    return cellRow(`«${x.name}» as «${label}»`, x, [
      cellVerdict(x.rel.forward, `If ${it}, then ${them}.`, g.forward, m.c),
      cellVerdict(x.rel.backward, `If ${them}, then ${it}.`, g.backward, m.c),
      cellVerdict(x.rel.apart, `Nothing fits both: no x such that ${it} and ${them}.`, g.apart, m.c)]);
  };
}

// The three goals of a relation cell as shown trees: the definition said of its places and the base notion.
function pairGoals(id, vs, pred, flip) {
  const [a, b] = vs.map(v => ['var', v]), d = ['pred', id, [a, b]], p = ['pred', pred, flip ? [b, a] : [a, b]];
  const all = g => ['forall', vs[0], ['forall', vs[1], g]];
  return { forward: all(['imp', d, p]), backward: all(['imp', p, d]), apart: all(['not', ['and', d, p]]) };
}

// One row of a relation matrix: the base notion in one order, the relation, its proofs or counterexamples.
function pairCell(m) {
  const [a, b] = m.vs, it = folEnglish(['pred', m.id, [['var', a], ['var', b]]]);
  return x => {
    const them = fillTemplate(FOL.preds[x.pred][1], x.flip ? [b, a] : [a, b]), g = pairGoals(m.id, m.vs, x.pred, x.flip);
    return cellRow(them, x, [
      cellVerdict(x.rel.forward, `For every ${a} and ${b}: if ${it}, then ${them}.`, g.forward, m.c),
      cellVerdict(x.rel.backward, `For every ${a} and ${b}: if ${them}, then ${it}.`, g.backward, m.c),
      cellVerdict(x.rel.apart, `No ${a} and ${b} such that ${it} and ${them}.`, g.apart, m.c)]);
  };
}

const cellRow = (head, x, verdicts) => `<tr><td>${esc(head)}</td><td><details><summary><span class="rel ${x.label.replace(/ /g, '-')}">${RELATION_WORDS[x.label]}</span></summary>
  ${verdicts.join('')}</details></td></tr>`;

// The matrix rows, those with shared vocabulary first; the rest (the same topic only) in a fold «Less related».
function matrixHTML(name, m) {
  if (m.error) return `<div class="muted">${esc(m.error)}</div>`;
  const what = m.vs ? 'two-place base notion' : 'contested concept';
  if (!m.rows.length && !m.total) return `<div class="muted">No ${what} shares its base notions or its topic.</div>`;
  const cell = m.vs ? pairCell(m) : conceptCell(m), near = m.rows.filter(x => x.shared), far = m.rows.filter(x => !x.shared);
  const table = rows => `<table class="matrix"><tr><th>${m.vs ? 'Relation' : 'Disputed idea'}</th><th>«${esc(name)}» …</th></tr>${rows.map(cell).join('')}</table>`;
  const less = far.length ? `<details class="fold less"><summary class="muted">Less related (${far.length}): no shared vocabulary, only the same topic</summary>${table(far)}</details>` : '';
  const left = m.total - m.rows.length - m.skipped;
  const notes = (m.skipped ? `<div class="muted">The time limit left ${m.skipped} comparisons unchecked.</div>` : '') +
    (left > 0 ? `<div class="muted">${left} more comparisons not made yet.</div>` : '');
  const intro = m.vs ? `«${esc(name)}» is a relation between ${m.vs.join(' and ')}. It is compared with each two-place base notion that it uses or that the debates of its topic use, in both orders.`
    : `«${esc(name)}» compared with each definition of the contested concepts that share its base notions or its topic. Most related first.`;
  return `<div class="muted">${intro} A label other than «open» rests on a proof or on counterexamples.</div>
    ${near.length ? table(near) : ''}${less}${notes}`;
}

// A definition used by an analysed statement: a place for its contested-concept matrix.
function usedDefBlock(id) {
  const d = concepts.def(id);
  return `<div class="def"><b>${esc(d.name)}</b><div id="foDef-${id}">${WAIT}</div>
    <div class="btns"><button onclick="app.openDefConnect('${id}')">What «${esc(d.name)}» settles</button></div></div>`;
}

// The definition card's comparison view: the matrix, then what the definition settles in the atlas.
function defConnectView(id, st) {
  const d = concepts.def(id);
  const of = st.of === 'we' ? `What follows if ${esc(fillTemplate(defReading(d), ['we']).replace(/\b(we|us)\b/, '«$1»'))}`
    : st.of === 'something' ? `What follows if ${esc(fillTemplate(defReading(d), ['something']))}` : `What «${esc(d.name)}» settles in the debates`;
  const settles = st.error ? `<div class="muted">${esc(st.error)}</div>` : '<div id="foEffects"></div>';
  return `${back('My concepts', 'app.openMine()')}<h1 class="k">Compare with contested concepts</h1>
    ${teleBlock(`<div class="claim"><b>${esc(d.name)}</b> := ${english(ATLAS, concepts.tree(d.tokens).shown)}</div>`)}
    <div id="progress" class="progress" tabindex="-1"></div>
    ${section(defOfTwo(concepts, id) ? 'Against related relations' : 'Against the contested concepts', `<div id="foDef-${id}">${WAIT}</div>`)}
    ${section(of, settles)}${postulatesLink()}`;
}

// The steps of the comparison view: the matrix, then what the definition settles.
function* defConnectSteps(state, id) {
  if (defOfOne(concepts, id) || defOfTwo(concepts, id)) yield* matrixPart(state, id);
  else {
    state.matrix[id] = relationMatrix(concepts, id);
    yield 'foDef-' + id;
  }
  if (!state.an) return;
  state.cons = state.an.consistency();
  yield* effectPart(state);
}

function marksFor(items) {
  const marks = {};
  for (const it of items) {
    if (it.claim) marks[it.claim] = it.kind === 'excluded' ? COLORS.red : COLORS.gold;
    it.support.filter(id => Object.hasOwn(ATLAS.claims, id)).forEach(id => { marks[id] = marks[id] || COLORS.blue; });
  }
  return marks;
}

const SAVED = () => JSON.parse(localStorage.atlasStatements || '[]');

Object.assign(app, {
  tokens: [],
  useRoute: true,
  items: [],

  // After an analysis the builder starts empty; «Continue the last statement» brings it back.
  openBuilder() {
    app.edit = null;
    if (app.analyzed) Object.assign(app, { lastTokens: app.tokens, tokens: [], analyzed: false });
    Object.assign(ui, { debate: null, question: null, selected: null, marks: null });
    app.show(builderView(app.tokens, app.useRoute, SAVED()), () => app.openBuilder(), '#/build');
    focusRelated(app.tokens);
  },

  continueLast() {
    app.tokens = [...app.lastTokens];
    app.openBuilder();
  },

  // The token list being built: a concept's (app.edit, see mine.js) or the statement's.
  active() { return app.edit ? app.edit.tokens : app.tokens; },
  addAtom(a) { app.active().push({ atom: a }); app.edited(); },
  addDef(id) { app.active().push(defOfOne(concepts, id) ? { def: id, args: [null] } : { def: id }); app.edited(); },
  addOp(o) { app.active().push({ op: o }); app.edited(); },
  addPred(name) { app.active().push({ pred: name, args: Array(name === '=' ? 2 : FOL.preds[name][0]).fill(null) }); app.edited(); },
  addQuant(kind) { app.active().push({ q: kind, args: [null] }); app.edited(); },
  addUse(k, i) { app.active().push({ use: CONCEPT_NAMES[k], i, args: [null] }); app.edited(); },

  // The typed words (builder.js textTokens) join the statement; else the reason shows by the field.
  addText() {
    const r = textTokens(document.getElementById('typedText').value), box = document.getElementById('typedError');
    if (r.error) {
      Object.assign(box, { textContent: r.error, hidden: false });
      return alertText(r.error);
    }
    app.active().push(...r.tokens);
    app.edited();
  },

  // After a word is added or removed: the page again. Focus goes to an empty slot, else stays on
  // the button pressed, else (a search result) goes to the search box. The words are announced.
  edited() {
    app.view();
    const slot = document.querySelector('#panel .slot button');
    if (slot) slot.focus();
    else if (!panel.contains(document.activeElement) || document.activeElement.tagName === 'H1') document.getElementById('atomSearch')?.focus();
    announce('Statement so far: ' + plain(tokenChips(app.active())));
  },

  // Puts a variable or a name into the first empty slot.
  fillSlot(value) {
    const list = app.active(), k = list.findIndex(x => x.args?.includes(null));
    if (!value || k < 0) return;
    const args = [...list[k].args];
    args[args.indexOf(null)] = value;
    list[k] = { ...list[k], args };
    app.edited();
  },
  popToken() { app.active().pop(); app.edited(); },
  clearTokens() { app.active().length = 0; app.edited(); },
  toggleUseRoute() { app.useRoute = !app.useRoute; app.openBuilder(); },

  searchAtoms(q, fol) {
    const skip = app.edit?.kind === 'def' ? app.edit.id : null;
    document.getElementById('atomResults').innerHTML = atomResults(q, skip, fol);
    announceMatches('atomResults');
  },

  analyze() {
    const { tree, shown, free } = tokensToTree(app.tokens);
    if (!tree || free?.length) return app.openBuilder();  // a concept it used was deleted
    const saved = SAVED(), text = plain(english(ATLAS, shown));
    if (!saved.some(s => s.text === text)) {
      localStorage.atlasStatements = JSON.stringify([{ text, tokens: app.tokens }, ...saved].slice(0, 20));
    }
    app.analyzed = true;
    app.showAnalysis({ tokens: app.tokens, route, useRoute: app.useRoute }, () => app.analyze());
  },

  // job: {tokens, route, useRoute, linked?}; linked: from a permalink. Sets job.code (the permalink code).
  showAnalysis(job, view) {
    const { tree, shown, fol } = tokensToTree(job.tokens);
    // The truth tables know no postulates: a statement that one of the visitor's reaches goes to the prover.
    if (fol || linkedPostulates([folLift(tree)]).some(r => r.p.visitor)) return app.analyzeFol(tree, shown, job, view);
    app.analysis = new Analysis(tree, job.route, job.useRoute, concepts.premises());
    job.code = analysisCode(job.tokens, app.analysis.base, job.route);
    app.items = [];
    app.lastAnalysis = [job, view];
    app.show(analysisView(app.analysis, app.items, shown, job), view, analysisPath(job));
    ui.marks = marksFor(app.items);
    map.focusOn(Object.keys(ui.marks));
    SOUND.accept();
  },

  // A permalink (#analyze=…): the analysis with the link's statement, concepts and claims.
  // The link's concepts hold until the next page (app.show puts this browser's back).
  openPermalink(code) {
    const a = decodeAnalysis(code);
    if (!a) return;
    const own = ui.ownConcepts ?? concepts;
    concepts = a.concepts;
    const res = tokensToTree(a.tokens);
    if (!res.tree || res.free?.length) { concepts = own; return; }
    app.keepLinked = true;
    app.showAnalysis({ tokens: a.tokens, route: a.route, useRoute: true, linked: true }, () => app.openPermalink(code));
    app.keepLinked = false;
    ui.ownConcepts = own;
  },

  copyCitation() {
    const box = document.getElementById('citeText'), done = ok => {
      document.getElementById('citeCopied').textContent = ok ? 'Copied.' : 'Select the citation and copy it.';
      announce(ok ? 'Copied' : 'Select the citation and copy it.');
    };
    const fallback = () => { box.select(); done(document.execCommand('copy')); };
    if (navigator.clipboard) navigator.clipboard.writeText(box.value).then(() => done(true), fallback);
    else fallback();
  },

  // «Add a link statement» after an analysis that settles nothing: a link joins a basic concept to the atlas.
  linkFromAnalysis() {
    const a = concepts.atoms.find(x => !x.def);
    return a ? app.newLink(a.id) : app.newAtom();
  },

  // button: the Show steps button, which says whether the steps are open.
  toggleSteps(i, button) {
    const box = document.getElementById('steps' + i);
    button?.setAttribute('aria-expanded', String(!box.innerHTML));
    if (box.innerHTML) { box.innerHTML = ''; return; }
    const it = app.items[i], an = app.analysis;
    box.innerHTML = stepRows(derive(it.assumptions || it.support, id => an.tree(id), it.target));
  },

  // The page shows at once; its searches then run in small steps (runSteps). job, view: as in showAnalysis.
  analyzeFol(tree, shown, job, view) {
    const an = app.analysis = new FolAnalysis(tree, job.route, job.useRoute, concepts.premises());
    const defs = defsUsed(concepts, job.tokens).filter(id => defOfOne(concepts, id) || defOfTwo(concepts, id));
    job.code = analysisCode(job.tokens, an.base, job.route);
    app.lastAnalysis = [job, view];
    app.show(folAnalysisView(an, shown, defs, job), view, analysisPath(job));
    ui.marks = Object.fromEntries(an.base.filter(c => Object.hasOwn(ATLAS.claims, c)).map(c => [c, COLORS.blue]));
    map.focusOn(Object.keys(ui.marks));
    SOUND.accept();
    const state = { an, shown, matrix: {} };
    app.runSteps(state, folSteps(state, defs), ['foPost'], ANALYSIS_CAP_MS);
  },

  openDefConnect(id) {
    if (!concepts.def(id)) return app.openMine();
    const st = definitionStatement(concepts, id, route);
    app.show(defConnectView(id, st), () => app.openDefConnect(id), '#/mine/compare/' + id);
    const state = { an: st.analysis, matrix: {}, name: concepts.def(id).name, sub: true };
    app.runSteps(state, defConnectSteps(state, id), [], MATRIX_CAP_MS);
  },

  // Runs the steps of a page (a generator of part ids) with pauses, so the page stays
  // responsive. Each part is redrawn as it fills; a progress line has a Stop button.
  // last: parts to draw at the end (also after a stop). app.show stops a run in progress.
  // capMs: the hard limit on wall time for the whole page.
  runSteps(state, steps, last, capMs) {
    const job = app.job = new Chunked(capMs), drawn = new Set();
    const put = (id, html) => { const el = document.getElementById(id); if (el) el.innerHTML = html; };
    put('progress', '<span id="progressText" class="muted"></span> <button onclick="app.stopJob()">Stop</button>');
    announce('Analysis started.');
    job.run(steps, key => {
      state.now = key;
      drawn.add(key);
      put(key, drawPart(state, key));
      put('progressText', progressText(state));
    }).then(() => {
      if (app.job !== job) return;
      if (state.fx) state.fx.stopped = job.stopped;
      [...drawn, ...last].forEach(key => put(key, drawPart(state, key)));
      const stop = document.getElementById('progress')?.contains(document.activeElement);
      put('progress', endText(job, state));
      if (stop) document.getElementById('progress').focus();
      announce(job.stopped ? 'Analysis stopped.' : job.capped ? capText(state) : 'Analysis done.');
      const cut = job.stopped ? 'stopped before this part' : 'the time limit came first';
      if (!job.done) document.querySelectorAll('#panel .wait').forEach(el => { el.textContent = `Not checked: ${cut}.`; });
      app.job = null;
    });
  },

  stopJob() { app.job?.stop(); },

  // The back button names the page this one was opened from: the site's name for the home page, else its heading.
  openPostulates() {
    const h1 = document.querySelector('#panel h1');
    if (app.path !== '#/postulates') app.postulatesFrom = app.path === '#/home' ? SITE_TITLE : h1?.firstChild?.textContent.trim() || 'Back';
    app.show(postulatesView(app.postulatesFrom), null, '#/postulates');
  },

  loadStatement(i) { Object.assign(app, { tokens: [...SAVED()[i].tokens], analyzed: false }); app.openBuilder(); },
});
