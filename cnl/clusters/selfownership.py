"""Atlas English for the selfownership cluster."""
from cnl.lexicon import N, PN, V1, V2, Adv

N("person", "people"); N("natural talent"); N("common asset"); N("body", "bodies")
N("act of labour", "acts of labour")
PN("the distribution of natural talents"); PN("justice")
Adv("completely")
V1("need", "the government to tax some people to benefit the worse off")
V2("own"); V2("deserve"); V2("perform")

_OW = ("every person completely owns every body that that person has and every person "
       "completely owns every natural talent that that person has and every person completely "
       "owns every act of labour that that person performs")
_RD = "justice needs the government to tax some people to benefit the worse off"
_DT = "no person deserves some natural talent that that person has"
_CA = "the distribution of natural talents is a common asset"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SELFOWNERSHIP": _s(_OW),
    "TAXLABOUR": f"If {_OW}, then justice does not need the government to tax some people to "
                 "benefit the worse off.",
    "REDISTRIBUTE": _s(_RD),
    "OWNNOTCOMMON": f"If {_OW}, then the distribution of natural talents is not a common asset.",
    "LOTTERYASSET": f"If {_DT}, then {_CA}.",
}

NOTES = {
    "SELFOWNERSHIP": "'Each person completely owns their own body, talents and labour' "
                     "becomes three universal sentences: every body, every natural talent and "
                     "every act of labour that a person has or performs. Atlas English has no "
                     "possessives ('their own') and no coordinated objects. 'completely' is a "
                     "preverbal adverb on 'own' (the freewill cluster's verb). The label "
                     "'self-ownership' is dropped.",
    "TAXLABOUR": "'If so' is replaced by the SELFOWNERSHIP sentence. 'needs the government to "
                 "tax some people to benefit the worse off' is one opaque predicate of "
                 "'justice' (the veil cluster's name): Atlas English has no control verbs "
                 "with an object ('need X to Y') and no purpose clauses.",
    "REDISTRIBUTE": "Same opaque predicate as TAXLABOUR.",
    "OWNNOTCOMMON": "'If people own themselves' is read as the SELFOWNERSHIP sentence (atom "
                    "Ow). The gloss 'their talents are their own' is dropped: it restates the "
                    "talent part of SELFOWNERSHIP. 'their distribution' becomes the name 'the "
                    "distribution of natural talents' (the communitarianism cluster's name for "
                    "the atom Ca).",
    "LOTTERYASSET": "The antecedent is LOTTERY of the justice cluster, word for word (atom "
                    "not Dt). The consequent is the first conjunct of COMMONASSET.",
}
