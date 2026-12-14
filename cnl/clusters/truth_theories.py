"""Atlas English for the truth_theories cluster."""
from cnl.lexicon import N, A, AP, PN, V2, Doc
from cnl.g3_arguments import DEF_TRUTH, FITCH, KNOWABILITY as _G3, KNOWABILITY_LEMMAS

N("fact"); N("truth"); N("knower"); N("proposition"); N("sentence"); N("truth condition")
A("negative"); A("true")
AP("acceptable to ideal inquiry")
PN("the truth predicate")
V2("correspond", "to"); V2(("know", "knew", "known"))
V2(("give", "gave", "given"), "the meaning of")
A("transparent")
Doc("deflationism")

_CO = "every truth corresponds to some fact"
_DH = "deflationism is true"
_EH = "every truth is acceptable to ideal inquiry"
_TC = "every sentence has some truth condition that gives the meaning of that sentence"
_KB = "every truth is such that it is possible that some knower knows that truth"
_NK = "no knower knows that truth"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "TRUTHTHEORIES": f"Either {_CO} or it is true that either {_DH} or {_EH}.",
    "CORRESPONDNEGATIVE": f"If {_CO}, then every negative truth corresponds to some negative "
                          "fact.",
    "NONEGATIVEFACTS": "No thing is a negative fact.",
    "DEFLATIONTRANSPARENT": f"If {_DH}, then the truth predicate is transparent.",
    "TRUTHCONDITIONS": _s(_TC),
    "DEFLATIONMEANING": f"If {_DH}, then not {_TC}.",
    "EPISTEMICKNOWABLE": f"If {_EH}, then {_KB}.",
    "KNOWABILITY": _s(_G3["conclusion"][len("so, "):]),
    "UNKNOWNTRUTHS": f"Some truth is such that both {_NK} and both it has always been the case "
                     f"that {_NK} and it will always be the case that {_NK}.",
}

ARGUMENTS = {
    "KNOWABILITY": [_s(p) for p in _G3["premises"]] + [_s(_G3["conclusion"])],
    "KNOWABILITY_LEMMA_TRUTH": [_s(p) for p in KNOWABILITY_LEMMAS[0]["premises"]]
                               + [_s(KNOWABILITY_LEMMAS[0]["conclusion"])],
    "KNOWABILITY_LEMMA_UNKNOWABLE": [_s(KNOWABILITY_LEMMAS[1]["conclusion"])],
}

HIDDEN = {
    "NEGATIVETRUTH": "Some truth is negative.",
}

PACKS = ("TRUTH", "COMPREHENSION", "FACTIVITY", "DISTRIBUTION", "TRANSPARENCY")

NOTES = {
    "PACKS": "TRUTH: TRUTHTHEORIES nests its three-way 'or' as 'it is true that either ...' "
             "(binary 'either' only). TRUTH, COMPREHENSION, FACTIVITY, DISTRIBUTION and "
             "TRANSPARENCY are the packs of the two G3 lemmas of the Fitch argument "
             "(cnl/g3_arguments.py); no conflict of the cluster needs them.",
    "TRUTHTHEORIES": "'Truth is correspondence to fact' becomes 'every truth corresponds to "
                     "some fact' (one direction of the identity; the converse is not used). "
                     "'nothing more than the T-schema' is the name 'deflationism'. 'ideal "
                     "acceptance' becomes the opaque predicate 'acceptable to ideal inquiry'.",
    "CORRESPONDNEGATIVE": "The example 'there are no unicorns' is dropped; 'a negative truth' "
                          "is read as every negative truth. See NEGATIVETRUTH.",
    "NEGATIVETRUTH": "Hidden: the atom conflict needs some negative truth to exist. The claim "
                     "only gives an example ('there are no unicorns'); without the premise "
                     "CORRESPONDNEGATIVE is vacuous and the conflict is consistent in FOL.",
    "NONEGATIVEFACTS": "'Negative facts do not exist' is read as 'there are no negative "
                       "facts' (no thing is a negative fact), not the existence predicate.",
    "DEFLATIONTRANSPARENT": "Consequent is the truth cluster's TSCHEMA sentence (atom Ts). The "
                            "gloss ''S is true' and S can replace each other' is dropped, as "
                            "in TSCHEMA: it quantifies over quotations.",
    "TRUTHCONDITIONS": "'the conditions under which it is true' becomes 'some truth condition'; "
                       "'meaning' is the relation 'gives the meaning of' (the PN 'meaning' "
                       "is taken).",
    "DEFLATIONMEANING": "'cannot explain meaning' becomes the plain denial of TRUTHCONDITIONS; "
                        "the explanatory 'cannot' is not metaphysical necessity. The reason "
                        "(the T-schema presupposes meaning) is dropped: not deductive.",
    "EPISTEMICKNOWABLE": "'knowable' is the G3 wording: possibly some knower knows that truth.",
    "KNOWABILITY": "The claim is the G3 conclusion. ARGUMENTS gives the G3 argument and its "
                   "two lemmas (DEF_TRUTH; the Fitch statement cannot be known); all proved. "
                   "'finite knower' is 'knower'.",
    "UNKNOWNTRUTHS": "'never known' becomes: not known now, never known before, never known "
                     "later (TIME operators). 'human or other finite knower' is 'knower'.",
}
