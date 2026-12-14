"""Atlas English for the enhancement cluster."""
from cnl.lexicon import N, A, PN, V1, V2, V3, V1modal, add

N("principled moral distinction"); N("child", "children"); N("parent")
A("permissible"); A("wrong")
PN("genetic therapy"); PN("genetic enhancement"); PN("the worse-off child")
V1(("choose", "chose", "chosen"), "the possible child with the best expected life")
V1("accept", "our children as gifts")
V1(("seek", "sought", "sought"), "mastery over the traits of our children")
V1("improve", "children through education and training")
V1modal("can", "cannot", "question or undo the plans fixed in the genes of that child")
V1modal("can", "cannot", "question and undo the plans made in the upbringing of that child")
V2(("choose", "chose", "chosen")); V1("use", "genetic enhancement to give the child the best life")
add("wrong verb", "V2", 'v2 (mkV "wrong") []')
V2(("choose", "chose", "chosen"), "the genes of")
V2("differ", "morally from")
V3("separate", "from")

_GT = "genetic therapy is permissible"
_TE = "no principled moral distinction separates genetic therapy from genetic enhancement"
_GE = "genetic enhancement is permissible"
_NGE = "genetic enhancement is not permissible"
_BN = "every parent ought to choose the possible child with the best expected life"
_GF = ("we ought to accept our children as gifts and we ought not to seek mastery over the "
       "traits of our children")
_DZ = ("every child that some parent chooses the genes of is such that both that child cannot "
       "question or undo the plans fixed in the genes of that child and that child can question "
       "and undo the plans made in the upbringing of that child")
_EG = ("genetic enhancement does not differ morally from improving children through education "
       "and training")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "THERAPY": _s(_GT),
    "NOLINE": f"If {_GT} and {_TE}, then {_GE}.",
    "NOPRINCIPLEDLINE": _s(_TE),
    "BENEFICENCE": _s(_BN),
    "BENEFICENCEENH": f"If {_BN}, then {_GE} and every parent ought to use genetic enhancement to "
                      "give the child the best life.",
    "BENEFICENCEWC": f"If {_BN}, then choosing the worse-off child is wrong.",
    "GIFTEDNESS": _s(_GF),
    "GIFTNOENHANCE": f"If {_GF}, then {_NGE}.",
    "AUTHORSHIP": _s(_DZ),
    "AUTHORNOENH": f"If {_DZ}, then {_NGE}.",
    "EDUCATIONPARITY": _s(_EG),
    "PARITYENH": f"If {_EG}, then {_GE}.",
}

ARGUMENTS = {
    "AUTHORNOENH": [
        f"If {_DZ}, then genetic enhancement wrongs some child.",
        f"If genetic enhancement wrongs some child, then {_NGE}.",
        f"so, if {_DZ}, then {_NGE}.",
    ],
    "PARITYENH": [
        "Improving children through education and training is permissible.",
        f"If improving children through education and training is permissible and {_EG}, "
        f"then {_GE}.",
        f"so, if {_EG}, then {_GE}.",
    ],
}

NOTES = {
    "THERAPY": "'Genetic therapy' and 'genetic enhancement' are names of practices; "
               "'permissible' is predicated of them directly. No conflict in this cluster "
               "needs ACTS.",
    "NOLINE": "'separates it from enhancement' becomes 'separates genetic therapy from genetic "
              "enhancement' (no pronouns); this is the NOPRINCIPLEDLINE sentence.",
    "BENEFICENCE": "'of the children they could have, the one expected to have the best life' "
                   "is one opaque predicate, 'choose the possible child with the best expected "
                   "life': Atlas English has no superlatives, no 'could have' over possible "
                   "children, and no pronouns. 'Parents' becomes 'every parent': a bare-plural generic "
                   "compiles to an atom that is not identified with the same generic inside "
                   "BENEFICENCEENH and BENEFICENCEWC, so the chains would break. The label 'procreative "
                   "beneficence' is dropped.",
    "BENEFICENCEENH": "'If so' is replaced by the BENEFICENCE sentence. 'may, and ought to' "
                      "becomes 'genetic enhancement is permissible and every parent ought to use "
                      "genetic enhancement to give the child the best life'. The purpose clause "
                      "stays inside one opaque predicate ('the child' there is fixed text): "
                      "Atlas English has no purpose clauses and no possessives.",
    "BENEFICENCEWC": "The consequent is WRONGCHOICE of the population cluster, word for word "
                     "(the atom Wc). 'to conceive a worse-off child instead of a better-off "
                     "one' is folded into the name 'the worse-off child'; the comparison "
                     "'instead of' is lost.",
    "GIFTEDNESS": "'our children' and 'their traits' stay inside the predicates (no "
                  "possessives). The two duties are two conjoined 'ought' sentences.",
    "GIFTNOENHANCE": "The reason 'genetic enhancement seeks such mastery' is dropped from the "
                     "claim: linking 'seek mastery' as an agent's act to the name 'genetic "
                     "enhancement' needs a relation between practices and their users that "
                     "the lexicon does not have. The claim is the atom layer's Gf -> not Ge.",
    "AUTHORSHIP": "'a child's genes' becomes 'every child that some parent chooses the genes "
                  "of'. 'the plans they fixed in its genes' and 'plans made in its upbringing' "
                  "stay inside two opaque ability predicates; 'that child' inside them is "
                  "fixed text, not an anaphor. The contrast 'as it can ...' becomes the second "
                  "conjunct. Lost: possessives ('its genes', 'their plans') and the "
                  "comparison of the two kinds of plan.",
    "AUTHORNOENH": "'If so' is replaced by the AUTHORSHIP sentence. The reason 'genetic "
                   "enhancement wrongs the child' goes to ARGUMENTS; the argument needs an "
                   "unstated bridge (what wrongs some child is not permissible).",
    "EDUCATIONPARITY": "'improving children through education and training' is an act type "
                       "(a gerund term) and the object of 'differs morally from'.",
    "PARITYENH": "The 'so' reason goes to ARGUMENTS. PARITYENH says 'education', "
                 "EDUCATIONPARITY 'education and training'; the atom layer reads both as Eg, "
                 "so both use the longer phrase. The argument needs an unstated bridge "
                 "(parity with a permissible practice transfers permissibility).",
}
