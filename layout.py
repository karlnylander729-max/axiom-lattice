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
