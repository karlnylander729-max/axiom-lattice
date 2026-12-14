"""Atlas English for the ideal cluster."""
from cnl.lexicon import N, AP, V1, V2, add

# Same entries as ought_can and freewill (identical entries merge): OIC is imported.
add("act noun", "N", 'noun (mkN "act")')
V2("perform")
N("path of reform toward a more just society", "paths of reform toward a more just society")
N("principle of justice", "principles of justice")
AP("achievable by people as they are")
V2(("choose", "chose", "chosen"))
V1(("know", "knew", "known"), "what a perfectly just society is like")
V1("judge", "which of two societies is more just")

_OIC = ("every agent is such that every act is such that if that agent ought to perform that "
        "act, then that agent can perform that act")
_IQ = ("it is necessary that if we choose some path of reform toward a more just society, then "
       "we know what a perfectly just society is like")
_NOTIQ = ("it is possible that both we choose some path of reform toward a more just society "
          "and we do not know what a perfectly just society is like")
_FQ = "every principle of justice is achievable by people as they are"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "IDEALFIRST": _s(_IQ),
    "COMPARATIVE": "It is possible that both we judge which of two societies is more just and "
                   "we do not know what a perfectly just society is like.",
    "NEEDIDEAL": f"If {_IQ}, then it is necessary that if we judge which of two societies is "
                 "more just, then we know what a perfectly just society is like.",
    "IDEOLOGY": _s(_NOTIQ),
    "COMPLIANCE": f"If {_FQ}, then {_NOTIQ}.",
    "OICFEASIBLE": f"If {_OIC}, then {_FQ}.",
}

NOTES = {
    "IDEALFIRST": "'We need to know X to choose a path of reform' is read as necessity: in "
                  "every accessible world, if we choose such a path, we know X. 'first' (knowing "
                  "before choosing) is lost: Atlas English has no time comparison ('before'). "
                  "'what a perfectly just society is like' is an embedded question, kept inside "
                  "one opaque predicate 'know what a perfectly just society is like'. The label "
                  "'(ideal theory comes first)' is this sentence.",
    "COMPARATIVE": "'We can' is read as possibility. 'judge which of two societies is more just' "
                   "is an opaque predicate (embedded question with a comparative).",
    "NEEDIDEAL": "'also needs the ideal' is the same necessity as IDEALFIRST, applied to "
                 "judging.",
    "IDEOLOGY": "The claim is the conclusion 'ideal theory cannot come first', the negation of "
                "IDEALFIRST. The reasons (it assumes away oppression and its history; it hides "
                "the injustices that matter most now) are dropped: the superlative 'matter "
                "most' and 'its history' have no Atlas English form.",
    "COMPLIANCE": "The claim is the conditional Fq -> not Iq. The reasons (ideal theory assumes "
                  "full compliance; people as they are will not comply) are dropped: future "
                  "'will comply' with 'everyone' and the link from ideal theory's assumption to "
                  "knowing the ideal are not stated in the original either. 'must be "
                  "achievable' is read as the constraint itself: every principle of justice is "
                  "achievable by people as they are.",
    "OICFEASIBLE": "'ought implies can' is the ought_can OIC sentence, word for word. The label "
                   "'(feasibility constraint)' is dropped. The step from agents' acts to "
                   "principles of justice is in the claim itself, as in the original.",
}
