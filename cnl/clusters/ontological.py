"""Atlas English for the ontological cluster."""
from cnl.lexicon import N, A, V1, V3

N("island"); N("being")
A("greatest thinkable"); A("maximally great")
V1(("understand", "understood", "understood"), "the idea of a greatest thinkable being")
V1("exist", "in reality"); V1("exist", "only in the understanding")
V3(("make", "made", "made"), "greater than")

_IDEA = "we understand the idea of a greatest thinkable being"
_REAL = "existing in reality makes every thing greater than existing only in the understanding"
_NEC = ("it is necessary that if some maximally great being exists, then it is necessary that "
        "some maximally great being exists")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "GREATESTIDEA": _s(_IDEA),
    "REALPREDICATE": _s(_REAL),
    "ANSELM": f"If {_IDEA} and {_REAL}, then some greatest thinkable being that exists in "
              "reality is maximally great.",
    "ISLANDPARODY": f"If {_IDEA} and {_REAL}, then some greatest thinkable island exists.",
    "NOISLAND": "No greatest thinkable island exists.",
    "POSSIBLEGREAT": "It is possible that some maximally great being exists.",
    "MODALONTOLOGICAL": "If it is possible that some maximally great being exists, then some "
                        "maximally great being exists.",
    "POSSIBLENOGREAT": "It is possible that no maximally great being exists.",
    "MODALSYMMETRY": "If it is possible that no maximally great being exists, then no "
                     "maximally great being exists.",
    "GREATISGOD": "Every maximally great being is God.",
}

ARGUMENTS = {
    "MODALONTOLOGICAL": [_s(_NEC), "so, " + CLAIMS["MODALONTOLOGICAL"][0].lower()
                         + CLAIMS["MODALONTOLOGICAL"][1:]],
    "MODALSYMMETRY": [_s(_NEC), "so, " + CLAIMS["MODALSYMMETRY"][0].lower()
                      + CLAIMS["MODALSYMMETRY"][1:]],
}

HIDDEN = {
    "REALISEXISTS": "Every thing that exists in reality exists.",
}

PACKS = ("S5",)

NOTES = {
    "PACKS": "S5: MODALONTOLOGICAL and MODALSYMMETRY rest on S5 ('what is possibly necessary "
             "is necessary'). The two ARGUMENTS prove each conditional from the same premise "
             "under S5. The claims alone do not need S5 for their atom conflicts.",
    "GREATESTIDEA": "'understand the idea of a greatest thinkable being' is one opaque "
                    "predicate. The gloss 'one than which no greater being can be thought of' "
                    "is dropped: it needs a comparative between a thing and every thinkable "
                    "thing, under 'can be thought of'.",
    "REALPREDICATE": "Gerund terms: 'existing in reality makes every thing greater than "
                     "existing only in the understanding' (three-place 'make ... greater "
                     "than'). 'a thing' read as 'every thing'. The comparison is of one thing "
                     "across two modes of existing; the grammar has no such comparative, so "
                     "the predicate is opaque.",
    "ANSELM": "'If so' is spelled out as GREATESTIDEA and REALPREDICATE. The reason "
              "'otherwise a greater one could be thought of' is dropped (it is the reductio "
              "itself and needs the comparative of GREATESTIDEA). 'such a being is maximally "
              "great' becomes the relative clause plus 'is maximally great'.",
    "REALISEXISTS": "Hidden: ANSELM concludes 'exists in reality'; MODALSYMMETRY and "
                    "MODALONTOLOGICAL speak of plain 'exists'. The atom layer writes both as "
                    "Mb. The bridge is weak and true on any reading.",
    "ISLANDPARODY": "'If that reasoning works' read as 'if the premises of that reasoning "
                    "hold', as the atom layer does (Gg and Eo). The parity claim 'the same "
                    "reasoning' is lost: the sentence states only the conditional.",
    "MODALONTOLOGICAL": "The reason 'maximal greatness includes existing necessarily, and in "
                        "S5 what is possibly necessary is necessary' goes to ARGUMENTS. The "
                        "label 'in modal logic S5' becomes the S5 pack.",
    "MODALSYMMETRY": "The reason 'a maximally great being would exist necessarily' goes to "
                     "ARGUMENTS (same premise as MODALONTOLOGICAL).",
    "GREATISGOD": "Identity with God. The gloss 'omnipotent, omniscient and wholly good' is "
                  "dropped: it is the content of the name 'God' in this atlas.",
}
