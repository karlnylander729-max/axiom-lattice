"""Gate G1: Atlas English on the idealism and theology clusters.

Run: uv run python -m cnl.g1_test
"""
from engine.logic import show
from engine.witness import find
from engine.solver import consistent, minimal_conflicts, prove
from cnl.atlas_english import compile_tree, display, linearize_all, parse_all, _tokens
from cnl.g1_claims import CLAIMS, HIDDEN

ALL = {**CLAIMS, **HIDDEN}


def round_trip():
    """Each sentence has one tree; the tree prints the sentence; it parses back."""
    trees = parse_all(list(ALL.values()))
    bad = [k for k, ts in zip(ALL, trees) if len(ts) != 1]
    assert not bad, f"not exactly one parse: {bad}"
    trees = [ts[0] for ts in trees]
    back = linearize_all(trees)
    for k, s, b in zip(ALL, ALL.values(), back):
        assert b == display(_tokens(s)), (k, b)
    again = parse_all(back)
    assert all(a == [t] for a, t in zip(again, trees)), "re-parse differs"
    print(f"round trip: {len(trees)} sentences, one tree each, exact")
    return {k: compile_tree(t) for k, t in zip(ALL, trees)}


def check(label, result, want):
    print(f"{label}: {result}" + ("" if result == want else f"   <-- expected {want}"))
    assert result == want


def main():
    f = round_trip()
    god = f["THEISM"]
    berkeley = [f[k] for k in ("UNPERCEIVED", "PERCEIVEDBYGOD", "PERCEIVERISGOD", "IDEALISM")]
    r = prove(berkeley, god)
    check("Berkeley from parsed text", r.status, "open")
    print("  smallest countermodel:", smallest(berkeley + [Not_(god)]))
    check("  + one perceiver for all", prove(berkeley + [f["ONEPERCEIVER"]], god).status, "proved")

    taut = [k for k in CLAIMS if prove([], f[k]).status == "proved"]
    check("claims true by form alone", taut, ["GRATUITOUSISEVIL"])

    evil = [f[k] for k in ("THEISM", "EVIL", "BESTCREATION", "ALLFEASIBLE", "BETTERNOEVIL")]
    check("problem of evil, as stated", consistent(evil)[0], True)
    check("  + created world is actual", consistent(evil + [f["CREATEDISACTUAL"]])[0], False)
    check("NOEVILIFBEST from the bridge alone",
          prove([f["CREATEDISACTUAL"]], f["NOEVILIFBEST"]).status, "proved")
    check("naturalism refutes theism",
          prove([f["GODNONNAT"], f["NATONLY"]], Not_(god)).status, "proved")

    for extra in ([], ["CREATEDISACTUAL"]):
        keys = list(CLAIMS) + extra
        names = {f[k]: k for k in keys}
        found = minimal_conflicts([f[k] for k in keys], limit=50, budget_ms=60000)
        print(f"minimal conflicts, {' + '.join(['claims'] + extra)}:")
        for c in sorted(found, key=len):
            print("  ", sorted(names[x] for x in c))


def smallest(sentences):
    """The smallest finite model, printed as its true atomic facts."""
    n, t = find([show(x) for x in sentences])
    here = t["names"]["wact"]
    names = {v: k for k, v in t["names"].items() if k != "wact"}
    facts = [f"{p}({', '.join(names.get(a, a) for a in args[:-1])})"
             for p, rows in t["holds"].items() for args in rows if args[-1] == here]
    return f"{n} elements; at the actual world: " + ", ".join(sorted(facts))


def Not_(x):
    from engine.logic import Not
    return Not(x)


if __name__ == "__main__":
    main()
