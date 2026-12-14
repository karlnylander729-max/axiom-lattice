"""Atlas English for the science cluster."""
from cnl.lexicon import A, AP, PN, V2, add

A("successful"); A("past"); A("approximately true"); A("predictively successful")
AP("approximately true about structure")
PN("our best science")
PN("inference to the best explanation")
V2("rely", "on")
add("have good reason to believe", "VS",
    '{s = \\\\a => fin haveV ! a ++ "good" ++ "reason" ++ "to" ++ "believe" ; '
    'inf = "have" ++ "good" ++ "reason" ++ "to" ++ "believe" ; '
    'ger = "having" ++ "good" ++ "reason" ++ "to" ++ "believe"}')

_SU = "our best science is predictively successful"
_IE = "we are permitted to rely on inference to the best explanation"
_PF = "many successful past theories are not approximately true"
_SR = "every theory that belongs to our best science is approximately true"
_QS = ("every theory that belongs to our best science is approximately true about "
       "structure")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SUCCESS": _s(_SU),
    "NMA": f"If {_SU} and {_IE}, then {_SR}.",
    "IBE": _s(_IE),
    "PASTFALSE": _s(_PF),
    "PMI": f"If {_PF}, then no theory that belongs to our best science is "
           "approximately true.",
    "NMASTRUCT": f"If {_SU} and {_IE}, then {_QS}.",
    "STRUCTURECONTENT": f"If {_QS}, then {_SR}.",
    "REASONTOBELIEVE": f"We have good reason to believe that {_SR}.",
    "PMIREASON": f"If {_PF}, then we do not have good reason to believe that {_SR}.",
}

HIDDEN = {
    "BESTSCIENCEHASTHEORY": "Some theory belongs to our best science.",
}

NOTES = {
    "SUCCESS": "'Our best science' is a name. Approximate truth is said of each theory that "
               "belongs to it, in the mathematics cluster's REALISM wording ('every theory that "
               "belongs to our best science'), so that PMI and REALISM speak of the same "
               "theories.",
    "BESTSCIENCEHASTHEORY": "Hidden: PMI concludes that no theory of our best science is "
                            "approximately true; REALISM says every one is. They conflict "
                            "only if our best science has some theory. The atom layer (Sr vs "
                            "¬Sr) assumes it.",
    "IBE": "'may rely' is read as deontic permission (some ideal world). It is the same "
           "sentence in NMA and NMASTRUCT. The induction cluster's IBEIND uses 'relying on "
           "inference to the best explanation is not justified'; linking it to IBE needs a "
           "bridge (what is not justified is not permitted).",
    "NMA": "'explanatory inference' is the same name as in IBE. 'success shows approximate "
           "truth' is read as a material conditional, as the atom layer does: the evidential "
           "sense of 'shows' is lost.",
    "PASTFALSE": "'were not even' becomes 'are not': truth of a theory is not tensed; 'past' "
                 "is an adjective of the theories. 'even' is dropped. 'many' is the generalized "
                 "quantifier (an atom plus schemas).",
    "PMI": "'our best scientific theories are not approximately true' is read distributively: "
           "no theory of our best science is. 'either' is dropped. The conclusion is "
           "disbelief, as in the atom layer.",
    "NMASTRUCT": "'approximately true about structure' is one predicate. The colon gloss 'the "
                 "mathematical relations they state' is dropped.",
    "STRUCTURECONTENT": "The reason 'structure cannot be split from content' is dropped: Atlas "
                        "English has no way to say 'cannot be split from' for two parts of "
                        "content. The claim is the conditional.",
    "REASONTOBELIEVE": "'have good reason to believe that' is one attitude verb (VS). It is "
                       "not 'believe' plus a reason term.",
    "PMIREASON": "'no good reason' becomes 'do not have good reason'.",
}
