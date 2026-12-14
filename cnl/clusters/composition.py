"""Atlas English for the composition cluster."""
from cnl.lexicon import N, A, PN

N("object"); N("animal")
A("composite"); A("restricted"); A("vague")
PN("composition")

CLAIMS = {
    "COMPOSITES": "Some composite object exists.",
    "RESTRICTED": "Composition is restricted.",
    "VAGUECOMP": "If composition is restricted and some composite object exists, "
                 "then composition is vague.",
    "NOVAGUE": "It is necessary that composition is not vague.",
    "ANIMALCOMP": "If we are animals, then some composite object exists.",
}

PACKS = ("T",)

NOTES = {
    "PACKS": "T (necessity implies truth): NOVAGUE says 'cannot be vague'. Without T it says "
             "nothing about the actual world, and the conflict with VAGUECOMP does not hold.",
    "COMPOSITES": "'Some composite objects' (plural) becomes 'some composite object': only "
                  "existence matters.",
    "RESTRICTED": "'Arbitrary sums do not exist' is read as the atom reading 'composition is "
                  "restricted' (some things compose nothing). The example (my nose + the "
                  "Eiffel Tower) is dropped. The exact content needs plural quantification "
                  "('some things compose no object'), which Atlas English lacks, so "
                  "'restricted' stays an opaque predicate of composition.",
    "VAGUECOMP": "'happens' becomes 'some composite object exists' (the atom Oc). 'must "
                 "sometimes be vague' becomes 'composition is vague': 'vague' means vague in "
                 "some case. 'must' is read as the force of the conditional (the conclusion "
                 "of the Lewis-Sider argument), not as a separate necessity.",
    "NOVAGUE": "'cannot be vague' becomes 'it is necessary that composition is not vague'. "
               "The bundled consequence 'and so existence' is dropped: the claim is about "
               "composition.",
    "ANIMALCOMP": "Kept as 'animals', as the claim says. ANIMAL (identity) says 'human "
                  "animals'; 'human animal' entails 'animal', so the link holds.",
}
