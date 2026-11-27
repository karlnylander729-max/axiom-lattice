// Panel views: pure functions from state to HTML. Buttons call `app`.
// Voice: neutral. The panel reports the state of the atlas, never "you".

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const section = (title, body) => body ? `<div class="k">${title}</div>${body}` : '';
const row = (mark, cls, html) => `<div class="row"><span class="m ${cls}">${mark}</span><span>${html}</span></div>`;
const chip = (label, call) => `<span class="chip" onclick="${call}">${esc(label)}</span>`;
const back = (label, call) => `<div class="k">${chip('← ' + label, call)}</div>`;
const pct = p => percent(p) + '%';

// The five credence buttons: [credence, label, class].
const LEVELS = [[0.9, 'Accept', 'acc'], [0.7, 'Lean towards', 'acc'], [0.5, 'Undecided', ''],
                [0.3, 'Lean against', 'rej'], [0.1, 'Reject', 'rej']];
const levelButtons = call => LEVELS.map(([p, label, cls]) =>
  `<button class="${cls}" onclick="${call(p)}">${label} ${pct(p)}</button>`).join('');

// A first-order tree reads in the controlled English of fol.js.
function english(atlas, n) {
  if (isFol(n)) return folEnglish(n, true);
  if (n[0] === 'atom') return atomHTML(n[1]);
  const wrap = x => ['atom', 'not'].includes(x[0]) ? english(atlas, x) : `(${english(atlas, x)})`;
  if (n[0] === 'not') return `not: ${wrap(n[1])}`;
  if (n[0] === 'imp') return `if ${wrap(n[1])}, then ${wrap(n[2])}`;
  return `${wrap(n[1])} ${n[0]} ${wrap(n[2])}`;
}

function homeView(atlas, route) {
  const fields = atlas.fields.map(f => chip(f, `app.openField('${f}')`)).join('');
  const n = Object.keys(route.p).length;
  return `<div class="k">Atlas of arguments</div>
    <div class="muted">${Object.keys(atlas.claims).length} claims · ${atlas.debates.length} debates · ${atlas.conflictBases.filter(b => !b.length).length} base conflicts
      (${atlas.conflicts.length} with variants)</div>
    ${section('Subfields', `<div class="chips">${fields}</div>`)}
    ${section('Engine', `<div class="btns"><button onclick="app.openBuilder()">Build a statement</button></div>
      <div class="muted">Join statements from the atlas into a new one, and see what follows, with proofs.</div>`)}
    ${section('Base notions', `<div class="btns"><button onclick="app.openNotions()">Base notions</button>
      <button onclick="app.openContested()">Contested concepts</button></div>
      <div class="muted">${Object.keys(FOL.preds).length} base notions build ${Object.keys(FOL.defs).length} of the ${Object.keys(atlas.atoms).length} atlas statements.
        ${CONCEPT_NAMES.length} contested concepts have competing definitions.</div>`)}
    ${section('Concepts', `<div class="btns"><button onclick="app.openMine()">My concepts</button></div>
      <div class="muted">${concepts.defs.length} definitions · ${concepts.atoms.length} basic concepts. New terms and statements stay in this browser.</div>`)}
    ${section('My view', `<div class="btns"><button onclick="app.openView()">My view</button></div>
      <div class="muted">Accepted claims, own statements and concepts: a summary and a coherence check.</div>`)}
    ${section('Route', `<div class="muted">${n} claims answered</div>
      ${n || concepts.size() || myStatements.length ? `<div class="btns"><button onclick="app.share()">Share for a debate</button>
        ${n ? '<button onclick="app.reset()">Clear the route</button>' : ''}</div>` : ''}`)}
    ${ui.other ? section('Comparison', `<div class="btns"><button onclick="app.compare()">Compare with the ${esc(ui.otherLabel)}</button></div>`) : ''}`;
}

function fieldView(atlas, route, f) {
  const done = d => d.claims.every(c => route.decided(c)) ? ' ✓' : '';
  const debates = atlas.debates.filter(d => d.field === f)
    .map(d => chip(d.title + done(d), `app.openDebate('${d.id}')`)).join('');
  return `${back('Atlas', 'app.home()')}<div class="name">${esc(f)}</div>
    ${section('Debates', `<div class="chips">${debates}</div>`)}`;
}

function entailedRows(atlas, ent) {
  if (ent === null) return row('!', 'r', 'The accepted claims are inconsistent.');
  return ent.length ? teleBlock(ent.map(([a, v]) => row('⇒', 'e', (v ? '' : 'Not: ') + atomHTML(a))).join('')) : '';
}

function positionRows(list, limit = 6) {
  const rows = list.slice(0, limit).map(p => row('◇', 'muted', esc(p.name))).join('');
  return rows + (list.length > limit ? `<div class="muted">+ ${list.length - limit} more</div>` : '');
}

// Coherence bound on an unanswered claim, shown when it is below 100%.
function capAlert(atlas, route, c) {
  const b = route.caps[c];
  if (!b || b.cap >= 100) return '';
  const given = b.k.filter(x => x !== c)
    .map(x => `· ${esc(atlas.claims[x].claim)} <span class="muted">${pct(route.p[x])}</span>`).join('<br>');
  return `<div class="alert">At most ${b.cap}% is coherent, given:<br>${given}</div>`;
}

// Non-blocking: the accepted claims of a conflict, all held above 50%.
function noticeBlock(atlas, route) {
  const k = ui.notice;
  if (!k) return '';
  const items = k.map(x => '· ' + esc(atlas.claims[x].claim)).join('<br>');
  return `<div class="alert soft"><b>As flat-out beliefs, these accepted claims cannot all be true:</b><br>${items}
    <div class="muted">As credences they are coherent: their doubts add up to ${route.doubts(k)}%.
    Each can be likely while not all are true (the lottery paradox).</div></div>`;
}

function questionView(atlas, route, d, c) {
  const n = d.claims.filter(x => route.decided(x)).length + 1;
  const comp = route.compatible(d);
  return `${noticeBlock(atlas, route)}${back(d.field, `app.openField('${d.field}')`)}
    <div class="name">${esc(d.title)}</div>
    ${n === 1 ? `<div class="q">${esc(d.question)}</div><div class="muted">${esc(d.summary)}</div>` : ''}
    <div class="muted">Claim ${n} of ${d.claims.length}</div>
    ${teleBlock(segsHTML(atlas.claims[c].segs), 'claim')}${capAlert(atlas, route, c)}
    <div class="btns wrap">${levelButtons(p => `app.answer(${p})`)}
      <button onclick="app.showClaim('${c}')">Details</button></div>
    <div class="muted">Click an underlined word to open its definition.</div>
    ${section('Entailed', entailedRows(atlas, route.entailed(d)))}
    ${section(`Compatible positions: ${comp.length} of ${d.positions.length}`, positionRows(comp))}`;
}

// "Lower to ..." buttons for one member of an incoherent conflict: lean against and reject
// when below the current credence, and the highest value that makes the conflict coherent.
function lowerButtons(route, k, x) {
  const now = percent(route.p[x]), enough = now - (100 - route.doubts(k));
  const targets = [...new Set([30, 10, enough])].filter(t => t >= 0 && t < now).sort((a, b) => b - a);
  return targets.map(t => `<button class="rej" onclick="app.resolve('${x}', ${t / 100})">Lower to ${t}%${
    t === enough ? ' (just coherent)' : ''}</button>`).join('');
}

function variantNote(atlas, k) {
  const bases = atlas.conflictBases[atlas.conflicts.indexOf(k)];
  const simpler = i => atlas.conflicts[i].filter(x => !k.includes(x)).map(x => `“${esc(atlas.claims[x].claim.replace(/\.$/, ""))}”`).join(' and ');
  return bases.length ? `<div class="muted">This is a variant. Some of these claims entail
    ${bases.map(simpler).join(', or ')}. The base conflict uses that claim directly.</div>` : '';
}

function incoherentView(atlas, route, k) {
  const title = c => atlas.debates.find(d => d.id === atlas.claims[c].home).title;
  const items = k.map(x => `<div class="def">${esc(atlas.claims[x].claim)} <span class="muted">${pct(route.p[x])}</span>
    <div class="muted">${esc(title(x))}</div>
    <div class="btns wrap">${lowerButtons(route, k, x)}</div></div>`).join('');
  return `<div class="alert"><b>These ${k.length} claims cannot all be true.</b> Their doubts add up to
    ${route.doubts(k)}%; coherence needs at least 100%.${variantNote(atlas, k)}</div>${items}`;
}
