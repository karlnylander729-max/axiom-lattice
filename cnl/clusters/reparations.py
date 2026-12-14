"""Atlas English for the reparations cluster."""
from cnl.lexicon import N, A, PN, V1, V1have, V2, Adv, add

N("national government"); N("country", "countries"); N("person", "people"); N("group")
add("wrong noun", "N", 'noun (mkN "wrong")')
A("racial"); A("grave"); A("rich")
Adv("still")
V1("suffer", "from the effects of past racial injustice")
V2("govern"); V2("predate")
V2("owe", "repair for")
add("have done", "V2", 'v2 haveV "done"')
add("carried out slavery or colonial rule", "V1",
    'modal "carried" ("did" ++ "not" ++ "carry") ("out" ++ "slavery" ++ "or" ++ "colonial" ++ '
    '"rule")')
V1("owe", "reparations for slavery or colonial rule today to the descendants of those who were "
   "enslaved or ruled or to the countries of those descendants")
V1have("wealth that comes in large part from slavery or colonial rule")
PN("help given to people by present need whatever their ancestry")
add("would do as much as reparations to repair any lasting harm of slavery and colonial rule",
    "V1", 'modal "would" ("would" ++ "not") ("do" ++ "as" ++ "much" ++ "as" ++ "reparations" ++ '
    '"to" ++ "repair" ++ "any" ++ "lasting" ++ "harm" ++ "of" ++ "slavery" ++ "and" ++ '
    '"colonial" ++ "rule")')

_GOV = "national government that governs some country that carried out slavery or colonial rule"
_OWE = ("owes reparations for slavery or colonial rule today to the descendants of those who "
        "were enslaved or ruled or to the countries of those descendants")
_BAC = f"every {_GOV} {_OWE}"
_NOTBAC = f"not every {_GOV} {_OWE}"
_VW = "some racial group still suffers from the effects of past racial injustice"
_BAD = ("every national government that governs some country is such that that national government owes repair "
        "for every grave wrong that that country has done")
_BAE = "no person owes repair for some wrong that predates that person"
_BAF = "some rich country has wealth that comes in large part from slavery or colonial rule"
_BAG = ("help given to people by present need whatever their ancestry would do as much as "
        "reparations to repair any lasting harm of slavery and colonial rule")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "REPARATIONS": _s(_BAC),
    "LASTINGREPAIR": f"If {_VW}, then {_BAC}.",
    "STATEDEBT": _s(_BAD),
    "STATEDEBTREPAIR": f"If {_BAD}, then {_BAC}.",
    "NOINHERITEDGUILT": _s(_BAE),
    "TAXPAYERSBAR": f"If {_BAE}, then {_NOTBAC}.",
    "ENRICHED": _s(_BAF),
    "ENRICHEDREPAY": f"If {_BAF}, then {_BAC}.",
    "NEEDINSTEAD": _s(_BAG),
    "NEEDBAR": f"If {_BAG}, then {_NOTBAC}.",
}

ARGUMENTS = {
    "LASTINGROUTE": [_s(_VW), CLAIMS["LASTINGREPAIR"], f"so, {_BAC}."],
    "INHERITROUTE": [_s(_BAE), CLAIMS["TAXPAYERSBAR"], f"so, {_NOTBAC}."],
}

NOTES = {
    "REPARATIONS": "'The governments of countries that carried out slavery or colonial rule' "
                   "becomes 'every government that governs some country that carried out "
                   "...'. 'carried out' is a fixed past-tense phrase (no tense operator inside "
                   "a relative clause). 'owe reparations for it today, to the descendants ... "
                   "or to their countries' is one opaque predicate; 'it' becomes 'slavery or "
                   "colonial rule', 'their countries' becomes 'the countries of those "
                   "descendants'. The link between the reparations and the slavery that this "
                   "country carried out is lost.",
    "LASTINGREPAIR": "The antecedent is the affirmative PASTWRONGS sentence word for word "
                     "(atom Vw). The colon reasons (slavery and colonial rule are at the root of "
                     "that injustice; repair is owed where the harm lasts) are dropped.",
    "STATEDEBT": "'grave wrongs that the country did' becomes 'every grave wrong that that "
                 "country has done' (present perfect as a fixed V2). 'even after all who did "
                 "them or suffered them have died' is dropped: the universal already covers "
                 "those wrongs, but the time of owing is lost. The analogy 'just as it still "
                 "owes the country's old debts' is a reason and is dropped. 'repair' (STATEDEBT, "
                 "NOINHERITEDGUILT) and 'reparations' (REPARATIONS) stay different predicates: "
                 "no claim says a government is a person.",
    "STATEDEBTREPAIR": "The antecedent is the STATEDEBT sentence word for word.",
    "NOINHERITEDGUILT": "'a wrong that was done before they were born' becomes 'some wrong "
                        "that predates that person' ('predate' a person: earlier than the "
                        "birth of that person).",
    "TAXPAYERSBAR": "'need not pay reparations' becomes 'not every government ... owes "
                    "reparations': the weakest denial of REPARATIONS (atom ¬Bac). 'pay' is "
                    "read as 'owe'. The colon reason ('the money would come from citizens "
                    "who did no such wrong') is dropped.",
    "ENRICHED": "'Much of the wealth of some rich countries' becomes 'some rich country has "
                "wealth that comes in large part from ...' (one opaque predicate). 'today' is "
                "the present tense.",
    "ENRICHEDREPAY": "The colon reason ('wealth gained by injustice ought to go back to those "
                     "wronged or to their heirs') is dropped.",
    "NEEDINSTEAD": "A plural-free name for need-based help plus an opaque counterfactual "
                   "phrase ('would do as much as reparations ...'). Lost: the comparison of "
                   "amounts and the 'any' quantifier, which stay inside the phrase.",
    "NEEDBAR": "As TAXPAYERSBAR. The colon recommendation ('they ought to help people by "
               "their need instead') is dropped.",
}
