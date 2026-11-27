// End-of-debate view and the claim card.
// Order: what is accepted and what follows come first;
// the position's name and its neighbours go at the bottom.

function adjacent(d, here) {
  const only = (a, b) => a.drop.filter(x => !b.drop.includes(x));
  const dist = p => only(p, here).length + only(here, p).length;
  return d.positions.filter(p => p !== here).sort((a, b) => dist(a) - dist(b)).slice(0, 4)
    .map(p => ({ name: p.name, rejects: only(p, here), accepts: only(here, p) }));
}

function adjacentRows(atlas, list) {
  const claim = c => esc(atlas.claims[c].claim);
  return list.map(p => `<div class="def"><b>${esc(p.name)}</b>
    ${p.rejects.map(c => row('○', 'r', claim(c))).join('')}
    ${p.accepts.map(c => row('●', 'a', claim(c))).join('')}</div>`).join('');
}

function positionBlock(atlas, route, d) {
  const here = route.compatible(d)[0];
  if (here) {
    return section('Position', `<div class="name">${esc(here.name)}</div>`) +
      section('Adjacent positions', adjacentRows(atlas, adjacent(d, here)));
  }
  const fits = d.positions.filter(p => !p.drop.some(x => route.accepted.has(x)));
  return section('Position', `<div class="name">No exact position</div>
    <div class="muted">The rejections go beyond what consistency forces. The accepted claims fit:</div>
    ${positionRows(fits, 5)}`);
}

function resultView(atlas, route, d) {
  const list = (set, mark, cls) => d.claims.filter(c => set.has(c))
    .map(c => row(mark, cls, `${esc(atlas.claims[c].claim)} <span class="muted">${pct(route.p[c])}</span>`)).join('');
  const undecided = new Set(d.claims.filter(c => route.p[c] === 0.5));
  return `${back(d.field, `app.openField('${d.field}')`)}<div class="name">${esc(d.title)}</div>
    <div class="q">${esc(d.question)}</div>
    ${section('Accepted', list(route.accepted, '●', 'a') || '<div class="muted">none</div>')}
    ${section('Entailed', entailedRows(atlas, route.entailed(d)))}
    ${section('Rejected', list(route.rejected, '○', 'r') || '<div class="muted">none</div>')}
    ${section('Undecided', list(undecided, '◌', 'muted'))}
    ${positionBlock(atlas, route, d)}
    ${ui.other ? `<div class="btns"><button onclick="app.compare()">Compare with the ${esc(ui.otherLabel)}</button></div>` : ''}
    ${section('Compare with a position', `<div class="chips">${d.positions
      .map((p, i) => chip(p.name, `app.compareWithPosition('${d.id}', ${i})`)).join('')}</div>`)}`;
}

// Credence controls on the claim card: the five buttons and a range input in 5% steps.
function credenceBlock(route, c) {
  const p = route.decided(c) ? percent(route.p[c]) : 50;
  const status = route.decided(c) ? `Credence ${p}% · <a onclick="app.withdraw('${c}')">withdraw</a>` : 'Not answered';
  return `<div class="muted">${status}</div>
    <div class="btns wrap">${levelButtons(q => `app.setExact('${c}', ${q})`)}</div>
    <div class="row"><input type="range" min="0" max="100" step="5" value="${p}"
      oninput="this.nextElementSibling.textContent = this.value + '%'"
      onchange="app.setExact('${c}', this.value / 100)"><span>${p}%</span></div>`;
}

function claimView(atlas, route, c) {
  const x = atlas.claims[c];
  const debate = atlas.debates.find(d => d.id === x.home);
  return `${teleBlock(segsHTML(x.segs), 'claim')}
    ${credenceBlock(route, c)}${route.decided(c) ? '' : capAlert(atlas, route, c)}
    <div class="muted">Click an underlined word to open its definition.</div>
    ${section('Exact reading', teleBlock(`<div class="muted">${segsHTML(x.readsSegs)}</div>`))}
    <div class="muted">Generated from the formula, so it cannot drift from the logic. The wording above is a gloss.</div>
    ${section('Statements in it', teleBlock([...new Set(atomsIn(parse(x.formula)))].map(a => row('·', 'muted', atomHTML(a))).join('')))}
    <div class="muted">"base notions" opens the first-order definition of a statement.</div>    ${x.proof ? section('Machine-checked', `<div class="muted">✓ ${esc(x.proof)}</div>`) : ''}
    ${x.sources ? section('Discussed in', `<div class="muted">${esc(x.sources)}</div>`) : ''}
    ${section('Debate', `<div class="chips">${chip(debate.title, `app.openDebate('${debate.id}')`)}</div>`)}
    <div class="btns"><button onclick="app.back()">Back</button></div>`;
}
