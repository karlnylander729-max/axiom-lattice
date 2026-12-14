"""The idealism and theology claims in Atlas English (G1).

Each entry: id -> (current English text, Atlas English text).
Rewrites keep the claim; where the English bundled a reason or left a
term vague, the note in NOTES says what changed.
"""
CLAIMS = {
    "THEISM": "God exists.",
    "EVIL": "The actual world contains some evil.",
    "BESTCREATION": "If God exists, then God creates some world that no feasible world beats.",
    "ALLFEASIBLE": "Every world is feasible.",
    "BETTERNOEVIL": "Some world that contains no evil beats every world that contains some evil.",
    "NOEVILIFBEST": "If God creates some world that no feasible world beats and every world is "
                    "feasible and some world that contains no evil beats every world that "
                    "contains some evil, then the actual world contains no evil.",
    "INFEASIBLEFREE": "If some world is not feasible, then some creature has source freedom "
                      "and determinism is false.",
    "GODNONNAT": "If God exists, then God is not natural.",
    "NATONLY": "Every thing that exists is natural.",
    "NATEVIL": "The actual world contains some suffering that some natural event causes.",
    "NATURALISEVIL": "Every suffering that some natural event causes is an evil.",
    "GRATUITOUSISEVIL": "Every gratuitous evil is an evil.",
    "NATFREE": "If God exists, then every suffering that some natural event causes is caused "
               "by some free creature that is not human.",
    "NOANGELS": "No suffering that some natural event causes is caused by some free creature "
                "that is not human.",
    "GRATUITOUS": "The actual world contains some gratuitous evil.",
    "INSCRUTABLE": "Some evil that the actual world contains is such that we know of no good "
                   "that justifies God in allowing that evil.",
    "NOSEEUM": "If some evil that the actual world contains is such that we know of no good "
               "that justifies God in allowing that evil, then the actual world contains "
               "some gratuitous evil.",
    "NOGRATUITOUS": "If the actual world is feasible and no feasible world beats the actual "
                    "world, then the actual world contains no gratuitous evil.",
    "HIDDEN": "Some nonresistant nonbeliever exists.",
    "LOVENOHIDING": "If God exists, then no nonresistant nonbeliever exists.",
    "EXTKNOW": "We know that we have hands.",
    "VEILOFIDEAS": "Every thing that we directly perceive is mind-dependent.",
    "MINDINDEPENDENCE": "Every physical object is mind-independent.",
    "VEILSKEPTIC": "If every physical object is mind-independent and every thing that we "
                   "directly perceive is mind-dependent, then we do not know that we have hands.",
    "UNPERCEIVED": "Some physical object that no creature perceives exists.",
    "PERCEIVEDBYGOD": "If no physical object is mind-independent, then every physical object "
                      "that no creature perceives is perceived by some mind that is not a creature.",
    "NOPERCEIVER": "No mind that is not a creature perceives some physical object that no "
                   "creature perceives.",
    "PERCEIVERISGOD": "If some mind that is not a creature perceives every physical object that "
                      "no creature perceives, then God exists.",
}

# Premises the atom layer assumes without stating them.
HIDDEN = {
    # PERCEIVERISGOD needs one perceiver for all unperceived objects.
    "ONEPERCEIVER": "If every physical object that no creature perceives is perceived by some "
                    "mind that is not a creature, then some mind that is not a creature "
                    "perceives every physical object that no creature perceives.",
    # The theodicy claims treat the world God creates as the actual world.
    "CREATEDISACTUAL": "Every world that God creates is the actual world.",
    # The idealist branch of PERCEIVEDBYGOD.
    "IDEALISM": "No physical object is mind-independent.",
}
