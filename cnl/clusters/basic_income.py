"""Atlas English for the basic_income cluster."""
from cnl.lexicon import N, AP, PN, V1, V2, V1have

N("adult"); N("machine"); N("person", "people")
AP("unable to earn a living from work"); AP("able to work")
PN("the government")
V2("pay", "a universal basic income enough to meet basic needs to")
V1have("enough money to live on without having to accept whatever work is offered")
V1(("do", "did", "done"), "much of the work now done by people")
V1(("stop", "stopped", "stopped"), "working or work much less")
V1("live", "on what others produce")
V1("contribute", "something in return")
V1(("spend", "spent", "spent"), "more than a country can raise in taxes without great "
   "economic harm")

_UO = ("the government ought to pay a universal basic income enough to meet basic needs to "
       "every adult")
_NOTUO = ("the government ought not to pay a universal basic income enough to meet basic "
          "needs to every adult")
_PAY = ("it the case that the government pays a universal basic income enough to meet "
        "basic needs to every adult")
_YR = ("every person ought to have enough money to live on without having to accept whatever "
       "work is offered")
_AL = ("it will be the case that because machines do much of the work now done by people, "
       "many people are unable to earn a living from work")
_JT = (f"were {_PAY}, it would be the case that many people stop working or work much "
       "less")
_EB = ("every person that is able to work is such that if that person lives on what others "
       "produce, then that person ought to contribute something in return")
_KZ = (f"were {_PAY}, it would be the case that the government spends more than a country "
       "can raise in taxes without great economic harm")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "UNIVERSALINCOME": _s(_UO),
    "REALFREEDOM": _s(_YR),
    "FREEDOMINCOME": f"If {_YR}, then {_UO}.",
    "AUTOMATION": _s(_AL),
    "AUTOMATIONINCOME": f"If {_AL}, then {_UO}.",
    "STOPWORK": _s(_JT),
    "STOPWORKBAR": f"If {_JT}, then {_NOTUO}.",
    "RECIPROCITY": _s(_EB),
    "RECIPROCITYBAR": f"If {_EB}, then {_NOTUO}.",
    "COST": _s(_KZ),
    "COSTBAR": f"If {_KZ}, then {_NOTUO}.",
}

PACKS = ("D",)

NOTES = {
    "PACKS": "D (no conflicting obligations): UNIVERSALINCOME, FREEDOMINCOME and "
             "AUTOMATIONINCOME give 'ought to pay'; STOPWORKBAR, RECIPROCITYBAR and COSTBAR "
             "give 'ought not to pay'. Every conflict of the cluster needs the two duties to "
             "clash.",
    "UNIVERSALINCOME": "'pay every adult a universal basic income enough to meet basic needs' "
                       "becomes 'pay a universal basic income enough to meet basic needs to "
                       "every adult': Atlas English has no double-object verbs, so the income "
                       "phrase is fixed inside the verb 'pay ... to' and 'every adult' stays "
                       "a real quantifier.",
    "STOPWORKBAR": "'ought not pay it' becomes 'ought not to pay ... to every adult'. 'not' "
                   "scopes over 'every adult': the duty is not to pay every adult, which is "
                   "what refusing a universal income means. The reason 'those who work would "
                   "carry those who do not' is dropped (free relatives, a metaphor).",
    "REALFREEDOM": "'Everyone' becomes 'every person'. 'have enough money to live on without "
                   "having to accept whatever work is offered' is one opaque predicate (no "
                   "purpose clauses, no free relative 'whatever work is offered').",
    "AUTOMATION": "'Within a few decades' becomes the future 'it will be the case that': the "
                  "time span is lost. 'so much of the work ... that many people will be unable' "
                  "becomes 'because machines do much of the work now done by people, many "
                  "people are unable ...': the degree ('so much ... that') is lost, the causal "
                  "link is kept. 'machines' is a bare plural generic. 'much of the work now "
                  "done by people' stays inside the predicate (mass partitive).",
    "AUTOMATIONINCOME": "The antecedent 'machines will leave many people unable to earn a "
                        "living from work' is read as the AUTOMATION sentence, as the atom "
                        "layer does (atom Al).",
    "STOPWORK": "'A universal basic income ... would lead many people to' becomes a "
                "counterfactual: 'were it the case that the government pays ..., then it "
                "would be the case that many people ...'. 'stop working or work much less' is "
                "one opaque predicate: Atlas English has no verb phrase coordination.",
    "RECIPROCITY": "'People who are able to work and who live on what others produce' has two "
                   "relative clauses; it becomes 'every person that is able to work is such "
                   "that if that person lives on what others produce, then ...'. The generic "
                   "is read as universal. 'live on what others produce' and 'contribute "
                   "something in return' are opaque (free relative, 'in return').",
    "RECIPROCITYBAR": "The reason 'it asks nothing in return' is dropped (a pronoun, and "
                      "'ask' of a policy).",
    "COST": "Same counterfactual as STOPWORK. 'would cost more than a country could raise in "
            "taxes without great harm to its economy' becomes 'the government spends more than "
            "a country can raise in taxes without great economic harm': one opaque predicate "
            "(comparative between quantities, possessive 'its').",
    "COSTBAR": "The antecedent is the COST sentence, word for word.",
}
