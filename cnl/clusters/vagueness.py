"""Atlas English for the vagueness cluster."""
from cnl.lexicon import N, A, PN, V1have

N("heap"); N("future contingent")
A("meaningful"); A("true"); A("false"); A("sharp")
PN("the predicate heap")
PN("the boundary between clear cases and borderline cases")
V1have("a sharp cutoff")

_GB = ("every meaningful statement is such that either that statement is true or that "
       "statement is false")
_GAP = ("some meaningful statement is such that both that statement is not true and that "
        "statement is not false")
_CL = ("some number is such that both the statement that that number is enough for a heap "
       "is false and the statement that the successor of that number is enough for a heap "
       "is true")
_NOCL = ("no number is such that both the statement that that number is enough for a heap "
         "is false and the statement that the successor of that number is enough for a heap "
         "is true")
_TOL = ("no number is such that both the successor of that number is enough for a heap and "
        "that number is not enough for a heap")
_SB = "the boundary between clear cases and borderline cases is sharp"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "GENBIV": _s(_GB),
    "BIVSHARP": f"If {_GB} and some heap exists, then {_CL}.",
    "INSTANCECUTOFF": f"If {_CL}, then the predicate heap has a sharp cutoff.",
    "NOCUTOFF": _s(_NOCL),
    "TOLERANCE": _s(_TOL),
    "HEAPS": "Some heap exists.",
    "GENBIVFUT": f"If {_GB}, then every future contingent is such that either that future "
                 "contingent is true or that future contingent is false.",
    "GAPSHARP": f"If {_GAP} and some heap exists, then {_SB}.",
    "HIGHERORDER": "The boundary between clear cases and borderline cases is not sharp.",
}

ARGUMENTS = {
    "TOLERANCE": [
        "Every number is such that if the successor of that number is enough for a heap, "
        "then that number is enough for a heap.",
        f"So, {_TOL}.",
    ],
}

PACKS = ("GAPS",)

NOTES = {
    "PACKS": "GAPS (a true statement holds, a false statement fails; a statement may be "
             "neither). It links 'the statement that n is enough for a heap is false' to "
             "'n is not enough for a heap'. GAPS is the weakest truth pack: it does not "
             "assume bivalence, which this cluster puts in question.",
    "GENBIV": "'true or false' becomes 'either that statement is true or that statement is "
              "false'.",
    "BIVSHARP": "'n grains make a heap' becomes 'that number is enough for a heap'; 'n + 1' "
                "becomes 'the successor of that number'. 'heaps exist' becomes 'some heap "
                "exists'.",
    "INSTANCECUTOFF": "The quoted word 'heap' becomes the name 'the predicate heap'; "
                      "quotation is not in the grammar. 'has a sharp cutoff' is an opaque "
                      "predicate.",
    "TOLERANCE": "The claim bundles the tolerance principle and its consequence ('So ...'). "
                 "The claim is the consequence; the principle is the premise of the "
                 "TOLERANCE argument. The atom ¬Sh reads it as 'heap has no sharp cutoff'.",
    "NEWCONFLICT": "NEW conflict [BIVSHARP, GENBIV, HEAPS, TOLERANCE] (+GAPS) is real. "
                   "Under GAPS the instance cutoff (n is not enough for a heap, its successor "
                   "is) contradicts TOLERANCE directly. INSTANCECUTOFF is not needed: the "
                   "atom layer routes the conflict through the opaque atom Sh. The same holds "
                   "for [BIVSHARP, GAPSHARP, HEAPS, HIGHERORDER, TOLERANCE].",
    "GENBIVFUT": "'Bivalence for every statement covers future contingents' becomes: if "
                 "every meaningful statement is true or false, then every future contingent "
                 "is true or false. 'already' (tense) is lost. The conditional is not true by "
                 "form: nothing says that a future contingent is a meaningful statement.",
    "GAPSHARP": "'gaps' becomes 'some meaningful statement is not true and not false', the "
                "negation of GENBIV. 'the line between clear and borderline cases' becomes "
                "the name used in HIGHERORDER.",
}
