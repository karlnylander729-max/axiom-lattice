// «Disagree with a word?»: debates turn on words that the atlas defines in competing ways
// (FOL.concepts). On a claim built with such a word, the visitor picks one definition: a reading.
// A reading is a postulate of this view (My postulates, concepts.js), for example
//   every x (x is free if and only if x fits «free will» as «leeway»).
// So it is saved with the view, every analysis and comparison uses it, and «Share this view»
// links carry it (&concepts=). «Send» links of a debate carry the readings of the debate's words
// as a short code per person (round 34; own definitions stay home).
// The control then checks which claims of the debate now follow or fail from this view's
// answers with the reading (prover.js prove), and where the view then lands.

// The words, each with the contested concepts that define it. A base notion (pred) is read for
// every x. «source freedom» (atom S) has no definition of its own (it is the contested notion
// itself), so its reading is said of «we». forms: the word as the texts write it. debates (optional):
// the only debates where the word's contested sense is at issue (round 32). «person»: personal
// identity, survival and persistence; elsewhere «people» just means humans («most people can live
// healthy lives without eating meat»); abortion's atoms state personhood without the predicate.
// «physical»: the debates about mental states (not quantum states or physical objects in idealism).
// «true»: the debates about truth, bivalence and truthmakers (not «a true theory», «true belief»).
const CONTESTED_WORDS = [
  { word: 'free', pred: 'free', concepts: ['free will'], forms: /\bfree(ly|dom)?\b/i },
  { word: 'source freedom', atom: 'S', concepts: ['free will'], forms: /\bsource freedom\b/i },
  { word: 'person', pred: 'person', concepts: ['person', 'person (bearer of a right to life)'], forms: /\b(persons?|people)\b/i,
    debates: ['identity', 'survival', 'persistence'] },
  { word: 'woman', pred: 'woman', concepts: ['woman'], forms: /\bwom[ae]n\b/i },
  { word: 'man', pred: 'man', concepts: ['man'], forms: /\bm[ae]n\b/i },
  { word: 'physical', pred: 'physical', concepts: ['physical'], forms: /\bphysical(ly)?\b/i,
    debates: ['mind', 'identity', 'machine_minds', 'hard_problem', 'interlevel'] },
  { word: 'conscious', pred: 'conscious', concepts: ['conscious being'], forms: /\b(un)?conscious(ly|ness)?\b/i },
  { word: 'true', pred: 'true', concepts: ['truth'], forms: /\b(true|truths?)\b/i,
    debates: ['time_fatalism', 'mathematics', 'vagueness', 'truth', 'lucas_penrose', 'molinism', 'truth_theories', 'logic', 'foundations'] },
];

const CONTEST_MS = 250;        // per search
const CONTEST_CAP_MS = 15000;  // per check

// Does atom a use word w? Its text says the word, and its definition uses the base notion (or
// it is the word's atom). A word hidden deep in a definition («true» inside «knows everything») does not count.
const usesWord = (a, w) => w.forms.test(ATLAS.atoms[a]) &&
  (w.atom ? a === w.atom : !!atomDefinition(a) && folSymbols(atomDefinition(a)).includes(w.pred));

// The words of claim c with competing definitions: indices into CONTESTED_WORDS. A word with a
// debates list counts only in those debates (the claim's home).
function contestedWords(c) {
  const atoms = atomsIn(parse(ATLAS.claims[c].formula)), home = ATLAS.claims[c].home;
  const atIssue = w => !w.debates || w.debates.includes(home);
  return CONTESTED_WORDS.map((w, k) => k).filter(k => atIssue(CONTESTED_WORDS[k]) && atoms.some(a => usesWord(a, CONTESTED_WORDS[k])));
}

// ---- Readings as postulates ----

// The token of a reading's definition said of term t. ref: {use, i} (contested) or {def} (own).
const refToken = (ref, t) => ref.def !== undefined ? { def: ref.def, args: [t] } : { use: ref.use, i: ref.i, args: [t] };

// The postulate tokens of word w read by ref.
function readingTokens(w, ref) {
  if (w.atom) return [{ atom: w.atom }, { op: 'iff' }, refToken(ref, 'we')];
  return [{ q: 'every', args: ['x'] }, { op: '(' }, { pred: w.pred, args: ['x'] }, { op: 'iff' }, refToken(ref, 'x'), { op: ')' }];
}

// The reading of word w that postulate tokens state, or null.
function readingRef(w, tokens) {
  const t = tokens[w.atom ? 2 : 4];
  if (!t || (t.use === undefined && t.def === undefined)) return null;
  const ref = t.def !== undefined ? { def: t.def } : { use: t.use, i: t.i };
  return JSON.stringify(readingTokens(w, ref)) === JSON.stringify(tokens) ? ref : null;
}

// The postulate of view concepts c that reads word w, or undefined.
const readingPost = (c, w) => c.posts.find(p => readingRef(w, p.tokens));

// A definition's short name and plain gloss: «leeway» and «could have done otherwise».
function refLabel(ref) {
  if (ref.def !== undefined) return { name: concepts.def(ref.def)?.name ?? '?', gloss: 'own definition' };
  const label = FOL.concepts[ref.use][ref.i][0], k = label.indexOf(': ');
  return k < 0 ? { name: label, gloss: '' } : { name: label.slice(0, k), gloss: label.slice(k + 2) };
}

// «free» read as «leeway»; an own definition: «free» read by this view's own definition.
const readingPhrase = (w, ref) => `${quoted(w.word)} read ${readsAs(ref)}`;

// "as «leeway»", or "by this view's own definition".
const readsAs = ref => ref.def !== undefined ? "by this view's own definition" : 'as ' + quoted(refLabel(ref).name);

// The reading of word w in this view (a ref), or null.
function viewReading(w) {
  const post = readingPost(concepts, w);
  return post ? readingRef(w, post.tokens) : null;
}

// The view's concepts with word w read by ref (null: no reading); {c} or {error}.
function withReading(w, ref) {
  const c = concepts.copy(), old = readingPost(c, w);
  c.posts = c.posts.filter(p => p.id !== old?.id);
  if (!ref) return { c };
  const tokens = readingTokens(w, ref), error = postError(c, tokens);
  if (error) return { error };
  c.posts.push({ id: c.newId('Myp'), tokens });
  return { c };
}

// ---- What a reading changes in a debate ----

// This view's answers in debate d as premises (rejected claims negated), lifted; claim skip left out.
function answerPremises(route, d, skip) {
  return d.claims.filter(c => c !== skip && route.decided(c) && route.p[c] !== 0.5).map(c => ({
    f: folLift(route.signed({ c, neg: route.p[c] < 0.5 })), origin: { kind: 'own', label: claimText(c) } }));
}

// Do the other answers in d, with this view's postulates (readings included), prove tree t?
// The meaning postulates stay out: with them the searches take seconds per claim.
function provesFrom(route, d, c, t) {
  const mine = concepts.postulateRows().map(r => ({ f: r.f, origin: { kind: 'postulate', p: r.p } }));
  return !!prove([...answerPremises(route, d, c), ...mine], folLift(t), CONTEST_MS).proof;
}

// 'follows', 'fails' or null: claim c of d from the other answers. An answered claim is checked
// against its answer first, then on its own side (an accepted claim that now follows is listed too).
function claimVerdict(route, d, c) {
  const tree = route.trees[c], p = route.decided(c) ? route.p[c] : 0.5, follows = () => provesFrom(route, d, c, tree);
  if (p <= 0.5 && follows()) return 'follows';
  if (provesFrom(route, d, c, notTree(tree))) return 'fails';
  return p > 0.5 && follows() ? 'follows' : null;
}

// The claims of d whose verdict differs with the reading (concepts now) and without it
// (concepts without). Fills out {follows, fails, checked}; yields after each claim.
function* readingSteps(route, d, without, out) {
  for (const c of d.claims) {
    const now = claimVerdict(route, d, c);
    if (now && withConcepts(without, () => claimVerdict(route, d, c)) !== now) out[now].push(c);
    out.checked++;
    yield c;
  }
}

// The answered claims of d that the result goes against.
const clashing = (route, out) => [...out.fails.filter(c => route.p[c] > 0.5), ...out.follows.filter(c => route.p[c] < 0.5)];

// The landing sentence: where the view lands in d with the reading (phrase) counted.
function readingLanding(route, d, phrase, out) {
  if (clashing(route, out).length) return `With ${phrase}, this view's answers here no longer fit together.`;
  const own = ownExtra(route, d), open = c => !route.decided(c) || route.p[c] === 0.5;
  const plus = (set, list) => new Set([...(set ?? []), ...list.filter(open)]);
  const before = standing(route, d, own), after = standing(route, d, { accepted: plus(own?.accepted, out.follows), rejected: plus(own?.rejected, out.fails) });
  if (after.here && after.here !== before.here) return `With ${phrase}, this view now matches ${quoted(positionName(ATLAS, after.here))}.`;
  if (after.comp.length !== before.comp.length) return `With ${phrase}, ${positionCount(after.comp, d.positions)} fit this view, not ${before.comp.length}.`;
  return `With ${phrase}, the landing position of this debate stays the same.`;
}

// The lines of a result: the landing, then each claim that now follows or fails: against this view's
// answer, or on its side ("now follows from other answers (already accepted)").
function resultLines(route, d, phrase, out) {
  const answered = c => route.decided(c) && route.p[c] !== 0.5, agrees = (c, kind) => (kind === 'follows') === (route.p[c] > 0.5);
  const tail = (c, kind) => !answered(c) ? '' : agrees(c, kind) ? ` from other answers (already ${kind === 'follows' ? 'accepted' : 'rejected'})` : ", against this view's answer";
  const line = (c, kind) => `<div class="def">${esc(quoted(claimShort(c)))} now ${kind}${tail(c, kind)}.</div>`;
  const lines = [...out.follows.map(c => line(c, 'follows')), ...out.fails.map(c => line(c, 'fails'))].join('');
  const cut = out.checked < d.claims.length ? `<div class="muted">Stopped at the time limit: ${out.checked} of ${d.claims.length} claims checked.</div>` : '';
  return `<div class="landing"><b>${esc(readingLanding(route, d, phrase, out))}</b></div>
    ${lines || '<div class="muted">No claim of this debate now follows or fails because of it.</div>'}${cut}
    <div class="muted">Compared with no reading: the base word left undefined. Proofs from this view's answers in this debate and its postulates.</div>`;
}

// ---- The control ----

// Results of finished checks: key (debate, the view's postulates, its answers there) → out.
const CONTEST_RESULTS = new Map();
const contestKey = (route, d) => JSON.stringify([d.id, concepts.posts.map(p => p.tokens.map(tokenCode)), d.claims.map(c => route.p[c] ?? null)]);

// A definition of word k as a choice; pressed when it is the view's reading.
function refButton(k, ref, now) {
  const { name, gloss } = refLabel(ref), on = JSON.stringify(ref) === JSON.stringify(now);
  const call = ref.def !== undefined ? `app.chooseOwnReading('${ref.def}')` : `app.chooseReading(${CONCEPT_NAMES.indexOf(ref.use)}, ${ref.i})`;
  return `<button type="button" class="pick" aria-pressed="${on}" onclick="${call}"><b>${esc(name)}</b>${gloss ? ` <span class="muted">${esc(gloss)}</span>` : ''}${on ? ' <span class="tag">this view</span>' : ''}</button>`;
}

// The competing definitions of word k, the view's own reading (if any), then «Define your own».
function readingList(k) {
  const w = CONTESTED_WORDS[k], now = readingPost(concepts, w), ref = now && readingRef(w, now.tokens);
  const refs = w.concepts.flatMap(use => FOL.concepts[use].map((_, i) => ({ use, i })));
  const own = ref?.def !== undefined ? [ref] : [];
  const drop = ref ? `<button type="button" onclick="app.chooseReading(-1)">Leave «${esc(w.word)}» undefined again</button>` : '';
  return `<div class="muted">Competing definitions of «${esc(w.word)}» on the site. None is privileged.</div>
    <div class="reading-list">${[...refs, ...own].map(x => refButton(k, x, ref)).join('')}
    <button type="button" class="pick own" onclick="app.contestOwn()">Define your own</button></div>
    <div class="btns wrap">${drop}${ui.contestUndo ? '<button type="button" onclick="app.undoReading()">Undo</button>' : ''}</div>`;
}

// The result area: a finished check of the view's reading of word k in d, or a button that starts one.
function contestResultHTML(route, d, k) {
  const w = CONTESTED_WORDS[k], post = readingPost(concepts, w);
  if (!post) return '';
  const out = CONTEST_RESULTS.get(contestKey(route, d)), phrase = readingPhrase(w, readingRef(w, post.tokens));
  if (out) return resultLines(route, d, phrase, out);
  return `<div class="muted">${esc(readsLine(w, readingRef(w, post.tokens)))}</div><div class="btns"><button type="button" onclick="app.checkReading()">Show what changes</button></div>`;
}

// "This view reads «source freedom» as «agent causation»." (round 34: not "reads … read as").
const readsLine = (w, ref) => `This view reads ${quoted(w.word)} ${readsAs(ref)}.`;

// After the closed control: " — reading: «source freedom» as «agent causation»" for the words of
// claim c (indices ks) this view reads (round 34: a chosen reading was invisible); '' without one.
function readingNow(ks) {
  const said = ks.map(k => [CONTESTED_WORDS[k], viewReading(CONTESTED_WORDS[k])]).filter(([, ref]) => ref)
    .map(([w, ref]) => `${quoted(w.word)} ${ref.def !== undefined ? 'by its own definition' : 'as ' + quoted(refLabel(ref).name)}`);
  return said.length ? `<span class="muted contest-now"> — reading: ${esc(said.join('; '))}</span>` : '';
}

// The words of debate d with competing definitions (indices into CONTESTED_WORDS).
const contestedOf = d => [...new Set(d.claims.flatMap(contestedWords))];

// The lines "This view reads «x» as «y»." for the words of debate d (result page).
function readingNotes(d) {
  const lines = contestedOf(d).map(k => [CONTESTED_WORDS[k], viewReading(CONTESTED_WORDS[k])]).filter(([, ref]) => ref);
  return lines.map(([w, ref]) => `<div class="muted reading-note">${esc(readsLine(w, ref))}</div>`).join('');
}

// ---- Readings in Send links (round 34) ----
// A code per person: <k>-<n>-<i> per word, joined by '_' (k: the word's index in CONTESTED_WORDS,
// n: the contested concept's index in CONCEPT_NAMES, i: its definition). Own definitions stay home.

// This view's readings of the words of debate d (or of the words ks) as a code ('' without any).
function readingCode(d, ks = contestedOf(d)) {
  const part = k => { const ref = viewReading(CONTESTED_WORDS[k]); return ref?.use ? `${k}-${CONCEPT_NAMES.indexOf(ref.use)}-${ref.i}` : ''; };
  return ks.map(part).filter(Boolean).join('_');
}

// The readings of a code: [{k, ref}]; parts that name no word of debate d or no definition of its concepts drop out.
function codeReadings(d, code) {
  const words = contestedOf(d), one = ([k, n, i]) => ({ k, ref: { use: CONCEPT_NAMES[n], i } });
  const ok = ({ k, ref }) => words.includes(k) && CONTESTED_WORDS[k].concepts.includes(ref.use) && !!FOL.concepts[ref.use][ref.i];
  return code.split('_').filter(x => /^\d+-\d+-\d+$/.test(x)).map(x => one(x.split('-').map(Number))).filter(ok);
}

// A code with only its valid parts, for debate d.
const cleanReadings = (d, code) => codeReadings(d, code).map(({ k, ref }) => `${k}-${CONCEPT_NAMES.indexOf(ref.use)}-${ref.i}`).join('_');

// In the thread payoff: where another person reads a word of debate d otherwise than this view.
// "«Anna» reads «source freedom» as «agent causation»; this view reads it as «leeway»."
function threadReadings(d, others) {
  const mine = Object.fromEntries(contestedOf(d).map(k => [k, viewReading(CONTESTED_WORDS[k])]));
  const as = ref => ref ? readsAs(ref) : null, lines = [];
  for (const x of others) {
    const theirs = Object.fromEntries(codeReadings(d, x.rd || '').map(r => [r.k, r.ref]));
    for (const k of contestedOf(d).filter(k => as(theirs[k]) !== as(mine[k]))) {
      const w = quoted(CONTESTED_WORDS[k].word), they = theirs[k] ? `reads ${w} ${as(theirs[k])}` : `leaves ${w} undefined`;
      lines.push(`${quoted(x.name)} ${they}; this view ${mine[k] ? `reads it ${as(mine[k])}` : 'leaves it undefined'}.`);
    }
  }
  return lines.map(t => `<div class="muted reading-diff">${esc(t)}</div>`).join('');
}

// A claim of debate d that says «leeway freedom» (atom L) has no contested word: L is defined as the
// leeway reading itself, so no reading of «freedom» can change it (round 34). It points to the first
// claim of d (in the asking order) where a word of «free will» can be contested, by that word's own
// label («source freedom» at SOURCE); '' elsewhere.
function contestPointer(d, c) {
  const free = x => contestedWords(x).find(k => CONTESTED_WORDS[k].concepts.includes('free will'));
  const order = claimOrder(d), at = order.find(x => free(x) !== undefined);
  const says = atomsIn(parse(ATLAS.claims[c].formula)).some(a => /\bleeway freedom\b/i.test(ATLAS.atoms[a]));
  if (!at || !says || at === c) return '';
  const n = order.indexOf(at) + 1;
  return `<div class="muted contest-pointer">The word «${esc(CONTESTED_WORDS[free(at)].word)}» can be contested at <button type="button" class="linklike"
    onclick="app.contestAt('${d.id}', '${at}')" aria-label="${esc(`Go to claim ${n}: ${claimText(at)}`)}">claim ${n}</button>.</div>`;
}

// «Disagree with a word?» under claim c of debate d (answers in route); without a word of c that has
// competing definitions, the pointer to where «freedom» can be contested (or '').
function contestBlock(route, d, c) {
  const ks = contestedWords(c);
  if (!ks.length) return contestPointer(d, c);
  const open = ui.contest?.c === c, k = open && ks.includes(ui.contest.k) ? ui.contest.k : ks.length === 1 ? ks[0] : null;
  const words = ks.length > 1 ? `<div class="btns wrap">${ks.map(x => `<button type="button" aria-pressed="${x === k}" onclick="app.pickWord(${x})">«${esc(CONTESTED_WORDS[x].word)}»</button>`).join('')}</div>` : '';
  const intro = `${ks.length > 1 ? 'These words have' : `«${esc(CONTESTED_WORDS[ks[0]].word)}» has`} competing definitions on the site.
    A definition picked here applies to this view: every analysis and comparison uses it.`;
  return `<div class="contest" data-d="${d.id}" data-c="${c}"><button type="button" class="contest-open" aria-expanded="${open}" onclick="app.toggleContest(this)" ${about('Disagree with a word?', c)}>Disagree with a word?</button>${readingNow(ks)}
    <div class="contest-box"${open ? '' : ' hidden'}><div class="muted">${intro}</div>${words}
    ${k === null ? '' : readingList(k)}<div class="contest-result">${k === null ? '' : contestResultHTML(route, d, k)}</div></div></div>`;
}

Object.assign(app, {
  // The pointer of contestPointer: claim c of debate id, its control open (on word k; a word popover's
  // «Choose your reading ›», telescope.js popOwn).
  contestAt(id, c, k = contestedWords(c)[0]) {
    ui.debate = byId[id];
    ui.contest = { c, k };
    app.ask(c);
    const more = panel.querySelector(`[aria-controls="more-${c}"][aria-expanded="false"]`);
    if (more) toggleNuance(more);  // the control sits under More options
    panel.querySelector('.contest-open')?.focus();
  },

  // The debate and claim of the control on the page.
  contestPlace() {
    const el = panel.querySelector('.contest');
    return { d: byId[el.dataset.d], c: el.dataset.c };
  },

  // The box is not the button's next sibling once a reading shows (readingNow), so it is found by class.
  toggleContest(button) {
    const box = button.parentElement.querySelector('.contest-box'), more = button.closest('.nuance[hidden]');
    if (more) toggleNuance(panel.querySelector(`[aria-controls="${more.id}"]`));  // a click from script while More options is closed
    box.hidden = !box.hidden;
    button.setAttribute('aria-expanded', String(!box.hidden));
    const { c } = app.contestPlace(), ks = contestedWords(c);
    ui.contest = button.getAttribute('aria-expanded') === 'true' ? { c, k: ks.length === 1 ? ks[0] : ui.contest?.k } : null;
  },

  // Draws the control again; the focus goes to the element sel picks in it (else stays put).
  redrawContest(sel) {
    const { d, c } = app.contestPlace();
    panel.querySelector('.contest').outerHTML = contestBlock(route, d, c);
    if (sel) panel.querySelector('.contest ' + sel)?.focus();
  },

  pickWord(k) {
    ui.contest = { c: app.contestPlace().c, k };
    app.redrawContest(`[onclick="app.pickWord(${k})"]`);
  },

  // Applies the i-th definition of contested concept index n as the reading (n = -1: none).
  chooseReading(n, i) {
    app.applyReading(n < 0 ? null : { use: CONCEPT_NAMES[n], i });
  },

  chooseOwnReading(id) { app.applyReading({ def: id }); },

  // Makes ref the view's reading of the open word (null: none), with undo; then checks what changes.
  applyReading(ref) {
    const w = CONTESTED_WORDS[ui.contest.k], r = withReading(w, ref);
    if (r.error) return alertText(r.error);
    ui.contestUndo = { pack: concepts.pack(), k: ui.contest.k };
    app.putConcepts(r.c);
    app.redrawContest('.reading-list [aria-pressed="true"]');
    if (!ref) return announce(`«${w.word}» is undefined again in this view.`);
    announce(`Applied: ${readingPhrase(w, ref)}.`);
    app.checkReading();
  },

  putConcepts(c) {
    concepts = c.prune();
    saveConcepts(concepts);
    forgetUndo();
  },

  // Restores the concepts from before the last reading change.
  undoReading() {
    app.putConcepts(Concepts.unpack(ui.contestUndo.pack));
    ui.contest.k = ui.contestUndo.k;
    ui.contestUndo = null;
    app.redrawContest('.contest-open');
    announce('Reading undone.');
  },

  // Checks in small steps what the view's reading of the open word changes in the debate.
  checkReading() {
    const { d } = app.contestPlace(), w = CONTESTED_WORDS[ui.contest.k];
    const out = { follows: [], fails: [], checked: 0 }, key = contestKey(route, d), box = () => panel.querySelector('.contest-result');
    const job = app.job = new Chunked(CONTEST_CAP_MS), without = withReading(w, null).c;
    box().innerHTML = `<div class="muted" id="contestProgress">Checking what changes…</div>`;
    job.run(readingSteps(route, d, without, out), () => {
      const el = document.getElementById('contestProgress');
      if (el) el.textContent = `Checking what changes: ${out.checked} of ${d.claims.length} claims.`;
    }).then(() => {
      if (job.stopped || !box()) return;
      if (app.job === job) app.job = null;
      CONTEST_RESULTS.set(key, out);
      box().innerHTML = contestResultHTML(route, d, ui.contest.k);
      announce(box().querySelector('.landing')?.textContent ?? '');
    });
  },

  // «Define your own»: the definition form, with the word as its name. Saving makes it the reading.
  contestOwn() {
    const { d, c } = app.contestPlace(), w = CONTESTED_WORDS[ui.contest.k];
    const back = pageKind(app.path) === 'claim' ? () => app.showClaim(c) : () => { ui.debate = d; app.ask(c); };
    app.edit = { kind: 'def', id: null, name: w.word, tokens: [], reading: '', contest: { c, k: ui.contest.k, back } };
    app.openEdit();
  },

  // After «Define your own» is saved as definition id: the reading, back on the claim, checked.
  contestSaved(id) {
    const { c, k, back } = app.edit.contest;
    app.edit = null;
    ui.contest = { c, k };
    back();
    app.applyReading({ def: id });
  },
});
