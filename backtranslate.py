"""Back-translation check: does each claim's English, read on its own,
give the stored formula? backtranslation.json maps axiom id to a formula
written from the claim text and atom texts alone. This script compares
each reading with the stored formula by truth table.
Run: uv run backtranslate.py
"""
import json
from collections import Counter

import joint
from lattice import worlds
from render import atoms_in, evaluate, parse

CATEGORIES = ["equivalent", "stronger", "weaker", "incomparable", "unparsable"]


def compare(stored, read):
    """Category of the read formula relative to the stored one."""
    try:
        a, b = parse(stored), parse(read)
    except (ValueError, IndexError):
        return "unparsable"
    names = sorted(atoms_in(a) | atoms_in(b))
    pairs = [(evaluate(a, w), evaluate(b, w)) for w in worlds(names)]
    read_entails = all(s for s, r in pairs if r)
    stored_entails = all(r for s, r in pairs if s)
    if read_entails and stored_entails:
        return "equivalent"
    if read_entails:
        return "stronger"
    if stored_entails:
        return "weaker"
    return "incomparable"


def rows():
    """(axiom, reading, category) for every axiom that has a reading."""
    readings = json.load(open("backtranslation.json", encoding="utf-8"))
    axioms = {a.id: a for c in joint.CLUSTERS for a in c.AXIOMS}
    return [(a, readings[x], compare(a.formula, readings[x])) for x, a in axioms.items() if x in readings]


def unexplained():
    """Mismatches not reviewed in KNOWN."""
    return [a.id for a, _, cat in rows() if cat != "equivalent" and a.id not in KNOWN]


def main():
    axioms = {a.id for c in joint.CLUSTERS for a in c.AXIOMS}
    rows_ = rows()
    counts = Counter(cat for _, _, cat in rows_)
    print(f"{len(rows_)} of {len(axioms)} axioms read")
    for cat in CATEGORIES:
        print(f"  {cat}: {counts[cat]}")
    for cat in CATEGORIES[1:]:
        for a, read, c in rows_:
            if c == cat:
                print(f"{a.id} | {a.claim} | {a.formula} | {read} | {c}")


# Mismatches reviewed by the lead (2026-11-27). Any other mismatch fails the test.
REWRITTEN = "claim text rewritten to match the formula; awaits a fresh reading"
MISREAD = "the reader's error: the English supports the stored formula"
AMBIGUOUS = "the English allows both readings; for expert review"
KNOWN = {
    **dict.fromkeys("NOMEANS SHMAGENCY SAMEEND ANIMALUPLOAD HIGHERORDER OMNISCIENT ALLFEASIBLE "
                    "BIVSHARP TELEPSYCH SLEEPBELIEF KANTGUIDE".split(), REWRITTEN),
    **dict.fromkeys("JTB NOFALSELEMMA BELIEFFIRST CONSERVE UNINSTANTIATED ISLANDPARODY HARDCCF".split(),
                    MISREAD),
    **dict.fromkeys("GAP BRANCH MODALINDISCERNIBLE EXCLUSION CAUSALK CONTROLDESERT INFEASIBLEFREE".split(),
                    AMBIGUOUS),
}


if __name__ == "__main__":
    main()
