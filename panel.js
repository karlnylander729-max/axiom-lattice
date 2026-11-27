// Panel views: pure functions from state to HTML. Buttons call `app`.
// Voice: neutral. The panel reports the state of the atlas, never "you".

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const section = (title, body) => body ? `<div class="k">${title}</div>${body}` : '';
const row = (mark, cls, html) => `<div class="row"><span class="m ${cls}">${mark}</span><span>${html}</span></div>`;
const chip = (label, call) => `<span class="chip" onclick="${call}">${esc(label)}</span>`;
const back = (label, call) => `<div class="k">${chip('← ' + label, call)}</div>`;

function english(atlas, n) {
  if (n[0] === 'atom') return `<span class="atom">${segsHTML(atlas.atomSegs[n[1]])}</span>`;
  const wrap = x => ['atom', 'not'].includes(x[0]) ? english(atlas, x) : `(${english(atlas, x)})`;
  if (n[0] === 'not') return `not: ${wrap(n[1])}`;
  if (n[0] === 'imp') return `if ${wrap(n[1])}, then ${wrap(n[2])}`;
  return `${wrap(n[1])} ${n[0]} ${wrap(n[2])}`;
}

function homeView(atlas, route) {
  const fields = atlas.fields.map(f => chip(f, `app.openField('${f}')`)).join('');
  const n = route.accepted.size + route.rejected.size;
  return `<div class="k">Atlas of arguments</div>
    <div class="muted">${Object.keys(atlas.claims).length} claims · ${atlas.debates.length} debates · ${atlas.conflictBases.filter(b => !b.length).length} base conflicts
      (${atlas.conflicts.length} with variants)</div>
    ${section('Subfields', `<div class="chips">${fields}</div>`)}
    ${section('Engine', `<div class="btns"><button onclick="app.openBuilder()">Build a statement</button></div>
      <div class="muted">Join statements from the atlas into a new one, and see what follows, with proofs.</div>`)}
    ${section('Route', `<div class="muted">${n} claims answered</div>
      ${n ? `<div class="btns"><button onclick="app.share()">Share for comparison</button>
        <button onclick="app.reset()">Clear the route</button></div>` : ''}`)}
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
  return ent.map(([a, v]) => row('⇒', 'e', (v ? '' : 'Not: ') + esc(atlas.atoms[a]))).join('');
}

function positionRows(list, limit = 6) {
  const rows = list.slice(0, limit).map(p => row('◇', 'muted', esc(p.name))).join('');
  return rows + (list.length > limit ? `<div class="muted">+ ${list.length - limit} more</div>` : '');
}

function questionView(atlas, route, d, c) {
  const k = route.excluded[c], n = d.claims.filter(x => route.decided(x)).length + 1;
  const comp = route.compatible(d);
  const alert = k ? `<div class="alert">Excluded by accepted claims:<br>${k.filter(x => x !== c)
    .map(x => '· ' + esc(atlas.claims[x].claim)).join('<br>')}<br><span class="muted">Accepting it forces one of them out.</span></div>` : '';
  return `${back(d.field, `app.openField('${d.field}')`)}
    <div class="name">${esc(d.title)}</div>
    ${n === 1 ? `<div class="q">${esc(d.question)}</div><div class="muted">${esc(d.summary)}</div>` : ''}
    <div class="muted">Claim ${n} of ${d.claims.length}</div>
    ${teleBlock(segsHTML(atlas.claims[c].segs), 'claim')}${alert}
    <div class="btns"><button class="acc" onclick="app.answer(true)">Accept</button>
      <button class="rej" onclick="app.answer(false)">Reject</button>
      <button onclick="app.showClaim('${c}')">Details</button></div>
    <div class="muted">Click an underlined word to open its definition.</div>
    ${section('Entailed', entailedRows(atlas, route.entailed(d)))}
    ${section(`Compatible positions: ${comp.length} of ${d.positions.length}`, positionRows(comp))}`;
}

function clashView(atlas, k) {
  const title = c => atlas.debates.find(d => d.id === atlas.claims[c].home).title;
  const items = k.map(x => `<div class="def">${esc(atlas.claims[x].claim)}
    <div class="muted">${esc(title(x))}</div>
    <div class="btns"><button class="rej" onclick="app.resolve('${x}')">Reject this</button></div></div>`).join('');
  const bases = atlas.conflictBases[atlas.conflicts.indexOf(k)];
  const simpler = i => atlas.conflicts[i].filter(x => !k.includes(x)).map(x => `“${esc(atlas.claims[x].claim.replace(/\.$/, ""))}”`).join(' and ');
  const variant = bases.length ? `<div class="muted">This is a variant. Some of these claims entail
    ${bases.map(simpler).join(', or ')}. The base conflict uses that claim directly.</div>` : '';
  return `<div class="alert"><b>These ${k.length} claims cannot all hold.</b> One must be rejected.${variant}</div>${items}`;
}
