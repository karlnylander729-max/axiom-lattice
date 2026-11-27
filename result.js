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
    .map(c => row(mark, cls, esc(atlas.claims[c].claim))).join('');
  return `${back(d.field, `app.openField('${d.field}')`)}<div class="name">${esc(d.title)}</div>
    <div class="q">${esc(d.question)}</div>
    ${section('Accepted', list(route.accepted, '●', 'a') || '<div class="muted">none</div>')}
    ${section('Entailed', entailedRows(atlas, route.entailed(d)))}
    ${section('Rejected', list(route.rejected, '○', 'r') || '<div class="muted">none</div>')}
    ${positionBlock(atlas, route, d)}
    ${ui.other ? `<div class="btns"><button onclick="app.compare()">Compare with the ${esc(ui.otherLabel)}</button></div>` : ''}
    ${section('Compare with a position', `<div class="chips">${d.positions
      .map((p, i) => chip(p.name, `app.compareWithPosition('${d.id}', ${i})`)).join('')}</div>`)}`;
}

function claimView(atlas, route, c) {
  const x = atlas.claims[c];
  const status = route.accepted.has(c) ? 'Accepted' : route.rejected.has(c) ? 'Rejected' : '';
  const debate = atlas.debates.find(d => d.id === x.home);
  return `${teleBlock(segsHTML(x.segs), 'claim')}
    ${status ? `<div class="muted">${status} · <a onclick="app.withdraw('${c}')">withdraw</a></div>` : ''}
    <div class="muted">Click an underlined word to open its definition.</div>
    ${section('Structure', teleBlock(`<div class="muted">${english(atlas, route.trees[c])}</div>`))}
    ${x.proof ? section('Machine-checked', `<div class="muted">✓ ${esc(x.proof)}</div>`) : ''}
    ${x.sources ? section('Discussed in', `<div class="muted">${esc(x.sources)}</div>`) : ''}
    ${section('Debate', `<div class="chips">${chip(debate.title, `app.openDebate('${debate.id}')`)}</div>`)}
    <div class="btns"><button onclick="app.back()">Back</button></div>`;
}
