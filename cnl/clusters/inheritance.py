"""Atlas English for the inheritance cluster."""
from cnl.lexicon import N, AP, PN, V1

N("piece of wealth", "pieces of wealth")
AP("already taxed as income"); AP("passed on in large inheritances")
AP("taxed again when passed on at the death of the owner")
PN("large inheritances", plural=True)
PN("the wealthy", plural=True)
PN("the whole economy")
V1("tax", "large inheritances at a high rate")
V1(("make", "made", "made"), "the differences in wealth between families larger in each new "
   "generation")
V1("save", "and invest much less")
V1(("grow", "grew", "grown"), "more slowly")

_ZT = "the government ought to tax large inheritances at a high rate"
_NOTZT = "the government ought not to tax large inheritances at a high rate"
_OE = "justice needs people with the same talents and effort to have the same chances in life"
_YI = "large inheritances make the differences in wealth between families larger in each new generation"
_LI = ("every thing that some person justly possesses is such that that person is permitted to "
       "freely transfer that thing")
_ZX = ("were it the case that the government taxes large inheritances at a high rate, "
       "it would be the case that both the wealthy save and invest much less and the whole "
       "economy grows more slowly")
_XS = ("it is forbidden that some piece of wealth that is already taxed as income is taxed "
       "again when passed on at the death of the owner")
_XX = "most pieces of wealth that are passed on in large inheritances are already taxed as income"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "INHERITANCETAX": _s(_ZT),
    "DYNASTICWEALTH": _s(_YI),
    "OPPORTUNITYTAX": f"If {_OE} and {_YI}, then {_ZT}.",
    "BEQUESTFREE": f"If {_LI}, then {_NOTZT}.",
    "LESSSAVING": _s(_ZX),
    "SAVINGBAR": f"If {_ZX}, then {_NOTZT}.",
    "NODEATHTAX": _s(_XS),
    "TAXEDINLIFE": _s(_XX),
    "DEATHTAXBAR": f"If {_XS} and {_XX}, then {_NOTZT}.",
}

PACKS = ("D",)

ARGUMENTS = {
    "SAVINGCHAIN": [_s(_ZX), f"If {_ZX}, then {_NOTZT}.", f"so, {_NOTZT}."],
}

NOTES = {
    "PACKS": "D (obligations are consistent): INHERITANCETAX says 'ought to tax', the three "
             "bars say 'ought not to tax'. Without D both obligations can hold together.",
    "THE GOVERNMENT": "This file does not declare 'the government'. In the check grammar it is "
                      "healthcare's noun 'government' (Russell description). Most policy "
                      "clusters declare the name PN('the government'); the two entries clash "
                      "(two parses) once both are loaded. Healthcare should switch to the name.",
    "INHERITANCETAX": "'large inheritances' is a plural name, inside the opaque predicate 'tax "
                      "large inheritances at a high rate'. 'large' and 'high' stay vague.",
    "DYNASTICWEALTH": "'make the differences in wealth between families larger in each new "
                      "generation' is one opaque predicate: comparison across generations is "
                      "outside the grammar.",
    "OPPORTUNITYTAX": "The first antecedent is the healthcare FAIROPPORTUNITY sentence.",
    "BEQUESTFREE": "The antecedent is the justice LIBERTY sentence. The colon gloss ('leaving "
                   "what one owns to others at death is a free transfer like any gift') is a "
                   "reason; it is dropped. It is the premise that makes LIBERTY apply to "
                   "bequests, so the bar rests on it.",
    "LESSSAVING": "'would lead' becomes a counterfactual: if the government taxed large "
                  "inheritances at a high rate, both the wealthy would save and invest much less "
                  "and the economy would grow more slowly. 'and so' (the causal link between the "
                  "two) is lost; both parts are kept. 'the rich' becomes the name 'the wealthy' "
                  "('rich' is an adjective, so 'the rich' would parse two ways).",
    "SAVINGBAR": "The antecedent is the LESSSAVING sentence.",
    "NODEATHTAX": "'Wealth that was taxed as income ought not be taxed again when its owner "
                  "dies' becomes 'it is forbidden that some piece of wealth that is already "
                  "taxed as income is taxed again when passed on at the death of the owner'. "
                  "Tense ('was taxed') and the owner pronoun stay inside two opaque predicates.",
    "TAXEDINLIFE": "'Most of the wealth' becomes 'most pieces of wealth': 'most' counts pieces, "
                   "not value. Proportion by amount needs mass quantifiers the grammar lacks.",
    "DEATHTAXBAR": "The antecedents are the NODEATHTAX and TAXEDINLIFE sentences.",
}
