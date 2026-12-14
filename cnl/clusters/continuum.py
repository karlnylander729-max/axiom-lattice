"""Atlas English for the continuum cluster."""
from cnl.lexicon import N, A, AP, PN, V1have, V2

N("object"); N("universe of sets", "universes of sets")
A("abstract"); A("mathematical"); A("real")
PN("the continuum hypothesis"); PN("the concept of a set of real numbers")
AP("exact enough to fix which sets of real numbers exist")
V1have("a determinate truth value")
V2(("hold", "held", "held"), "in"); V2("fail", "in")

_MW = ("at least two real universes of sets exist and the continuum hypothesis holds in some "
       "real universe of sets and the continuum hypothesis fails in some real universe of sets")
_UW = "the real universe of sets exists"
_CZ = "the continuum hypothesis has a determinate truth value"
_SK = "the concept of a set of real numbers is exact enough to fix which sets of real numbers exist"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SETPLURALISM": _s(_MW),
    "PLURALINDETERMINATE": f"If {_MW}, then the continuum hypothesis does not have a "
                           "determinate truth value.",
    "SHARPCONCEPT": _s(_SK),
    "SHARPUNIVERSE": f"If {_SK}, then {_UW}.",
    "UNIVERSEDETERMINATE": f"If {_UW}, then {_CZ}.",
    "PLATONISMUNIVERSE": "If some abstract mathematical object exists, then either the real "
                         "universe of sets exists or at least two real universes of sets exist.",
}

NOTES = {
    "SETPLURALISM": "'all equally real' becomes 'real' on each universe: 'at least two real "
                    "universes of sets exist'. 'the universes of sets that forcing builds' "
                    "drops 'that forcing builds'. The conclusion 'no single universe of sets "
                    "is the only one' (not Uw) follows in FOL from 'at least two', so it needs "
                    "no conjunct.",
    "PLURALINDETERMINATE": "'no determinate truth value' is kept as an opaque predicate "
                           "('has a determinate truth value'). The gloss 'it holds in some "
                           "universes and fails in others' is already in the antecedent.",
    "SHARPCONCEPT": "'exact enough to fix which sets of real numbers exist' is an opaque "
                    "predicate ('which' clauses and 'enough to' are outside the grammar).",
    "SHARPUNIVERSE": "'exactly one universe of sets exists' becomes the Russellian 'the real "
                     "universe of sets exists'. Lost: 'at least as far as the sets of real "
                     "numbers' (uniqueness only of the part of the universe up to the reals); "
                     "the grammar has no restriction of a universe to a part.",
    "UNIVERSEDETERMINATE": "'either determinately true or determinately false in it' becomes "
                           "'has a determinate truth value'. 'in it' (truth relative to the "
                           "one universe) is dropped: with one universe, it adds nothing.",
    "PLATONISMUNIVERSE": "Ao in the mathematics wording. 'there are not many equally real "
                         "universes of sets' becomes 'at most one real universe of sets "
                         "exists'. This is stronger than the atom (not Mw, which also "
                         "includes the continuum hypothesis holding in some and failing in "
                         "others), and it is what the English says. The bundled 'the "
                         "continuum hypothesis is a question about it' is dropped.",
}
