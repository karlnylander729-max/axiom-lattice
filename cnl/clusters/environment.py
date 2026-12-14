"""Atlas English for the environment cluster."""
from cnl.lexicon import N, A, V1, V2, V1modal, V1have

N("animal"); N("suffering"); N("thing"); N("being"); N("whole"); A("intrinsic"); N("value")
N("last human")
A("natural"); A("non-human"); A("human"); A("morally right")
V1("destroy", "all remaining plants and animals"); V1("act", "wrongly")
V1("sacrifice", "individual people for the good of an ecosystem")
V1modal("can", "cannot", "outweigh the good of individual organisms")
V1have("direct moral weight")
V2(("undergo", "underwent", "undergone"))

_SA = "every suffering that some animal undergoes has direct moral weight"
_LX = ("it is necessary that every last human that destroys all remaining plants and animals "
       "acts wrongly")
_NH = "some non-human natural thing has some intrinsic value"
_HO = ("some natural whole has some intrinsic value that can outweigh the good of individual "
       "organisms")
_EZ = "sacrificing individual people for the good of an ecosystem is morally right"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LASTMAN": _s(_LX),
    "LASTMANVALUE": f"If {_LX}, then {_NH}.",
    "ANTHROPOCENTRISM": "Only human beings have some intrinsic value.",
    "SENTIENCE": f"If {_SA}, then {_NH}.",
    "LANDETHIC": _s(_HO),
    "HOLISMSACRIFICE": f"If {_HO}, then it is possible that {_EZ}.",
    "NOECOFASCISM": "It is necessary that sacrificing individual people for the good of an "
                    "ecosystem is not morally right.",
}

HIDDEN = {
    "NONHUMANNOTHUMAN": "No non-human thing is a human being.",
    "WHOLENOTHUMAN": "No natural whole is a human being.",
}

NOTES = {
    "LASTMAN": "'would act wrongly' in Routley's thought experiment is read as necessity: in "
               "every possible case, a last human who destroys all remaining plants and "
               "animals acts wrongly. A plain universal would be true vacuously (no last human "
               "exists). 'act wrongly' and 'destroy all remaining plants and animals' are "
               "opaque predicates.",
    "LASTMANVALUE": "The reason 'no human would be the worse for it' is dropped (it needs a "
                    "counterfactual comparison of well-being). 'the wrong must be a loss of "
                    "intrinsic value in non-human nature' is read as the atom Nh: some "
                    "non-human natural thing has some intrinsic value.",
    "ANTHROPOCENTRISM": "The claim is 'only humans have intrinsic value' ('human beings' = "
                        "the adjective 'human' on 'being'). The colon gloss ('neither "
                        "non-human beings nor natural wholes have it') is what the atom layer "
                        "writes (not Nh and not Ho); it follows only with the two HIDDEN "
                        "premises.",
    "NONHUMANNOTHUMAN": "Hidden: 'only human beings have intrinsic value' excludes non-human "
                        "natural things only if no non-human thing is a human being. True by "
                        "the meaning of 'non-human', but Atlas English treats 'non-human' as "
                        "an opaque adjective.",
    "WHOLENOTHUMAN": "Hidden: the gloss's 'nor natural wholes' needs: no natural whole is a "
                     "human being. Needed for ANTHROPOCENTRISM + LANDETHIC.",
    "SENTIENCE": "The antecedent is SUFFERCOUNTS of the animals cluster, word for word (atom "
                 "Sa). The reason 'animals are non-human natural beings' is dropped: the step "
                 "from the moral weight of a suffering to the intrinsic value of its bearer is "
                 "a further bridge the claim does not state.",
    "LANDETHIC": "'Wholes such as species and ecosystems' becomes 'some natural whole' (the "
                 "examples are dropped; the existential is the weakest reading that keeps the "
                 "thesis against anthropocentrism). Intrinsic value is an object, so 'has "
                 "some intrinsic value that can outweigh ...' entails 'has some intrinsic "
                 "value'.",
    "HOLISMSACRIFICE": "'If wholes can outweigh individuals' is read as the LANDETHIC "
                       "sentence. 'it can be right' becomes 'it is possible that ... is "
                       "morally right'. 'morally right' is a new surface form: 'right' in the "
                       "population cluster means 'correct' (the right axiology).",
    "NOECOFASCISM": "'never right' becomes 'it is necessary that ... is not morally right', "
                    "the dual of HOLISMSACRIFICE's 'it is possible that'.",
}
