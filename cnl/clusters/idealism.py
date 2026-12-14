"""Atlas English for the idealism cluster (ported from G1)."""
CLAIMS = {
    'VEILOFIDEAS': 'Every thing that we directly perceive is mind-dependent.',
    'MINDINDEPENDENCE': 'Every physical object is mind-independent.',
    'VEILSKEPTIC': 'If every physical object is mind-independent and every thing that we directly perceive is mind-dependent, then we do not know that we have hands.',
    'UNPERCEIVED': 'Some physical object that no creature perceives exists.',
    'PERCEIVEDBYGOD': 'If no physical object is mind-independent, then every physical object that no creature perceives is perceived by some mind that is not a creature.',
    'NOPERCEIVER': 'No mind that is not a creature perceives some physical object that no creature perceives.',
    'PERCEIVERISGOD': 'If some mind that is not a creature perceives every physical object that no creature perceives, then God exists.',
}

HIDDEN = {
    'ALLORNONE': 'Either every physical object is mind-independent or no physical object is mind-independent.',
    'ONEPERCEIVER': 'If every physical object that no creature perceives is perceived by some mind that is not a creature, then some mind that is not a creature perceives every physical object that no creature perceives.',
}

NOTES = {
    'VEILSKEPTIC': "Its antecedent says 'every physical object is mind-independent'; PERCEIVEDBYGOD needs 'no physical object is'. The atom layer reads both as one atom (Oo), so the veil conflicts need ALLORNONE: realism and idealism are taken as exhaustive.",
    'ONEPERCEIVER': "Vacuous when no object is unperceived: then it gives a non-creature mind outright. So FOL finds the God/naturalism conflict without UNPERCEIVED; that NEW conflict is this bridge's artefact.",
    'PERCEIVERISGOD': "The reason ('only an omniscient mind could perceive them all') is dropped; the claim is the conditional.",
}
