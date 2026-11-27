"""Axiom lattice engine: find conflicts and positions in a set of axioms.

Key facts:
- A set of axioms is consistent iff some truth assignment (world) makes all
  of them true. So positions (maximal consistent sets) are the maximal
  "axioms true in world w" sets.
- Conflicts (minimal inconsistent sets) are the minimal sets that meet the
  outside of every position. Positions are the complements of the minimal
  sets that meet every conflict. One hitting-set routine gives both.
- Clusters interact only through shared atoms. joint_conflicts removes the
  shared atoms one at a time (bucket elimination) to scale.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from typing import Callable


@dataclass(frozen=True)
class Axiom:
    id: str
    claim: str
    formula: str
    holds: Callable[[dict], bool]
    proof: str = ""  # where the inference is machine-checked, if anywhere
    sources: str = ""  # where the idea is discussed (people, works): never part of the claim


def worlds(atoms, fixed=None):
    """Every truth assignment to atoms, on top of the fixed assignment."""
    for values in product([True, False], repeat=len(atoms)):
        yield {**(fixed or {}), **dict(zip(atoms, values))}


def models(axioms, atoms):
    """Every world that makes all the axioms true."""
    return [w for w in worlds(atoms) if all(a.holds(w) for a in axioms)]


def minimal(sets):
    """The sets with no proper subset among the others. Subset tests run on
    integer bitmasks, which is much faster than on Python sets."""
    sets = set(sets)
    bit = {x: 1 << i for i, x in enumerate({x for s in sets for x in s})}
    mask = {s: sum(bit[x] for x in s) for s in sets}
    found = []
    for s in sorted(sets, key=len):
        m = mask[s]
        if not any(f & m == f for f in found):
            found.append(m)
    back = {m: s for s, m in mask.items()}
    return [back[m] for m in found]


def maximal(sets):
    found = []
    for s in sorted(set(sets), key=len, reverse=True):
        if not any(s <= f for f in found):
            found.append(s)
    return found


def hitting_sets(sets):
    """Minimal sets that share at least one element with every given set."""
    result = [frozenset()]
    for s in sets:
        grown = []
        for h in result:
            grown.extend([h] if h & s else [h | {x} for x in s])
        result = minimal(grown)
    return result


def positions(axioms, atoms, fixed=None):
    """Maximal consistent sets of axiom ids (brute force over worlds)."""
    return maximal(frozenset(a.id for a in axioms if a.holds(w))
                   for w in worlds(atoms, fixed))


def conflicts(axioms, atoms, fixed=None):
    """Minimal inconsistent sets of axiom ids (brute force over worlds)."""
    ids = frozenset(a.id for a in axioms)
    return hitting_sets([ids - p for p in positions(axioms, atoms, fixed)])


def home_axioms(clusters):
    """Each axiom belongs to the first cluster that lists it."""
    seen, homes = set(), []
    for _, axioms in clusters:
        homes.append([a for a in axioms if a.id not in seen])
        seen |= {a.id for a in axioms}
    return homes


def shared_atoms(clusters):
    counts = Counter(a for atoms, _ in clusters for a in atoms)
    return {a for a, n in counts.items() if n > 1}


# A table is (keys, data): keys are shared atoms, and data maps each
# assignment to them (a tuple of bools) to the minimal conflicts that hold
# under it. Inside the engine a conflict is an integer bitmask of axioms
# (bit i = axiom i), so subset tests are one AND.

def minimal_masks(masks):
    """The masks with no proper submask among the others."""
    found = []
    for m in sorted(set(masks), key=int.bit_count):
        for f in found:
            if f & m == f:
                break
        else:
            found.append(m)
    return found


def leaf_table(atoms, axioms, shared, bit):
    keys = [a for a in atoms if a in shared]
    local = [a for a in atoms if a not in shared]
    data = {}
    for s in worlds(keys):
        found = conflicts(axioms, local, s)
        data[tuple(s[k] for k in keys)] = [sum(bit[x] for x in c) for c in found]
    return keys, data


def join(tables):
    """Clusters with disjoint axioms: a set fails iff some part fails. No
    conflict of one table can contain a conflict of another (their axioms
    are disjoint), so the union needs no minimal() pass."""
    keys = sorted({k for t in tables for k in t[0]})
    where = [[keys.index(k) for k in t[0]] for t in tables]
    data = {}
    for row in product([True, False], repeat=len(keys)):
        data[row] = [f for t, w in zip(tables, where) for f in t[1][tuple(row[i] for i in w)]]
    return keys, data


def resolve(yes, no):
    """Minimal unions of one failure from each side. A failure on both
    sides stays; it makes every union that contains it redundant. Both
    inputs are antichains, so no union is smaller than a kept failure."""
    both = set(yes) & set(no)
    pairs = {f | g for f in yes if f not in both for g in no if g not in both}
    pairs = [m for m in pairs if not any(b & m == b for b in both)]
    return list(both) + minimal_masks(pairs)


def eliminate(table, atom):
    """A set fails for both values of the atom iff it contains a failure of each."""
    keys, old = table
    i = keys.index(atom)
    data = {}
    for row in product([True, False], repeat=len(keys) - 1):
        yes, no = old[row[:i] + (True,) + row[i:]], old[row[:i] + (False,) + row[i:]]
        data[row] = resolve(yes, no)
    return keys[:i] + keys[i + 1:], data


def settle(table, done):
    """Move conflicts that hold under every assignment to done. Such a set
    fails whatever the shared atoms are, so it is a conflict of the whole;
    any later union containing it would be redundant."""
    keys, data = table
    common = set.intersection(*(set(found) for found in data.values()))
    done.extend(common)
    return keys, {row: [f for f in found if f not in common] for row, found in data.items()}


def elimination_cost(atom, tables):
    """Cost of removing an atom next: the number of keys of the joined table,
    then the number of conflicts it joins, then the name. The name makes the
    order, and so the run time, the same on every run (set order is not)."""
    touching = [t for t in tables if atom in t[0]]
    width = len({k for t in touching for k in t[0]})
    size = sum(len(found) for t in touching for found in t[1].values())
    return width, size, atom


def joint_conflicts(clusters):
    """Conflicts of the union of clusters. clusters: list of (atoms, axioms).

    Bucket elimination: remove shared atoms one at a time, each time joining
    only the tables that use that atom. Conflicts that no longer depend on
    the remaining keys are set aside in done (see settle).
    """
    shared = shared_atoms(clusters)
    homes = home_axioms(clusters)
    ids = [a.id for axioms in homes for a in axioms]
    bit = {x: 1 << i for i, x in enumerate(ids)}
    done = []
    tables = [settle(leaf_table(atoms, axioms, shared, bit), done)
              for (atoms, _), axioms in zip(clusters, homes)]
    while shared:
        atom = min(shared, key=lambda a: elimination_cost(a, tables))
        touching = [t for t in tables if atom in t[0]]
        rest = [t for t in tables if atom not in t[0]]
        tables = rest + [settle(eliminate(join(touching), atom), done)]
        shared.discard(atom)
    return [frozenset(x for i, x in enumerate(ids) if m >> i & 1)
            for m in minimal_masks(done + join(tables)[1][()])]


def commitments(axioms, atoms):
    """For each atom: True or False if every model agrees, else None (open)."""
    found = models(axioms, atoms)
    result = {}
    for atom in atoms:
        values = {w[atom] for w in found}
        result[atom] = values.pop() if len(values) == 1 else None
    return result
