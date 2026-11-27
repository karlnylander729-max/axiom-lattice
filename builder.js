// The statement builder and its analysis (the philosophy engine).
// A statement is a list of tokens: atoms from the atlas and the words
// if, then, and, or, not, ( and ). Results show their support first (view A);
// "Show steps" expands a numbered derivation (view B).

const OPS = { if: '(', then: ') →', and: '∧', or: '∨', not: '¬', '(': '(', ')': ')' };

function tokensToTree(tokens) {
  if (!tokens.length) return { error: 'Empty statement.' };
  const formula = tokens.map(t => t.atom || OPS[t.op]).join(' ');
  try { return { tree: parse(formula) }; } catch (e) { return { error: 'Not yet a complete statement.' }; }
}

function tokenChips(tokens) {
  return tokens.map(t => t.atom ? `<span class="tok atom">${esc(ATLAS.atoms[t.atom])}</span>`
    : `<span class="tok op">${esc(t.op)}</span>`).join(' ') || '<span class="muted">No words yet.</span>';
}

function atomResults(q) {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  if (!words.length) return '';
  const hits = Object.entries(ATLAS.atoms).filter(([, text]) => words.every(w => text.toLowerCase().includes(w)));
  return hits.slice(0, 12).map(([a, text]) => `<div class="pick" onclick="app.addAtom('${a}')">${esc(text)}</div>`).join('')
    || '<div class="muted">No statement in the atlas matches.</div>';
}

function builderView(tokens, useRoute, saved) {
  const res = tokensToTree(tokens);
  const preview = res.tree ? teleBlock(`<div class="claim">${english(ATLAS, res.tree)}</div>`) : `<div class="muted">${res.error}</div>`;
  const ops = Object.keys(OPS).map(o => `<button onclick="app.addOp('${o}')">${esc(o)}</button>`).join('');
  const list = saved.map((s, i) => `<div class="pick" onclick="app.loadStatement(${i})">${esc(s.text)}</div>`).join('');
  return `${back('Atlas', 'app.home()')}<div class="k">Build a statement</div>
    <div class="muted">Join statements from the atlas with if/then, and, or, not. Example: if «determinism is true» then not «we could have done otherwise».</div>
    <div class="toks">${tokenChips(tokens)}</div>
    <div class="btns wrap">${ops}<button onclick="app.popToken()">⌫</button><button onclick="app.clearTokens()">Clear</button></div>
    <input class="search" placeholder="Search the atlas for a statement…" oninput="app.searchAtoms(this.value)">
    <div id="atomResults"></div>
    ${section('Reads as', preview)}
    <label class="muted"><input type="checkbox" ${useRoute ? 'checked' : ''} onchange="app.toggleUseRoute()">
      Reason with the accepted claims of this route (${route.accepted.size})</label>
    <div class="btns"><button class="acc" onclick="app.analyze()" ${res.tree ? '' : 'disabled'}>Analyze</button></div>
    ${list ? section('Saved statements', list) : ''}`;
}

const supportText = id => id === STATEMENT ? 'the new statement' : ATLAS.claims[id].claim;

function stepRows(steps) {
  const why = s => s.why === 'premise' ? `premise: ${esc(supportText(s.id))}` :
    `${s.why}${s.from.length ? ' from ' + s.from.join(', ') : ''}`;
  return `<ol class="steps">${steps.map(s => `<li>${english(ATLAS, s.tree)} <span class="muted">— ${why(s)}</span></li>`).join('')}</ol>`;
}

function resultItem(text, item, i) {
  const rests = item.support.map(id => `<span class="rest">${esc(supportText(id))}</span>`).join(' ');
  return `<div class="def"><div>${text}</div><div class="muted">rests on: ${rests}</div>
    <a class="more" onclick="app.toggleSteps(${i})">Show steps</a><div id="steps${i}"></div></div>`;
}

const STATUS = {
  contradiction: 'The statement contradicts itself: no assignment of truth values makes it true.',
  tautology: 'The statement is true by logic alone: it says nothing about the world.',
  clash: 'The statement conflicts with claims this route accepts (below).',
  contingent: 'The statement is consistent. What follows from it:',
};

function positionRows(list) {
  const open = list.filter(x => !x.fails.length).length;
  const note = open ? `<div class="muted">Fits every position of ${open} other debate${open > 1 ? 's' : ''} that use${open > 1 ? '' : 's'} its terms.</div>` : '';
  return note + list.filter(x => x.fails.length).map(({ debate, fits, fails }) => `<div class="def"><b>${esc(debate.title)}</b>
    <div class="muted">fits ${fits.length} of ${debate.positions.length} positions</div>
    ${fits.slice(0, 4).map(p => row('◇', 'a', esc(p.name))).join('')}
    ${fails.slice(0, 3).map(p => row('✕', 'r', esc(p.name))).join('')}</div>`).join('');
}
