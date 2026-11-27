"""Group conflicts that are variants of one another.

Conflict K is a variant of conflict K' when K = core ∪ S and
K' = core ∪ T, and the claims S entail every claim in T. Then K says
nothing K' does not: whoever holds S holds T, so K is K' reached through
a stronger route (often a definitional link: "natural evil exists" and
"natural evil is evil" entail "evil exists").

A base conflict is a variant of no other conflict. Each variant maps to
the base conflicts it reduces to (some reduce to more than one, so
variants are not merged into connected groups: that would join distinct
bases). When two conflicts are variants of each other, the smaller one
is the base. Swaps are searched up to MAX_S claims for MAX_T claims.
Run: uv run twins.py
"""
from collections import defaultdict
from functools import cache
from itertools import product

from render import atoms_in, parse

MAX_S, MAX_T = 3, 2


def entails(by_id, s, t):
    """True if the claims s entail every claim in t (checked in all worlds)."""
    trees = {x: parse(by_id[x].formula) for x in s | t}
    atoms = sorted(set().union(*(atoms_in(tr) for tr in trees.values())))
    for values in product([True, False], repeat=len(atoms)):
        w = dict(zip(atoms, values))
        if all(by_id[x].holds(w) for x in s) and not all(by_id[x].holds(w) for x in t):
            return False
    return True


def near(conflicts):
    """Pairs (i, j) whose conflicts differ by at most MAX_S and MAX_T claims."""
    holders = defaultdict(list)
    for i, k in enumerate(conflicts):
        for x in k:
            holders[x].append(i)
    for i, k in enumerate(conflicts):
        shared = defaultdict(int)
        for x in k:
            for j in holders[x]:
                shared[j] += 1
        for j, n in shared.items():
            if j != i and len(k) - n <= MAX_S and len(conflicts[j]) - n <= MAX_T:
                yield i, j


def variant_edges(conflicts, by_id):
    """i → set of j such that conflict i is a strict variant of conflict j."""
    check = cache(lambda s, t: entails(by_id, s, t))
    out = defaultdict(set)
    for i, j in near(conflicts):
        if check(conflicts[i] - conflicts[j], conflicts[j] - conflicts[i]):
            out[i].add(j)
    key = lambda i: (len(conflicts[i]), sorted(conflicts[i]))
    return {i: {j for j in js if not (i in out.get(j, ()) and key(i) < key(j))} for i, js in out.items()}


def bases(conflicts, by_id):
    """For each conflict index: [] if it is a base, else the bases it reduces to."""
    edges, memo = variant_edges(conflicts, by_id), {}

    def reach(i):
        """The bases below i; empty if i is itself a base."""
        if i not in memo:
            memo[i] = set()  # guards cycles
            for j in edges.get(i, ()):
                memo[i] |= reach(j) or {j}
        return memo[i]
    return [sorted(reach(i)) for i in range(len(conflicts))]


if __name__ == "__main__":
    import joint
    from lattice import joint_conflicts
    by_id = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    found = joint_conflicts([(list(c.ATOMS), c.AXIOMS) for c in joint.CLUSTERS])
    base = bases([frozenset(k) for k in found], by_id)
    print(f"{len(found)} conflicts: {sum(not b for b in base)} base conflicts, "
          f"{sum(bool(b) for b in base)} variants")
