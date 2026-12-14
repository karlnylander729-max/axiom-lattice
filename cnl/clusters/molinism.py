"""Atlas English for the molinism cluster."""
from cnl.lexicon import N, A, AP, PN, V2, V1have, Doc

N("counterfactual"); N("counterfactual of creaturely freedom", "counterfactuals of creaturely freedom")
A("moral"); N("good"); A("moral"); N("evil")
AP("a hard fact from before creation")
V1have("middle knowledge")
V2("ground")
Doc("transworld depravity")

_CC = "some counterfactual of creaturely freedom is true"
_TW = "transworld depravity is true"
_HC = "every true counterfactual of creaturely freedom is a hard fact from before creation"
_KP = "no available act leads to some world that has a different past"

CLAIMS = {
    "MIDDLEKNOW": "God exists and God has middle knowledge.",
    "MKCCF": f"If God has middle knowledge, then {_CC}.",
    "CCFINFEAS": f"If {_CC}, then not every world is feasible.",
    "TRANSWORLD": _TW[0].upper() + _TW[1:] + ".",
    "TWCCF": f"If {_TW}, then {_CC}.",
    "TWDNOGOOD": f"If {_TW}, then no feasible world that contains some moral good contains "
                 "no moral evil.",
    "GOODFEASIBLE": "God exists and some feasible world that contains some moral good "
                    "contains no moral evil.",
    "GROUNDING": "Every true counterfactual is grounded by some thing.",
    "NOGROUNDS": "No thing grounds some counterfactual of creaturely freedom.",
    "HARDCCF": _HC[0].upper() + _HC[1:] + ".",
    "HARDCCFFIX": f"If {_CC} and {_HC} and {_KP}, then we could not have done otherwise.",
}

HIDDEN = {
    "CCFISCF": "Every counterfactual of creaturely freedom is a counterfactual.",
}

NOTES = {
    "MIDDLEKNOW": "'There is a God who has middle knowledge' becomes two clauses about the "
                  "name 'God' (as in the theology cluster).",
    "MKCCF": "'Middle knowledge needs true counterfactuals' is read as the material "
             "conditional about God, as the atom layer has it.",
    "CCFINFEAS": "'not every possible world is feasible for God' becomes 'not every world is "
                 "feasible' (theology's 'world' and 'feasible', so it meets ALLFEASIBLE).",
    "TRANSWORLD": "The parenthetical (the defense needs only possible depravity) is a "
                  "comment, dropped here.",
    "TWDNOGOOD": "'has moral good and no moral evil' becomes 'that contains some moral good "
                 "contains no moral evil'. 'moral good' and 'moral evil' are single nouns.",
    "GOODFEASIBLE": "'could make a world in which free creatures do some good and never do "
                    "wrong' becomes 'some feasible world that contains some moral good "
                    "contains no moral evil', as the atom Fw has it. This reads Mackie's "
                    "'could make' as 'feasible', the very point Plantinga disputes (for him "
                    "'possible' and 'feasible' differ).",
    "GROUNDING": "'True counterfactuals need grounds' is about every true counterfactual. "
                 "'need grounds' is read as 'is grounded by some thing'.",
    "CCFISCF": "Hidden (lexical): GROUNDING speaks of counterfactuals, NOGROUNDS and MKCCF of "
               "counterfactuals of creaturely freedom.",
    "NOGROUNDS": "'counterfactuals of libertarian freedom' are the counterfactuals of "
                 "creaturely freedom (Molinist freedom is libertarian); one noun is used.",
    "HARDCCF": "'counterfactuals of freedom' read as counterfactuals of creaturely freedom; "
               "'hard facts from before creation' is one predicate.",
    "HARDCCFFIX": "'Hard true counterfactuals, with the past kept' is spelled out as CC, "
                  "HARDCCF and KEEPPAST (freewill cluster wording). 'no leeway' is LEEWAY's "
                  "negation. Lost: the counterfactuals concern our acts; the derivation "
                  "(lean/NoChoice.lean: hasker) is not reproduced.",
}
