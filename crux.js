// Crux finder: compare two routes and group their disagreements.
//
// A disagreement is a claim one route accepts (> 50%) and the other rejects (< 50%).
// Its weight is the gap between the two credences; cruxes sort by total weight.
// The rejection is *forced* when a conflict holds the claim and the rejecting
// route accepts every other member of it. A forced rejection is linked to
// the members of that conflict on which the two routes also disagree.
// Linked disagreements form one crux: one independent point of
// disagreement. Changing an answer inside one crux leaves the others alone.

const CONFLICTS_OF = {};
for (const k of ATLAS.conflicts) for (const c of k) (CONFLICTS_OF[c] = CONFLICTS_OF[c] || []).push(k);

// Link code: entries ID:t joined by '.', t = credence in tenths; a trailing '+' adds 5%.
function encodeRoute(r) {
  return Object.keys(r.p).map(c => {
    const pc = percent(r.p[c]);
    return `${c}:${Math.floor(pc / 10)}${pc % 10 >= 5 ? '+' : ''}`;
  }).join('.');
}

// Old link code: accepted ids, '~', rejected ids.
function decodeOldRoute(r, code) {
  const [acc, rej] = code.split('~');
  (acc || '').split('.').forEach(c => { r.p[c] = 0.9; });
  (rej || '').split('.').forEach(c => { r.p[c] = 0.1; });
}

function decodeRoute(code) {
  const r = new Route(ATLAS);
  if (code.includes('~')) decodeOldRoute(r, code);
  else for (const entry of code.split('.')) {
    const m = entry.match(/^(.+):(\d+)(\+?)$/);
    if (m) r.p[m[1]] = Math.min(1, (Number(m[2]) + (m[3] ? 0.5 : 0)) / 10);
  }
  for (const c in r.p) if (!(c in ATLAS.claims)) delete r.p[c];
  r.recompute();
  return r;
}

// The route that holds a named position of a debate: keep all (100%), drop its drop set (0%).
function positionRoute(d, p) {
  const r = new Route(ATLAS);
  d.claims.forEach(c => { r.p[c] = p.drop.includes(c) ? 0 : 1; });
  r.recompute();
  return r;
}

// Claims whose acceptance by r forces r to reject c.
function forcers(r, c) {
  const out = new Set();
  for (const k of CONFLICTS_OF[c] || []) {
    const others = k.filter(x => x !== c);
    if (others.every(x => r.accepted.has(x))) others.forEach(x => out.add(x));
  }
  return out;
}

function disagreements(a, b) {
  return [...a.accepted].filter(c => b.rejected.has(c))
    .concat([...a.rejected].filter(c => b.accepted.has(c)));
}

// Connected components of the link graph.
function components(nodes, link) {
  const seen = new Set(), groups = [];
  for (const start of nodes) {
    if (seen.has(start)) continue;
    const group = [], stack = [start];
    seen.add(start);
    while (stack.length) {
      const x = stack.pop();
      group.push(x);
      [...link[x]].filter(y => !seen.has(y)).forEach(y => { seen.add(y); stack.push(y); });
    }
    groups.push(group);
  }
  return groups;
}

// Groups of linked disagreements; forced = rejections forced by the rejecter's own answers.
function cruxGroups(a, b, diff) {
  const inDiff = new Set(diff), link = Object.fromEntries(diff.map(c => [c, new Set()]));
  const forced = new Set();
  for (const c of diff) {
    const rejecter = a.rejected.has(c) ? a : b;
    const by = forcers(rejecter, c);
    if (by.size) forced.add(c);
    for (const x of by) if (inDiff.has(x)) { link[c].add(x); link[x].add(c); }
  }
  const groups = components(diff, link).map(g => g.sort((x, y) => forced.has(x) - forced.has(y)));
  return { groups, forced };
}

// Weight of a disagreement: |pA - pB| in percents; of a crux: the sum over its claims.
const weight = (a, b, c) => Math.abs(percent(a.p[c]) - percent(b.p[c]));

function compareRoutes(a, b) {
  const diff = disagreements(a, b);
  const { groups, forced } = cruxGroups(a, b, diff);
  const total = g => g.reduce((sum, c) => sum + weight(a, b, c), 0);
  groups.sort((g, h) => total(h) - total(g) || h.length - g.length);
  const both = s => [...a[s]].filter(c => b[s].has(c));
  const oneSided = Object.keys(ATLAS.claims).filter(c => a.decided(c) !== b.decided(c));
  return { groups, forced, diff, weight: c => weight(a, b, c), total,
    bothAccept: both('accepted'), bothReject: both('rejected'), oneSided };
}
