"""Atlas English for the billionaires cluster."""
from cnl.lexicon import N, V1, V2, V1have

N("person", "people"); N("thing"); N("market income")
V1("deserve", "to own a billion dollars or more")
V1("deserve", "reward only for effort and for risks and costs taken on")
V1("own", "a billion dollars or more")
V1have("a fortune that comes from building firms that sell what people choose to buy and not "
       "from inheritance or monopoly power or favours from government")
V1have("a lead in wealth over others who worked as hard and as well that comes mostly from luck")
V2("deserve"); V2("earn")
V2(("come", "came", "come"), "by luck to")

_AZ = "some person deserves to own a billion dollars or more"
_NOTAZ = "no person deserves to own a billion dollars or more"
_DD = "every person deserves every market income that that person earns"
_ZL = ("most people that own a billion dollars or more have a fortune that comes from building "
       "firms that sell what people choose to buy and not from inheritance or monopoly power or "
       "favours from government")
_LE = ("every person that owns a billion dollars or more has a lead in wealth over others who "
       "worked as hard and as well that comes mostly from luck")
_LZ = "no person deserves some thing that comes by luck to that person"
_EJ = "every person deserves reward only for effort and for risks and costs taken on"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "BILLIONDESERVED": _s(_AZ),
    "BUILTFORTUNES": _s(_ZL),
    "EARNEDFORTUNE": f"If {_DD} and {_ZL}, then {_AZ}.",
    "LUCKYFORTUNES": _s(_LE),
    "LUCKUNDESERVED": _s(_LZ),
    "LUCKBAR": f"If {_LE} and {_LZ}, then {_NOTAZ}.",
    "EFFORTDESERT": _s(_EJ),
    "EFFORTBAR": f"If {_EJ}, then {_NOTAZ}.",
}

ARGUMENTS = {
    "EFFORTCHAIN": [_s(_EJ), f"If {_EJ}, then {_NOTAZ}.", f"so, it is false that {_AZ}."],
}

PACKS = ("FALSITY",)

NOTES = {
    "PACKS": "FALSITY is used only by the EFFORTCHAIN argument ('so, it is false that ...').",
    "BILLIONDESERVED": "'Some people' becomes 'some person': only existence matters. 'deserve "
                       "to own a billion dollars or more' is one predicate; the amount is not "
                       "analysed (no arithmetic over money).",
    "BUILTFORTUNES": "'Most of those who own a billion dollars or more' becomes 'most people "
                     "that own a billion dollars or more'. 'gained it by building firms ...' "
                     "becomes the present 'have a fortune that comes from building firms ...' "
                     "(one opaque predicate; the past tense and the pronoun are lost). The "
                     "list 'inheritance, monopoly power or favours' is joined by 'or' (commas "
                     "cannot stand inside a predicate).",
    "EARNEDFORTUNE": "'people deserve their market income' is the justice MERIT sentence. The "
                     "shorter wording 'sell what people choose to buy' is read as the "
                     "BUILTFORTUNES sentence, as the atom layer does (one atom Zl).",
    "LUCKYFORTUNES": "'a billionaire' is read as 'every person that owns a billion dollars or "
                     "more'. 'Most of the difference between the wealth of a billionaire and "
                     "the wealth of others who worked as hard and as well comes from luck' "
                     "becomes one opaque predicate 'has a lead in wealth over others who worked "
                     "as hard and as well that comes mostly from luck'. 'most of the "
                     "difference' (a proportion of an amount) is outside the grammar.",
    "LUCKUNDESERVED": "'No one deserves what comes to them by luck' becomes 'no person "
                      "deserves some thing that comes by luck to that person'. 'deserve' is the "
                      "justice V2.",
    "LUCKBAR": "The antecedents are the LUCKYFORTUNES and LUCKUNDESERVED sentences. The step "
               "from 'the lead in wealth comes mostly from luck' to 'no one deserves a billion' "
               "is carried by the conditional itself; the compiled LUCKUNDESERVED does not reach "
               "'deserves to own a billion dollars' alone.",
    "EFFORTDESERT": "'People' is read as 'every person'. 'deserve reward only for their effort "
                    "and for the risks and costs they take on' is one opaque predicate (the "
                    "pronouns become 'taken on'). 'not for the value that their work happens to "
                    "produce' is dropped: 'only' already excludes it.",
    "EFFORTBAR": "The colon gloss ('no one's effort, risks and costs are thousands of times "
                 "those of others') is the reason for the bar; it is dropped (comparison of "
                 "quantities by a factor).",
}
