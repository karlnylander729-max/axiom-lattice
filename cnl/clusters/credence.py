"""Atlas English for the credence cluster."""
from cnl.lexicon import N, A, PN, add

N("belief"); N("agent"); N("credence"); N("threshold")
N("belief about probabilities", "beliefs about probabilities")
A("basic")
PN("the state of belief"); PN("the state of credence")
add("be above", "V2", 'v2be "above"')

_FC = ("some threshold is such that both every belief is such that both that belief is a "
       "credence and that belief is above that threshold and every credence that is above that "
       "threshold is a belief")
_BK = "the state of belief is more basic than the state of credence"


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "LOCKEAN": _s(_FC),
    "THRESHOLDBASIC": f"If {_FC}, then no thing that is the state of belief is "
                      "more basic than the state of credence.",
    "BELIEFFIRST": _s(_BK),
    "BELIEFROUTE": f"If {_BK}, then it is necessary that every credence is a belief about "
                   "probabilities.",
    "NOPROBBELIEF": "It is possible that some agent is such that both that agent has some "
                    "credence and that agent has no belief about probabilities.",
}

PACKS = ("DEGREES",)

UNSUPPORTED = {
    "CONJCLOSE": "conjunction term over propositions: 'if it is rational to believe each of "
                 "two propositions, it is rational to believe their conjunction'. Wave 2 "
                 "'other than' gives 'two distinct propositions', but 'their conjunction' "
                 "needs a term built from two bound propositions (a two-place function); N2 "
                 "takes one argument and 'the statement that both A and B' cannot contain "
                 "variables bound outside it. It exists only as the logic pack CONJUNCTION, "
                 "not as a sentence that can be dropped.",
    "CONSISTENT": "collective possibility over the actual beliefs: 'they can all be true "
                  "together' needs 'it is possible that every belief the agent actually has "
                  "is true'. 'every rational belief' outside 'possible' gives each belief "
                  "alone (distributive, too weak); inside it ranges over the beliefs at the "
                  "other world (wrong objects). The grammar has no 'actually' (rigid plural). "
                  "Wave 2 does not add one. The pack CONSISTENCY covers one belief at a time.",
    "LOTTERYPARADOX": "a bundled argument whose claim is 'if LOCKEAN and CONJCLOSE, then not "
                      "CONSISTENT'; CONJCLOSE and CONSISTENT still have no sentence (see "
                      "above). Also 'every ticket has the same chance' (probability). The "
                      "argument itself is in cnl/g3_arguments.py (LOTTERY), checked under "
                      "packs.",
}

NOTES = {
    "PACKS": "DEGREES: 'more basic than' is a strict order. Not needed for a conflict; it "
             "makes the comparative behave as a comparative.",
    "LOCKEAN": "'Belief is credence above a threshold' is read as an identity of states, "
               "both ways: some threshold is such that the beliefs are exactly the credences "
               "above it. 'a threshold' becomes 'some threshold' with wide scope. The label "
               "'Lockean thesis' is dropped. A belief is a state here, not a content.",
    "BELIEFFIRST": "'Belief' and 'credence' as kinds of state are names ('the state of "
                   "belief'), so that 'more basic than' compares two things. The noun 'belief' "
                   "(single states) is a different word.",
    "THRESHOLDBASIC": "The grammar has no negated comparative ('is not more basic than'). "
                      "'no thing that is the state of belief is more basic than ...' says the "
                      "same.",
    "BELIEFROUTE": "'credences are beliefs about probabilities' is read as a necessary "
                   "universal (a thesis about what credences are). NOPROBBELIEF says 'can'; "
                   "an actual universal does not conflict with a possibility, and the atom "
                   "layer's conflict needs the two at one modal level.",
    "NOPROBBELIEF": "'Agents can have credences without beliefs about probabilities' becomes "
                    "'it is possible that some agent has some credence and has no belief "
                    "about probabilities'.",
}
