"""Atlas English for the trade cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V3, add

N("country", "countries"); N("industry", "industries"); N("worker"); N("seller")
A("new")
AP("richer as a whole"); AP("protected from foreign competition for a time")
PN("foreign competition"); PN("free trade")
V3("protect", "from")
V1("lose", "a job to imports from countries where wages are low")
V1(("find", "found", "found"), "work as good again")
V1(("grow", "grew", "grown"), "strong enough to compete with foreign rivals")
V1(("take", "took", "taken"), "part in free trade")
V1("lose", "from free trade")
V1(("give", "gave", "given"),
   "more weight to the interests of its own citizens than to the interests of foreigners")
add("have a right to buy goods from", "V2", 'v2 haveV "a right to buy goods from"')

_ZZ = ("every country ought to protect some industry that that country has from foreign "
       "competition")
_NOTZZ = ("every country ought to protect no industry that that country has from foreign "
          "competition")
_JE = ("every country ought to give more weight to the interests of its own citizens than to "
       "the interests of foreigners")
_JY = ("many workers are such that both that worker loses a job to imports from countries "
       "where wages are low and it will always be the case that that worker does not find "
       "work as good again")
_EN = ("some new industry is such that it is necessary that either that industry does not "
       "grow strong enough to compete with foreign rivals or that industry is protected from "
       "foreign competition for a time")
_OZ = ("every country that takes part in free trade is such that both that country is richer "
       "as a whole and some person that belongs to that country loses from free trade")
_ZJ = "every person has a right to buy goods from every seller"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "PROTECTION": _s(_ZZ),
    "TRADEJOBS": _s(_JY),
    "JOBSBRIDGE": f"If {_JE} and {_JY}, then {_ZZ}.",
    "INFANTINDUSTRY": _s(_EN),
    "INFANTBRIDGE": f"If {_EN}, then {_ZZ}.",
    "TRADEGAINS": _s(_OZ),
    "GAINSBRIDGE": f"If {_OZ}, then {_NOTZZ}.",
    "FREEEXCHANGE": _s(_ZJ),
    "EXCHANGEBRIDGE": f"If {_ZJ}, then {_NOTZZ}.",
}

HIDDEN = {
    "SOMECOUNTRY": "Some country exists.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D: 'ought to protect some industry' (PROTECTION) and 'ought to protect no "
             "industry' (GAINSBRIDGE, EXCHANGEBRIDGE) clash only if some ideal world exists.",
    "SOMECOUNTRY": "Hidden: the atom Zz ('a country ought to ...') is read as 'every country "
                   "ought to ...'. Zz and not-Zz clash only if some country exists.",
    "PROTECTION": "Generic 'a country' becomes 'every country'. 'give some of its industries "
                  "protection from foreign competition' becomes 'protect some industry that "
                  "that country has from foreign competition' (no possessives).",
    "TRADEJOBS": "'cost many workers their jobs, and many of those workers never find work as "
                 "good again' becomes one 'many workers' that both lose a job and never again "
                 "find work as good. This merges the two 'many'. 'never' is 'it will always "
                 "be the case that ... does not'. 'countries where wages are low' stays inside "
                 "an opaque verb phrase (no 'where' relatives).",
    "JOBSBRIDGE": "The antecedent 'cost many workers their jobs for good' is the TRADEJOBS "
                  "sentence, as the atom layer has it. 'more weight to its own citizens' "
                  "interests than to foreigners' interests' is an opaque verb phrase (atom Je, "
                  "home in another cluster): the pronoun 'its' is inside it.",
    "INFANTINDUSTRY": "'can grow strong enough ... only if they are protected' becomes 'it is "
                      "necessary that either the industry does not grow ... or it is "
                      "protected'. Plural 'some new industries' becomes 'some new industry'. "
                      "The time order (protection first, then growth) is lost.",
    "INFANTBRIDGE": "The antecedent is the INFANTINDUSTRY sentence ('to compete' with foreign "
                    "rivals made explicit).",
    "TRADEGAINS": "'makes ... richer as a whole' becomes 'is richer as a whole': the causal "
                  "'makes' and the comparison base (richer than without trade) are lost. "
                  "'even though some of its people lose' becomes the conjunct 'some person "
                  "that belongs to that country loses from free trade'.",
    "GAINSBRIDGE": "The reason 'its gains can pay to help those who lose' is dropped (rule 2). "
                   "'ought not give any of its industries protection' becomes 'ought to "
                   "protect no industry that that country has ...'.",
    "FREEEXCHANGE": "'People have a right' is a universal right: 'every person has a right'. "
                    "'from whoever they choose, wherever the seller lives' becomes 'from every "
                    "seller': a right to buy from any seller at all is the right to choose "
                    "among them, and 'every' covers foreign sellers.",
}
