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
// ID:d is a dropped principle (Reject on a principle). Old links have no 'd': material rejections.
// A trailing 'a' marks an answer set from a coherence prompt (Route.adjusted).
function encodeRoute(r) {
  return Object.keys(r.p).map(c => {
    const a = r.adjusted.has(c) ? 'a' : '';
    if (r.dropped(c)) return `${c}:d${a}`;
    const pc = percent(r.p[c]);
    return `${c}:${Math.floor(pc / 10)}${pc % 10 >= 5 ? '+' : ''}${a}`;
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
    const m = entry.match(/^(.+):(\d+)(\+?)(a?)$/), d = entry.match(/^(.+):d(a?)$/);
    if (m) r.p[m[1]] = Math.min(1, (Number(m[2]) + (m[3] ? 0.5 : 0)) / 10);
    if (d && Object.hasOwn(ATLAS.claims, d[1])) r.setDrop(d[1]);
    if (m?.[4] || d?.[2]) r.adjusted.add((m || d)[1]);
  }
  for (const c in r.p) if (!Object.hasOwn(ATLAS.claims, c)) delete r.p[c];  // not «toString» (security review 2026-12-01)
  r.adjusted.forEach(c => { if (!Object.hasOwn(r.p, c)) r.adjusted.delete(c); });
  r.recompute();
  return r;
}

// The route that holds a named position of a debate: keep all (100%), drop its drop set
// (a literal at 0%; a principle as a dropped principle, as the atlas drops axioms). Marked as a
// position: its stances read "accepts" / "rejects" (panel.js positionWord).
function positionRoute(d, p) {
  const r = new Route(ATLAS);
  d.claims.forEach(c => { r.p[c] = p.drop.includes(c) ? 0 : 1; });
  p.drop.forEach(c => { if (!isLiteral(r.trees[c])) r.drops.add(c); });
  r.recompute();
  r.position = true;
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

// Round 45: whether a difference on claim c counts among routes: not when c is an if-claim whose "if" part every
// one of them rules out (Route.ifRuledOut; it was optional for each), so moot answers do not inflate a comparison.
// The one rule of every comparison: disagreements (main split, cruxes, «… and you differ», the party), the grid's
// counts and muted rows (thread.js), agree-most, the party's shared claims and Calculemus's shared count.
const weighs = (routes, c) => routes.some(r => !r.ifRuledOut(c));

// The claims one of routes a and b accepts and the other rejects, where the difference counts (weighs).
function disagreements(a, b) {
  return [...a.accepted].filter(c => b.rejected.has(c))
    .concat([...a.rejected].filter(c => b.accepted.has(c))).filter(c => weighs([a, b], c));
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

// ---- Roles inside a crux (presentation only; the groups above stay as they are) ----

// The disagreements in crux g whose acceptance forces the rejection of c.
const forcedBy = (res, g, c) => [...forcers(res.a.rejected.has(c) ? res.a : res.b, c)].filter(x => g.includes(x));

// For each node, the nodes that force it directly or through others. by(c): the direct forcers.
function upstream(nodes, by) {
  const up = {};
  for (const c of nodes) {
    const seen = new Set(), stack = [...by(c)];
    while (stack.length) {
      const x = stack.pop();
      if (!seen.has(x)) { seen.add(x); stack.push(...by(x)); }
    }
    up[c] = seen;
  }
  return up;
}

// Whether claims c and x are linked between the two views (round 44): an atlas conflict holds both,
// and each of its claims is accepted by at least one view. A forcing chain that only passes through
// a third claim is no link (free speech: MISUSE is not tied to MARKETPLACE through BANHATE).
const sharesClash = (res, c, x) => (CONFLICTS_OF[c] || [])
  .some(k => k.includes(x) && k.every(y => res.a.accepted.has(y) || res.b.accepted.has(y)));

// The role of each claim of crux g: {c: {role, from, with, to}}. Forcing is read as a graph,
// and claims that force one another (a cycle) stand or fall together, so no "follows from"
// runs in a circle. linked: a principle its rejecter drops with no answer forcing it; it is
// a root only when every claim of the crux is one. root: no other claim forces it (with: the
// claims it stands or falls with, role 'together'). follows: other claims force it (from: the direct
// forcers, else the claims above it that share a clash with it; none: 'together' or 'root').
function cruxRoles(res, g) {
  const by = Object.fromEntries(g.map(c => [c, forcedBy(res, g, c)]));
  const weak = c => !by[c].length && (res.a.rejected.has(c) ? res.a : res.b).dropped(c);
  const linked = g.every(weak) ? [] : g.filter(weak), rest = g.filter(c => !linked.includes(c));
  const up = upstream(rest, c => by[c].filter(x => rest.includes(x))), out = {};
  for (const c of rest) {
    const peers = rest.filter(x => x !== c && up[c].has(x) && up[x].has(c));
    const above = [...up[c]].filter(x => x !== c && !peers.includes(x)), direct = above.filter(x => by[c].includes(x));
    const from = direct.length ? direct : above.filter(x => sharesClash(res, c, x));
    const role = from.length ? 'follows' : peers.length ? 'together' : 'root';
    out[c] = { role, from, with: peers };
  }
  for (const c of linked) out[c] = { role: 'linked', to: g.filter(x => by[x].includes(c)) };
  return out;
}

// The smallest atlas conflict that splits the two routes: each member accepted by at least one
// side, and on each side some disputed members only that side accepts. {a, b, shared} or null.
// Ties go to the larger gap in credence. roots: when given, only conflicts that hold one of them.
function minimalSplit(res, roots = null) {
  const { a, b } = res, diff = new Set(res.diff);
  let best = null;
  for (const k of ATLAS.conflicts) {
    if (roots && !k.some(c => roots.includes(c))) continue;
    if (!k.every(c => a.accepted.has(c) || b.accepted.has(c))) continue;
    const onlyA = k.filter(c => !b.accepted.has(c)), onlyB = k.filter(c => !a.accepted.has(c));
    if (!onlyA.length || !onlyB.length || ![...onlyA, ...onlyB].every(c => diff.has(c))) continue;
    const size = onlyA.length + onlyB.length, gap = [...onlyA, ...onlyB].reduce((s, c) => s + res.weight(c), 0);
    if (!best || size < best.size || (size === best.size && gap > best.gap)) {
      best = { a: onlyA, b: onlyB, shared: k.filter(c => a.accepted.has(c) && b.accepted.has(c)), size, gap };
    }
  }
  return best;
}
