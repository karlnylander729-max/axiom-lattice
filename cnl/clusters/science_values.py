"""Atlas English for the science_values cluster."""
from cnl.lexicon import N, A, AP, PN, Adv, add

N("scientist"); N("hypothesis", "hypotheses"); N("value")
A("non-epistemic")
AP("free of practical harm when wrongly accepted")
AP("sensitive to the badness of wrongly calling a chemical safe")
PN("the toxicological standard of evidence for calling a chemical safe")
Adv("as scientists")
# "accept or reject" as one two-place verb (no VP disjunction in the grammar).
add("accept or reject", "V2", 'v2 (mkV "accept") ("or" ++ "reject")')
add("affect the acceptance of", "V2", 'v2 (mkV "affect") ("the" ++ "acceptance" ++ "of")')

_HA = "scientists as scientists accept or reject hypotheses"
_NOPU = "no hypothesis is free of practical harm when wrongly accepted"
_PU = "some hypothesis is free of practical harm when wrongly accepted"
_VAL = "some non-epistemic value affects the acceptance of that hypothesis"
_LV = f"every hypothesis is such that it is permitted that {_VAL}"
_VL = f"some hypothesis is such that it is permitted that {_VAL}"
_TZ = ("the toxicological standard of evidence for calling a chemical safe is sensitive to "
       "the badness of wrongly calling a chemical safe")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ACCEPTANCE": _s(_HA),
    "ALLRISKY": _s(_NOPU),
    "PURERESEARCH": _s(_PU),
    "INDUCTIVERISK": f"If {_HA} and {_NOPU}, then {_LV}.",
    "PUREFREE": f"If {_PU}, then not every hypothesis is such that it is obligatory that "
                f"{_VAL}.",
    "EVERYSOME": f"If {_LV}, then {_VL}.",
    "TOXICOLOGY": _s(_TZ),
    "TOXICLADEN": f"If {_TZ}, then {_VL}.",
    "VALUEFREEIDEAL": f"No hypothesis is such that it is permitted that {_VAL}.",
}

PACKS = ()

NOTES = {
    "ACCEPTANCE": "Generic bare plurals, as in the original. 'accept or reject' is one "
                  "lexical verb (no VP disjunction). 'as scientists' is an adverb before the "
                  "verb (commas dropped).",
    "ALLRISKY": "'could do practical harm if wrongly accepted' becomes 'not free of practical "
                "harm when wrongly accepted'; the modal 'could' lives inside the predicate "
                "('free of harm' = cannot do harm), so ALLRISKY and PURERESEARCH speak of one "
                "property.",
    "PURERESEARCH": "'Some hypotheses' becomes 'some hypothesis'. The example 'e.g. in pure "
                    "research' is dropped.",
    "INDUCTIVERISK": "'properly affect' is read as deontic permission: a value properly "
                     "affects an acceptance when it is permitted that it affects it. The "
                     "actual influence in 'properly affect' is lost. The colon gloss ('how "
                     "much evidence is enough always depends on how bad the harm would be') is "
                     "the reason; it is dropped (dependence with an embedded question). 'the "
                     "acceptance of' is fixed in the verb (no relational nouns).",
    "PUREFREE": "'need not affect every acceptance' is the negation of an obligation, so "
                "'not every hypothesis is such that it is obligatory that ...'. The atom layer "
                "writes ¬Lv, the negation of the permission reading; the text says 'need not', "
                "which is weaker and does not conflict with INDUCTIVERISK. No atom conflict "
                "uses PUREFREE.",
    "EVERYSOME": "Not true by form: 'every hypothesis' does not entail that some hypothesis "
                 "exists.",
    "TOXICOLOGY": "Dependence with an embedded question ('how much evidence is enough ... "
                  "depends on how bad it would be ...') has no form in the grammar. It is kept "
                  "as one opaque predicate of a name: the toxicological standard of evidence "
                  "is 'sensitive to the badness of wrongly calling a chemical safe'.",
    "TOXICLADEN": "'If so' is spelled out as TOXICOLOGY. 'the acceptance of some hypotheses' "
                  "becomes the same de re form as VALUEFREEIDEAL.",
    "VALUEFREEIDEAL": "'ought never to affect' becomes 'no hypothesis is such that it is "
                      "permitted that some value affects its acceptance' (forbidden for every "
                      "hypothesis). 'which hypotheses scientists accept' becomes 'the "
                      "acceptance of' a hypothesis. With 'properly' read as permission, it "
                      "is the plain negation of the consequent of TOXICLADEN and EVERYSOME.",
}
