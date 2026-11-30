"""Map layout: debate positions by a deterministic force simulation.

Debates start on spirals around their subfield's anchor (a ring of
anchors). Then three forces act for a fixed number of steps: debates
that share atoms pull together (more shared atoms, stronger pull), all
debates push apart, and each debate is pulled toward its anchor. The
result keeps subfields as regions while related debates drift toward
each other across region borders.
"""
import math

STEPS, SPRING, REPEL, ANCHOR, STEP, CAP = 300, 0.004, 1200.0, 0.03, 0.85, 10


def anchors(fields):
    n = len(fields)
    return {f: (2300 * math.cos(i / n * 2 * math.pi - math.pi / 2),
                1700 * math.sin(i / n * 2 * math.pi - math.pi / 2)) for i, f in enumerate(fields)}


def start(debates, anchor):
    pos, seen = {}, {}
    for d in debates:
        i = seen[d["field"]] = seen.get(d["field"], -1) + 1
        r, a = 120 * math.sqrt(i + 0.5), i * 2.39996
        ax, ay = anchor[d["field"]]
        pos[d["id"]] = [ax + r * math.cos(a), ay + r * math.sin(a)]
    return pos


def links(debates):
    """(a, b, weight): debates sharing atoms, weight = number shared."""
    out = []
    for i, d in enumerate(debates):
        for e in debates[i + 1:]:
            if n := len(set(d["atoms"]) & set(e["atoms"])):
                out.append((d["id"], e["id"], n))
    return out


def forces(pos, debates, edges, anchor):
    f = {k: [0.0, 0.0] for k in pos}
    ids = list(pos)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            d2 = dx * dx + dy * dy + 1.0
            k = REPEL / d2
            f[a][0] += k * dx; f[a][1] += k * dy; f[b][0] -= k * dx; f[b][1] -= k * dy
    for a, b, w in edges:
        dx, dy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
        k = SPRING * min(w, 4)
        f[a][0] += k * dx; f[a][1] += k * dy; f[b][0] -= k * dx; f[b][1] -= k * dy
    for d in debates:
        ax, ay = anchor[d["field"]]
        f[d["id"]][0] += ANCHOR * (ax - pos[d["id"]][0]); f[d["id"]][1] += ANCHOR * (ay - pos[d["id"]][1])
    return f


def layout(debates, fields):
    """{debate id: (x, y)} and {field: (x, y)} (field label at its debates' centre)."""
    anchor = anchors(fields)
    pos, edges = start(debates, anchor), links(debates)
    for _ in range(STEPS):
        for k, (fx, fy) in forces(pos, debates, edges, anchor).items():
            pos[k][0] += STEP * max(-CAP, min(CAP, fx)); pos[k][1] += STEP * max(-CAP, min(CAP, fy))
    centre = {f: tuple(sum(pos[d["id"]][i] for d in debates if d["field"] == f) /
                       sum(d["field"] == f for d in debates) for i in (0, 1)) for f in fields}
    return {k: (round(x), round(y)) for k, (x, y) in pos.items()}, {f: (round(x), round(y)) for f, (x, y) in centre.items()}


# ---- Hex map: one pointy-top hex per debate, each field one compact cluster of its debates ----
# Axial coordinates (q, r). The site draws a hex at x = √3·q + √3/2·r, y = 1.5·r (times its size).
# Only debates have hexes: no empty land. The force layout above only says where each field goes.

DIRS = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
FLAT = 2.0  # clusters grow wider than high (y distances count twice): map areas are landscape


def axial(x, y):
    """The fractional axial coordinates of a point (unit hex size)."""
    return math.sqrt(3) / 3 * x - y / 3, 2 / 3 * y


def pixel(h):
    """The point of hex h (unit hex size)."""
    return math.sqrt(3) * (h[0] + h[1] / 2), 1.5 * h[1]


def hex_round(q, r):
    s = -q - r
    rq, rr, rs = round(q), round(r), round(s)
    dq, dr, ds = abs(rq - q), abs(rr - r), abs(rs - s)
    if dq > dr and dq > ds:
        rq = -rr - rs
    elif dr > ds:
        rr = -rq - rs
    return int(rq), int(rr)


def neighbours(h):
    return [(h[0] + dq, h[1] + dr) for dq, dr in DIRS]


def components(cells):
    """The connected groups of a set of hexes."""
    left, out = set(cells), []
    while left:
        todo, group = [left.pop()], set()
        while todo:
            c = todo.pop()
            group.add(c)
            for n in neighbours(c):
                if n in left:
                    left.remove(n)
                    todo.append(n)
        out.append(group)
    return out


def targets(debates, where, spread):
    """{field: (x, y)}: the middle of each field's debates in the force layout, scaled so the
    farthest field middle lies spread hex widths from the middle of all."""
    by = {}
    for d in debates:
        by.setdefault(d["field"], []).append(where[d["id"]])
    mid = {f: (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)) for f, ps in by.items()}
    cx, cy = sum(p[0] for p in mid.values()) / len(mid), sum(p[1] for p in mid.values()) / len(mid)
    far = max(math.hypot(x - cx, y - cy) for x, y in mid.values()) or 1
    k = spread * math.sqrt(3) / far
    return {f: ((x - cx) * k, (y - cy) * k) for f, (x, y) in mid.items()}


def best_cell(cells, f, goal):
    """The free hex next to field f's cluster that keeps it compact: most neighbours in the cluster,
    then nearest the field's target goal; None when the cluster is shut in."""
    free = {n for c, x in cells.items() if x == f for n in neighbours(c) if n not in cells}
    if not free:
        return None
    def score(h):
        own = sum(cells.get(n) == f for n in neighbours(h))
        x, y = pixel(h)
        return (-min(own, 3), (x - goal[0]) ** 2 + (FLAT * (y - goal[1])) ** 2, h)
    return min(free, key=score)


def grow(goals, sizes):
    """{(q, r): field}: every field grows from the free hex nearest its target, one hex per field in
    turn (the largest field first), until it holds sizes[f] hexes. None when a field is shut in."""
    order, cells = sorted(sizes, key=lambda f: (-sizes[f], f)), {}
    for f in order:
        seed = hex_round(*axial(*goals[f]))
        while seed in cells:
            seed = min((n for c in [seed] + list(cells) for n in neighbours(c) if n not in cells),
                       key=lambda h: (math.dist(pixel(h), goals[f]), h))
        cells[seed] = f
    while len(cells) < sum(sizes.values()):
        if not grow_turn(cells, order, goals, sizes):
            return None
    return cells


def grow_turn(cells, order, goals, sizes):
    """One turn: each field short of its size takes one more hex (cells changes in place). False
    when a field is shut in."""
    for f in [f for f in order if sum(x == f for x in cells.values()) < sizes[f]]:
        h = best_cell(cells, f, goals[f])
        if h is None:
            return False
        cells[h] = f
    return True


def shared(debates):
    """{(a, b): number of atoms debates a and b share} (both orders)."""
    w = {}
    for i, d in enumerate(debates):
        for e in debates[i + 1:]:
            if n := len(set(d.get("atoms", [])) & set(e.get("atoms", []))):
                w[d["id"], e["id"]] = w[e["id"], d["id"]] = n
    return w


def gain(h, d, at, w):
    """How much debate d shares with the debates on the hexes next to h."""
    return sum(w.get((d, at[n]), 0) for n in neighbours(h) if n in at)


def assign(debates, cells, w):
    """{debate id: (q, r)}: each debate on a hex of its field's cluster. The debate that shares most
    with the debates placed so far goes next (first: the most positions), on the free hex of its
    field next to the most shared atoms (ties: nearest its cluster's middle)."""
    at, left = {}, sorted(debates, key=lambda d: (-len(d["positions"]), d["id"]))
    mids = {}
    for f in {d["field"] for d in debates}:
        ps = [pixel(c) for c, x in cells.items() if x == f]
        mids[f] = (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
    while left:
        d = max(left, key=lambda d: sum(w.get((d["id"], e), 0) for e in at.values()))
        left.remove(d)
        free = [c for c, x in cells.items() if x == d["field"] and c not in at]
        h = min(free, key=lambda c: (-gain(c, d["id"], at, w), math.dist(pixel(c), mids[d["field"]]), c))
        at[h] = d["id"]
    return at


def improve(at, cells, w):
    """Swaps two debates of one field while that puts more shared atoms side by side (at changes in place)."""
    better = True
    while better:
        better = False
        for a, b in [(a, b) for a in sorted(at) for b in sorted(at) if a < b and cells[a] == cells[b]]:
            da, db = at[a], at[b]
            before = gain(a, da, at, w) + gain(b, db, at, w)
            at[a], at[b] = db, da
            if gain(a, db, at, w) + gain(b, da, at, w) > before:
                better = True
            else:
                at[a], at[b] = da, db
    return at


def pockets(cells):
    """The groups of empty hexes that clusters shut in (not joined to the empty land around the map)."""
    qs, rs = [c[0] for c in cells], [c[1] for c in cells]
    box = {(q, r) for q in range(min(qs) - 1, max(qs) + 2) for r in range(min(rs) - 1, max(rs) + 2)}
    groups = components(box - set(cells))
    edge = lambda g: any(c[0] in (min(qs) - 1, max(qs) + 1) or c[1] in (min(rs) - 1, max(rs) + 1) for c in g)
    return [g for g in groups if not edge(g)]


def outline(cells):
    """The length of all field borders: walls between two fields count once from each side, walls
    to empty land twice (so fields apart with empty land between do not count as shorter)."""
    return sum((n not in cells) + (cells.get(n) != f) for c, f in cells.items() for n in neighbours(c))


def label_hex(cells):
    """The hex of a cluster nearest its middle (the field's name goes there)."""
    ps = [pixel(c) for c in cells]
    cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
    return min(cells, key=lambda c: (math.dist(pixel(c), (cx, cy)), c))


def hex_map(debates, where):
    """The hex placement: ({debate id: (q, r)}, {field: [q, r]}). where: {debate id: (x, y)} from
    layout(), the guide for where each field goes. The fields start 2 to 5 hex widths from the
    middle; of the spreads where no field is shut in and no empty hex is shut in between clusters,
    the one with the shortest field borders wins (the most compact land)."""
    sizes = {}
    for d in debates:
        sizes[d["field"]] = sizes.get(d["field"], 0) + 1
    tries = [cells for k in range(13) if (cells := grow(targets(debates, where, 2 + k / 4), sizes)) and not pockets(cells)]
    cells = min(tries, key=outline)
    debates = sorted(debates, key=lambda d: d["id"])
    at = improve(assign(debates, cells, shared(debates)), cells, shared(debates))
    labels = {f: list(label_hex([c for c, x in cells.items() if x == f])) for f in sorted(sizes)}
    return {d: h for h, d in at.items()}, labels
