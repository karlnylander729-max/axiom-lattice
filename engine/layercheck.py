"""Cross-check the predicate layer against the atlas and the Lean verdicts.

For each atlas axiom: lift it to first-order logic (engine.atoms.lift)
and ask Z3 whether the meaning postulates prove it, refute it, or leave
it open. Expected, by the axiom's kind in depth.AXIOM_KIND:
- proven (Lean): proved;
- independent (Lean models both ways): open;
- premise: open (proved means a hidden definitional truth; refuted means
  the definitions contradict the premise: both are findings to review).
Each axiom is checked once, in parallel worker processes.
Run: uv run python -m engine.layercheck [cluster ...]
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import depth
import joint
from .atoms import DEFS, lift, postulate_sentences

from .solver import prove

EXPECTED = {"proven": "proved", "independent": "open", "premise": "open",
            "definitional": "proved", "consistent": "open"}
TIMEOUT_MS = 3000  # per solver check


def check_axiom(axiom, postulates, timeout_ms=TIMEOUT_MS):
    """(Z3 status, expected status) for one atlas axiom."""
    status = prove(postulates, lift(axiom.formula), timeout_ms).status
    return status, EXPECTED[depth.AXIOM_KIND[axiom.id][0]]


def defined_axioms(clusters):
    """Axioms of the clusters whose atoms all have definitions."""
    import render
    for c in clusters:
        for a in c.AXIOMS:
            if render.atoms_in(render.parse(a.formula)) <= set(DEFS):
                yield a


def _status(formula):
    return prove(postulate_sentences(), lift(formula), TIMEOUT_MS).status


def report(clusters):
    axioms = list(defined_axioms(clusters))
    unique = {a.id: a.formula for a in axioms}
    with ProcessPoolExecutor(max_workers=os.cpu_count()) as pool:
        got = dict(zip(unique, pool.map(_status, unique.values())))
    rows = [(a.id, got[a.id], EXPECTED[depth.AXIOM_KIND[a.id][0]]) for a in axioms]
    bad = [r for r in rows if r[1] != r[2]]
    print(f"{len(rows)} axioms with all atoms defined; {len(rows) - len(bad)} as expected")
    for aid, got_, want in dict.fromkeys(bad):
        print(f"  {aid}: Z3 {got_}, expected {want} ({depth.AXIOM_KIND[aid][0]})")
    return bad


if __name__ == "__main__":
    names = set(sys.argv[1:])
    report([c for c in joint.CLUSTERS if not names or c.__name__ in names])
