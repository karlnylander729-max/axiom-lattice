"""Atlas English for the moral_luck cluster."""
from cnl.lexicon import N, A, PN, V2, add

N("agent"); N("person", "people"); N("thing")
A("blameworthy")
PN("the driver who kills"); PN("the driver who does not kill")
V2("control")
add("be morally responsible for", "V2", 'v2be "morally responsible for"')
add("act noun", "N", 'noun (mkN "act")')

_CP = "every thing that we are morally responsible for is such that we control that thing"

CLAIMS = {
    "CPBLAME": f"If {_CP}, then every agent is such that every person that is more blameworthy "
               "than that agent controls some thing that that agent does not control.",
    "BLAMEDIFF": "The driver who kills is more blameworthy than the driver who does not kill.",
    "SAMECONTROL": "The driver who does not kill controls every thing that the driver who kills "
                   "controls and the driver who kills controls every thing that the driver who "
                   "does not kill controls.",
    "CPSOURCE": f"If {_CP} and we do not have source freedom, then we are morally responsible "
                "for no act.",
}

HIDDEN = {
    "DRIVERSAREAGENTS": "The driver who kills is a person and the driver who does not kill is "
                        "an agent.",
}

NOTES = {
    "CP": "'Under the control principle' becomes 'if' plus the punishment cluster's CONTROLP "
          "sentence, word for word.",
    "CPBLAME": "'more blame needs more control' is read as a general principle: an agent "
               "more blameworthy than another controls something the other does not. Read as "
               "a material conditional, as the atom layer does. Two nouns ('agent', 'person') "
               "are used because 'that agent' inside the relative clause of 'every agent' "
               "binds to that same noun phrase (it compiled to 'x more blameworthy than x').",
    "BLAMEDIFF": "The two drivers are names ('the driver who kills', 'the driver who does not "
                 "kill'). 'more blameworthy' needs a comparison class; it is the other driver.",
    "SAMECONTROL": "'controlled the same things' becomes control in both directions. Past "
                   "tense is dropped: the drivers' control is in the present tense, like "
                   "the rest of the case.",
    "CPSOURCE": "'no source freedom means no responsibility' becomes 'we do not have source "
                "freedom' -> 'we are morally responsible for no act' (the negation of RESP). "
                "The label 'constitutive luck' is dropped.",
    "DRIVERSAREAGENTS": "Hidden: CPBLAME speaks of agents and persons; the atom layer applies "
                        "it to the two drivers without saying that they are such.",
}
