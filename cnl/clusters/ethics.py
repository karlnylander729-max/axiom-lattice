"""Atlas English for the ethics cluster."""
from cnl.lexicon import N, A, AP, V1, V2, Doc

Doc("act consequentialism")
N("punishment"); N("constraint against harming", "constraints against harming")
A("agent-relative"); A("wrong"); A("permissible")
AP("justified by consequences")
V1("push", "the large man off the footbridge")
V2(("give", "gave", "given"), "away")

_RI = "some agent-relative constraint against harming exists"

CLAIMS = {
    "ACTCONS": "Act consequentialism is true.",
    "DEMAND": "If act consequentialism is true, then it is obligatory that we give away most "
              "things.",
    "NODEMAND": "It is permitted that we do not give away most things.",
    "FOOTBRIDGE": "If act consequentialism is true, then pushing the large man off the "
                  "footbridge is permissible.",
    "NOPUSH": "Pushing the large man off the footbridge is wrong.",
    "CONSTRAINTS": _RI[0].upper() + _RI[1:] + ".",
    "CONSTRFB": "If some constraint against harming exists, then pushing the large man off "
                "the footbridge is wrong.",
    "CONSTRNOTAC": f"It is necessary that if {_RI}, then act consequentialism is false.",
    "PUNCONS": "If act consequentialism is true, then some punishment is justified by "
               "consequences.",
}

PACKS = ("ACTS", "T")

NOTES = {
    "PACKS": "ACTS: 'wrong' and 'permissible' act types are forbidden and permitted to "
             "everyone; this links NOPUSH and CONSTRFB (wrong) to FOOTBRIDGE (permissible). "
             "T: CONSTRNOTAC is read as necessity ('incompatible'); T brings it to the "
             "actual world.",
    "DEMAND": "'Act consequentialism demands X' is read as: if act consequentialism is true, "
              "then X is obligatory. 'Giving most things away' becomes 'we give away most "
              "things' (the agent is made explicit as 'we').",
    "NODEMAND": "'Morality is not that demanding' is read as the negation of the DEMAND "
                "consequent: it is permitted that we do not give away most things (not "
                "obligatory). 'That demanding' refers back to DEMAND; the atom layer reads it "
                "the same way (one atom Dm).",
    "FOOTBRIDGE": "'Pushing in the footbridge case' is one fixed act type, 'pushing the large "
                  "man off the footbridge' (the case is not analysed). 'allows' is read as "
                  "'is permissible' under act consequentialism.",
    "CONSTRAINTS": "'Agent-relative constraints against harming exist' read as existential.",
    "CONSTRFB": "'Constraints forbid X' read as: if some constraint against harming exists, "
                "then X is wrong. CONSTRAINTS (agent-relative) entails the antecedent.",
    "CONSTRNOTAC": "'Constraints' is the agent-relative constraints of CONSTRAINTS. "
                   "'Incompatible' becomes necessity of the conditional.",
    "PUNCONS": "'Justifies punishment by its consequences' read as: if act consequentialism "
               "is true, then some punishment is justified by consequences (the atom Cs, "
               "shared with punishment; same sentence there). 'its' is dropped: the grammar "
               "has no pronouns, and 'justified by consequences' is one predicate.",
}
