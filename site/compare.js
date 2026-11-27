// Crux finder views and controller. Route A is this browser's route;
// route B is a shared link or a named position.

const mark = (r, c) => r.accepted.has(c) ? '<span class="a">●</span>' : r.rejected.has(c) ? '<span class="r">○</span>' : '·';

function cruxBox(a, b, group, forced, i) {
  const allForced = group.every(c => forced.has(c));
  const note = allForced
    ? 'A trade-off: on each side, these answers force one another.'
    : 'Roots first: answers not forced by other answers. The rest follow from them.';
  const rows = group.map(c => `<div class="row"><span class="m">${mark(a, c)}</span><span class="m">${mark(b, c)}</span>
    <span>${esc(ATLAS.claims[c].claim)} <span class="muted">${forced.has(c) ? 'follows' : 'root'}</span></span></div>`).join('');
  return `<div class="def"><b>Crux ${i + 1}</b><div class="muted">${note}</div>${rows}</div>`;
}

function compareView(a, b, label) {
  const res = compareRoutes(a, b);
  const shared = res.bothAccept.slice(0, 8).map(c => row('●', 'a', esc(ATLAS.claims[c].claim))).join('');
  const more = res.bothAccept.length > 8 ? `<div class="muted">+ ${res.bothAccept.length - 8} more</div>` : '';
  return `${back('Atlas', 'app.endCompare()')}
    <div class="k">Comparison</div><div class="name">This route · ${esc(label)}</div>
    <div class="muted">Columns: this route, then ${esc(label)}. ● accepted, ○ rejected.</div>
    ${section('Summary', `<div class="muted">${res.bothAccept.length} claims accepted by both · ${res.bothReject.length} rejected by both ·
      ${res.diff.length} disagreements in ${res.groups.length} ${res.groups.length === 1 ? 'crux' : 'cruxes'} ·
      ${res.oneSided.length} answered on one side only</div>`)}
    ${section('Cruxes', res.groups.map((g, i) => cruxBox(a, b, g, res.forced, i)).join('') || '<div class="muted">No disagreements.</div>')}
    ${section('Shared ground', shared + more)}
    <div class="btns"><button onclick="app.endCompare()">End comparison</button></div>`;
}

function incomingView(other) {
  const count = (r, d) => d.claims.filter(c => r.decided(c)).length;
  const debates = ATLAS.debates.filter(d => count(other, d))
    .map(d => chip(`${d.title} (${count(route, d)}/${count(other, d)})`, `app.openDebate('${d.id}')`)).join('');
  return `<div class="k">Shared route</div>
    <div class="muted">A route with ${other.accepted.size + other.rejected.size} answered claims. Answer the same debates,
      then compare. Counts show answered claims here / in the shared route.</div>
    ${section('Debates in the shared route', `<div class="chips">${debates}</div>`)}
    <div class="btns"><button onclick="app.compare()">Compare now</button></div>`;
}

function shareView(link) {
  return `${back('Atlas', 'app.home()')}<div class="k">Share this route</div>
    <div class="muted">Send this link. Whoever opens it answers the same debates, then compares.</div>
    <textarea class="link" readonly onclick="this.select()">${esc(link)}</textarea>`;
}

Object.assign(app, {
  share() {
    const link = location.href.split('#')[0] + '#route=' + encodeURIComponent(encodeRoute(route));
    navigator.clipboard?.writeText(link).catch(() => {});
    app.show(shareView(link));
  },

  loadShared(code) {
    ui.other = decodeRoute(code);
    ui.otherLabel = 'shared route';
    app.show(incomingView(ui.other), () => app.show(incomingView(ui.other)));
  },

  compare() {
    Object.assign(ui, { debate: null, question: null, selected: null });
    ui.crux = new Set(disagreements(route, ui.other));
    map.fly(map.centre(), map.fit());
    app.show(compareView(route, ui.other, ui.otherLabel), () => app.compare());
  },

  compareWithPosition(debateId, i) {
    const d = byId[debateId];
    ui.other = positionRoute(d, d.positions[i]);
    ui.otherLabel = d.positions[i].name;
    app.compare();
    map.fly(map.pos.debate[debateId], 1.2);
  },

  endCompare() {
    Object.assign(ui, { other: null, crux: null });
    history.replaceState(null, '', location.pathname);
    app.home();
  },
});

