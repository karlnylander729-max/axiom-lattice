"""Atlas English for the extended_mind cluster."""
from cnl.lexicon import A, N, AP, PN, V1, V1have, V2, add

A("mental"); N("state"); N("functional role"); N("belief"); N("cognitive state")
N("entry in the notebook of Otto", "entries in the notebook of Otto")
N("mark in a notebook", "marks in a notebook")
PN("Otto"); PN("the notebook of Otto")
AP("reliably coupled with the brain of Otto")
V1("play", "the same role in guiding the behaviour of Otto as biological memory plays in "
           "other people")
V1have("non-derived content"); V1have("derived content")
add("have", "V2", "v2 haveV []")
add("be part of", "V2", 'v2be "part of"')

_FN = "every mental state is a functional role"
_OM = ("the notebook of Otto plays the same role in guiding the behaviour of Otto as biological "
       "memory plays in other people")
_KQ = "the notebook of Otto is reliably coupled with the brain of Otto"
_XM = "every entry in the notebook of Otto is part of some belief that Otto has"
_NG = "every cognitive state has non-derived content"
_NN = ("every mark in a notebook has derived content and no mark in a notebook has non-derived "
       "content")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "OTTO": _s(_OM),
    "FUNCTIONALPARITY": f"If {_FN} and {_OM}, then {_XM}.",
    "COUPLED": _s(_KQ),
    "COUPLINGCONSTITUTES": f"If {_KQ}, then {_XM}.",
    "NONDERIVED": _s(_NG),
    "NOTEBOOKDERIVED": _s(_NN),
    "MARKOFCOGNITIVE": f"If {_NG} and {_NN}, then no entry in the notebook of Otto is part of "
                       "some belief.",
}

HIDDEN = {
    "ENTRIESEXIST": "Some entry in the notebook of Otto exists.",
}

NOTES = {
    "OTTO": "'Otto's notebook' becomes the name 'the notebook of Otto' (a sentence cannot "
            "start with a possessive name). 'plays the same role in guiding his behaviour as "
            "biological memory plays in other people' is one opaque verb phrase: the grammar "
            "has no comparison of roles between two subjects.",
    "FUNCTIONALPARITY": "'mental states are functional roles' is machine_minds' FUNCTIONALISM "
                        "sentence. The non-restrictive 'which play the role of memory' is the "
                        "OTTO condition (the atom formula has Om in the antecedent), so it is "
                        "spelled out as the OTTO sentence. 'part of his beliefs' becomes 'part "
                        "of some belief that Otto has'. The label '(the parity principle)' is "
                        "dropped.",
    "COUPLED": "The colon gloss ('always available, consulted at once and automatically "
               "trusted') is dropped: it defines 'reliably coupled', which stays opaque.",
    "COUPLINGCONSTITUTES": "The claim is the conditional the atom layer has (Kq -> Xm). The "
                           "general principle ('a resource so coupled with the brain is part "
                           "of the cognitive system') is dropped; the step from 'part of the "
                           "cognitive system' to 'part of his beliefs' is unstated in the "
                           "original as well.",
    "NOTEBOOKDERIVED": "'only derived content' becomes 'every mark ... has derived content and no "
                       "mark ... has non-derived content', so it meets NONDERIVED's predicate. The "
                       "relative 'which comes from conventions' is dropped.",
    "MARKOFCOGNITIVE": "'If so' is spelled out as NONDERIVED and NOTEBOOKDERIVED. 'the "
                       "notebook's entries' becomes 'entry in the notebook of Otto'. Lost: "
                       "the route through 'whatever is part of a belief is a cognitive state' "
                       "and 'an entry is a mark in a notebook'; the claim is the bridge "
                       "conditional, as in the atom layer.",
    "ENTRIESEXIST": "Hidden: 'every entry ... is part of some belief' and 'no entry ... is part "
                    "of some belief' are consistent if the notebook has no entries. The atom "
                    "Xm presupposes that Otto's notebook has entries.",
}
