"""Atlas English for the causation cluster."""
from cnl.lexicon import N, A, AP, PN, V1, V2, add

# "cause" is already a verb (V2 "cause"); the noun gets its own slug, same surface.
add("cause noun", "N", 'noun (mkN "cause")')
N("event")
A("sufficient"); A("preempting")
AP("difference-making"); AP("simple counterfactual dependence")
AP("the transfer of a conserved quantity from cause to effect")
PN("causation")
V1(("make", "made", "made"), "a difference")
V2("cause")

_WW = "causation is difference-making"
_CF = "causation is simple counterfactual dependence"
_TH = "causation is the transfer of a conserved quantity from cause to effect"
_PE = "it is possible that some preempting cause does not make a difference"

CLAIMS = {
    "DIFFMAKING": "Causation is difference-making.",
    "NOCOMPETE": f"If {_WW}, then it is possible that some event that some sufficient cause "
                 "causes is caused by some cause that is not sufficient.",
    "SIMPLEDEP": "Causation is simple counterfactual dependence.",
    "SIMPLEISDIFF": f"If {_CF}, then {_WW}.",
    "PREEMPTION": _PE[0].upper() + _PE[1:] + ".",
    "PREEMPTFAIL": f"If {_PE}, then causation is not simple counterfactual dependence.",
    "TRANSFER": "Causation is the transfer of a conserved quantity from cause to effect.",
    "PROCESSNOTDIFF": f"If {_TH}, then causation is not difference-making.",
}

NOTES = {
    "THEORIES": "'Causation is X' (a theory of what the causal relation is) is an opaque "
                "predicate of the name 'causation'. Saying what a relation is needs "
                "quantification over relations (higher order), which Atlas English lacks.",
    "DIFFMAKING": "The colon gloss is dropped. 'every cause makes a difference to its effect' "
                  "alone would be false to the claim: the gloss weakens it with 'in some cases "
                  "only when some other facts are kept the same' (holding fixed, a ceteris "
                  "paribus counterfactual). Atlas English cannot say 'keeping F fixed'.",
    "NOCOMPETE": "'sufficient causes need not compete' becomes: it is possible that an event "
                 "that a sufficient cause causes has some other cause that is not sufficient. "
                 "This is the possible denial of PRODUCTION (mind); 'other' follows because a "
                 "cause that is not sufficient differs from a sufficient one. The conflict "
                 "with PRODUCTION is skipped until mind has that sentence. It holds only if "
                 "PRODUCTION is read as necessary (or with the T pack and PRODUCTION under "
                 "'it is necessary that'); the atom layer drops 'need not'.",
    "SIMPLEDEP": "The colon gloss (c causes e exactly when, had c not happened, e would not "
                 "have happened) is dropped. It needs 'exactly when' (biconditional) and two "
                 "anaphors to two events ('that event' picks only the nearest one).",
    "PREEMPTION": "'need not make a difference' becomes 'it is possible that some preempting "
                  "cause does not make a difference'. 'make a difference' is an opaque "
                  "predicate of the cause; 'to its effect' is folded in.",
    "TRANSFER": "The example 'such as energy' is dropped.",
    "PROCESSNOTDIFF": "'the transfer of a conserved quantity' gets 'from cause to effect', so "
                      "that it is the same predicate as in TRANSFER (the atom Th is one atom).",
}
