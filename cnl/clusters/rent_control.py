"""Atlas English for the rent_control cluster."""
from cnl.lexicon import N, PN, V1, V1have

N("person", "people"); N("city", "cities")
PN("the government"); PN("rent control")
V1("limit", "by law how much landlords may raise rents")
V1have("a right to a secure home at an affordable rent")
V1(("let", "let", "let"), "many tenants remain in homes that rising rents would otherwise "
   "force those tenants to leave")
V1(("lead", "led", "led"), "landlords to offer less housing for rent")
V1("raise", "the rents that other tenants pay")
V1have("high rents mainly because rules on the use of land stop enough homes from being built")
V1(("let", "let", "let"), "more homes be built")

_QN = "the government ought to limit by law how much landlords may raise rents"
_NOTQN = "the government ought not to limit by law how much landlords may raise rents"
_YO = "every person has a right to a secure home at an affordable rent"
_YV = ("rent control lets many tenants remain in homes that rising rents would otherwise force "
       "those tenants to leave")
_ZP = ("rent control leads landlords to offer less housing for rent and rent control raises "
       "the rents that other tenants pay")
_LI = ("every thing that some person justly possesses is such that that person is permitted to "
       "freely transfer that thing")
_QU = ("many cities have high rents mainly because rules on the use of land stop enough homes "
       "from being built")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "RENTCONTROL": _s(_QN),
    "HOUSINGRIGHT": _s(_YO),
    "TENANTSREMAIN": _s(_YV),
    "SECUREHOME": f"If {_YO} and {_YV}, then {_QN}.",
    "LESSHOUSING": _s(_ZP),
    "HOUSINGBAR": f"If {_ZP}, then {_NOTQN}.",
    "LETTINGFREE": f"If {_LI}, then {_NOTQN}.",
    "TOOFEWHOMES": _s(_QU),
    "BUILDINSTEAD": f"If {_QU}, then both {_NOTQN} and the government ought to let more homes "
                    "be built.",
}

PACKS = ("D",)

ARGUMENTS = {
    "SUPPLYCHAIN": [_s(_QU), f"If {_QU}, then both {_NOTQN} and the government ought to let "
                    "more homes be built.", "so, the government ought to let more homes be built."],
}

NOTES = {
    "PACKS": "D (obligations are consistent): RENTCONTROL says 'ought to limit', the three "
             "bars say 'ought not to limit'.",
    "RENTCONTROL": "The label '(rent control)' is dropped. 'limit by law how much landlords may "
                   "raise rents' is one opaque predicate (the embedded question and 'may' are "
                   "not analysed). 'the government' is a name, as in the other policy clusters.",
    "HOUSINGRIGHT": "'Everyone' becomes 'every person'. 'at a rent they can afford' becomes 'at "
                    "an affordable rent' inside one predicate; 'affordable' is read as "
                    "affordable to that person.",
    "TENANTSREMAIN": "One opaque predicate of the name 'rent control'; 'many' and the "
                     "counterfactual 'would otherwise force' stay inside it ('them' becomes "
                     "'those tenants').",
    "SECUREHOME": "The antecedents are the HOUSINGRIGHT and TENANTSREMAIN sentences.",
    "LESSHOUSING": "The relative 'which raises the rents that other tenants pay' becomes a "
                   "second conjunct with 'rent control' as subject: rent control raises those "
                   "rents through the fall in supply. The causal link between the two "
                   "conjuncts is lost.",
    "HOUSINGBAR": "The antecedent is the LESSHOUSING sentence.",
    "LETTINGFREE": "The antecedent is the justice LIBERTY sentence. The colon gloss ('letting a "
                   "home for rent is a free exchange between owner and tenant') is the reason "
                   "that makes LIBERTY apply to letting; it is dropped.",
    "TOOFEWHOMES": "'Rents are high in many cities mainly because ...' becomes 'many cities have "
                   "high rents mainly because ...', one opaque predicate. Atlas English "
                   "'because B, A' is a plain factive cause; it cannot say 'mainly because'.",
    "BUILDINSTEAD": "The colon gloss 'it ought to let more homes be built' is a second "
                    "obligation; it is kept as a conjunct.",
}
