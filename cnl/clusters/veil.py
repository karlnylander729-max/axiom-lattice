"""Atlas English for the veil cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V1have, V1modal, Doc

N("rule behind the veil", "rules behind the veil"); N("principle"); N("outcome")
A("just"); A("best")
AP("chosen behind the veil of ignorance")
PN("maximin"); PN("justice"); PN("the parties", plural=True); PN("the difference principle")
V1("maximize", "aggregate well-being")
V1have("the most aggregate well-being")
V1modal("can", "cannot", "assign probabilities to the positions behind the veil")
V1modal("can", "cannot", "assign equal probabilities to the positions behind the veil")
Doc("act consequentialism")

_MX = "the rational rule behind the veil is maximin"
_WF = "the best outcome has the most aggregate well-being"
_VI = ("every just principle is chosen behind the veil of ignorance and every principle that is "
       "chosen behind the veil of ignorance is just")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "MAXIMIN": _s(_MX),
    "VEILMAX": f"If {_VI} and {_MX}, then both the difference principle is chosen behind the "
               "veil of ignorance and justice does not maximize aggregate well-being.",
    "CONSJUST": f"If act consequentialism is true and {_WF}, then justice maximizes aggregate "
                "well-being.",
    "WELFARIST": _s(_WF),
    "MAXIMINCOND": "Maximin is a rational rule behind the veil only if the parties cannot assign probabilities to the "
                   "positions behind the veil.",
    "EQUIPROB": "The parties can assign equal probabilities to the positions behind the veil.",
}

HIDDEN = {
    "EQUALISPROB": "If the parties can assign equal probabilities to the positions behind the "
                   "veil, then the parties can assign probabilities to the positions behind "
                   "the veil.",
}

NOTES = {
    "MAXIMIN": "'Maximin is the rational rule behind the veil' is written with the "
               "description as subject ('the rational rule behind the veil is maximin'): the "
               "grammar has identity only with a name after 'is'. Same content (Russell: "
               "exactly one rational rule behind the veil, and it is maximin).",
    "VEILMAX": "'Veil + maximin' is the conjunction of VEIL (justice cluster, its exact "
               "wording) and MAXIMIN. 'Choose the difference principle, not aggregate well-being' "
               "becomes two conjuncts: the difference principle is chosen behind the veil, "
               "and justice does not maximize aggregate well-being (atom not Ut).",
    "CONSJUST": "'Welfarism holds' is spelled out as WELFARIST. 'Justice maximizes aggregate "
                "well-being' (atom Ut: 'justice needs us to maximize aggregate well-being') "
                "is one opaque predicate of 'justice'.",
    "WELFARIST": "'The best outcome' is a Russellian description. 'Has the most aggregate "
                 "well-being' is one opaque predicate: the grammar has no superlative over "
                 "quantities. The gloss 'total or average' is dropped.",
    "MAXIMINCOND": "'Maximin is rational' means rational behind the veil (the MAXIMIN "
                   "context). 'Probabilities are unknown' becomes the atom gloss Pk: the "
                   "parties cannot assign probabilities to the positions behind the veil.",
    "EQUIPROB": "'Use equal probabilities' becomes 'assign equal probabilities'. It is a "
                "different predicate from 'assign probabilities': see EQUALISPROB.",
    "EQUALISPROB": "Hidden: the atom layer writes EQUIPROB as not Pk, so it assumes that "
                   "assigning equal probabilities (insufficient reason) counts as assigning "
                   "probabilities. This is the exact point Rawls denies against Harsanyi: "
                   "equal probabilities without grounds are not a real assignment.",
}
