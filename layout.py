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


# ---- Hex map: one pointy-top hex per debate, fields as territories ----
# Axial coordinates (q, r). The site draws a hex at x = √3·q + √3/2·r, y = 1.5·r (times its size).

GRID, SPREAD, REACH = 15, 2.3, 2
DIRS = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]


def axial(x, y):
    """The fractional axial coordinates of a point (unit hex size)."""
    return math.sqrt(3) / 3 * x - y / 3, 2 / 3 * y


def hex_round(q, r):
    s = -q - r
    rq, rr, rs = round(q), round(r), round(s)
    dq, dr, ds = abs(rq - q), abs(rr - r), abs(rs - s)
    if dq > dr and dq > ds:
        rq = -rr - rs
    elif dr > ds:
        rr = -rq - rs
    return int(rq), int(rr)


def ring(c, k):
    """The hexes at distance k from hex c, in a fixed order."""
    if k == 0:
        return [c]
    out, (q, r) = [], (c[0] - k, c[1] + k)
    for dq, dr in DIRS:
        for _ in range(k):
            out.append((q, r))
            q, r = q + dq, r + dr
    return out


def hex_distance(a, b):
    dq, dr = a[0] - b[0], a[1] - b[1]
    return (abs(dq) + abs(dr) + abs(dq + dr)) // 2


def snap(goal, taken):
    """The free hex nearest the fractional point goal (q, r)."""
    c = hex_round(*goal)
    for k in range(GRID):
        free = [h for h in ring(c, k) if h not in taken]
        if free:
            q, r = goal
            return min(free, key=lambda h: ((h[0] - q) ** 2 + (h[1] - r) ** 2 + (h[0] - q) * (h[1] - r), h))
    raise ValueError("no free hex")


def place(debates, where):
    """{debate id: (q, r)}: each debate on its own hex, the debates with most positions first.
    where: {debate id: (x, y)} from layout(), scaled so the grid spans GRID·SPREAD hexes."""
    xs, ys = [p[0] for p in where.values()], [p[1] for p in where.values()]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    cx, cy, k = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, GRID * SPREAD / span
    taken = {}
    for d in sorted(debates, key=lambda d: (-len(d["positions"]), d["id"])):
        x, y = where[d["id"]]
        taken[snap(axial((x - cx) * k, (y - cy) * k), taken)] = d["id"]
    return {d: h for h, d in taken.items()}


def territory(hexes, field):
    """{(q, r): field}: every hex within REACH of a debate goes to the field of its nearest debate
    (ties: the debate first in id order). hexes: {debate id: (q, r)}; field: {debate id: field}."""
    owner = {}
    for d, h in sorted(hexes.items()):
        for k in range(REACH + 1):
            for c in ring(h, k):
                if c not in owner or k < owner[c][0]:
                    owner[c] = (k, field[d])
    return {c: f for c, (_, f) in owner.items()}


def components(cells):
    """The connected groups of a set of hexes."""
    left, out = set(cells), []
    while left:
        todo, group = [left.pop()], set()
        while todo:
            c = todo.pop()
            group.add(c)
            for n in ring(c, 1):
                if n in left:
                    left.remove(n)
                    todo.append(n)
        out.append(group)
    return out


def label_hex(cells):
    """The hex of a territory nearest its centre (the field's name goes there)."""
    xs = [math.sqrt(3) * (q + r / 2) for q, r in cells]
    ys = [1.5 * r for _, r in cells]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    return min(cells, key=lambda c: ((math.sqrt(3) * (c[0] + c[1] / 2) - cx) ** 2 + (1.5 * c[1] - cy) ** 2, c))


def hex_line(a, b):
    """The hexes on the straight line from hex a to hex b."""
    n = hex_distance(a, b)
    return [hex_round(a[0] + (b[0] - a[0]) * i / n + 1e-6, a[1] + (b[1] - a[1]) * i / n + 1e-6) for i in range(n + 1)]


def bridge(cells, hexes, f):
    """Joins the parts of field f's territory to its largest part along straight lines of hexes
    that hold no debate (cells changes in place). Returns the parts that stay apart."""
    debate_cells = set(hexes.values())
    parts = sorted(components([c for c, x in cells.items() if x == f]), key=lambda g: (-len(g), min(g)))
    for part in parts[1:]:
        a, b = min(((a, b) for a in part for b in parts[0]), key=lambda p: (hex_distance(*p), p))
        path = hex_line(a, b)
        if any(c in debate_cells and cells.get(c) != f for c in path):
            continue
        for c in path:
            cells[c] = f
    return components([c for c, x in cells.items() if x == f])


def hex_map(debates, where):
    """The hex placement and the territories: ({debate id: (q, r)}, [[q, r, field]], {field: [q, r]})."""
    hexes = place(debates, where)
    field = {d["id"]: d["field"] for d in debates}
    cells = territory(hexes, field)
    for f in sorted(set(field.values())):
        bridge(cells, hexes, f)
    labels = {f: list(label_hex([c for c, x in cells.items() if x == f])) for f in sorted(set(field.values()))}
    return hexes, [[q, r, f] for (q, r), f in sorted(cells.items())], labels
