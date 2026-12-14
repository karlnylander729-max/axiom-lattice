"""Atlas English for the saying_showing cluster."""
from cnl.lexicon import N, AP, PN, V1have, V2, V3, add

N("sentence"); N("thing"); N("insight")
N("possible state of affairs", "possible states of affairs")
N("logical form"); N("sentence about logical form", "sentences about logical form")
AP("about the nature of language and logic")
PN("the picture theory")
V1have("sense")
V2("depict"); V2("convey"); V3("share", "with")
add("be part of", "V2", 'v2be "part of"')

_PJ = ("every sentence that has sense is such that some possible state of affairs is such that "
       "both that sentence depicts that possible state of affairs and that sentence shares some "
       "logical form with that possible state of affairs")
_LF = ("every sentence that shares some logical form with some thing that that sentence "
       "depicts is such that it is necessary that that sentence does not depict that logical "
       "form")
_FH = "no sentence about logical form has sense"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PICTURE": _s(_PJ),
    "FORMUNSAYABLE": _s(_LF),
    "FORMSENSELESS": f"If {_PJ} and {_LF}, then {_FH}.",
    "SELFAPPLICATION": f"If {_FH}, then the picture theory does not have sense.",
    "SENSELESSEMPTY": "No thing that does not have sense conveys some insight.",
    "INSIGHT": "The picture theory conveys some insight that is about the nature of language "
               "and logic.",
}

ARGUMENTS = {
    "SELFAPPLICATION": [
        "Every sentence that is part of the picture theory is a sentence about logical form.",
        "If the picture theory has sense, then some sentence that is part of the picture "
        "theory has sense.",
        f"so, if {_FH}, then the picture theory does not have sense.",
    ],
}

NOTES = {
    "PICTURE": "'depicts a possible state of affairs by sharing its logical form' becomes "
               "'depicts some possible state of affairs and shares some logical form with "
               "that state of affairs'. Lost: 'by' (sharing form is the means of depicting); "
               "the grammar has no means adverbial. 'possible' is part of the noun, because "
               "an adjective 'possible' would make 'it is possible that' ambiguous.",
    "FORMUNSAYABLE": "'the logical form that it shares with what it depicts' becomes a donkey "
                     "anaphor: 'every sentence that shares some logical form with some thing "
                     "that that sentence depicts is such that it is necessary that that "
                     "sentence does not depict that logical form' ('cannot' as necessary "
                     "non-depiction; donkey anaphora needs 'every', not 'no'). The reason "
                     "('it would have to stand outside logic') is dropped.",
    "FORMSENSELESS": "The claim is the conditional the atom layer has (Pj and Lf -> not Fh), "
                     "with PICTURE and FORMUNSAYABLE spelled out. 'So' and the gloss "
                     "('logical form shows itself, but cannot be said') are dropped: showing "
                     "has no entry, and the step from the premises to the conclusion needs "
                     "'a sentence about logical form has sense only if it depicts logical "
                     "form', which no claim states.",
    "SELFAPPLICATION": "The claim is the conditional. The reason ('the picture theory is "
                       "made of sentences about logical form') goes to ARGUMENTS, with the "
                       "unstated step that a theory has sense only if some of its sentences "
                       "do. 'neither does the theory' becomes 'the picture theory does not "
                       "have sense'.",
    "SENSELESSEMPTY": "'What has no sense' becomes 'no thing that does not have sense'. "
                      "Ramsey's quip ('what we cannot say we cannot whistle either') is "
                      "dropped.",
    "INSIGHT": "'insight into the nature of language and logic' becomes 'some insight that "
               "is about the nature of language and logic', so SENSELESSEMPTY ('some "
               "insight') applies to it with no bridge.",
}
