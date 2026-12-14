"""Atlas English for the sufficient_reason cluster."""
from cnl.g3_arguments import MODALCOLLAPSE as _MC
from cnl.lexicon import N, A, V1

N("being"); N("measurement outcome")
A("concrete")
V1("happen", "by irreducible chance")

_PSR = "every fact that holds is explained by some explanation that holds"
_NEC = ("every explanation is such that every fact that that explanation explains is such that "
        "it is necessary that either that explanation does not hold or that fact holds")
_CU = "some fact is contingent"
_QR = "some measurement outcome happens by irreducible chance"
_NB = "some concrete being is such that it is necessary that that being exists"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PSR": _s(_PSR),
    "CONTINGENCY": _s(_CU),
    "NECESSITATION": _s(_NEC),
    "MODALCOLLAPSE": f"If {_PSR} and {_NEC}, then no fact is contingent.",
    "COSMOLOGICAL": f"If {_PSR} and {_CU}, then {_NB}.",
    "NONECESSARYBEING": "No concrete being is such that it is necessary that that being exists.",
    "CHANCE": _s(_QR),
    "CHANCEBRUTE": f"If {_QR} and {_NEC}, then some fact that holds is such that no explanation "
                   "that holds explains that fact.",
}

ARGUMENTS = {
    "MODALCOLLAPSE": [_s(p) for p in _MC["premises"]] + [_MC["conclusion"][0].upper()
                                                         + _MC["conclusion"][1:] + "."],
}

NOTES = {
    "PSR": "The gloss 'a reason why it holds and not otherwise' is dropped. 'Has an explanation' "
           "is read as factive: the explanation holds.",
    "CONTINGENCY": "'contingent' is the G3 word; the gloss 'could have failed to hold' is its "
                   "definition (DEF_CONTINGENT, used in the MODALCOLLAPSE argument). The "
                   "examples are dropped.",
    "NECESSITATION": "'Given the explanation, the fact could not have failed to hold' is "
                     "strict implication from the explanation to the fact, written as 'it is "
                     "necessary that either that explanation does not hold or that fact holds'.",
    "MODALCOLLAPSE": "The claim is the conditional Pd and Xn -> not Cu, with PSR and "
                     "NECESSITATION as the antecedent. The reasoning (the big conjunctive "
                     "contingent fact, a necessary or a self-explaining explanation) is the "
                     "G3 argument in ARGUMENTS. That argument merges PSR and NECESSITATION in "
                     "one premise and adds the big fact premises and DEF_CONTINGENT.",
    "COSMOLOGICAL": "The middle step 'the existence of contingent things has an explanation "
                    "that is not contingent' is a reason and is dropped. 'A necessary concrete "
                    "being' is de re: some concrete being that exists in every accessible world.",
    "NONECESSARYBEING": "The reason (Hume's conceivability argument) is dropped.",
    "CHANCE": "The gloss 'nothing earlier fixes them' is dropped: Atlas English has no time "
              "comparison ('earlier'). 'happens by irreducible chance' is one opaque predicate, "
              "shared with quantum (COLLAPSECHANCE).",
    "CHANCEBRUTE": "The middle step 'nothing earlier necessitates them' is dropped (no time "
                   "comparison). 'Those outcomes have no explanation' becomes 'some fact that "
                   "holds is such that no explanation that holds explains that fact': the link "
                   "from the outcome to the fact that it happens is lost, which is weaker but "
                   "is what the atom (not Pd) says.",
}
