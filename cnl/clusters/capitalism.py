"""Atlas English for the capitalism cluster."""
from cnl.lexicon import N, A, AP, PN, V2

N("worker"); N("person", "people"); N("principle")
A("socialist"); A("desirable")
AP("achievable on a large scale")
PN("socialism"); PN("capitalism")
V2("prefer"); V2("exploit"); V2("own")

_XP = "capitalism exploits workers"
_OW = "every person owns that person"
_SD = "socialist principles are desirable"

CLAIMS = {
    "CALCULATION": "Socialism is not achievable on a large scale.",
    "PREFERACHIEVABLE": "We ought to prefer socialism only if socialism is achievable on a "
                        "large scale.",
    "EXPLOITATION": _XP[0].upper() + _XP[1:] + ".",
    "EXPLOITSOCIALISM": f"If {_XP}, then we ought to prefer socialism.",
    "EXPLOITOWN": f"{_XP[0].upper() + _XP[1:]} only if {_OW}.",
    "CONSENTINGADULTS": f"If {_OW}, then we ought not to prefer socialism.",
    "CAMPINGTRIP": _SD[0].upper() + _SD[1:] + ".",
    "DESIRABLEPREFER": f"If {_SD}, then we ought to prefer socialism.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D: 'we ought to prefer socialism' (EXPLOITSOCIALISM) and 'we ought not to "
             "prefer socialism' (CONSENTINGADULTS) must clash. Without D both duties can hold "
             "when no world is ideal.",
    "PREFERACHIEVABLE": "'it' resolved to 'socialism'. 'prefer socialism' keeps the claim's "
                        "words; the atom gloss adds 'to capitalism'.",
    "EXPLOITATION": "The colon gloss 'capitalists wrongly take part of the economic value that "
                    "workers produce' is dropped: it says what exploitation is, and it needs a "
                    "partitive ('part of the value') and a mass noun the grammar lacks. "
                    "'exploits workers' is a bare-plural generic object (workers as a class).",
    "EXPLOITOWN": "The asserted proposition is the conclusion: the exploitation charge rests "
                  "on self-ownership, i.e. capitalism exploits workers only if people own "
                  "themselves. The premise 'taking part of what workers produce wrongs them "
                  "only if they own their own labour' is dropped (partitive and free relative "
                  "'what workers produce' not in the grammar). Self-ownership is 'every person "
                  "owns that person': 'own' is the property sense shared with freewill.",
    "CONSENTINGADULTS": "The asserted proposition is the conditional after 'so'. The reasons "
                        "(self-owners may freely trade and hire one another; socialism must "
                        "forbid this) and the labels are dropped: reciprocal 'one another' is "
                        "not in the grammar. 'people own themselves' read as 'every person "
                        "owns that person', the same sentence as EXPLOITOWN, as the atom Ow "
                        "has it. 'ought not to' becomes 'ought not to'.",
    "CAMPINGTRIP": "The camping-trip example is dropped (rule 2). 'of equality and community' "
                   "is dropped: it describes socialist principles, it does not restrict them. "
                   "Bare-plural generic, as in the original.",
}
