"""Atlas English for the spacetime cluster."""
from cnl.lexicon import N, AP, PN, V1, add

N("substance")
PN("spacetime"); PN("rotation")
PN("the laws of general relativity", plural=True)
AP("fixed by the relations among material things")
V1("fix", "exactly one possible future from the state of the world at one time")
add("be a smooth rearrangement of", "V2", 'v2be "a smooth rearrangement of"')

_RW = "rotation is not fixed by the relations among material things"
_SS = "spacetime is a substance"
_HH = ("some world that is a smooth rearrangement of the actual world is not identical to the "
       "actual world")
_GY = ("the laws of general relativity fix exactly one possible future from the state of the "
       "world at one time")


def _s(text):
    return text[0].upper() + text[1:] + "."


CLAIMS = {
    "ABSOLUTEROTATION": _s(_RW),
    "BUCKET": f"If {_RW}, then {_SS}.",
    "SHIFTDISTINCT": f"If {_SS}, then {_HH}.",
    "SHIFTNOREASON": "If every fact that holds is explained by some explanation that holds, then every world that is a smooth "
                     "rearrangement of the actual world is the actual world.",
    "HOLE": f"If {_HH}, then the laws of general relativity do not fix exactly one possible "
            "future from the state of the world at one time.",
    "GRDETERMINISM": _s(_GY),
}

NOTES = {
    "ABSOLUTEROTATION": "'Whether an object rotates does not depend only on its relations to "
                        "other material things' becomes 'rotation is not fixed by the relations "
                        "among material things' (an opaque predicate of rotation; 'whether' "
                        "clauses are outside the grammar). The bucket and globes examples are "
                        "dropped: they are the evidence, not the claim.",
    "BUCKET": "'If so' is spelled out. The gloss 'relations among material things cannot fix "
              "which objects rotate' restates the antecedent and is dropped.",
    "SHIFTDISTINCT": "'a world like ours but with its material things smoothly rearranged over "
                     "the spacetime points is a distinct possibility' becomes 'not every world "
                     "that is a smooth rearrangement of the actual world is not identical to the "
                     "actual world' (wave 2: negated real identity; before, 'not every ... is "
                     "the actual world' gave the same truth conditions indirectly). "
                     "'distinct possibility' is read as non-identity of worlds. 'A world like "
                     "ours' is narrowed to the actual world; the general claim about any two "
                     "such worlds is lost, but the atom Hh needs only one such pair.",
    "SHIFTNOREASON": "'no two possibilities differ only by such a rearrangement' is read for the "
                     "actual world: every smooth rearrangement of it is identical to it. The "
                     "reason ('nothing could explain why one holds rather than the other') is "
                     "dropped. 'If every fact has an explanation' uses the sufficient_reason "
                     "wording of PSR.",
    "HOLE": "The reason (a rearrangement confined to a future region gives many futures that "
            "match the past) is dropped; the claim is the conditional. 'with the state of the "
            "world at one time' and 'fix exactly one possible future' stay inside one opaque "
            "predicate of the laws. Wave 2 has 'given that' and 'exactly one', but the "
            "sentence would need 'exactly one future is possible given the laws and the state "
            "at one time': quantification over futures (or worlds that agree up to a time) "
            "and a time-indexed state, which the grammar lacks. The antecedent is the "
            "SHIFTDISTINCT consequent, now with negated identity.",
    "GRDETERMINISM": "Same opaque predicate as HOLE.",
}
