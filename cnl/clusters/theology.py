"""Atlas English for the theology cluster (ported from G1)."""
CLAIMS = {
    'THEISM': 'God exists.',
    'EVIL': 'The actual world contains some evil.',
    'BESTCREATION': 'If God exists, then God creates some world that no feasible world beats.',
    'ALLFEASIBLE': 'Every world is feasible.',
    'BETTERNOEVIL': 'Some world that contains no evil beats every world that contains some evil.',
    'NOEVILIFBEST': 'If God creates some world that no feasible world beats and every world is feasible and some world that contains no evil beats every world that contains some evil, then the actual world contains no evil.',
    'INFEASIBLEFREE': 'If some world is not feasible, then some creature has source freedom and determinism is false.',
    'GODNONNAT': 'If God exists, then God is not natural.',
    'NATEVIL': 'The actual world contains some suffering that some natural event causes.',
    'NATURALISEVIL': 'Every suffering that some natural event causes is an evil.',
    'GRATUITOUSISEVIL': 'Every gratuitous evil is an evil.',
    'NATFREE': 'If God exists, then every suffering that some natural event causes is caused by some free creature that is not human.',
    'NOANGELS': 'No suffering that some natural event causes is caused by some free creature that is not human.',
    'GRATUITOUS': 'The actual world contains some gratuitous evil.',
    'INSCRUTABLE': 'Some evil that the actual world contains is such that we know of no good that justifies God in allowing that evil.',
    'NOSEEUM': 'If some evil that the actual world contains is such that we know of no good that justifies God in allowing that evil, then the actual world contains some gratuitous evil.',
    'NOGRATUITOUS': 'If the actual world is feasible and no feasible world beats the actual world, then the actual world contains no gratuitous evil.',
    'HIDDEN': 'Some nonresistant nonbeliever exists.',
    'LOVENOHIDING': 'If God exists, then no nonresistant nonbeliever exists.',
}

HIDDEN = {
    'CREATEDISACTUAL': 'Every world that God creates is the actual world.',
    'CREATEDISFEASIBLE': 'Every world that God creates is feasible.',
}

NOTES = {
    'NOGRATUITOUS': "Links to BESTCREATION only through CREATEDISFEASIBLE (God can create "
                    "only feasible worlds: the Molinist sense of 'feasible'). With all three "
                    "bridges, NOEVILIFBEST follows from the other claims, so FOL finds the "
                    "smaller conflicts without it.",
    'GRATUITOUSISEVIL': "Compiles to a claim true by form alone: 'gratuitous evil' already says 'evil'.",
    'NATEVIL': "'Natural evil' made explicit: suffering that some natural event causes.",
}
