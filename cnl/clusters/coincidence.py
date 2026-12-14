"""Atlas English for the coincidence cluster."""
from cnl.lexicon import N, A, PN, V1modal, V1have

N("object"); N("individual"); N("counterpart")
A("composite"); A("world-bound")
PN("the statue"); PN("the lump of clay")
V1modal("could", "could not", "survive being squashed into a ball")
V1have("temporal parts")

_SE = "the statue exists and the lump of clay exists"
_SM = ("the lump of clay could survive being squashed into a ball and the statue could not "
       "survive being squashed into a ball")
_TP = "every object has temporal parts"
_WB = "every individual is world-bound and every individual has some counterpart"

CLAIMS = {
    "STATUELUMP": "The statue exists and the lump of clay exists.",
    "STATUECOMPOSITE": f"If {_SE}, then some composite object exists.",
    "MODALDIFFERENCE": _SM[0].upper() + _SM[1:] + ".",
    "MODALINDISCERNIBLE": f"If the statue is the lump of clay and {_SM}, then {_WB}.",
    "NOCOINCIDENCE": f"If {_SE}, then the statue is the lump of clay.",
    "OVERLAPPINGWORMS": f"If {_TP} and {_SE}, then the statue is not identical to the lump of clay.",
}

NOTES = {
    "STATUELUMP": "'the statue' and 'the lump of clay' are proper names of the example "
                  "objects, not Russellian descriptions.",
    "STATUECOMPOSITE": "'some composite objects' becomes 'some composite object' (composition "
                       "wording, atom Oc).",
    "MODALDIFFERENCE": "'could survive being squashed into a ball' is one opaque modal "
                       "predicate (V1modal), as 'could have done otherwise' in freewill.",
    "MODALINDISCERNIBLE": "Consequent in the modality wording (atom Wb). FINDING: the claim is "
                          "true by form alone. Identity in FOL obeys Leibniz's law, and "
                          "'could survive ...' is one predicate, so the antecedent (identity "
                          "plus modal difference) is contradictory. Lewis's way out (modal "
                          "predicates are inconstant: 'could' selects a counterpart relation "
                          "by the sortal) is not expressible: Atlas English has no "
                          "sortal-relative or counterpart-relative modal predicate.",
    "NEW": "NEW conflict {STATUELUMP, MODALDIFFERENCE, NOCOINCIDENCE} in FOL: Leibniz's law "
           "alone refutes coincidence-denial plus modal difference (the Gibbard/Wiggins "
           "argument). The atom layer lets monists escape via counterpart theory (Wb), "
           "blocked only by COUNTERPARTNOTSELF and DERE. FOL closes that escape, because the "
           "grammar has no inconstant modal predicates. The conflict is real under a constant "
           "reading of 'could'; it is too strong for counterpart theorists.",
    "NOCOINCIDENCE": "'they are not two objects' becomes identity: 'the statue is the lump of "
                     "clay'. The reason (two objects cannot be made of the same clay in the "
                     "same place at once; nothing could ground their modal difference) is "
                     "dropped.",
    "OVERLAPPINGWORMS": "Temporal parts in the persistence wording (atom Tp). Wave 2: 'they "
                        "are two objects' is 'the statue is not identical to the lump of "
                        "clay' (negated real identity). Before, the workaround 'not every "
                        "thing that is the statue is the lump of clay' said the same. The "
                        "reason (the lump existed before the statue; two worms share present "
                        "temporal parts) is dropped.",
}
