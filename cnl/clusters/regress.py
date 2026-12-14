"""Atlas English for the regress cluster."""
from cnl.lexicon import N, A, AP, V2, add

N("belief"); N("agent"); N("mind"); N("thing")
N("ordinary fact about the external world", "ordinary facts about the external world")
N("chain of justifying reasons", "chains of justifying reasons")
A("justified"); A("circular"); A("infinite"); A("finite")
AP("justified without support from other beliefs"); AP("justified by coherence alone")
V2("end", "in")
add("have a reason for", "V2", 'v2 haveV "a reason for"')
add("be a reason for", "V2", 'v2be "a reason for"')

_HR = ("it is necessary that every agent that has some justified belief has a reason for that "
       "belief")
_OB = "it is necessary that every thing that is a reason for some belief is a belief"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "KNEEDSJ": "It is necessary that every agent that knows some ordinary fact about the "
               "external world has some justified belief.",
    "REGRESS": "If some belief is justified, then every chain of justifying reasons is such "
               "that either that chain of justifying reasons ends in some belief that is "
               "justified without support from other beliefs or that chain of justifying "
               "reasons is such that either that chain of justifying reasons is circular or "
               "that chain of justifying reasons is infinite.",
    "HASREASON": _s(_HR),
    "ONLYBELIEFS": _s(_OB),
    "NOBASIC": f"If {_HR} and {_OB}, then no belief is justified without support from other "
               "beliefs.",
    "ISOLATION": "It is necessary that no belief is justified by coherence alone.",
    "FINITEMIND": "It is necessary that no finite mind has some infinite chain of justifying "
                  "reasons.",
}

HIDDEN = {
    "WEAREAGENTS": "We are agents.",
    "HANDSORDINARY": "The statement that we have hands is an ordinary fact about the external "
                     "world.",
    "CHAINEXISTS": "If some belief is justified, then some chain of justifying reasons exists.",
    "CIRCLEISCOHERENCE": "If some circular chain of justifying reasons exists, then some belief "
                         "is justified by coherence alone.",
    "FINITEHOLDERS": "Every infinite chain of justifying reasons is such that some finite mind "
                     "has that chain of justifying reasons.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): KNEEDSJ ('needs'), HASREASON and ONLYBELIEFS "
             "(conceptual conditions), ISOLATION and FINITEMIND ('cannot') are read as "
             "necessities. Without T they say nothing about the actual world.",
    "KNEEDSJ": "'Knowing ordinary facts' becomes 'every agent that knows some ordinary fact "
               "about the external world' (the noun epistemology uses); 'justified beliefs' "
               "becomes 'some justified belief' (the belief need not be of that fact). 'knows' is the predicate that 'knows that' also uses.",
    "REGRESS": "The three-way 'end in ..., go in a circle, or go on forever' is a nested "
               "'either ... or'. 'basic beliefs' becomes 'some belief that is justified "
               "without support from other beliefs', the words NOBASIC uses. 'go in a circle' "
               "and 'go on forever' become 'circular' and 'infinite'. The generic 'chains' is "
               "a universal; that some chain exists is the hidden premise CHAINEXISTS.",
    "HASREASON": "'the subject' becomes the agent that has the belief. The same sentence, "
                 "with 'possible' and 'does not have', is the consequent of the justification "
                 "cluster's RELNOREASON.",
    "ONLYBELIEFS": "'Only beliefs can be reasons for beliefs' becomes a necessary universal "
                   "over things that are a reason for some belief.",
    "NOBASIC": "'justification needs reasons' and 'only beliefs are reasons' are the "
               "HASREASON and ONLYBELIEFS sentences. 'basic' is spelled out as in REGRESS; the "
               "predicate is opaque, so the step from the antecedent to the consequent is not "
               "derived.",
    "ISOLATION": "The reason after the colon ('a coherent system can have no connection with "
                 "the world') is dropped: it does not entail the claim without further "
                 "premises. 'Coherence alone cannot justify' becomes 'it is necessary that no "
                 "belief is justified by coherence alone'.",
    "FINITEMIND": "'an infinite chain of reasons' becomes 'some infinite chain of justifying "
                  "reasons', the noun REGRESS uses.",
    "WEAREAGENTS": "Hidden: KNEEDSJ is about every agent; EXTKNOW is about us.",
    "HANDSORDINARY": "Hidden: EXTKNOW says we know that we have hands; KNEEDSJ speaks of "
                     "ordinary facts. The atom layer reads Kw as both.",
    "CHAINEXISTS": "Hidden: REGRESS says what every chain does, not that a chain exists. The "
                   "regress argument gets a chain from HASREASON (a justified belief has a "
                   "reason, which needs a reason, ...); the atom layer assumes it.",
    "CIRCLEISCOHERENCE": "Hidden: REGRESS speaks of circular chains, ISOLATION of justification "
                         "by coherence alone. The atom Cr is both; the bridge is that a circular "
                         "chain justifies by coherence alone.",
    "FINITEHOLDERS": "Hidden: FINITEMIND is about chains that finite minds have. An infinite "
                     "chain is excluded only if some finite mind has it (every believer is a "
                     "finite mind).",
}
