"""Atlas English for the animals cluster."""
from cnl.lexicon import N, A, V1, V2, V3, V1modal, V1have

N("animal"); N("suffering"); N("being"); N("person", "people")
N("meat product"); N("farm")
N("future like ours", "futures like ours")
A("wrong"); A("permissible"); A("seriously wrong"); A("human")
V1modal("can", "cannot", "reason")
V1modal("can", "cannot", "live a healthy life without eating meat")
V1have("direct moral weight")
V1("eat", "meat"); V1("eat", "eggs and dairy"); V1("buy", "meat")
V1(("make", "made", "made"), "a difference to how many animals suffer")
V2(("undergo", "underwent", "undergone")); V2(("come", "came", "come"), "from"); V2("kill")
V2("cause", "much suffering to")
V3("deprive", "of")

_SA = "every suffering that some animal undergoes has direct moral weight"
_HS = ("every human being that cannot reason is such that every suffering that that being "
       "undergoes has direct moral weight")
_FF = "most meat products come from some farm that causes much suffering to many animals"
_NC = "most people can live a healthy life without eating meat"
_WM = ("every person that can live a healthy life without eating meat is forbidden to "
       "eat meat")
_WV = ("every person that can live a healthy life without eating meat is forbidden to "
       "eat eggs and dairy")
_FL = ("every being is such that if killing that being deprives that being of some future like "
       "ours, then killing that being is seriously wrong")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "SUFFERCOUNTS": _s(_SA),
    "HUMANSTATUS": _s(_HS),
    "MARGINALCASES": f"If {_HS}, then {_SA}.",
    "FACTORYFARMS": _s(_FF),
    "NONECESSITY": _s(_NC),
    "NEEDLESSHARM": f"If {_SA} and {_FF} and {_NC}, then {_WM}.",
    "OMNIVORE": "Eating meat is permissible.",
    "MAKESDIFF": f"If {_WM}, then buying meat makes a difference to how many animals suffer.",
    "NODIFF": "Buying meat does not make a difference to how many animals suffer.",
    "FLOANIMALS": f"If {_FL}, then {_WM}.",
    "VEGANBRIDGE": f"If {_WM}, then {_WV}.",
    "LACTOOVO": "Eating eggs and dairy is permissible.",
}

PACKS = ("ACTS",)

NOTES = {
    "PACKS": "ACTS: a permissible act type is permitted to everyone. This links OMNIVORE "
             "('eating meat is permissible') to 'is forbidden to eat meat', and LACTOOVO to "
             "'is forbidden to eat eggs and dairy'.",
    "SUFFERCOUNTS": "'Animal suffering' becomes 'every suffering that some animal undergoes'. "
                    "'has direct moral weight' is one predicate.",
    "HUMANSTATUS": "'The suffering of humans who cannot reason' becomes 'every human being "
                   "that cannot reason is such that every suffering that that being "
                   "undergoes ...' (one relative clause per noun). 'human being' is the "
                   "adjective 'human' on the noun 'being', so the anaphor is 'that being'. 'can reason' is the ability predicate of the "
                   "abortion cluster (one lexical entry, not the possibility operator).",
    "MARGINALCASES": "The 'so' reason (no morally relevant difference separates such humans "
                     "from animals with like mental abilities) and the label 'argument from "
                     "marginal cases' are dropped. The reason needs comparison between kinds "
                     "('like mental abilities') that Atlas English does not have.",
    "FACTORYFARMS": "'Most meat' (a mass noun) becomes 'most meat products'. 'cause animals "
                    "much suffering' becomes 'causes much suffering to many animals'; 'much' "
                    "stays inside the predicate (vague words stay words).",
    "NONECESSITY": "'live healthy lives without eating meat' is one ability predicate.",
    "NEEDLESSHARM": "The claim is 'if animal suffering counts, eating meat is wrong for those "
                    "who can live healthily without it'. The reason ('supporting much "
                    "suffering that is not necessary is wrong') brings in two facts: the "
                    "suffering is much (FACTORYFARMS) and not necessary (NONECESSITY). They "
                    "are written as conditions of the antecedent, as the atom layer does "
                    "(Sa ∧ Fm ∧ Nc → Wm). 'wrong for those who ...' becomes 'every person "
                    "that can ... is forbidden to eat meat'.",
    "OMNIVORE": "'Eating meat' is an act type. Under ACTS it is permitted to everyone, so it "
                "conflicts with the restricted prohibition once some person can live healthily "
                "without meat (NONECESSITY gives one: 'most' entails 'some').",
    "MAKESDIFF": "'Eating meat is wrong' is read as the NEEDLESSHARM consequent, as the atom "
                 "layer does (one atom Wm). 'one's buying' becomes the act type 'buying meat': "
                 "no possessive gerunds. 'how many animals suffer' stays inside the predicate.",
    "NODIFF": "'A single person's buying meat' becomes the act type 'buying meat'. The "
              "contrast single/collective is lost: Atlas English has no possessive gerunds "
              "and no plural agents.",
    "FLOANIMALS": "The antecedent is FUTURELIKEOURS of the abortion cluster, word for word "
                  "(the atom layer's Fl). The consequent is the NEEDLESSHARM consequent.",
    "VEGANBRIDGE": "The 'so' reason (egg and dairy farming causes much suffering and kills "
                   "male chicks and calves) is dropped. 'so is eating eggs and dairy' copies "
                   "the predicate 'forbidden for every person that can live healthily without "
                   "meat'.",
    "CONFLICTS": "All six atom conflicts are reproduced; no NEW conflict. "
                 "No hidden premise is needed: 'most people can ...' gives some person for the "
                 "restricted prohibition.",
}
