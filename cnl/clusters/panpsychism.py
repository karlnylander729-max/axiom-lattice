"""Atlas English for the panpsychism cluster."""
from cnl.lexicon import N, A, PN, V1, V1have, V2, add

A("mental"); N("state"); N("thing")
A("conscious"); A("wholly nonconscious"); A("fundamental"); A("physical")
PN("our experiences", plural=True)
V1have("conscious experience")
V1(("arise", "arose", "arisen"), "by combining the experiences of our physical parts")
V2(("arise", "arose", "arisen"), "from")
add("be made of", "V2", 'v2be "made of"')

_Q = "some conscious mental state exists"
_NY = "no conscious mental state can arise from only wholly nonconscious things"
_PH = "every fundamental physical thing that we are made of has conscious experience"
_KJ = "our experiences arise by combining the experiences of our physical parts"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "NOEMERGENCE": _s(_NY),
    "PANPSYCHISMARGUMENT": f"If we are conscious and {_NY}, then {_PH}.",
    "MICROCOMBINATION": f"If {_PH}, then {_KJ}.",
    "COMBINATIONPROBLEM": "Our experiences do not arise by combining the experiences of our "
                          "physical parts.",
}

HIDDEN = {
    "QUALIAAREOURS": f"If {_Q}, then we are conscious.",
}

PACKS = ()

NOTES = {
    "NOEMERGENCE": "'Consciousness' (mass) becomes 'conscious mental state', the noun of the "
                   "mind cluster's QUALIA. 'things that wholly lack it' becomes 'wholly "
                   "nonconscious things'. 'arise from only X' says every thing it arises from "
                   "is X; 'can' is possibility. The label 'no radical emergence' is dropped.",
    "PANPSYCHISMARGUMENT": "The reason 'we are made of fundamental physical things' is not a "
                           "separate premise; 'those things' becomes 'every fundamental physical "
                           "thing that we are made of'. The label 'panpsychism' is dropped.",
    "QUALIAAREOURS": "Hidden: the atom layer writes the antecedent 'we are conscious' as Q, "
                     "the atom of QUALIA ('some conscious mental state exists'). The step "
                     "from 'some conscious state exists' to 'we are conscious' is unstated.",
    "MICROCOMBINATION": "'fundamental physical things have experience' is the same sentence as "
                        "the consequent of PANPSYCHISMARGUMENT (the things we are made of). "
                        "'combining theirs' becomes 'combining the experiences of our physical "
                        "parts', the wording of COMBINATIONPROBLEM: the atom layer uses one atom "
                        "Kj for both, so it treats the fundamental things we are made of as our "
                        "physical parts. 'arise by combining ...' is one fixed predicate "
                        "(no possessives in the grammar).",
    "COMBINATIONPROBLEM": "Same fixed predicate as MICROCOMBINATION.",
}
