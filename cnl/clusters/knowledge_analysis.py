"""Atlas English for the knowledge_analysis cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, add

N("belief"); A("mental"); N("state")
A("justified"); A("true")
AP("true only by luck"); AP("analysable into true belief plus further conditions")
PN("knowledge"); PN("knowing")
V2("constitute"); V1(("know", "knew", "known"), "little about the external world")
add("be inferred from", "V2", 'v2be "inferred from"')

_FJ = "it is possible that some justified belief is not true"
_AN = "knowledge is analysable into true belief plus further conditions"
_NFL = "justified true belief that is inferred from no false belief"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "FALLIBLE": _s(_FJ),
    "GETTIERCASE": f"If {_FJ}, then some justified true belief is true only by luck.",
    "BARNCASE": f"If {_FJ}, then some {_NFL} is true only by luck.",
    "ANTILUCK": "No belief that is true only by luck constitutes knowledge.",
    "JTB": f"{_s(_AN)[:-1]} and it is necessary that both every justified true belief "
           "constitutes knowledge and every belief that constitutes knowledge is a justified "
           "true belief.",
    "NOFALSELEMMA": f"{_s(_AN)[:-1]} and it is necessary that both every {_NFL} constitutes "
                    "knowledge and every belief that constitutes knowledge is such that both that "
                    "belief is a justified true belief and that belief is inferred from no "
                    "false belief.",
    "ANALYSABLE": _s(_AN),
    "KMENTAL": "Knowing is a mental state.",
    "NOCONJANALYSIS": "If knowing is a mental state, then knowledge is not analysable into "
                      "true belief plus further conditions.",
    "INFALLSKEP": "If it is necessary that every justified belief is true, then we know little "
                  "about the external world.",
}

HIDDEN = {
    "LITTLENOHANDS": "If we know little about the external world, then we do not know that we "
                     "have hands.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T: JTB and NOFALSELEMMA state an analysis, read as necessity ('it is necessary "
             "that every ... constitutes knowledge'). Without T they say nothing about the "
             "actual Gettier and barn cases.",
    "FALLIBLE": "'can be false' becomes 'it is possible that some justified belief is not "
                "true', so that INFALLSKEP's 'must guarantee truth' ('it is necessary that "
                "every justified belief is true') is its exact dual. The label "
                "'fallibilism' is dropped.",
    "GETTIERCASE": "'some justified true beliefs' becomes 'some justified true belief'. The "
                   "label 'Gettier cases' is dropped.",
    "BARNCASE": "'inferred from no false belief' is the copular 'is inferred from no false "
                "belief'. The label 'fake-barn cases' is dropped.",
    "ANTILUCK": "The claim is 'a belief true only by luck is not knowledge'. The colon gloss "
                "(Gettier cases refute JTB; barn cases refute JTB and no false lemmas) is the "
                "conflict pattern the checker derives, not a separate assertion; dropped. "
                "'is knowledge' becomes 'constitutes knowledge'.",
    "JTB": "'Knowledge has an analysis' is ANALYSABLE's sentence; 'it is justified true "
           "belief' is the necessary biconditional, written as two necessary universals.",
    "NOFALSELEMMA": "'with no false lemmas' becomes 'that is inferred from no false belief' "
                    "(BARNCASE wording). The converse direction uses 'is such that both "
                    "...' (the grammar has no relative clause after 'is a').",
    "ANALYSABLE": "'can be analysed' becomes the predicate 'is analysable into ...'.",
    "KMENTAL": "'itself' is dropped. 'Knowing' is a proper name of the state type.",
    "NOCONJANALYSIS": "The reason after the colon (a factive mental state is not belief plus "
                      "truth, since truth is not mental) is dropped; the claim is the "
                      "conditional.",
    "INFALLSKEP": "'justification must guarantee truth' becomes 'it is necessary that every "
                  "justified belief is true'. 'we know little about the external world' is "
                  "an opaque predicate.",
    "LITTLENOHANDS": "Hidden: the atom layer gives INFALLSKEP's consequent the atom ¬Kw of "
                     "EXTKNOW ('we know that we have hands'). Knowing little about the "
                     "external world does not by itself rule out knowing that we have hands; "
                     "the step is a substantive premise.",
}
