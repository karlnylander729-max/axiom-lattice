"""Atlas English for the modality cluster."""
from cnl.lexicon import N, A, AP, V1, PN, V2, add

N("possible world"); N("ersatz world"); N("universe"); N("multiverse")
N("individual"); N("counterpart"); N("counterpart statement")
A("concrete"); A("world-bound"); A("otherworldly")
AP("indispensable to modal theorizing")
PN("Humphrey"); PN("the election")
V1(("do", "did", "done"), "the work of possible worlds")
V2("talk", "about"); V2(("win", "won", "won"))
add("be about", "V2", 'v2be "about"')

_PW = "talking about possible worlds is indispensable to modal theorizing"
_EF = "no ersatz world can do the work of possible worlds"
_LR = "every possible world is a concrete universe"
_WB = "every individual is world-bound and every individual has some counterpart"
_HU = ("the statement that it is possible that it was the case that Humphrey wins the "
       "election")

CLAIMS = {
    "POSSWORLDS": _PW[0].upper() + _PW[1:] + ".",
    "ERSATZFAIL": _EF[0].upper() + _EF[1:] + ".",
    "CONCRETEWORLDS": f"If {_PW} and {_EF}, then {_LR}.",
    "MRMULTIVERSE": f"If {_LR}, then some physical multiverse exists.",
    "WORLDBOUND": f"If {_LR}, then {_WB}.",
    "COUNTERPARTNOTSELF": "Every individual is such that no counterpart statement that is about "
                          "some otherworldly counterpart that that individual has is about "
                          "that individual.",
    "DERE": _HU[0].upper() + _HU[1:] + " is about Humphrey.",
}

HIDDEN = {
    "HUMPHREYCP": "If every individual is world-bound, then Humphrey is an individual and "
                  f"{_HU} is a counterpart statement and {_HU} is about some "
                  "otherworldly counterpart that Humphrey has.",
}

NOTES = {
    "POSSWORLDS": "'Talk of possible worlds' becomes the act type 'talking about possible "
                  "worlds' (bare plural object).",
    "ERSATZFAIL": "'Abstract (ersatz) worlds' becomes the one noun 'ersatz world'; 'the work' "
                  "becomes the opaque phrase 'do the work of possible worlds'.",
    "CONCRETEWORLDS": "The 'so' marks this as a conclusion of POSSWORLDS and ERSATZFAIL; the "
                      "claim is the conditional, as the atom layer has it. 'Modal realism' "
                      "is the consequent 'every possible world is a concrete universe' here "
                      "and in MRMULTIVERSE and WORLDBOUND.",
    "MRMULTIVERSE": "The colon gloss 'many universes in which the physical constants differ' "
                    "defines 'physical multiverse' and is dropped. The consequent matches "
                    "NOMULTIVERSE in the fine-tuning cluster.",
    "WORLDBOUND": "'has counterparts' becomes 'has some counterpart'.",
    "COUNTERPARTNOTSELF": "The generic 'counterpart statements are not about the individual "
                          "itself' becomes: no counterpart statement about an otherworldly "
                          "counterpart of an individual is about that individual. "
                          "'otherworldly' keeps out the trivial case (each thing is its own "
                          "counterpart in its own world).",
    "HUMPHREYCP": "Hidden: the atom layer writes Wb -> ¬Hu. The step from world-bound "
                  "individuals to 'Humphrey could have won' being a counterpart statement "
                  "about an otherworldly counterpart is the counterpart analysis of de re "
                  "modality. No claim states it.",
    "DERE": "'could have won' becomes 'it is possible that it was the case that Humphrey "
            "wins the election'; 'himself' is dropped (plain 'about Humphrey').",
}
