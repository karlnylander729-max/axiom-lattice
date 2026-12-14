"""Atlas English for the lucas_penrose cluster."""
from cnl.lexicon import N, A, PN, add

N("formal system"); A("mental"); N("state"); N("functional role")
A("consistent"); A("mathematical"); A("absolutely undecidable")
PN("our Gödel sentence"); PN("human mathematical reasoning")
add("be the output of", "V2", 'v2be "the output of"')

_FN = "every mental state is a functional role"
_OA = "human mathematical reasoning is the output of some formal system"
_MC = "human mathematical reasoning is the output of some consistent formal system"
_GS = "we can know that our Gödel sentence is true"

CLAIMS = {
    "KNOWOWNGODEL": _GS[0].upper() + _GS[1:] + ".",
    "SYSTEMNOGODEL": f"If {_MC}, then it is necessary that we do not know that our Gödel "
                     "sentence is true.",
    "FUNCCOMP": f"If {_FN}, then {_OA}.",
    "CONSISTENTREASON": f"If {_OA}, then that formal system is consistent.",
    "UNDECIDABLEIFSYS": f"If {_MC}, then some mathematical truth is absolutely undecidable.",
    "NOIGNORABIMUS": "No mathematical truth is absolutely undecidable.",
}

NOTES = {
    "KNOWOWNGODEL": "'Our own Gödel sentence' is one name: the grammar has no 'the N of that "
                    "N' for an arbitrary N, so the sentence is not tied to the system.",
    "SYSTEMNOGODEL": "The claim is Mc -> not Gs. 'If we are one' is read through the atom Mc: "
                     "human mathematical reasoning is the output of a consistent formal "
                     "system. 'We cannot know' is 'it is necessary that we do not know' (the "
                     "grammar's 'can not' is 'possibly not'). The reason (a consistent formal "
                     "system cannot prove its own Gödel sentence) is dropped: it needs 'the "
                     "Gödel sentence of that system' and a bridge from what the system proves "
                     "to what we can know.",
    "FUNCCOMP": "'Functionalism is true' is written as FUNCTIONALISM (machine_minds): every "
                "mental state is a functional role.",
    "CONSISTENTREASON": "'That system' refers back to 'some formal system' in the antecedent "
                        "(donkey anaphora), so the conditional gives Mc.",
    "UNDECIDABLEIFSYS": "'Our reasoning is a consistent formal system' read as Mc (output "
                        "of). 'Absolutely undecidable for us' becomes 'absolutely undecidable': "
                        "in Gödel's sense 'absolutely' already means undecidable by human "
                        "reason, so 'for us' adds nothing.",
    "NOIGNORABIMUS": "Hilbert's 'no ignorabimus', as stated.",
}
