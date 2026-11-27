// Crux finder views and controller. Route A is this browser's route;
// route B is a shared link or a named position.

const sign = (r, c) => r.accepted.has(c) ? '<span class="a">●</span>' : r.rejected.has(c) ? '<span class="r">○</span>' : '·';
const mark = (r, c) => sign(r, c) + (r.decided(c) ? ` <span class="muted">${pct(r.p[c])}</span>` : '');

function cruxBox(a, b, res, i) {
  const group = res.groups[i], forced = res.forced;
  const allForced = group.every(c => forced.has(c));
  const note = allForced
    ? 'A trade-off: on each side, these answers force one another.'
    : 'Roots first: answers not forced by other answers. The rest follow from them.';
  const rows = group.map(c => `<div class="row"><span class="m">${mark(a, c)}</span><span class="m">${mark(b, c)}</span>
    <span>${esc(ATLAS.claims[c].claim)}
      <span class="muted">${forced.has(c) ? 'follows' : 'root'} · weight ${res.weight(c)}</span></span></div>`).join('');
  return `<div class="def"><b>Crux ${i + 1}</b> <span class="muted">weight ${res.total(group)}</span>
    <div class="muted">${note}</div>${rows}</div>`;
}

function compareView(a, b, label) {
  const res = compareRoutes(a, b);
  const shared = res.bothAccept.slice(0, 8).map(c => row('●', 'a', esc(ATLAS.claims[c].claim))).join('');
  const more = res.bothAccept.length > 8 ? `<div class="muted">+ ${res.bothAccept.length - 8} more</div>` : '';
  return `${back('Atlas', 'app.endCompare()')}
    <div class="k">Comparison</div><div class="name">This route · ${esc(label)}</div>
    <div class="muted">Columns: this route, then ${esc(label)}. ● accepted, ○ rejected.
      Weight: the gap between the two credences, in percentage points; a crux sums its claims. Cruxes sort by weight.</div>
    ${section('Summary', `<div class="muted">${res.bothAccept.length} claims accepted by both · ${res.bothReject.length} rejected by both ·
      ${res.diff.length} disagreements in ${res.groups.length} ${res.groups.length === 1 ? 'crux' : 'cruxes'} ·
      ${res.oneSided.length} answered on one side only</div>`)}
    ${section('Cruxes', res.groups.map((g, i) => cruxBox(a, b, res, i)).join('') || '<div class="muted">No disagreements.</div>')}
    ${section('Shared ground', shared + more)}
    ${ui.otherConcepts ? conceptRows(compareConcepts(concepts, ui.otherConcepts)) : ''}
    <div class="btns"><button onclick="app.endCompare()">End comparison</button></div>`;
}

const CONCEPT_STATUS = { same: ['=', 'a', 'same meaning'], differ: ['≠', 'r', 'different meanings'],
  open: ['?', 'e', 'no difference in models with up to 3 things; not proved'],
  here: ['·', 'muted', 'only on this side'], there: ['·', 'muted', 'only in the shared route'] };

// Concepts of the two sides: a word both use with different meanings is a crux of words.
function conceptRows(list) {
  if (!list.length) return '';
  const rows = list.map(x => { const [m, cls, note] = CONCEPT_STATUS[x.status];
    return row(m, cls, `${esc(x.label)} <span class="muted">${x.kind} · ${note}</span>`); }).join('');
  return section('Concepts', `<div class="muted">Definitions match by name, basic concepts by text.
    Same meaning: the formulas (for a basic concept, its link statements) are logically equivalent.
    First-order definitions are compared in small models only.</div>${rows}`);
}

function incomingView(other) {
  const count = (r, d) => d.claims.filter(c => r.decided(c)).length;
  const debates = ATLAS.debates.filter(d => count(other, d))
    .map(d => chip(`${d.title} (${count(route, d)}/${count(other, d)})`, `app.openDebate('${d.id}')`)).join('');
  return `<div class="k">Shared route</div>
    <div class="muted">A route with ${Object.keys(other.p).length} answered claims and
      ${ui.otherConcepts.size() ? 'its own concepts' : 'no concepts of its own'}. Answer the same debates,
      then compare. Counts show answered claims here / in the shared route.</div>
    ${section('Debates in the shared route', `<div class="chips">${debates}</div>`)}
    <div class="btns"><button onclick="app.compare()">Compare now</button></div>`;
}

function shareView(link) {
  return `${back('Atlas', 'app.home()')}<div class="k">Share this route</div>
    <div class="muted">Send this link. Whoever opens it answers the same debates, then compares. The link also carries My concepts.</div>
    <textarea class="link" readonly onclick="this.select()">${esc(link)}</textarea>`;
}

Object.assign(app, {
  share() {
    const own = encodeConcepts(concepts);
    const link = location.href.split('#')[0] + '#route=' + encodeURIComponent(encodeRoute(route)) +
      (own ? '&concepts=' + own : '');
    navigator.clipboard?.writeText(link).catch(() => {});
    app.show(shareView(link));
  },

  // code: the route; own: the concepts parameter (base64url), or ''.
  loadShared(code, own) {
    ui.other = decodeRoute(code);
    ui.otherConcepts = decodeConcepts(own);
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
    ui.otherConcepts = null;
    ui.otherLabel = d.positions[i].name;
    app.compare();
    map.fly(map.pos.debate[debateId], 1.2);
  },

  endCompare() {
    Object.assign(ui, { other: null, otherConcepts: null, crux: null });
    history.replaceState(null, '', location.pathname);
    app.home();
  },
});

