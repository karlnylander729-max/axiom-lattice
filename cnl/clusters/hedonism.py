"""Atlas English for the hedonism cluster."""
from cnl.lexicon import N, AP, PN, V1have

N("experience")
AP("intrinsically good or bad for us")
PN("death")
V1have("reason not to plug into the experience machine")

_HD = "only experiences are intrinsically good or bad for us"
_EM = "we have reason not to plug into the experience machine"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "HEDONISM": _s(_HD),
    "MACHINE": _s(_EM),
    "MACHINEHD": f"If {_EM}, then some thing that is not an experience is intrinsically good "
                 "or bad for us.",
    "EXPNODEATHHARM": f"If {_HD}, then no person that dies is such that death is bad for that "
                      "person.",
}

HIDDEN = {
    "WEDIE": "We are people and we die.",  # same sentence as death
}

ARGUMENTS = {
    "EXPNODEATHHARM": [
        _s(_HD),
        "Death is not an experience.",
        "so, death is not intrinsically good or bad for us.",
    ],
}

NOTES = {
    "HEDONISM": "'Good or bad for us' is one predicate: the grammar has no disjunction of "
                "adjectives. The atom gloss '(experientialism, including hedonism)' is a "
                "label; dropped.",
    "MACHINE": "'Have reason not to plug into the experience machine' is one opaque "
               "predicate: 'reason' is not a modal of the grammar.",
    "MACHINEHD": "'If so' is spelled out as MACHINE. The claim is the conditional; its "
                 "consequent 'something besides experience matters for how well our lives "
                 "go' is written as 'some thing that is not an experience is intrinsically "
                 "good or bad for us', the exact negation of HEDONISM. The conclusion 'so "
                 "hedonism is false' then adds nothing and is dropped.",
    "EXPNODEATHHARM": "The relative clause 'which is not experienced' is a reason; it goes to "
                      "ARGUMENTS as 'death is not an experience'. That argument proves only "
                      "that death is not INTRINSICALLY bad for us. The claim says death is "
                      "not bad at all (DEATHBAD wording 'bad for the one who dies'). The gap is "
                      "real: the deprivation account (Nagel, Feldman) holds that death is "
                      "extrinsically bad. The atom layer reads Hd -> not Db as valid; in FOL "
                      "it is a separate premise. 'Bad for us' and 'bad for the one who dies' "
                      "are different predicates. 'the one who dies' becomes 'no person that dies', with the words of DEATHBAD (death cluster), so the conflict needs WEDIE as there.",
}
