"""Gate G3: the five hardest claims compile and their arguments check.

Run: uv run python -m cnl.g3_test
"""
from engine.logic import show
from engine.solver import consistent, prove
from engine.witness import find
from cnl import g3_arguments as g
from cnl.atlas_english import Unresolved, compile_problem, display, linearize_all, parse_all, _tokens

ARGS = {"MODALCOLLAPSE": g.MODALCOLLAPSE, "KNOWABILITY lemma 1": g.KNOWABILITY_LEMMAS[0],
        "KNOWABILITY lemma 2": g.KNOWABILITY_LEMMAS[1], "KNOWABILITY": g.KNOWABILITY,
        "LOTTERYPARADOX": g.LOTTERY, "SELFCOST": g.SELFCOST, "BIVSHARP": g.BIVSHARP}
HEAP = "some number is enough for a heap"
BIV = ("every meaningful statement is such that either that statement is true or that "
       "statement is false")
SHARP = g.BIVSHARP_CLAIM.split("then ", 1)[1]
TIMEOUT = 20000


def sentences():
    out = {s for a in ARGS.values() for s in a["premises"] + [a["conclusion"]]}
    return sorted(out | {g.CEM, HEAP, BIV, "so, " + SHARP})


def trees():
    ss = sentences()
    parses = parse_all(ss)
    bad = [s for s, t in zip(ss, parses) if len(t) != 1]
    assert not bad, f"not exactly one parse: {bad}"
    one = [t[0] for t in parses]
    for s, back in zip(ss, linearize_all(one)):
        assert back == display(_tokens(s)), (s, back)
    print(f"round trip: {len(ss)} sentences, one tree each, exact")
    return dict(zip(ss, one))


def check(t, premises, conclusion, packs):
    try:
        ps, c = compile_problem([t[p] for p in premises], t[conclusion], packs, discourse=True)
    except Unresolved:
        return "ill-formed (unresolved 'that N')"
    return prove(ps, c, timeout_ms=TIMEOUT).status


def dependence(t, a):
    """Which packs and premises the proof needs: drop each and re-check."""
    packs = [p for p in a["packs"] if check(t, a["premises"], a["conclusion"],
                                            tuple(q for q in a["packs"] if q != p)) != "proved"]
    prem = [i for i, _ in enumerate(a["premises"])
            if check(t, a["premises"][:i] + a["premises"][i + 1:], a["conclusion"],
                     a["packs"]) != "proved"]
    return packs, prem


def premises_consistent(t, a):
    """A proof from inconsistent premises would be empty."""
    ps, _ = compile_problem([t[p] for p in a["premises"]], t[a["conclusion"]], a["packs"],
                            discourse=True)
    ok = consistent(ps, timeout_ms=TIMEOUT)[0]
    if ok is None:  # Z3 gave no answer: search for a finite model instead
        ok = find([show(p) for p in ps], max_size=3)[0] is not None
    return ok


def show_result(name, status, packs, prem, a):
    print(f"{name}: {status}")
    print(f"   needs packs: {packs or 'none'}; needs premises: "
          f"{[i + 1 for i in prem]} of {len(a['premises'])}")


def lottery(t):
    """The three packs together are inconsistent with the premises; each alone is not."""
    a, three = g.LOTTERY, ("AGGREGATION", "CONJUNCTION", "CONSISTENCY")

    def ok(packs):
        ps, _ = compile_problem([t[p] for p in a["premises"]], t[a["conclusion"]], packs,
                                discourse=True)
        return consistent(ps, timeout_ms=TIMEOUT)[0]
    print(f"   premises + {' + '.join(three)}: consistent = {ok(three)}")
    for p in three:
        print(f"   ... without {p}: consistent = {ok(tuple(q for q in three if q != p))}")


def bivalence(t):
    h = g.BIVSHARP_HIDDEN
    base = ("COMPREHENSION", "ARITHMETIC")
    sharp = "so, " + SHARP
    print("   classical truth and falsity, no bivalence premise:",
          check(t, h + [HEAP], sharp, base + ("TRUTH", "FALSITY")))
    print("   truth-value gaps, no bivalence premise:", check(t, h + [HEAP], sharp, base + ("GAPS",)))
    print("   truth-value gaps, with bivalence premise:",
          check(t, h + [HEAP, BIV], sharp, base + ("GAPS",)))


def main():
    t = trees()
    results = {}
    for name, a in ARGS.items():
        status = check(t, a["premises"], a["conclusion"], a["packs"])
        results[name] = status
        packs, prem = dependence(t, a) if status == "proved" else ([], [])
        show_result(name, status, packs, prem, a)
        sat = premises_consistent(t, a)
        print(f"   premises + packs consistent: {sat}")
        assert sat
        if name == "LOTTERYPARADOX":
            lottery(t)
        if name == "BIVSHARP":
            bivalence(t)
        if name == "SELFCOST":
            print("   with Fregean names (no RUSSELLIAN):",
                  check(t, a["premises"], a["conclusion"], ()))
            print("   conditional excluded middle, Lewis:", check(t, [], g.CEM, ("SUCCESS",)))
            print("   conditional excluded middle, Stalnaker:",
                  check(t, [], g.CEM, ("SUCCESS", "STALNAKER")))
    assert all(s == "proved" for s in results.values()), results


if __name__ == "__main__":
    main()
