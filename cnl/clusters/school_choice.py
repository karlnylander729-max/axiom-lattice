"""Atlas English for the school_choice cluster."""
from cnl.lexicon import N, PN, V1, V1have, V2

N("parent")
PN("school vouchers", plural=True)
PN("pupils who use school vouchers to move from public schools to private schools", plural=True)
PN("private and selective schools", plural=True)
V2("allow")
V2(("give", "gave", "given"), "a school voucher that may be spent at any public or private "
   "school to")
V1have("a right to choose how their own children are brought up and taught including in "
       "their own beliefs and values within limits that protect those children from serious "
       "harm")
V1("learn", "more on average than they would have learned if they had stayed in the public "
   "schools")
V1("lead", "private schools to fill their places with the pupils who need least help and "
   "leave public schools with more of the pupils who need most help")
V1(("give", "gave", "given"), "their pupils better chances of places at the best universities "
   "and of jobs that pay well than pupils of the same ability get at the schools open to all")

# The parents' right, shared word for word with public_theology and social_media (atom Vj).
_VJ = ("every parent has a right to choose how their own children are brought up and taught "
       "including in their own beliefs and values within limits that protect those children "
       "from serious harm")
_NU = ("the government ought to give a school voucher that may be spent at any public or "
       "private school to every parent")
_NOTNU = f"it is false that {_NU}"
_JH = ("pupils who use school vouchers to move from public schools to private schools learn "
       "more on average than they would have learned if they had stayed in the public schools")
_JR = ("school vouchers lead private schools to fill their places with the pupils who need "
       "least help and leave public schools with more of the pupils who need most help")
# Fair equality of opportunity, word for word as in the healthcare cluster (atom Oe).
_OE = "justice needs people with the same talents and effort to have the same chances in life"
_OQ = "the government is permitted to allow private and selective schools"
_NOTOQ = "the government is forbidden to allow private and selective schools"
_OU = ("private and selective schools give their pupils better chances of places at the best "
       "universities and of jobs that pay well than pupils of the same ability get at the "
       "schools open to all")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "VOUCHERS": _s(_NU),
    "PARENTSRIGHT": _s(_VJ),
    "CHOICEVOUCHER": f"If {_VJ}, then {_NU}.",
    "VOUCHERGAINS": _s(_JH),
    "GAINSVOUCHER": f"If {_JH}, then {_NU}.",
    "SORTING": _s(_JR),
    "SORTINGBAR": f"If {_OE} and {_JR}, then {_NOTNU}.",
    "PRIVATESCHOOLS": _s(_OQ),
    "ELITEEDGE": _s(_OU),
    "EDGEBAR": f"If {_OE} and {_OU}, then {_NOTOQ}.",
    "PARENTSELITE": f"If {_VJ}, then {_OQ}.",
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY: 'it is false that A' holds just when A does not. SORTINGBAR says 'need "
             "not give', written 'it is false that the government ought to give'. Without the "
             "pack the conflicts that use SORTINGBAR do not hold.",
    "GOVERNMENT": "'the government' is a Russell description here: the healthcare cluster "
                  "(imported for atom Oe) has the noun 'government', so a proper name 'the "
                  "government' would parse two ways. 'the law may allow' becomes 'the "
                  "government is permitted to allow', as in free_speech.",
    "VOUCHERS": "'give parents the public money that pays for their child's schooling as a "
                "school voucher, which they may spend at any school they choose' becomes 'give "
                "a school voucher that may be spent at any public or private school to every "
                "parent' (one opaque verb with the object last; no double objects). The value "
                "of the voucher (the public cost of the child's schooling) is lost. The label "
                "is dropped.",
    "PARENTSRIGHT": "'Parents' becomes 'every parent', as in enhancement. The right is one "
                    "opaque phrase: 'their own children' and 'those children' stay inside it "
                    "(no possessives, no plural anaphora). The sentence is shared word for "
                    "word with public_theology (PARENTSFAITH) and social_media (PARENTSBAR), "
                    "whose shorter antecedents the atom layer reads as the same claim.",
    "CHOICEVOUCHER": "The reason 'otherwise only parents who can pay fees can use such a "
                     "right' is dropped (rule 2). 'school vouchers that they may spend at any "
                     "school' is the VOUCHERS duty.",
    "VOUCHERGAINS": "The pupils are a plural name (a kind), not a generic: a bare plural in "
                    "two claims gives two unlinked atoms (GAINSVOUCHER repeats it). 'on "
                    "average' and the counterfactual comparison stay inside one opaque "
                    "predicate: Atlas English has no averages and no comparatives between "
                    "counterfactual quantities.",
    "GAINSVOUCHER": "The antecedent is the VOUCHERGAINS sentence, as the atom layer reads it "
                    "(atom Jh); the original's shorter wording drops 'on average'.",
    "SORTING": "'School vouchers' is a plural name. 'lead private schools to fill ... and "
               "leave public schools with ...' is one opaque predicate (no verb phrase "
               "coordination, no superlatives 'least'/'most').",
    "SORTINGBAR": "The antecedent states the whole SORTING sentence, as the atom layer does "
                  "(atom Jr); the original names only the second half. 'need not give' "
                  "becomes 'it is false that the government ought to give'.",
    "PRIVATESCHOOLS": "'private schools and selective schools' is one plural name, shared with "
                      "ELITEEDGE. The concession 'even where they give a better education "
                      "than the schools open to all' is dropped: an unrestricted permission "
                      "already covers those cases.",
    "ELITEEDGE": "The comparison is one opaque predicate (comparative between chances of "
                 "different groups; possessive 'their').",
    "EDGEBAR": "'it is wrong for the law to allow' becomes 'the government is forbidden to "
               "allow'. The antecedent states the whole ELITEEDGE sentence.",
}
