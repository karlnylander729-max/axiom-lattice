"""Atlas English for the epistemology cluster."""
from cnl.lexicon import A, N, V2

N("ordinary fact about the external world", "ordinary facts about the external world")
N("brain in a vat", "brains in vats")
N("epistemic reason"); A("moral"); N("fact"); N("fact")
V2(("know", "knew", "known"))

CLAIMS = {
    "EXTKNOW": "We know that we have hands.",
    "KCLOSURE": "If we know some ordinary fact about the external world, then we know that "
                "we are not brains in vats.",
    "NOBIV": "We do not know that we are not brains in vats.",
    "EPISTREAL": "Some epistemic reason exists.",
    "PARITY": "If no moral fact exists, then no epistemic reason exists.",
    "EPNONNAT": "No epistemic reason is a natural fact.",
}

HIDDEN = {
    "HANDSORDINARY": "The statement that we have hands is an ordinary fact about the external "
                     "world.",
    "REASONSAREFACTS": "Every epistemic reason is a fact.",
}

NOTES = {
    "KCLOSURE": "'ordinary facts' read as 'some ordinary fact' (knowing any one is enough). "
                "The atom layer writes the antecedent as Kw, the atom of EXTKNOW.",
    "HANDSORDINARY": "Hidden: KCLOSURE is about ordinary facts in general; EXTKNOW is about "
                     "hands. The atom layer uses one atom Kw for both, so it silently assumes "
                     "that 'we have hands' is an ordinary fact about the external world. "
                     "Without this, [EXTKNOW, KCLOSURE, NOBIV] is consistent.",
    "EPISTREAL": "'Epistemic reasons exist' becomes 'some epistemic reason exists'. The "
                 "parenthetical reason 'denying them undermines itself' is dropped: a "
                 "self-defeat argument needs 'the denial of X is a reason against itself', "
                 "self-reference that the grammar lacks.",
    "PARITY": "'No moral facts means no epistemic reasons' becomes a conditional on "
              "existence. The label '(companions in guilt)' is dropped. The atom writes the "
              "antecedent as ¬T, the negation of MORALFACTS ('some moral fact is independent "
              "of human attitudes'); the text says 'no moral facts' at all, which is "
              "stronger than ¬T. No atom conflict of this cluster uses PARITY.",
    "EPNONNAT": "Kept as 'are not natural facts'. The atom writes W -> Z ('non-natural facts "
                "exist'), so it reads 'epistemic reasons are facts' into the claim.",
    "REASONSAREFACTS": "Hidden: [EPISTREAL, EPNONNAT, NATONLY] needs it. 'No epistemic reason "
                       "is a natural fact' leaves open that an epistemic reason is natural "
                       "but not a fact; NATONLY then makes it natural and there is no "
                       "conflict. The atom Z ('non-natural facts exist') assumes that "
                       "reasons are facts (Parfit, Scanlon); a non-factualist about reasons "
                       "denies it.",
}
