"""Atlas English for the semantic_content cluster."""
from cnl.lexicon import N, A, AP, PN, V2

N("sentence"); N("context"); N("obvious indexical"); N("thing")
N("limited set of context-sensitive expressions", "limited sets of context-sensitive expressions")
A("stable")
AP("fixed by obvious indexicals alone")
AP("fixed by a limited set of context-sensitive expressions")
AP("fixed by context throughout")
AP("usable to say the same thing in very different contexts")
AP("sensitive to the context of the speaker")
PN("semantic content"); PN("the word know")
V2("contain"); V2(("hold", "held", "held"), "in")

_MN = "semantic content is fixed by obvious indexicals alone"
_LK = "semantic content is fixed by a limited set of context-sensitive expressions"
_RY = "semantic content is fixed by context throughout"
_KH = ("some sentence that contains no obvious indexical is such that both that sentence "
       "holds in some context and some context is such that that sentence does not hold in "
       "that context")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SEMANTICVIEWS": f"Either {_MN} or it is true that either {_LK} or {_RY}.",
    "CONTEXTSHIFT": _s(_KH),
    "SHIFTCONTENT": f"If {_KH}, then semantic content is not fixed by obvious indexicals "
                    "alone.",
    "INSTABILITY": "No limited set of context-sensitive expressions is stable.",
    "COMMUNICATION": "Some sentence is usable to say the same thing in very different contexts "
                     "and semantic content is not fixed by context throughout.",
    "MINIMALKNOWS": f"If {_MN}, then the word know is not sensitive to the context of the "
                    "speaker.",
}

ARGUMENTS = {
    "MINIMALKNOWS": [
        "The word know is not an obvious indexical.",
        f"If {_MN}, then no thing that is not an obvious indexical is sensitive to the "
        "context of the speaker.",
        "So, " + CLAIMS["MINIMALKNOWS"][0].lower() + CLAIMS["MINIMALKNOWS"][1:],
    ],
}

HIDDEN = {
    "STABLESET": f"If {_LK}, then some limited set of context-sensitive expressions is stable.",
}

PACKS = ("TRUTH",)

NOTES = {
    "PACKS": "TRUTH: SEMANTICVIEWS nests its three-way 'or' as 'it is true that either ...'.",
    "SEMANTICVIEWS": "The three views are opaque predicates of the name 'semantic content' "
                     "('fixed by obvious indexicals alone', ...), read globally as the atoms "
                     "do, not sentence by sentence.",
    "CONTEXTSHIFT": "The example 'the leaves are green' is dropped. 'says something true in one "
                    "context and false in another' becomes 'holds in some context and does not "
                    "hold in some context' (the contextualism verb 'holds in'). A first draft "
                    "('does not hold in some context') scoped 'not' over 'some' and "
                    "contradicted itself; fixed.",
    "SHIFTCONTENT": "'differs with context beyond the obvious indexicals' is written as its "
                    "content: not fixed by obvious indexicals alone.",
    "INSTABILITY": "The claim is the conclusion; the reason (every argument for one expression "
                   "works for all) needs 'argument that A' as a noun complement and is "
                   "dropped. See STABLESET.",
    "STABLESET": "Hidden: INSTABILITY denies a stable limited set; SEMANTICVIEWS's moderate "
                 "view only says a limited set fixes content. The bridge (such a set must be "
                 "stable) is Cappelen and Lepore's unstated step.",
    "COMMUNICATION": "'A, which no radical contextualism allows' is 'A and (if radical "
                     "contextualism, not A)', equivalent to 'A and radical contextualism "
                     "fails'. 'can say the same thing with the same sentence' is the opaque "
                     "predicate 'usable to say the same thing in very different contexts'.",
    "MINIMALKNOWS": "Consequent uses the contextualism wording (atom Cx). The reason ('knows' "
                    "is not an obvious indexical) is the MINIMALKNOWS argument (proved).",
}
