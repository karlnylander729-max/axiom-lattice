"""Is the suite sensitive? Plant one semantic bug at a time in the compiler
and count the items that then disagree with gold. A bug no item catches is
a hole in the suite. Run: uv run python -m cnl.g2_mutants
"""
from engine.logic import Quant
from cnl import atlas_english as ae
from cnl.packs import PACKS
from cnl.g2_test import parse_suite, run_item, suite

C = ae.Compiler


def not_every_as_no(self, q, cn, w, k):
    return ORIG["quant"](self, "No" if q == "NotEvery" else q, cn, w, k)


def passive_unswapped(self, f, a, w, x):
    return ORIG["_vp"](self, "ComplV2" if f == "Passive" else f, a, w, x)


def adverb_ignored(self, f, a, w, x):
    return self.vp(a[1], w, x) if f == "AdvVP" else ORIG["_vp"](self, f, a, w, x)


def no_distinctness(self, n, cn, w, k):
    xs, parts = [], []
    for _ in range(n):
        x, r, body = self.bind(cn, w, k)
        xs.append(x)
        parts.append(ae._and(r, body))
    f = ae._and(*parts)
    for x in reversed(xs):
        f = Quant("exists", x, f)
    return f


ORIG = {"quant": C.quant, "_vp": C._vp, "at_least": C.at_least}
MUTANTS = {
    "'not every' read as 'no'": ("quant", not_every_as_no),
    "passive keeps active argument order": ("_vp", passive_unswapped),
    "adverb dropped": ("_vp", adverb_ignored),
    "counting without distinctness": ("at_least", no_distinctness),
}
def score(rows, tree):
    return sum(run_item(r, tree)[0] != r["gold"] for r in rows)


def main():
    rows = suite()
    tree = parse_suite(rows)
    assert score(rows, tree) == 0
    for label, (attr, fn) in MUTANTS.items():
        setattr(C, attr, fn)
        print(f"{label}: caught by {score(rows, tree)} items")
        setattr(C, attr, ORIG[attr])
    for pack in ("MOST", "FACTIVITY"):
        keep = PACKS[pack]
        PACKS[pack] = lambda comp: []
        print(f"pack {pack} emptied: caught by {score(rows, tree)} items")
        PACKS[pack] = keep


if __name__ == "__main__":
    main()
