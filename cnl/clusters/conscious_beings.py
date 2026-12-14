"""Atlas English for the conscious_beings cluster."""
from cnl.lexicon import N, A, AP, V1have, add

A("mental"); N("state"); N("subject"); N("thought"); N("infant"); N("cat"); N("insect")
N("insect brain"); N("plant"); N("computer program"); A("digital"); N("computer"); N("animal")
A("conscious"); A("newborn"); A("human")
add("be about", "V2", 'v2be "about"')
add("have", "V2", "v2 haveV []")
V1have("enough neurons to support consciousness")
V1have("a cortex like ours")
AP("conscious by running the right program")

_HOT = ("every conscious mental state is such that some subject that has that state "
        "has some thought that is about that state")
_BX = "no insect brain has enough neurons to support consciousness"
_CE = "only animals that have a cortex like ours are conscious"
_NONE = "no insect is conscious and no plant is conscious and no computer program is conscious"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "HIGHERORDERTHOUGHT": _s(_HOT),
    "HOTEXCLUDES": f"If {_HOT}, then no newborn human infant is conscious and no cat is "
                   "conscious.",
    "NEWBORNS": "Every newborn human infant is conscious.",
    "CATS": "Every cat is conscious.",
    "INSECTS": "Every insect is conscious.",
    "SMALLBRAINS": _s(_BX),
    "SMALLNOTCONSCIOUS": f"If {_BX}, then no insect is conscious.",
    "PLANTS": "Every plant is conscious.",
    "NERVOUSSYSTEM": "No plant is conscious.",
    "AISPEECH": "Some computer program is conscious.",
    "AIINDICATORS": "No computer program is conscious.",
    "PROGRAMDIGITAL": "If some computer program is conscious, then it is possible that some "
                      "digital computer is conscious by running the right program.",
    "CORTEXEXCLUDES": f"If {_CE}, then {_NONE}.",
}

ARGUMENTS = {
    "CORTEXEXCLUDES": ["No insect has a cortex like ours.", "No plant has a cortex like ours.",
                       "No computer program has a cortex like ours.",
                       f"so, if {_CE}, then {_NONE}."],
}

HIDDEN = {
    "NEWBORNSEXIST": "Some newborn human infant exists.",
    "CATSEXIST": "Some cat exists.",
    "INSECTSEXIST": "Some insect exists.",
    "PLANTSEXIST": "Some plant exists.",
}

NOTES = {
    "HIGHERORDERTHOUGHT": "'its subject' becomes 'some subject that has that state' "
                          "(no possessives). 'that very state' is the anaphor 'that mental "
                          "state'.",
    "HOTEXCLUDES": "'If so' is spelled out as HIGHERORDERTHOUGHT. The reason 'they have no "
                   "thoughts about their own mental states' is dropped: the step from it to "
                   "'not conscious' needs 'a being is conscious only if some mental state of "
                   "that being is conscious', and the HOT sentence's 'some subject' need not be "
                   "the newborn or the cat.",
    "NEWBORNS": "'Newborn human infants are conscious' read as universal, so that it conflicts "
                "with HOTEXCLUDES. The same holds for CATS, INSECTS and PLANTS.",
    "NEWBORNSEXIST": "Hidden: the universal claims (NEWBORNS, CATS, INSECTS, PLANTS) conflict "
                     "with their 'no ... is conscious' denials only if the kind is not empty. "
                     "The atom layer assumes this. The same holds for CATSEXIST, INSECTSEXIST "
                     "and PLANTSEXIST.",
    "SMALLBRAINS": "'enough neurons to support consciousness' stays one opaque predicate "
                   "(no threshold, rule 10).",
    "NERVOUSSYSTEM": "The reason 'every being with good evidence of consciousness has a "
                     "nervous system, and plants have none' is dropped: it concerns evidence, "
                     "and 'no evidence' does not entail 'not conscious', so as ARGUMENTS it "
                     "would not prove the claim.",
    "AISPEECH": "'that exist now' is the present tense of the sentence. The example 'such as "
                "large language models' is dropped.",
    "AIINDICATORS": "'that exists now' is the present tense of the sentence.",
    "PROGRAMDIGITAL": "'conscious by running the right program' is one opaque predicate ('by' "
                      "as means is beyond the grammar). The reason 'computer programs that "
                      "exist now run on digital computers' is dropped. 'some possible digital "
                      "computer' becomes 'it is possible that some digital computer'.",
    "CORTEXEXCLUDES": "'only animals with a cortex like ours' uses the 'only Ns' quantifier. "
                      "The reason 'none has such a cortex' goes to ARGUMENTS.",
}
