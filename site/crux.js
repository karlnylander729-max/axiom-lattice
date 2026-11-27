// Crux finder: compare two routes and group their disagreements.
//
// A disagreement is a claim one route accepts and the other rejects. The
// rejection is *forced* when a conflict holds the claim and the rejecting
// route accepts every other member of it. A forced rejection is linked to
// the members of that conflict on which the two routes also disagree.
// Linked disagreements form one crux: one independent point of
// disagreement. Changing an answer inside one crux leaves the others alone.

const CONFLICTS_OF = {};
for (const k of ATLAS.conflicts) for (const c of k) (CONFLICTS_OF[c] = CONFLICTS_OF[c] || []).push(k);

function encodeRoute(r) {
  return [...r.accepted].join('.') + '~' + [...r.rejected].join('.');
}

function decodeRoute(code) {
  const r = new Route(ATLAS), [acc, rej] = code.split('~');
  const known = c => c in ATLAS.claims;
  r.accepted = new Set((acc || '').split('.').filter(known));
  r.rejected = new Set((rej || '').split('.').filter(known));
  r.recompute();
  return r;
}

// The route that holds a named position of a debate: keep all, drop its drop set.
function positionRoute(d, p) {
  const r = new Route(ATLAS);
  d.claims.forEach(c => (p.drop.includes(c) ? r.rejected : r.accepted).add(c));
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
  return { groups: groups.sort((g, h) => h.length - g.length), forced };
}

function compareRoutes(a, b) {
  const diff = disagreements(a, b);
  const { groups, forced } = cruxGroups(a, b, diff);
  const both = s => [...a[s]].filter(c => b[s].has(c));
  const oneSided = Object.keys(ATLAS.claims).filter(c => a.decided(c) !== b.decided(c));
  return { groups, forced, diff, bothAccept: both('accepted'), bothReject: both('rejected'), oneSided };
}
