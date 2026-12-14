"""Atlas English for the minimum_wage cluster."""
from cnl.lexicon import N, PN, V1, V1have

N("low-paid working family", "low-paid working families"); N("low-paid worker")
PN("the government")
V1(("set", "set", "set"), "the minimum wage at a living wage")
V1("work", "forty hours a week")
V1have("enough money to meet the basic costs of living")
V1("leave", "poverty")
V1(("lose", "lost", "lost"), "jobs or working hours")

_MF = "the government ought to set the minimum wage at a living wage"
_YY = ("every person that works forty hours a week ought to have enough money to meet the "
       "basic costs of living")
_SET = "it the case that the government sets the minimum wage at a living wage"
_LL = f"were {_SET}, it would be the case that many low-paid working families leave poverty"
_JO = f"were {_SET}, it would be the case that many low-paid workers lose jobs or working hours"
_OW = ("every person completely owns every body that that person has and every person "
       "completely owns every natural talent that that person has and every person completely "
       "owns every act of labour that that person performs")
_NOTMF = "the government ought not to set the minimum wage at a living wage"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LIVINGWAGE": _s(_MF),
    "DECENTPAY": _s(_YY),
    "LIFTPOVERTY": _s(_LL),
    "DECENTPAYLAW": f"If {_YY} and {_LL}, then {_MF}.",
    "JOBLOSS": _s(_JO),
    "JOBLOSSBAR": f"If {_JO}, then {_NOTMF}.",
    "OWNWAGE": f"If {_OW}, then {_NOTMF}.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D (no conflicting obligations): LIVINGWAGE says the government ought to set the "
             "minimum wage at a living wage; JOBLOSSBAR and OWNWAGE say it ought not to. "
             "Without D both duties can hold at once and no conflict holds.",
    "LIVINGWAGE": "'set the minimum wage at a living wage' is one opaque predicate of 'the "
                  "government': Atlas English has no prepositional phrase 'at a living wage'.",
    "DECENTPAY": "'Anyone who works' becomes 'every person that works'. 'have enough money to "
                 "meet the basic costs of living' is one opaque predicate (no purpose clauses).",
    "LIFTPOVERTY": "'A minimum wage set at a living wage would' becomes a counterfactual: 'if "
                   "it were the case that the government sets the minimum wage at a living "
                   "wage, it would be the case that ...'. 'lift many low-paid working "
                   "families out of poverty' becomes 'many low-paid working families leave "
                   "poverty': the causal 'lift' is carried by the counterfactual, not by a "
                   "verb.",
    "DECENTPAYLAW": "Both antecedents are the DECENTPAY and LIFTPOVERTY sentences, word for "
                    "word.",
    "JOBLOSS": "Same counterfactual as LIFTPOVERTY. 'cost many low-paid workers their jobs or "
               "working hours' becomes 'many low-paid workers lose jobs or working hours' (one "
               "opaque predicate: the grammar has no possessives and no coordinated objects).",
    "JOBLOSSBAR": "'ought not set it' becomes 'ought not to set the minimum wage at a living "
                  "wage'. The reason 'it would harm many of the people it aims to help' is "
                  "dropped: it is a gloss on the antecedent, and Atlas English has no purpose "
                  "clause ('aims to help').",
    "OWNWAGE": "The antecedent is the selfownership cluster's SELFOWNERSHIP sentence, word for "
               "word (atom Ow), although the original names only labour. The reason 'a person "
               "may sell their labour at any price they accept' is dropped: it needs "
               "possessives and a free relative ('any price they accept').",
}
